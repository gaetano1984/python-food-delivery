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
- [ ] Test (priorità 2): `pytest` + `TestClient`: login ok/401, rotte senza token → 401, registrazione duplicata → 409, carrello vuoto → 422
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
- [ ] Assistente AI (passo 3): `uv add anthropic` e immagine `api` ricostruita
- [ ] Assistente AI (passo 3): `schemas.py`: modello della richiesta (`restaurant_id`, testo con `max_length`) e della risposta (`dish_id`, `quantity` ≥ 1, `reason`)
- [ ] Assistente AI (passo 3): `routers/assistant.py`: `POST /assistant/suggest` protetto da `check_token`; legge dal DB piatti, prezzi e ingredienti del ristorante (404 se non esiste)
- [ ] Assistente AI (passo 3): chiamata a Claude con risposta JSON a schema fisso; modello da env (`ANTHROPIC_MODEL`)
- [ ] Assistente AI (passo 3): controllo della risposta: scartare i `dish_id` che non sono nel menu, `price_id` e totale presi dal DB, mai dall'AI
- [ ] Assistente AI (passo 3): errori gestiti: senza chiave API → 503, errore o timeout di Claude → 502, senza bloccare il resto del sito
- [ ] Assistente AI (passo 4): test `pytest` con la chiamata a Claude simulata: piatto inesistente scartato, totale corretto, 401 senza token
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

## Agenti e skill (Claude Code)
Obiettivo: decido un task, scrivo `/verify-task <task>` e parte un flusso ripetibile (e2e → verifica → commit).
Vincolo: un subagent non può lanciare altri subagent, quindi la regia sta nella sessione principale (una skill lanciata da me).
Stato attuale: skill `e2e-api` ed `e2e-frontend` (`disable-model-invocation: true`), agente `verify-task`; il pre-commit git controlla la sintassi nei container.

### Decisioni da prendere insieme (nessuna è data per scontata)
- [x] Regia: skill `verify-task`, lanciata con `/verify-task <numero di riga di TODO.md>` (es. `/verify-task 131`); parte senza chiedere conferma, ma si ferma se la riga non è un task aperto (`- [ ]`): titolo, riga vuota o task già spuntato
- [x] Nomi: l'agente attuale `verify-task` diventa `task-checker`; l'eventuale agente di commit si chiamerà `committer`
- [x] Quali e2e lanciare: la regia sceglie una di queste 5 combinazioni in base al task
    - solo backend FastAPI → `e2e-api`
    - solo frontend (grafica, layout, nessuna API toccata) → `e2e-frontend`
    - solo Filament → `e2e-backoffice`
    - frontend che usa API nuove o cambiate → `e2e-api` + `e2e-frontend`
    - Filament che tocca dati letti anche dalle API → `e2e-api` + `e2e-backoffice`
    - sito + Filament insieme, oppure caso non chiaro → tutte e tre, in sequenza (`e2e-api`, `e2e-frontend`, `e2e-backoffice`)
- [x] E2e sempre in sequenza, nell'ordine `e2e-api`, `e2e-frontend`, `e2e-backoffice` (solo quelle della combinazione scelta); se una e2e fallisce la regia si ferma subito e riporta l'errore, senza lanciare le successive
- [x] E2e: restano le skill attuali, separate (`e2e-api`, `e2e-frontend`, poi `e2e-backoffice`), un agente per ognuna
- [ ] Come un agente usa una skill con `disable-model-invocation: true`: campo `skills:` nel frontmatter dell'agente? Da provare in Claude Code sul PC; se non va, togliere `disable-model-invocation` (le lancia solo la regia)
- [x] Ordine dei passi: 1) `task-checker` legge task e codice e dice se è implementato (sola lettura, non spunta); 2) se no → stop, niente e2e; 3) se sì → e2e della combinazione, in sequenza; 4) se passano tutte, la regia spunta la riga in `TODO.md`
- [x] Report degli agenti (tornano alla regia, gli agenti non si parlano tra loro)
    - e2e: `<nome>: PASSATA | FALLITA`, passi con ✓/✗ (es. `✗ order/place 422`), errore con file/riga se c'è, utenze create e se sono state pulite
    - `task-checker`: `IMPLEMENTATO | NON IMPLEMENTATO`, motivazione con cosa c'è e cosa manca (file e righe)
