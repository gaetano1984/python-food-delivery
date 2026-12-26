# TODO

## Backend (FastAPI)
- [x] `Field` non importato in main.py: l'API non parte
- [x] `check_token`: verificare davvero il token su personal_access_tokens
- [x] `check_token`: `return check.tokenable_id` (serve a place_order per orders.user_id)
- [x] Login: credenziali errate → 401 (oggi 200 con {"ko"})
- [x] `/menu`: aggiungere `price_id` ai piatti (serve per l'ordine)
- [x] `/menu`: restituire anche `restaurant` (nome, tipo, indirizzo, città, CAP)
- [x] `/menu`: 404 se il ristorante non esiste
- [x] `place_order`: chiamata Stripe e redirect funzionanti
- [x] `place_order`: manca `db.commit()` dopo l'insert, gli ordini non vengono salvati in `orders`
- [x] `place_order`: chiave Stripe spostata in `.env` (radice) come `STRIPE_SECRET_KEY`
- [x] Rigenerare la chiave Stripe (quella vecchia è stata nel codice e in chat)
- [x] `.env` nel `.gitignore` al momento del `git init`
- [x] `place_order`: togliere `dependencies=[Depends(check_token)]` dal decoratore (`check_token` gira due volte)
- [x] `place_order`: `success_url`/`cancel_url` da env (`STRIPE_SUCCESS_URL`, `STRIPE_CANCEL_URL`)
- [x] `place_order`: togliere il `print`
- [x] `PlaceOrder.cart`: Field(min_length=1)
- [x] `POST /user/register`: 409 se l'email esiste, bcrypt `$2y$`, insert + commit, `{"ok": ...}`
- [x] `Register` (modello): `Field(min_length=1)` sui campi (campi vuoti → 422, nessun utente creato)
- [x] `Register` (modello): `username` come `EmailStr` (`uv add email-validator`), oggi `"pippo"` → 200 e utente creato
- [x] `Register` (modello): rifiutare i campi fatti solo di spazi (`StringConstraints(strip_whitespace=True, min_length=1)`), oggi `" "` → 200
- [x] `Register` (modello): `max_length=255` su `name`/`lastname` (e `username`), oggi un `name` di 300 caratteri → 500 (colonna `varchar(255)`)
- [x] `Register` (modello): rifiutare la password fatta solo di spazi senza modificarla (`Field(min_length=1, pattern=r"\S")`), oggi `"   "` → 200 e utente creato
- [x] `/menu`: `price` come stringa (`str(d.price)` → `"8.00"`) come Laravel, oggi restituisce il numero `8.0`
- [x] Pulizia: cancellare gli utenti di test creati dall'e2e (email `e2e_*@test.local`, `pippo_*` e quelle che iniziano con spazi)
- [x] Pulizia: default di DATABASE_URL rimosso
- [x] Pulizia: import inutilizzati (`Header`, `Text`, `declarative_base` + `Base`)
- [x] Webhook Stripe (priorità 1): migration Laravel con colonna `stripe_session_id` in `orders`
- [x] Webhook Stripe (priorità 1): `place_order` salva l'id della sessione Stripe nell'ordine
- [x] Webhook Stripe (priorità 1): `POST /stripe/webhook` con verifica firma (`STRIPE_WEBHOOK_SECRET` da env), `checkout.session.completed` → `status = 'paid'`
- [x] Webhook Stripe (priorità 1): prova in locale con la Stripe CLI (container `stripe` in `docker-compose.yaml`: `listen --events checkout.session.completed,checkout.session.expired --forward-to api:8000/stripe/webhook`)
- [ ] Test (priorità 2): piano completo nella sezione «Test e refactor service/repository (Python)»
- [x] I miei ordini (priorità 3): `GET /user/getorder` protetto, ordini dell'utente con piatti, quantità, ristorante e data
- [x] I miei ordini (priorità 3): `GET /user/getorder`: aggiungere `status` e totale, ordini dal più recente, `price` come stringa (come in `/menu`)
- [x] Area personale: `GET /user/me` protetto con nome, cognome ed email dell'utente
- [x] Sessione: `POST /user/logout` che cancella il token da `personal_access_tokens` (oggi "Esci" lo toglie solo dal browser)
- [x] Filament (priorità 5): risorsa Ordini con lista e filtro per stato (l'azione "segna come consegnato" è in Ruoli C)
- [x] Filament (priorità 5): widget dashboard con ordini e incasso del giorno
- [ ] Filament (più avanti): upload delle immagini di piatti e ristoranti (poi su S3)
- [x] Pulizia (passo 1): cancellare `backend/__main.py` e i riferimenti in `CLAUDE.md` e `backend/CLAUDE.md`
- [ ] Dati demo (passo 2): `DemoSeeder` Laravel con 2-3 ristoranti e 10-15 piatti con descrizione, categoria e ingredienti (`is_allergen`/`allergen_type` compilati), collegati ai ristoranti; rilanciabile senza creare doppioni
- [ ] Dati demo (passo 2): il seeder crea prodotto e prezzo su Stripe (`stripe_id`, `price_id`) se c'è `STRIPE_SECRET`: oggi lo fa solo `CreateDish::afterCreate`, che con un seeder non scatta
- [ ] Assistente AI (passo 3): `schemas.py`: modello della richiesta (`restaurant_id`, testo con `max_length`) e della risposta (`dish_id`, `quantity` ≥ 1, `reason`)
- [ ] Assistente AI (passo 3): `routers/assistant.py`: `POST /assistant/suggest` protetto da `check_token`; legge dal DB piatti, prezzi e ingredienti del ristorante (404 se non esiste)
- [ ] Assistente AI (passo 3): chiamata al modello locale tramite `LLMProvider` (sezione «AI locale») con risposta JSON a schema fisso
- [ ] Assistente AI (passo 3): controllo della risposta: scartare i `dish_id` che non sono nel menu, `price_id` e totale presi dal DB, mai dall'AI
- [ ] Assistente AI (passo 3): errori gestiti: senza `LLM_BASE_URL` → 503, errore o timeout del modello → 502, senza bloccare il resto del sito
- [ ] Assistente AI (passo 4): test `pytest` con `FakeLLMProvider`: piatto inesistente scartato, totale corretto, 401 senza token
- [x] Ruoli A (Filament): migration con colonna `role` in `users`, `enum('customer','restaurateur','rider','admin')` con default `customer`
- [x] Ruoli A (Filament): `User implements FilamentUser`, `canAccessPanel()` vero per tutti tranne `customer` (oggi in locale entra chiunque, in produzione nessuno)
- [x] Ruoli A (Filament): comando `app:create-admin` che chiede nome, cognome, email e password e crea l'utente con `role = 'admin'`
- [x] Ruoli A: `POST /user/login` rifiuta chi non è `customer` con 401, la stessa risposta delle credenziali errate
- [x] Ruoli A: `check_token` rifiuta i token di utenti non `customer` (anche quelli emessi dal login Laravel su `:8001/api`)
- [x] Ruoli A (Filament): disattivare le API Laravel del monolite (`routes/api.php` non caricato o rotte commentate), tenendo i controller come riferimento del porting
- [x] Ruoli A: prova: cliente su `/admin` resta alla pagina di login (Filament lo rifiuta già al login), admin entra, login dal frontend con un admin → rifiutato
- [ ] Ruoli B (Filament): migration pivot `restaurant_users(restaurant_id, user_id)` e relazioni `belongsToMany` in `Restaurant` e `User`
- [ ] Ruoli B (Filament): risorsa Utenti, solo admin: crea ristoratori e rider, sceglie il ruolo, assegna i ristoranti ai ristoratori
- [ ] Ruoli B (Filament): Policy per ristoranti, piatti, categorie, ingredienti, ordini e utenti secondo `ruoli.md`
- [ ] Ruoli B (Filament): ristoratore: Ristoranti, Piatti e Ordini filtrati sui suoi ristoranti (`getEloquentQuery()`); chi crea un ristorante ne diventa gestore
- [ ] Ruoli B (Filament): rider: nel menu del pannello vede solo Ordini
- [ ] Ruoli B (Filament): widget `DashboardOrders`: l'admin vede ordini e incasso di tutti, il ristoratore solo dei suoi ristoranti, al rider il widget non compare (`canView()`)
- [ ] Ruoli C (Filament): migration: `shipping` nell'enum `orders.status` e colonna `rider_id` in `orders`; aggiungere `shipping` anche al filtro per stato della tabella Ordini
- [ ] Ruoli C (Filament): transizioni di stato in un solo posto (model `Order`), `delivered` ed `error` mai modificabili; la select dello stato nella form offre solo le transizioni ammesse
- [ ] Ruoli C (Filament): rider: elenco con ordini liberi (`paid` senza rider), suoi in corso e storico delle sue consegne
- [ ] Ruoli C (Filament): rider: azione "Prendi in consegna" con `UPDATE ... WHERE rider_id IS NULL` → `shipping`; se l'ordine è già preso, messaggio "ordine già preso da un altro rider"
- [ ] Ruoli C (Filament): rider: azione "Consegnato" solo sui suoi ordini `shipping`
- [ ] Ruoli C (Filament): widget `DashboardOrders`: contare anche gli ordini `shipping` nell'incasso
- [ ] Ruoli C: `GET /user/getorder` restituisce anche lo stato `shipping`
- [ ] Ruoli D (Filament): migration: indirizzo in `users` e copia in `orders`, con via, città, CAP e note per il rider
- [ ] Ruoli D: `GET /user/me` restituisce anche l'indirizzo; `PUT /user/address` (protetta) lo salva
- [ ] Ruoli D: `/order/place` rifiuta l'ordine se il profilo non ha l'indirizzo, altrimenti lo copia in `orders`
- [ ] Ruoli D (Filament): indirizzo di consegna nel dettaglio ordine (rider e ristoratore)
- [ ] Ruoli E (Filament): migration: colonna `is_active` in `restaurants`; "cancella" diventa "disattiva" per ristoratore e admin
- [ ] Ruoli E: `/restaurants/list` e `/menu` escludono i ristoranti disattivati; `/order/place` rifiuta un ristorante disattivato
- [ ] Ruoli E (Filament): annullamento (`→ error`) di un ordine `paid`/`shipping` con rimborso Stripe (dalla sessione al payment intent)
- [ ] Ruoli E (Filament): alla disattivazione di un ristorante, i suoi ordini `paid`/`shipping` vengono annullati e rimborsati
- [ ] Ruoli E (Filament): cancellazione di un ordine permessa solo se `placed` o `error`

## Refactor backend (main.py in moduli)
Solo spostamento di codice: risposte e codici HTTP devono restare identici.
- [x] Smoke test di riferimento sulle API (curl) prima di toccare il codice
- [x] `db.py`: `DATABASE_URL`, `engine`, `SessionLocal`, `get_db`
- [x] `schemas.py`: `Login`, `Register`, `CartItem`, `PlaceOrder`
- [x] `auth.py`: `bearer` e `check_token`
- [x] `auth.py`: `hash_password(password)` → hash `$2y$` (import `bcrypt`); `register` in `routers/user.py` la usa al posto delle due righe con `bcrypt.hashpw`
- [x] `auth.py`: `verify_password(password, hashed)` → `True`/`False` (`$2y$` → `$2b$` + `checkpw`); `login` la usa, il 401 resta nella rotta
- [x] `auth.py`: `issue_token(db, user_id)` → `"{id}|{plain}"`, con insert e commit (import `secrets`, `string`, `zlib`, `datetime`/`timezone`); `db` è un parametro normale, senza `Depends`; `login` la usa
- [x] `routers/user.py`: togliere gli import non più usati (`bcrypt`, `hashlib`, `secrets`, `string`, `zlib`); `datetime`/`timezone` restano per `register`
- [x] `routers/user.py`: `POST /user/register`, `POST /user/login`
- [x] `routers/restaurants.py`: `GET /restaurants/list`, `GET /restaurants/{id}/menu`
- [x] `routers/order.py`: `POST /order/place` (poi anche il webhook Stripe)
- [x] `main.py`: solo creazione dell'app e `include_router`
- [x] Stesso smoke test: risposte identiche; `/docs` con le rotte raggruppate per tag
- [x] `backend/CLAUDE.md`: sezioni Struttura e Regole aggiornate (`APIRouter` al posto di `@app`)
- [x] `/e2e-api` completo (lo lancia l'utente)

## Test e refactor service/repository (Python)
Obiettivo: fare pratica con Python (pytest, fixture, mock, `Protocol`, dataclass, eccezioni custom) sul backend FastAPI.
Regola: i test delle fasi 1-2 li scrivo io (pratica), `test-writer` fa la revisione. Nelle fasi 3 e 4 risposte e codici HTTP restano identici ai contratti di `backend/CLAUDE.md`; i test della fase 2 devono restare verdi a ogni passo.

### Fase 1: ambiente di test
Decisione (`agenti.md`): i test girano sul MySQL di sviluppo del Docker, con record di test creati e cancellati da fixture. I test li scrivo io; l'agente `test-writer` li rivede.
- [ ] `uv add --dev pytest pytest-cov httpx` in `backend/` e immagine `api` ricostruita
- [ ] `pyproject.toml`: sezione `[tool.pytest.ini_options]` con `testpaths = ["tests"]` e `pythonpath = ["."]` (import assoluti come in uvicorn)
- [ ] Comando unico: `docker compose exec api uv run pytest` (dal container il DB è `db`, come per l'API); annotarlo in `backend/CLAUDE.md`
- [ ] `tests/conftest.py`: fixture `client` (`TestClient(app)`, nessun override: usa `get_db` vero)
- [ ] `tests/conftest.py`: fixture `db` con una `SessionLocal()` per preparare e controllare i dati, chiusa alla fine
- [ ] `tests/factories.py`: helper con `INSERT` su `text()` (niente ORM): `create_user(role="customer")` con email `e2e_<timestamp>_<n>@test.it`, `create_token(user_id)` (usa `issue_token` di `auth.py`), `create_restaurant()` e `create_dish()` con nome che inizia per `e2e_`
- [ ] Pulizia nelle fixture (`yield` + teardown, anche se il test fallisce): ordini → token → utenti `e2e_%@test.it`, poi piatti, pivot `restaurant_dishes`, categorie e ristoranti `e2e_%`
- [ ] `tests/conftest.py`: fixture `customer`, `auth_headers` (`{"Authorization": "Bearer id|plain"}`), `restaurateur`, `restaurant_with_menu`
- [ ] Controllo di fine sessione (`scope="session"`): nessun record `e2e_` rimasto, altrimenti il giro fallisce e li elenca
- [ ] Primo test `tests/test_restaurants.py::test_list_ok` verde
- [ ] I test non devono dipendere dai dati veri del DB (es. contare i ristoranti): si controllano solo i record creati dal test
### Fase 2: test di caratterizzazione (contratti di `backend/CLAUDE.md`)
- [ ] `test_user.py`: register 200 e utente creato con hash `$2y$`; email già esistente → 409
- [ ] `test_user.py`: register con body non valido → 422, con `parametrize` (email non valida, campi vuoti, solo spazi, `name` di 300 caratteri, password solo spazi)
- [ ] `test_user.py`: login ok → `{"token": "id|plain"}`; password errata, email inesistente e utente non `customer` → 401 con lo stesso `{"detail": "Unauthorized"}` (`parametrize`), nessun token creato per chi è rifiutato
- [ ] `test_user.py`: `GET /user/me` → nome, cognome, email dell'utente del token
- [ ] `test_user.py`: `GET /user/getorder` → solo gli ordini dell'utente, dal più recente, con `status`, totale e `price` stringa
- [ ] `test_user.py`: logout cancella solo il token usato (un secondo token dello stesso utente resta valido); lo stesso token riusato → 401
- [ ] `test_auth.py`: tutte le rotte protette → 401 `{"detail": "Unauthenticated."}` senza token, token malformato, token inesistente, token di un utente non `customer`, utente cancellato (`parametrize` su rotte × casi)
- [ ] `test_restaurants.py`: lista con `{id, type, name, address}`
- [ ] `test_restaurants.py`: menu raggruppato per categoria, `menu` è un array, `price` stringa `"8.00"`, `restaurant` con `name, type, address, city, CAP`; ristorante inesistente → 404
- [ ] `test_order.py`: `place` con `stripe.checkout.Session.create` simulato (`monkeypatch`): risposta `{"url": ...}`, ordine `placed` salvato con `stripe_session_id`; il mock riceve i `price_id` e le quantità del carrello
- [ ] `test_order.py`: carrello vuoto → 422
- [ ] `test_order.py`: webhook senza `Stripe-Signature` o con firma non valida → 400; `checkout.session.completed` con `stripe.Webhook.construct_event` simulato → ordine `paid`
- [ ] Revisione dei test di fase 2 con l'agente `test-writer` (casi mancanti, test che non provano niente)
- [ ] Copertura di partenza: `uv run pytest --cov=. --cov-report=term-missing`, annotare la percentuale qui

### Fase 3: refactor service/repository
Una risorsa alla volta; il SQL resta `text()` dentro i repository (il passaggio all'ORM è un'altra attività).
- [ ] `domain/models.py`: `@dataclass(frozen=True)` `Restaurant`, `Dish`, `MenuCategory`, `User`, `Order`
- [ ] `domain/exceptions.py`: `DomainError` base e `RestaurantNotFound`, `EmailAlreadyRegistered`, `InvalidCredentials`, `InvalidWebhookSignature`
- [ ] `main.py`: exception handler che traducono le eccezioni di dominio in 404/409/401/400 con lo stesso `detail` di oggi
- [ ] Ristoranti: `repositories/restaurant_repo.py` (`RestaurantRepository` come `Protocol` + `SqlRestaurantRepository`), `services/restaurant_service.py` (raggruppamento del menu), `routers/restaurants.py` solo HTTP con il service da `Depends`
- [ ] Ristoranti: test fase 2 verdi
- [ ] Utenti: `repositories/user_repo.py` e `token_repo.py`, `services/user_service.py` (register, login, me, logout); `auth.py` tiene solo hash e token
- [ ] Utenti: `user.py`/repository senza `;` a fine riga e senza `SELECT *` (colonne elencate)
- [ ] Utenti: `/user/getorder` senza query N+1, una sola query sui piatti con `IN` (`bindparam(..., expanding=True)`)
- [ ] Utenti: test fase 2 verdi
- [ ] Ordini: `PaymentGateway` (`Protocol`) con `StripeGateway` in `payments/stripe_gateway.py`, che crea lo `StripeClient` una volta sola (non a ogni ordine e a ogni webhook); `services/order_service.py` (validazione carrello, creazione ordine, webhook) e `repositories/order_repo.py`
- [ ] Ordini: test fase 2 verdi, con un `FakePaymentGateway` al posto del `monkeypatch` su `stripe`
- [ ] Nessun `db.execute` rimasto in `routers/` (`grep`)
- [ ] `backend/CLAUDE.md`: tabella Struttura e Regole aggiornate (route → service → repository)
- [ ] `/e2e-api` completo (lo lancia l'utente)

### Fase 4: test unitari dei service
- [ ] `tests/fakes.py`: repository finti in memoria che rispettano i `Protocol` (`InMemoryRestaurantRepository`, ...)
- [ ] `tests/unit/`: menu raggruppato, totale ordine, carrello con prodotti di un altro ristorante, login di un non `customer`, senza DB
- [ ] Marker `unit`/`integration` in `pyproject.toml`; `uv run pytest -m unit` gira in meno di un secondo
- [ ] Copertura finale sopra l'80% su `services/` e `routers/`
- [ ] CI (priorità 2, Infrastruttura): workflow GitHub Actions che lancia `uv run pytest` (Docker disponibile sui runner `ubuntu-latest`)

## Pratica Python: altre attività (backend)
Ordine consigliato: Tooling → sezione «Test e refactor» → Typing → Filtri → Stato ordine → Orari → Recensioni → Cache → Async.
Regole: lo schema si cambia solo con migration Laravel; FastAPI scrive solo azioni del cliente (`CLAUDE.md`, «Chi scrive sul DB»); ogni modifica ai contratti va in `backend/CLAUDE.md` e `frontend/CLAUDE.md`; ogni attività ha i suoi test pytest.
I vecchi task «Python» sono stati distribuiti qui e nella sezione «Test e refactor». Scartati per ora: upload immagini lato Python, WebSocket per il tracking, email con coda, export CSV.

### Tooling
- [ ] `uv add --dev ruff`; `[tool.ruff]` in `pyproject.toml` (`line-length`, `target-version = "py312"`, regole `E,F,I,UP,B,SIM`)
- [ ] `uv run ruff check --fix .` e `uv run ruff format .` in un commit a parte, solo formattazione (risposte identiche)
- [ ] `.githooks/pre-commit`: aggiungere `ruff check` sui `.py` in stage, nel container `api` come il controllo di sintassi
- [ ] `backend/CLAUDE.md`: comandi ruff nella sezione comandi
- [ ] `config.py` con `pydantic-settings` al posto degli `os.getenv` sparsi (`db.py`, `routers/order.py`); se manca una variabile l'app non parte
- [ ] `logging` nel webhook Stripe e negli errori delle rotte

### Typing (mypy strict graduale)
Dopo la fase 3 del refactor, quando esistono `domain/`, `services/` e `repositories/`.
- [ ] `uv add --dev mypy`; `[tool.mypy]` con `strict = true` solo per `domain.*`, `services.*`, `repositories.*` (`[[tool.mypy.overrides]]`), il resto con `ignore_errors`
- [ ] `domain/`: dataclass completamente tipizzate, `Literal`/`StrEnum` per i valori fissi
- [ ] `services/` e `repositories/`: tipi su tutti i parametri e ritorni, `Protocol` dei repository verificati da mypy (i fake dei test compresi)
- [ ] Rotte: `Annotated[Session, Depends(get_db)]` e alias riusabili (`DbSession`, `CurrentUserId`) al posto di `= Depends(...)`
- [ ] Risposte tipizzate con modelli Pydantic (`response_model`) che rispettano la forma JSON di oggi; test di fase 2 verdi
- [ ] `strict` esteso a `routers.*`, `auth.py`, `db.py`; zero errori con `uv run mypy .`
- [ ] mypy nel pre-commit e nella CI

### Filtri e paginazione su `GET /restaurants/list`
- [ ] Spec: query `q` (nome, LIKE), `type`, `city`, `page` (≥1, default 1), `per_page` (1-50, default 12), `sort` (`name`|`-name`); risposta `{"restaurants": [...], "total", "page", "per_page", "pages"}` (chiave `restaurants` invariata, campi in più); in `backend/CLAUDE.md` e `frontend/CLAUDE.md`
- [ ] `schemas.py`: `RestaurantFilters` (Pydantic, `Annotated` + `Field`) usato con `Depends()`; valori fuori range → 422
- [ ] Repository: query costruita in modo dinamico con parametri bind (mai f-string con i valori), `COUNT(*)` per il totale, `LIMIT/OFFSET`; `sort` su whitelist
- [ ] Test: ogni filtro, combinazioni, pagina oltre l'ultima → lista vuota, `per_page=0`/`51` → 422, `sort` non ammesso → 422, `q` con `%` e `_` trattati come testo
- [ ] Frontend: collega il punto «Più avanti: ricerca e filtri nella lista ristoranti» (barra di ricerca del layout nuovo, select tipo/città, paginazione)

### Stato dell'ordine con Enum
- [ ] `domain/order_status.py`: `class OrderStatus(StrEnum)` con `placed, paid, shipping, delivered, error` (`shipping` arriva con Ruoli C)
- [ ] Webhook Stripe, `place_order` e `getorder` usano `OrderStatus` al posto delle stringhe
- [ ] Test che confronta `OrderStatus` con i valori dell'enum MySQL (`information_schema.COLUMNS.COLUMN_TYPE` di `orders.status`): fallisce se Laravel aggiunge uno stato e Python no
- [ ] Il webhook porta a `paid`/`error` solo da `placed` (`UPDATE ... WHERE status = 'placed'`); evento ripetuto → nessun cambio, risposta 200 (idempotenza), con test

### Orari di apertura
- [ ] Migration Laravel: tabella `restaurant_opening_hours(id, restaurant_id, weekday tinyint 1-7, opens_at time, closes_at time)`, più fasce per giorno; `closes_at < opens_at` = chiusura dopo mezzanotte
- [ ] Filament: orari nella form del ristorante (Repeater), validazione `opens_at != closes_at`
- [ ] `services/opening_hours.py`: `is_open(hours, now: datetime) -> bool` puro, con `zoneinfo.ZoneInfo("Europe/Rome")`; gestisce la fascia dopo mezzanotte (domenica 19:00-01:00 è aperto lunedì alle 00:30)
- [ ] Orologio iniettabile (`Clock` come `Protocol` o funzione `now` passata con `Depends`) per testare orari fissi
- [ ] `/restaurants/list` e `/menu`: campo `is_open` e orari del giorno; ristorante senza orari → `is_open: false`
- [ ] `/order/place`: ristorante chiuso → 409 `{"detail": "Ristorante chiuso"}`, nessun ordine e nessuna chiamata Stripe
- [ ] Test unitari di `is_open` con `parametrize` (prima/dopo l'apertura, a cavallo di mezzanotte, cambio ora legale di marzo e ottobre) e test API del 409
- [ ] Frontend: badge «Aperto ora»/«Chiuso» con i dati veri, pulsante «Ordina» disattivato se chiuso; contratti aggiornati

### Recensioni
- [ ] Migration Laravel: `reviews(id, user_id, restaurant_id, order_id, rating tinyint 1-5, text varchar(1000) null, is_hidden bool default false, timestamps)`, `unique(user_id, restaurant_id)`
- [ ] `POST /restaurants/{id}/reviews` (protetta): body `{rating, text}` validato (rating 1-5, testo senza solo spazi, max 1000); permessa solo con un ordine `paid` o `delivered` dell'utente su quel ristorante → altrimenti 403; seconda recensione → 409; ristorante inesistente → 404
- [ ] `GET /restaurants/{id}/reviews` (protetta): paginata come `/list`, dalla più recente, esclude `is_hidden`, nome del cliente abbreviato (`Mario R.`)
- [ ] `/restaurants/list` e `/menu`: `rating_avg` (una cifra decimale, stringa come i prezzi, `null` se nessuna) e `rating_count`, calcolati solo sulle recensioni visibili
- [ ] Filament: risorsa Recensioni (admin tutte, ristoratore solo dei suoi ristoranti dopo Ruoli B) con azione «Nascondi»
- [ ] Test: 403 senza ordine, 403 con ordine solo `placed`, 409 doppia, recensione nascosta esclusa da lista e media, 422 con `parametrize`
- [ ] Frontend: stelle e media nella card del ristorante; sezione recensioni nel dettaglio; form nella tab Ordini di `/account` per i ristoranti già ordinati; contratti aggiornati

### Cache Redis con decoratore e context manager
- [ ] Container `redis` in `docker-compose.yaml`, `REDIS_URL` in env; `uv add redis`
- [ ] `cache.py`: decoratore `@cached(ttl=60, key="menu:{restaurant_id}")` scritto a mano con `functools.wraps`, chiave costruita dagli argomenti, serializzazione JSON; con Redis spento chiama la funzione senza cache e logga un avviso (il sito non si blocca)
- [ ] `@cached` sui metodi del service per lista ristoranti e menu (non sulle rotte, che dipendono dal token)
- [ ] Invalidazione: il catalogo lo scrive Filament, quindi TTL breve + observer Laravel su `Restaurant`/`Dish`/`DishCategory` che cancella le chiavi `menu:*` e `restaurants:*` (stesso Redis)
- [ ] `db.py` o `services/`: context manager `transaction(session)` (`contextlib.contextmanager`) con commit/rollback; `place_order` e `register` lo usano al posto dei `db.commit()` sparsi
- [ ] Test: seconda chiamata servita dalla cache (repository finto che conta le chiamate), scadenza del TTL, Redis non raggiungibile → risposta corretta senza cache, rollback del context manager su eccezione
- [ ] Quando si passa ad async: versione `async` del decoratore (`inspect.iscoroutinefunction`) e `asynccontextmanager`

### Async end-to-end
Ultima attività: richiede il refactor completato e i test verdi.
- [ ] `uv add sqlalchemy[asyncio] asyncmy` (o `aiomysql`); `DATABASE_URL` con `mysql+asyncmy://`
- [ ] `db.py`: `create_async_engine`, `async_sessionmaker`, `get_db` asincrono
- [ ] Repository `async def` con `await session.execute(text(...))`; `Protocol` aggiornati; service `async`
- [ ] Rotte `async def`; le chiamate Stripe (libreria sincrona) con `await asyncio.to_thread(...)`; bcrypt (lento, CPU) anche in `to_thread`
- [ ] `asyncio.gather` dove ha senso (es. menu: ristorante e piatti), con una sessione per query (una `AsyncSession` non si usa in parallelo)
- [ ] Test: `uv add --dev pytest-asyncio`, fixture asincrone, `httpx.AsyncClient` con `ASGITransport`; tutti i test di fase 2 verdi
- [ ] Confronto prima/dopo con un piccolo carico (`uv run --with locust` o `hey`) e risultati annotati qui
- [ ] `backend/CLAUDE.md`: struttura e regole aggiornate (async ovunque, niente chiamate bloccanti nelle rotte)

## AI locale (modello locale, API OpenAI-compatibile)
Decisioni: solo modello locale (niente API a pagamento). Il backend parla l'API OpenAI-compatibile (`/v1/chat/completions`) esposta da llama.cpp, Ollama, LM Studio, vLLM e LocalAI: il motore si cambia con `LLM_BASE_URL`, senza toccare il codice.
- Uso quotidiano: motore installato su Windows (llama.cpp o Ollama) che sfrutta la RX 9070 XT; il container `api` lo raggiunge su `http://host.docker.internal:<porta>/v1`.
- Stack riproducibile: servizio `llm` opzionale nel compose (llama.cpp server su CPU, modello piccolo), per chi clona la repo o per provare tutto in Docker.
- GPU dentro Docker: su Windows/WSL2 non ci sono `/dev/kfd` e `/dev/dri` (solo `/dev/dxg` con `librocdxg`, sperimentale); con Linux in dual boot l'immagine `server-rocm` con `/dev/kfd` e `/dev/dri` funziona.
Dove `LLM_BASE_URL` non c'è (es. produzione su AWS senza GPU) le funzioni AI rispondono 503 e il frontend le nasconde. Regola per tutte le funzioni: l'AI sceglie o spiega, i dati (piatti, prezzi, totali, allergeni) arrivano sempre dal DB e Python scarta tutto ciò che non esiste.
Funzioni: assistente carrello (task «Assistente AI» in Backend e Frontend), ricerca in linguaggio naturale, domande su un piatto, «Riordina come al solito».

### Setup
- [ ] Motore su Windows (llama.cpp con backend Vulkan o ROCm, oppure Ollama) con la GPU in uso al 100%; annotare porta e comando di avvio
- [ ] Scelta del modello (GGUF): confronto di 2-3 modelli da 7-14B sullo stesso set di prompt (JSON valido, piatti inventati, tempi); risultati annotati qui; nome in `LLM_MODEL`
- [ ] `docker-compose.yaml`: servizio `llm` con `profiles: ["ai-local"]`, immagine `ghcr.io/ggml-org/llama.cpp:server` (CPU, versione fissata), volume `./models` (nel `.gitignore`), porta interna 8080; non parte con il normale `docker compose up`
- [ ] Script o comando documentato per scaricare il modello piccolo del servizio `llm` in `./models`
- [ ] `LLM_BASE_URL`, `LLM_MODEL` e `LLM_API_KEY` (vuota per i motori locali) in `.env`, `.env.example` e `docker-compose.yaml`; poi `docker compose up -d api`
- [ ] README: sezione «AI locale» (motore su Windows con GPU, oppure `docker compose --profile ai-local up -d`; scelta di `LLM_BASE_URL`; verifica GPU)

### Base Python
- [ ] Client HTTP asincrono (`httpx`, dipendenza normale) verso `/v1/chat/completions`, con timeout; niente SDK legati a un motore specifico
- [ ] `ai/provider.py`: `LLMProvider` (`Protocol`) con `generate_json(messages, schema: type[BaseModel]) -> BaseModel` e `stream(messages)`; implementazione `OpenAICompatibleProvider`
- [ ] Output strutturato: `response_format` con lo schema JSON del modello Pydantic quando il motore lo supporta, altrimenti istruzioni nel prompt; validazione con Pydantic, un nuovo tentativo con l'errore nel prompt, poi 502
- [ ] `get_llm` come dipendenza FastAPI: `None` se manca `LLM_BASE_URL` → 503 `{"detail": "Assistente non disponibile"}`
- [ ] `GET /ai/status` (protetta): `{"enabled": true|false}`, così il frontend sa se mostrare le funzioni
- [ ] `tests/fakes.py`: `FakeLLMProvider` che restituisce risposte preparate; nessun test chiama il modello vero
- [ ] Test d'integrazione opzionale (marker `llm`, escluso di default) contro il servizio `llm` del compose: JSON valido e schema rispettato
- [ ] Prompt in file separati (`ai/prompts/*.txt`) con i dati del DB inseriti dal codice; il testo del cliente sempre delimitato e con `max_length` (non può cambiare le regole del prompt)

### Ricerca in linguaggio naturale
Dopo «Filtri e paginazione» e «Orari di apertura».
- [ ] `POST /ai/search` (protetta): body `{"text"}` (max 300); il modello restituisce `RestaurantFilters` (gli stessi di `/restaurants/list`) più `exclude_allergens`, `max_price`
- [ ] Valori fuori dalle whitelist (tipi e città presi dal DB) scartati; la ricerca la fa il repository, non il modello; risposta come `/list` più i filtri usati, per mostrarli al cliente
- [ ] Test: testo → filtri attesi (fake), filtri inventati scartati, 503 senza modello, 422 testo vuoto o troppo lungo
- [ ] Frontend: la barra di ricerca della lista passa a `/ai/search` quando l'AI è attiva, con i filtri trovati mostrati come chip modificabili

### Domande su un piatto
- [ ] `POST /ai/dish/{id}/ask` (protetta): body `{"question"}`; il prompt contiene solo nome, descrizione, ingredienti e allergeni del piatto presi dal DB; 404 se il piatto non esiste
- [ ] Risposta `{"answer", "allergens"}`: `allergens` presi dal DB, non dal modello; avviso fisso «verifica sempre con il ristorante»
- [ ] Risposta in streaming (`StreamingResponse` + generatore async con i token del modello) come esercizio; versione non streaming per i test
- [ ] Test: allergeni sempre dal DB anche se il fake ne inventa altri, 404, 503
- [ ] Frontend: pulsante «Chiedi» nel dettaglio piatto, risposta che compare man mano, avviso allergeni sempre visibile

### Riordina come al solito
- [ ] `GET /ai/reorder` (protetta): dallo storico ordini del cliente (ultimi N ordini `paid`/`delivered`) propone un carrello per un ristorante aperto; piatti non più nel menu scartati, `price_id` e totale dal DB
- [ ] Senza storico → `{"suggestion": null}` senza chiamare il modello; con un solo ordine possibile proporlo senza AI (prima la regola semplice, l'AI solo per scegliere tra più ordini)
- [ ] Test: piatto rimosso dal menu scartato, ristorante chiuso escluso, utente senza ordini, solo gli ordini dell'utente usati
- [ ] Frontend: card «Riordina» in cima alla lista ristoranti con pulsante «Aggiungi al carrello» (`CartContext`)

## Frontend (React)
- [x] `[id].jsx`: leggere le info del ristorante dalla risposta di /menu (stato `props`)
- [x] `[id].jsx`: rinominare lo stato `props` in `restaurant` (init `null`, un solo `{restaurant && ...}`)
- [x] `[id].jsx`: `class=` → `className=` (riga carrello vuoto) e `key` invertite sui pulsanti +/-
- [x] CartContext: salvare in sessionStorage (chiave `cart`)
- [x] CartContext: `removeFromCart` modifica `item.quantity` direttamente (con StrictMode può scalare di 2)
- [x] CartContext: togliere i `console.log` in `addToCart`; aggiornare il commento "parte come un array vuoto"
- [x] Navigazione interna con useNavigate/Link invece di window.location (resta `window.location` solo per il redirect a Stripe)
- [x] Login.jsx, RestaurantList.jsx e Register.jsx: `?.` su `e.response` nel catch (Register mostra `detail` solo se stringa)
- [x] Register.jsx: URL `api/user/register` → `/api/user/register`
- [x] main.jsx: import di Register duplicato
- [x] Register.jsx: schema zod con `name`/`lastname`
- [x] Register.jsx: rinominare la funzione `login` in `register`
- [x] Register.jsx: stato `form` con `name`/`lastname`/`errorName`/`errorLastname`
- [x] Register.jsx: errori di `name`/`lastname` nei campi giusti
- [x] Register.jsx: `FormGroup` name/lastname con `errorName`/`errorLastname`
- [x] Register.jsx: errori zod azzerati al nuovo invio
- [x] Register.jsx: messaggio di successo prima del redirect a `/login`
- [x] Register.jsx: zod `username: z.string().trim().email("Email non valida")`, oggi accetta qualsiasi stringa
- [x] Register.jsx: zod `.trim().min(1, ...)` su password/name/lastname, oggi `"   "` passa la validazione
- [x] Register.jsx: zod `.max(255, ...)` su username/name/lastname, oggi un nome troppo lungo arriva al backend e dà 500
- [x] Register.jsx: nel `catch` zod mostrare il primo errore per campo (scrivere `errorX` solo se ancora vuoto), oggi con username vuoto compare "Email non valida" invece di "Username obbligatorio"
- [x] Chiamate protette tramite src/api.js (interceptor token + 401 → /login)
- [x] RestaurantList.jsx e [id].jsx: togliere `import axios` (non più usato)
- [x] Rotta `/` mancante (priorità 4)
- [x] I miei ordini (priorità 3): tab Ordini in `/account` (`Pages/User/Account.jsx`) con piatti, ristorante e data
- [x] I miei ordini (priorità 3): mostrare stato e totale nella tab Ordini
- [x] Area personale: tab Info con i dati dell'utente (`GET /user/me`)
- [x] Sessione (priorità 4): pulsante logout (cancella token e carrello)
- [x] Sessione (priorità 4): rotte protette, senza token → `/login` prima della chiamata
- [x] Layout: `MainLayout` (loggato) e `GuestLayout` (login e registrazione) con header e footer
- [ ] Layout: rotta `*` in `main.jsx` per le URL sconosciute, oggi pagina bianca
- [ ] Layout: `h-screen` → `min-h-[70vh]` in Login, Register, Ok e Ko, oggi la pagina scorre a vuoto
- [ ] Sessione: con token scaduto (`api.js`) svuotare anche il carrello ed evitare l'alert prima del login (in `/account` oggi compare due volte, una per chiamata)
- [x] `Menu.jsx`: aprire la prima categoria del ristorante, oggi parte da `'primo'` e il menu appare vuoto finché non si clicca una tab
- [ ] Ingredienti rimovibili (priorità 6): nel dettaglio piatto togliere gli ingredienti con `is_removerable`
- [ ] Più avanti: ricerca e filtri nella lista ristoranti (tipo, città)
- [x] Pagine (passo 1): `Login.jsx` e `Register.jsx` in `Pages/Auth/`
- [x] Pagine (passo 1): `RestaurantList.jsx` in `Pages/Restaurants/`; `[id].jsx` nella stessa cartella
- [x] Pagine (passo 1): `Ok.jsx` e `KO.jsx` (rinominato `Ko.jsx`) in `Pages/Payments/`
- [x] Pagine (passo 1): import relativi corretti nei file spostati (`../../Components/...`, `../../context/...`, `../../api`) e in `main.jsx`; poi riavviare il container `frontend` e provare tutte le rotte
- [x] Pagine (passo 1): `Layouts/MainLayout.jsx` importa `Header` e `Footer`, che non esistono: completarlo o cancellarlo
- [ ] Assistente AI (passo 3): nel dettaglio ristorante, campo di testo sopra il menu con proposta (piatti, quantità, motivo, totale), stato di caricamento ed errore
- [ ] Assistente AI (passo 3): pulsante "Aggiungi al carrello" che usa `CartContext`
- [ ] Assistente AI (passo 3): avviso sugli allergeni (la proposta può contenere errori, chiedere conferma al ristorante); assistente nascosto se non è configurato
- [ ] Ruoli C: tab Ordini in `/account`: stato `shipping` mostrato come "In consegna"
- [ ] Ruoli D: `/account`: inserimento e modifica dell'indirizzo di consegna
- [ ] Ruoli D: "Ordina" senza indirizzo nel profilo manda a `/account` con un messaggio, senza chiamare `/order/place`

## Specifiche (frontend/CLAUDE.md)
- [x] `backend/CLAUDE.md` e `frontend/CLAUDE.md`: la risposta di `/menu` contiene anche `restaurant`
- [ ] Dettaglio: errori 401/404 su /menu e su "Ordina"
- [ ] Carrello con ristoranti diversi: svuotare o bloccare?
- [x] Svuotare il carrello dopo il pagamento (spec + codice in /payments/ok)
- [x] Sezione Registrazione
- [x] Sezione Pagamento ok
- [x] Register: spec allineata su `lastname`
- [ ] Ingredienti rimovibili (priorità 6): dove salvare le scelte, metadati Stripe o JSON in `orders.order`?
- [ ] Assistente AI (passo 3): descrivere `POST /api/assistant/suggest` e il comportamento in pagina qui e in `backend/CLAUDE.md`; decidere come il frontend sa se l'assistente è attivo
- [x] Ruoli utente: chiudere i punti aperti in `ruoli.md`, poi spezzarlo in passi nei gruppi Backend/Frontend
- [ ] Ruoli A-E: a ogni blocco aggiornare `CLAUDE.md` (Schema DB, Autenticazione), `backend/CLAUDE.md` (contratti API) e `frontend/CLAUDE.md`
- [ ] Area personale: descrivere `/account`, `GET /user/getorder` e i due layout qui e in `backend/CLAUDE.md`

## Agents
Decisioni in `agenti.md`.
- [ ] Provare se un agente carica una skill con `disable-model-invocation: true` tramite `skills:` nel frontmatter; se non va, togliere `disable-model-invocation` dalle skill e2e
- [ ] Agente `task-checker`: rinominare l'agente `verify-task`, sola lettura (niente `Edit`), report `IMPLEMENTATO | NON IMPLEMENTATO` con motivazione
- [ ] Agente `e2e-api`: esegue la skill `e2e-api` e restituisce il report nel formato comune
- [ ] Agente `e2e-frontend`: esegue la skill `e2e-frontend` e restituisce il report nel formato comune
- [ ] Skill `e2e-api` ed `e2e-frontend`: report finale nel formato comune (passi ✓/✗, errore, utenze create e pulite)
- [ ] Skill `e2e-frontend`: verificare che l'ordine passi a `paid` con il webhook (container Stripe CLI acceso)
- [ ] Skill `e2e-backoffice`: login Filament con un admin di test `e2e_<timestamp>_admin@test.it`, controlli secondo `ruoli.md`
- [ ] Agente `e2e-backoffice`: esegue la skill `e2e-backoffice` e restituisce il report nel formato comune
- [ ] Skill `e2e-cleanup`: script SQL fisso che conta, cancella (ordini → token → utenti `e2e_%@test.it`), ricontrolla e riporta i record tolti; cancella anche ristoranti, piatti e categorie `e2e_%` creati dai test pytest
- [ ] Agente `committer`: branch `task/<riga>-<descrizione>` da `main`, file da `git status` senza `terraform.md`, messaggio nello stile attuale, conferma prima del commit, niente push, stop se il pre-commit blocca
- [ ] Skill `verify-task` (regia): controllo della riga, `task-checker`, scelta della combinazione e2e, e2e in sequenza, warning di ambiente, spunta, `e2e-cleanup`, `committer`
- [ ] Skill `check-task`: lancia solo `task-checker` sulla riga indicata
- [ ] `.claude/settings.json`: regole `deny` (`git push`, `git add .`/`-A`, `.env`, `git reset --hard`, `git checkout -- .`, `git merge`, `rm -rf`)
- [ ] `CLAUDE.md`: paragrafo "Sviluppo con Claude Code" che rimanda ad `agenti.md`
- [ ] Skill `e2e-api`, dopo la fase 2 dei test: ridotta a smoke test del percorso felice sullo stack vero (nginx, MySQL, Stripe test mode); i casi limite restano in pytest; le forme JSON non si ricopiano più, si rimanda a `backend/CLAUDE.md` (oggi l'esempio di `getorder` è vecchio: `price` numero, senza `status` e totale)
- [ ] Prova del flusso su un task frontend piccolo (es. rotta `*` in `main.jsx`) e su uno di Filament
- [ ] Base dei test pytest: è la Fase 1 della sezione «Test e refactor service/repository (Python)»
- [ ] Agente `docs-sync`: modalità spec (scrive nel file giusto, mostra le differenze, applica le mie modifiche) e modalità verifica (confronto codice/spec)
- [ ] Agente `test-writer`: in modalità revisione (fasi 1-2 di «Test e refactor»: segnala casi mancanti e test che non provano niente, non scrive); poi anche in modalità scrittura per i task nuovi di backend: lancia tutti i test, riepiloga cosa fallisce, stop se uno passa già
- [ ] Skill `start-task`: spec con `docs-sync`, test con `test-writer` (solo backend), marcatore `(spec ✓)` sulla riga; se il marcatore c'è già salta la spec
- [ ] `filament/SPEC.md`: creare il file per le spec di Filament che non riguardano i ruoli
- [ ] Skill `verify-task`: stop se manca `(spec ✓)`; `docs-sync` (verifica) come primo passo; `task-checker` lancia anche pytest; alla spunta toglie `(spec ✓)`

## Infrastruttura
- [x] git init (+ `.gitignore` nella radice)
- [x] Primo commit e push su `origin/main` (github.com/gaetano1984/python-food-delivery)
- [x] filament/Dockerfile mancante (ricreato: php:8.4-cli + composer)
- [x] Webhook Stripe (priorità 1): `STRIPE_WEBHOOK_SECRET` in `.env`, `.env.example` e `docker-compose.yaml`
- [ ] CI (priorità 2): workflow GitHub Actions che esegue i test a ogni push (primo pezzo della pipeline AWS)
- [x] Skill `e2e-frontend`: browser visibile e pausa di 2-3 secondi dopo ogni controllo
- [x] Ruoli A: README, sezione Avvio: `app:create-admin` al posto di `make:filament-user`
- [ ] Deploy: `APP_DEBUG=false` nel `.env` di Laravel in produzione (oggi è `true`: le pagine di errore mostrano file e stack trace)
- [ ] Più avanti: deploy su AWS (piano in `terraform.md`)
