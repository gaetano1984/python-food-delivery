---
name: e2e
description: Test end-to-end dell'app nel browser, dalla registrazione al pagamento Stripe in modalità test, con pulizia dei dati di test alla fine. Segna nel TODO.md ciò che fallisce.
disable-model-invocation: true
---
# Test end-to-end

## Dati di test
- Email solo sul modello `e2e_<ts>@test.it` (`<ts>` = `date +%s` all'inizio del run). Per le varianti usa `e2e_<ts>_<suffisso>@test.it`, così la pulizia le trova tutte con `e2e\_<ts>%@test.it`.
- Password di test generata da te: non riportarla nel resoconto.

## Preparazione
1. `docker compose ps`: tutti i servizi (`api`, `db`, `filament`, `frontend`, `nginx`) devono essere `running`.
2. `docker compose restart frontend`: su Windows Vite non vede le modifiche ai file e servirebbe codice vecchio. Se un comportamento non corrisponde al codice su disco, confronta `fetch('/src/<file>.jsx')` con il file prima di segnalarlo come bug.
3. Apri il frontend da `http://localhost/` (mai da `:5173`), con `sessionStorage` vuoto.

## Step
1. **Registrazione, backend**: chiama direttamente `POST http://127.0.0.1:8000/user/register` e verifica:
   - 422 con campi vuoti, campi mancanti, email non valida, `name` o `password` di soli spazi, `name` di 300 caratteri;
   - 200 `{"ok": "Utente registrato correttamente"}` con dati validi;
   - 409 sulla stessa email registrata due volte.
2. **Registrazione, frontend**: su `/register` verifica che zod blocchi l'invio (nessuna richiesta all'API) e mostri l'errore sotto il campo giusto con campi vuoti, email non valida e campi di soli spazi. Poi registra l'utente valido: alert di successo e redirect a `/login`.
3. **Login**: con password errata → 401, alert, nessun token in `sessionStorage`. Con password corretta → token salvato.
4. **Lista ristoranti**: dopo il login si arriva a `/restaurants/list` con almeno un ristorante.
5. **Menu**: con "vedi menu" si apre `/restaurants/{id}` con info del ristorante e tab per categoria. Ogni piatto ha i pulsanti − e +.
6. **Carrello**:
   - "−" su un piatto non presente nel carrello non fa nulla;
   - "+" dal menu aggiunge, "+" e "−" del carrello cambiano la quantità di 1 alla volta, il totale si aggiorna;
   - la chiave `cart` in `sessionStorage` è allineata a ciò che si vede e il carrello resta uguale dopo il refresh.
7. **Acquisto**:
   - prima di cliccare "Ordina" controlla `docker compose exec -T api printenv STRIPE_SECRET_KEY | cut -c1-8`: se non è `sk_test_` **fermati** e non pagare;
   - il pannello browser deve essere visibile, altrimenti Stripe Checkout resta bianco;
   - "Ordina" porta a `checkout.stripe.com` (sessione `cs_test_…`, banner Sandbox) con il totale giusto;
   - compila con la carta di test `4242 4242 4242 4242`, una scadenza futura, un CVC qualsiasi e l'email di test.
8. **Pagina OK**: dopo il pagamento si arriva a `/payments/ok` con il messaggio di successo e `cart` vuoto. Controlla nel DB che l'ordine esista con le righe giuste.

## Esito
- Per ogni step fallito aggiungi in `TODO.md` la fix da implementare, nel gruppo esistente giusto (Backend, Frontend, Specifiche, Infrastruttura), senza creare sezioni nuove. Prima controlla che non ci sia già una voce che la copre.
- Riporta all'utente una tabella step → esito.

## Pulizia (sempre, anche se il test fallisce)
Le chiavi esterne non hanno vincoli, quindi cancella in quest'ordine, limitandoti alle email del run:
1. `personal_access_tokens` degli utenti del run (filtra per `tokenable_id`: il client `mysql` mostra `App\Models\User` con le backslash raddoppiate, quindi un filtro su `tokenable_type` scritto a mano rischia di non trovare nulla);
2. `orders` con `user_id` degli utenti del run;
3. `users` con `email like 'e2e\_<ts>%@test.it'`.

Alla fine verifica con una `select count(*)` che non resti nulla e riportalo.
