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
- [ ] Webhook Stripe (priorità 1): migration Laravel con colonna `stripe_session_id` in `orders`
- [ ] Webhook Stripe (priorità 1): `place_order` salva l'id della sessione Stripe nell'ordine
- [ ] Webhook Stripe (priorità 1): `POST /stripe/webhook` con verifica firma (`STRIPE_WEBHOOK_SECRET` da env), `checkout.session.completed` → `status = 'paid'`
- [ ] Webhook Stripe (priorità 1): prova in locale con la Stripe CLI (`stripe listen --forward-to localhost:8000/stripe/webhook`)
- [ ] Test (priorità 2): `pytest` + `TestClient`: login ok/401, rotte senza token → 401, registrazione duplicata → 409, carrello vuoto → 422
- [ ] I miei ordini (priorità 3): `GET /orders` protetto, ordini dell'utente (data, ristorante, totale, stato)
- [ ] Filament (priorità 5): risorsa Ordini con lista, filtro per stato, azione "segna come consegnato"
- [ ] Filament (priorità 5): widget dashboard con ordini e incasso del giorno
- [ ] Filament (più avanti): upload delle immagini di piatti e ristoranti (poi su S3)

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
- [ ] I miei ordini (priorità 3): pagina con lo storico degli ordini
- [ ] Sessione (priorità 4): pulsante logout (cancella token e carrello)
- [ ] Sessione (priorità 4): rotte protette, senza token → `/login` prima della chiamata
- [ ] Ingredienti rimovibili (priorità 6): nel dettaglio piatto togliere gli ingredienti con `is_removerable`
- [ ] Più avanti: ricerca e filtri nella lista ristoranti (tipo, città)

## Specifiche (frontend/CLAUDE.md)
- [x] `backend/CLAUDE.md` e `frontend/CLAUDE.md`: la risposta di `/menu` contiene anche `restaurant`
- [ ] Dettaglio: errori 401/404 su /menu e su "Ordina"
- [ ] Carrello con ristoranti diversi: svuotare o bloccare?
- [x] Svuotare il carrello dopo il pagamento (spec + codice in /payments/ok)
- [x] Sezione Registrazione
- [x] Sezione Pagamento ok
- [x] Register: spec allineata su `lastname`
- [ ] Ingredienti rimovibili (priorità 6): dove salvare le scelte, metadati Stripe o JSON in `orders.order`?

## Infrastruttura
- [x] git init (+ `.gitignore` nella radice)
- [x] Primo commit e push su `origin/main` (github.com/gaetano1984/python-food-delivery)
- [x] filament/Dockerfile mancante (ricreato: php:8.4-cli + composer)
- [ ] Webhook Stripe (priorità 1): `STRIPE_WEBHOOK_SECRET` in `.env`, `.env.example` e `docker-compose.yaml`
- [ ] CI (priorità 2): workflow GitHub Actions che esegue i test a ogni push (primo pezzo della pipeline AWS)
- [ ] Più avanti: deploy su AWS (piano in `terraform.md`)