- [x] Regola per spuntare: codice implementato (checker) **e** tutte le e2e della combinazione passate
- [x] Errori di ambiente (container spento, Stripe CLI non avviato, connessione rifiutata): non contano come errore del task ma come **warning** "ambiente non pronto"; la regia si ferma, non spunta e chiede di verificare il sistema prima di rilanciare
- [x] Quando il flusso si ferma: nessuna modifica a codice e `TODO.md`; la regia mostra il report dell'agente fermo e a che punto si è arrivati (es. "checker ✓, e2e-api ✗ al passo order/place")
- [x] Pulizia: skill `e2e-cleanup` lanciata in automatico dalla regia alla fine di ogni `/verify-task` (passato o fallito) e lanciabile anche a mano; cancella tutte le utenze di test `e2e_%@test.it` con token e ordini, senza chiedere conferma; se il DB non risponde la regia segnala le utenze rimaste
- [x] Commit: lo fa l'agente `committer`
    - file: tutti i modificati da `git status` (mai `git add .`), escluso sempre `terraform.md`; alla conferma posso escluderne altri
    - messaggio: stile attuale, sezione del TODO + descrizione (es. "Ruoli B: Policy per ristoranti e piatti")
    - branch: uno dedicato per ogni task, `task/<riga>-<descrizione-breve>` (es. `task/131-rotta-404`), sempre da `main`; lo crea il `committer` al momento del commit portandosi le modifiche non salvate (io lavoro su `main` senza commit); se non sono su `main` si ferma e mi chiede
    - se il pre-commit blocca: si ferma e mi mostra l'errore, senza correggere
- [x] Commit: prima mi mostra file e messaggio e aspetta il mio ok; il push lo faccio sempre io, mai l'agente
- [x] Pre-commit: se blocca il commit, il `committer` si ferma e mi mostra l'errore; decido io
- [x] Permessi in `.claude/settings.json` (regole `deny`, valgono per tutto Claude Code nel progetto): `git push`, `git add .`/`-A`, lettura e modifica dei `.env`, `git reset --hard`, `git checkout -- .`, `rm -rf`, `git merge`; le altre operazioni git che modificano il repo le faccio io
    - il divieto di commit su `main` non si esprime con un pattern: lo garantisce la regola del `committer` (si ferma se non crea il branch)
- [x] Versione veloce: skill separata `/check-task <riga>` che lancia solo `task-checker` (niente e2e, pulizia, spunta o commit), per sapere a che punto è un task
- [x] Documentazione: paragrafo "Sviluppo con Claude Code" nel `CLAUDE.md` della root (passi del flusso e regole)

### Skill
- [ ] `e2e-backoffice` (nuova): login Filament con admin, ristoratore e rider; per ognuno controllare cosa vede e cosa può fare secondo la tabella di `ruoli.md`; dati e pulizia secondo "Dati di test" (per ora solo un admin di test, `e2e_<timestamp>_admin@test.it`, cancellato da `e2e-cleanup`; ristoratore e rider dopo Ruoli B)
- [ ] `e2e-api` ed `e2e-frontend`: verificare che funzionino anche lanciate da un agente; allineare il formato del report finale a quello deciso
- [ ] `e2e-frontend`: con il webhook attivo, verificare che l'ordine passi a `paid` (serve il container Stripe CLI acceso)
- [ ] `e2e-cleanup` (nuova): script SQL fisso nella cartella della skill; conta, cancella in ordine (ordini → token → utenti, poi ristoratori/rider di test di `e2e-backoffice`), ricontrolla che sia a zero e riporta i record tolti
- [ ] Skill di regia `verify-task`: scrivere i passi secondo le decisioni sopra
- [ ] `check-task` (nuova): lancia solo `task-checker` sulla riga indicata e mostra il report

### Agenti
- [ ] Agente/i e2e: strumenti consentiti (`tools`), skill caricate, cosa restituiscono
- [ ] Checker (ex `verify-task`): sola lettura (niente `Edit` nei `tools`), input il task, output esito sì/no + motivazione
- [ ] Committer: strumenti (Bash per git, Read), regole su branch, file e messaggio come deciso sopra, niente push

### Chiusura
- [ ] Prova del flusso su un task reale piccolo (es. "Layout: rotta `*` in `main.jsx`") e su uno di Filament
- [ ] Scrivere il paragrafo "Sviluppo con Claude Code" in `CLAUDE.md`
- [ ] Commit su un branch dedicato (es. `feature/agents-skills`) e pull request verso `main`

## Infrastruttura
- [x] git init (+ `.gitignore` nella radice)
- [x] Primo commit e push su `origin/main` (github.com/gaetano1984/python-food-delivery)
- [x] filament/Dockerfile mancante (ricreato: php:8.4-cli + composer)
- [x] Webhook Stripe (priorità 1): `STRIPE_WEBHOOK_SECRET` in `.env`, `.env.example` e `docker-compose.yaml`
- [ ] CI (priorità 2): workflow GitHub Actions che esegue i test a ogni push (primo pezzo della pipeline AWS)
- [ ] Assistente AI (passo 3): account Claude Console con poco credito e limite di spesa (l'abbonamento Pro non copre le API)
- [ ] Assistente AI (passo 3): `ANTHROPIC_API_KEY` e `ANTHROPIC_MODEL` in `.env`, `.env.example` (chiave vuota) e `docker-compose.yaml`; poi `docker compose up -d api`
- [x] Skill `e2e-frontend`: browser visibile e pausa di 2-3 secondi dopo ogni controllo
- [x] Ruoli A: README, sezione Avvio: `app:create-admin` al posto di `make:filament-user`
- [ ] Deploy: `APP_DEBUG=false` nel `.env` di Laravel in produzione (oggi è `true`: le pagine di errore mostrano file e stack trace)
- [ ] Più avanti: deploy su AWS (piano in `terraform.md`)
