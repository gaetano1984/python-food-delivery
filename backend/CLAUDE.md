# backend/CLAUDE.md

API FastAPI usata dal frontend. È un porting delle API Laravel (`filament/app/Http/Controllers/`): **le risposte devono avere la stessa forma JSON di quelle Laravel**, perché il frontend è stato scritto per quelle.

## Struttura

uvicorn carica `main:app` (`uvicorn main:app --reload`) con `/app` come cartella di lavoro: i moduli si importano in modo assoluto dalla radice di `backend/` (`from db import get_db`, `from routers.user import router`).

| File | Contenuto |
|---|---|
| `main.py` | Solo `app = FastAPI()` e un `app.include_router(...)` per ogni router. Nessuna rotta, nessuna logica. |
| `db.py` | `DATABASE_URL` (da env), `engine`, `SessionLocal`, dipendenza `get_db` |
| `schemas.py` | Modelli Pydantic dei body: `Login`, `Register` (con `NonBlankStr`), `CartItem`, `PlaceOrder` |
| `auth.py` | Tutta la compatibilità con Laravel: `bearer` (`HTTPBearer`), dipendenze `check_token` e `current_token`, `hash_password`, `verify_password`, `issue_token`, `revoke_token` |
| `routers/user.py` | `POST /user/register`, `POST /user/login`, `GET /user/me`, `GET /user/getorder`, `POST /user/logout` |
| `routers/restaurants.py` | `GET /restaurants/list`, `GET /restaurants/{id}/menu` |
| `routers/order.py` | `POST /order/place`, `POST /stripe/webhook` (con la dipendenza `raw_body`) |

- Le rotte si dichiarano **senza** `/api`: nginx toglie il prefisso. `FastAPI()` va creato senza `root_path`.

## API (contratti)

| Metodo e path | Auth | Body | Risposta 200 |
|---|---|---|---|
| `POST /user/register` | no | `{"username": email, "password", "name", "lastname"}` | `{"ok": "Utente registrato correttamente"}`; 409 se l'email esiste |
| `POST /user/login` | no | `{"username": email, "password"}` | `{"token": "id\|plain"}` |
| `GET /user/me` | Bearer | nessuno | `{"user": {name, lastname, email}}` dell'utente del token |
| `POST /user/logout` | Bearer | nessuno | `{"ok": "Logout effettuato"}`; cancella **solo** il token usato nella richiesta, gli altri login dell'utente restano validi. Rifatto con lo stesso token → 401 |
| `GET /restaurants/list` | Bearer | nessuno | `{"restaurants": [{id, type, name, address}]}` |
| `GET /restaurants/{id}/menu` | Bearer | nessuno | `{"restaurant": {name, type, address, city, CAP}, "menu": [{id, category, dishes: [{id, name, price, price_id}]}]}`: `menu` è un **array**, non un oggetto |
| `POST /order/place` | Bearer | `{"cart": [{price_id, quantity, ...}], "restaurant_id"}` | `{"url": "<stripe checkout>"}` |
| `POST /stripe/webhook` | firma `Stripe-Signature` | evento Stripe (body grezzo) | `{"received": true}` |

Errori:
- `POST /user/login`: 401 `{"detail": "Unauthorized"}` se le credenziali sono errate **o se l'utente non è `customer`**. La risposta è la stessa in tutti i casi, così da fuori non si capisce se l'account esiste né che ruolo ha. Il controllo del ruolo sta prima di `issue_token`: chi viene rifiutato non riceve token.
- Rotte protette: 401 `{"detail": "Unauthenticated."}` se il token manca, non è valido, appartiene a un utente non `customer` o a un utente cancellato.
- `GET /restaurants/{id}/menu`: 404 se il ristorante non esiste.
- `POST /stripe/webhook`: 400 se l'header `Stripe-Signature` manca o la firma non è valida.
- 422 se il body non è valido (lo fa FastAPI da solo).

