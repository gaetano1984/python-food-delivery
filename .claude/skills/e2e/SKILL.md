---
name: e2e
description: pippo
---
# verify task

## Dati di test
- usare solo mail riconoscibili sul modello e2e_<ts>@test.it

## Step
- verificare che docker sia avviato
- testare la validazione delle api di registrazione, sia lato frontend che lato backend
- testare la login
- controllare che dopo la login acceda alla lista dei ristoranti
- selezionando un ristorante deve comparire il menu dei piatti
- per ogni piatto compaiono i pulsanti per aggiungerlo/toglierlo dal carrello
- nel carrello compaiono i pulsanti per aumentare e diminuire la qta di piatti
- cliccare sul pulsate per confermare l'acquisto
- completare la procedura sulla pagina di Stripe
- se l'acquisto si conclude correttamente, si viene rediretti alla pagina OK.jsx
- qualunque task fallisca, aggiungere nel TODO.md la fix da implementare nella sezione corretta
- a prescindere del risultato dei test, cancellare tutti i dati di test creati in quel test-run