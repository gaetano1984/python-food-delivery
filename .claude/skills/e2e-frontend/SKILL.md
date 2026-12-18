---
name: e2e-frontend
description: check del flusso software via browser, controllerà il comportamento di registrazione, login, lista ristoranti, consultazione menu, arrivo su Stripe, pagamento, verifica della lista ordini dell'utente e logout
disable-model-invocation: true
---
# Dall'iscrizione all'acquisto
  - Questa skill dovrà simulare il processo di acquisto di un utente, dalla registrazione al 
sito, fino alla creazione dell'ordine e relativo pagamento su Stripe.
  - per le utenze di test e la loro pulizia, segui la sezione "Dati di test" del `CLAUDE.md`
  - il sito si apre da `http://localhost`, non chiamare mai le api, usa solo le pagine
  - guida il browser con Playwright (`playwright-core`, usando il Chrome già installato), da installare nella cartella temporanea e mai nel progetto
  - apri il browser **visibile**: `chromium.launch({ channel: 'chrome', headless: false, slowMo: 500 })`, così si vede tutta l'esecuzione
  - fai una pausa di 2-3 secondi dopo ogni controllo, per seguire il test a occhio
  - a fine test lascia la pagina aperta qualche secondo prima di chiudere il browser

## Login
 - vai alla pagina `http://localhost`
 - viene fatto il redirect alla pagina di login
 - tenta la login con delle utenze di test inesistenti, comparirà un alert di errore; chiudi l'alert alla fine

## Register
 - clicca sul link registrati
 - nella pagina di registrazione, prova a non compilare alcun input e fare la register, mi aspetto che la validazione frontend blocchi il tentativo
 - i campi nella pagina di registrazione hanno queste regole, prova a inserire dati che violino la validazione lato browser:
    - username: formato email
    - password: stringa di almeno un carattere che non è uno spazio
    - name: stringa non vuota di massimo 255 caratteri
    - lastname: stringa non vuota di massimo 255 caratteri
  - compila i campi con dati validi e procedi alla creazione dell'utente, verrai rimandato alla pagina di login
  - effettua la login con l'utente appena iscritto

## Lista Ordini
 - nell'header della pagina, c'è il link per l'area personale
 - si viene rediretti alla pagina `http://localhost/account`
 - cliccare sul tab Ordini
 - deve comparire il messaggio "Attenzione: non hai mai effettuato ordini"

## Lista Ristoranti
 - nell'header della pagina, c'è il link per i ristoranti
 - cliccare il link Ristoranti
 - si viene rediretti alla pagina `http://localhost/restaurants/list`
 - compare la lista dei ristoranti 
    - se non è stato configurato alcun ristorante, compare il messaggio `Attenzione: nessun ristorante disponibile al momento`
 - cliccare sul menu di uno dei ristoranti disponibili, si viene rediretti alla pagina del ristorante scelto: il formato della url sarà `http://localhost/restaurants/{id}`, dove `id` è l'id del ristorante presente a DB

 ## Pagina ristorante
  - nella parte alta compare l'anagrafica del ristorante con le sue foto, sotto un menu a tab per consultare e ordinare i piatti, sulla destra il carrello
  - all'inizio nella zona del carrello compare solo un messaggio `Non hai selezionato alcun piatto`
  - cliccare su una delle categorie disponibili
  - aggiungere un piatto
    - nel carrello compare il piatto scelto con quantità iniziale ad 1
    - incrementare la qta del piatto, il carrello si aggiorna in parallelo
    - decrementare la qta del piatto, il carrello si aggiorna in parallelo
    - finché è presente almeno un piatto nel carrello, sarà disponibile anche il pulsante per effettuare il pagamento
    - clicca il pulsante ordina, verrà fatto il redirect ad una pagina di pagamento su Stripe

  ## Pagina Stripe
  - procedi solo se `STRIPE_SECRET_KEY` nel container `api` inizia con `sk_test_`: controlla solo il prefisso, non stampare mai la chiave intera
  - paga con la carta `4242 4242 4242 4242`, scadenza futura, CVC qualsiasi, e l'email dell'utenza appena creata
  - alla conclusione del pagamento viene fatto il redirect alla pagina `http://localhost/payments/ok`

  ## Verifica ordine
  - il pagamento ha avuto buon esito, torna all'area personale
  - nel tab degli ordini compare l'ultimo ordine effettuato: piatto, quantità, prezzo e ristorante devono coincidere con il carrello

  ## Logout
  - prima del logout aggiungi un piatto al carrello da una pagina ristorante, e annota il valore di `token` nel sessionStorage
  - clicca "Esci" nell'header
    - il browser fa una chiamata `POST /api/user/logout` con risposta 200 (osservala dalle richieste di rete, non chiamarla tu)
    - si viene rediretti a `http://localhost/login`
    - nel sessionStorage non c'è più `token` e il carrello è vuoto
  - rimetti il vecchio token nel sessionStorage e apri `http://localhost/account`: il token è stato cancellato anche sul backend, quindi si torna a `/login` e `token` sparisce di nuovo dal sessionStorage
    - in questo passaggio compare l'alert "Utenza non valida", anche più volte: è un comportamento noto (TODO, task sul token scaduto), chiudilo e non considerarlo un errore

  ## Pulizia
  Al termine cancella le utenze create in questo giro, con i loro ordini e token, anche se il test fallisce. Non toccare le altre utenze `e2e_` presenti nel DB