`price_id` nei piatti del menu è obbligatorio: il carrello lo copia dal piatto e `/order/place` lo manda a Stripe.

## Regole

- **Rotte nei router, mai in `main.py`**: ogni file in `routers/` crea `router = APIRouter(tags=["..."])` (il tag raggruppa le rotte in `/docs`: `Utenti`, `Ristoranti`, `Ordini`) e decora le rotte con `@router.get`/`@router.post` (in un router `app` non esiste). Il path nel decoratore è completo (`'/user/login'`), come prima con `@app`.
  - Una rotta nuova va nel router del suo dominio.
  - Un dominio nuovo è un nuovo file in `routers/` più, in `main.py`, l'import con alias (`from routers.x import router as router_x`) e `app.include_router(router_x)`. L'alias serve perché ogni modulo chiama la sua variabile `router`: senza, il secondo import sovrascrive il primo senza errori.
- **Ogni modulo importa ciò che usa, dalla sua origine**: `Session` da `sqlalchemy.orm`, `text` da `sqlalchemy`, `json` dalla libreria standard, `StripeClient` da `stripe`. Non riprendere nomi passati per un altro modulo (`from db import Session`): si rompe appena quel modulo toglie l'import.
- **Endpoint con `def`, non `async def`**: la sessione SQLAlchemy è sincrona e dentro `async def` bloccherebbe il server.
- **DB**: usa la dipendenza `db: Session = Depends(get_db)`. Le query si scrivono SQL con `text()` e **parametri con nome** (`:id` più un dict, mai f-string).
  - Per leggere i risultati: `.mappings().all()` per una lista di dict, `.first()` per una riga sola.
  - Dopo INSERT/UPDATE serve `db.commit()` (la sessione ha `autocommit=False`).
  - Non usare `select *` nelle JOIN: più tabelle hanno `id`/`created_at`, quindi elenca le colonne.
- **Auth**: `check_token` è una dipendenza, l'equivalente di `auth:sanctum`. Oltre al token controlla che l'utente esista e sia `customer` (in `_verify_token`, quindi vale anche per `current_token`).
  - Password e token passano solo dalle funzioni di `auth.py`, mai da `bcrypt` o `personal_access_tokens` usati direttamente in una rotta:
    - `hash_password(password)` restituisce l'hash `$2y$`;
    - `verify_password(password, hashed)` restituisce `True`/`False`: riceve stringhe (l'`.encode()` lo fa la funzione) e il 401 lo solleva la rotta;
    - `issue_token(db, user_id)` salva il token (commit compreso) e restituisce `"{id}|{plain}"`;
    - `revoke_token(db, token_id)` cancella un solo token (commit compreso), come `currentAccessToken()->delete()` di Sanctum.
  - `check_token` si importa con `from auth import check_token`.
  - Se ti serve solo bloccare la rotta: `@router.get(..., dependencies=[Depends(check_token)])`.
  - Se ti serve l'utente: `user_id: int = Depends(check_token)` come parametro.
  - Se ti serve il token della richiesta (es. logout): `token_id: int = Depends(current_token)`. Fa la stessa verifica di `check_token` (401 compreso), ma restituisce l'id in `personal_access_tokens`.
  - Per bloccare la richiesta deve **sollevare** `HTTPException(401)`. Il valore restituito non blocca niente.
- **Body**: un modello Pydantic per ogni body, in `schemas.py`. Le liste annidate richiedono un modello per l'elemento (es. `CartItem` dentro `PlaceOrder.cart`). Usa `Field(ge=1)` e `Field(min_length=1)` per le validazioni.
- **Formato come Laravel**: i `decimal` vanno restituiti come stringa (`str(d.price)` → `"7.00"`). Dove Laravel usa `array_values`, restituisci `list(d.values())`.
- **Webhook Stripe** (`POST /stripe/webhook`): è l'unica scrittura sugli ordini che non nasce da un'azione del cliente.
  - La firma si verifica sul **body grezzo**: lo legge la dipendenza `async def raw_body(request: Request) -> bytes`, mentre l'endpoint resta `def`. Un modello Pydantic o `request.json()` cambierebbero i byte e la firma non tornerebbe più.
  - `StripeClient(STRIPE_SECRET_KEY).construct_event(payload, stripe_signature, STRIPE_WEBHOOK_SECRET)`; `SignatureVerificationError` o `ValueError` → `raise HTTPException(400)`.
  - `checkout.session.completed` → `paid`, `checkout.session.expired` → `error`, con `UPDATE ... WHERE stripe_session_id = :sid AND status = 'placed'`: un evento ripetuto non cambia niente e uno stato già avanzato non torna indietro.
  - Risponde **sempre 200**, anche per eventi ignorati o sessioni sconosciute: con un errore Stripe ritenta.
  - In locale gli eventi arrivano dal container `stripe` (Stripe CLI, `listen --forward-to api:8000/stripe/webhook`). Il suo segreto `whsec_` va in `.env` come `STRIPE_WEBHOOK_SECRET`. Se gli eventi non arrivano: `docker compose restart stripe`.
- **Configurazione** solo da env (`DATABASE_URL`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `STRIPE_SUCCESS_URL`, `STRIPE_CANCEL_URL`, `FRONTEND_URL`), passate da `docker-compose.yaml`.
- Non nominare variabili come i tipi predefiniti (`list`, `id`, `dict`), che li nascondono.

## Errori ricorrenti

- Un percorso senza `/` iniziale (`@router.get('health')`) dà 404.
- `include_router` è un metodo da chiamare, non un decoratore: `app.include_router(router_x)`, dopo `app = FastAPI()`. Con `@app.include_router` sopra una funzione, FastAPI riceve la funzione al posto del router (`AttributeError: ... '_contains_router'`). Il metodo si chiama `include_router`, non `include`.
- `from routers.x import nome` richiede che `nome` esista in `routers/x.py`: per un nome diverso si usa `as` (`ImportError: cannot import name ...`).
- Un modulo senza i suoi import fa cadere tutta l'API al reload (`NameError`): guarda i log, il traceback indica file e riga.
- `FastApi` va scritto `FastAPI`.
- `from stripe import StripeClient` crea solo il nome `StripeClient`, non `stripe`: `stripe.SignatureVerificationError` dà `NameError`. Un `except` è valutato solo quando arriva un'eccezione, quindi l'errore non esce al reload ma come 500 alla prima richiesta che fallisce.
- `return HTTPException(...)` risponde 200 con l'oggetto dentro: le eccezioni si **sollevano** con `raise`.
- Dentro un dict ogni coppia chiave-valore va separata da una virgola: una virgola mancante dà `SyntaxError` e fa cadere tutta l'API.
- I nomi dei parametri SQL devono coincidere: `:ts` nella query vuole la chiave `'ts'` nel dict. `text()` si importa da `sqlalchemy`, non è un metodo della sessione (`db.text` non esiste).
- Una stringa SQL senza `text()` dà `ArgumentError`. Il metodo è `fetchall()`, non `fetchAll()`.
- Stringhe SQL spezzate su più righe: ogni pezzo deve finire con uno spazio.
- `"App\Models\User"` in Python va scritto `"App\\Models\\User"` (`\U` è un escape).
- Il parametro di path (`{id}`) deve stare nella firma della funzione, altrimenti `id` diventa la funzione predefinita di Python.

## Debug

- Se un'API non risponde, guarda prima `docker compose logs --tail 30 api`: di solito è un errore Python che impedisce all'app di partire.
- Per i test diretti: `http://127.0.0.1:8000/docs` (Swagger).
- Per creare un token e chiamare una rotta protetta, fai il login con `curl -X POST 127.0.0.1:8000/user/login -H "Content-Type: application/json" -d '{"username":"...","password":"..."}'`, poi usa `-H "Authorization: Bearer <token>"`.
