---
name: e2e-api
description: check del flusso software dalla registrazione alla creazione della sessione di pagamento, verifica dell'ordine salvato e logout, solo via api
disable-model-invocation: true
---
# Dall'iscrizione all'acquisto
  - Questa skill dovrà simulare il processo di acquisto di un utente, dalla registrazione al 
sito, fino alla creazione della sessione di pagamento su Stripe.
  - per le utenze di test e la loro pulizia, segui la sezione "Dati di test" del `CLAUDE.md`
  - la baseurl delle varie api è `http://127.0.0.1/api/`

## Register
- la rotta POST /user/register è quella che si occupa di registrare un utente a sistema
  - il body della request è composto da 4 campi: 
    - username: formato email
    - password: stringa di almeno un carattere che non è uno spazio
    - name: stringa non vuota di massimo 255 caratteri
    - lastname: stringa non vuota di massimo 255 caratteri
  
### Possibili esiti
  - se i dati passano la validazione, viene creato un utente sul database e si risponde con http 200; la response sarà ` {"ok": "Utente registrato correttamente"}`
  - se la validazione dei dati fallisce, restituisce 422; 
  - nel caso la mail fosse già presente risponde con 409

## Login
- la rotta POST /user/login è quella che si occupa di controllare le credenziali di un utente su db e, se presenti, creare un token sanctum da usare nelle successive chiamate API
  - il body della request è composto da 2 campi:
    - username
    - password
- nel caso in cui la login abbia esito positivo, il token che riceviamo nella response dovrà essere usato nell'header Authorization di tutte le successive chiamate, esempio: `Authorization: Bearer <token>`
### Possibili esiti
  - se le credenziali sono corrette, viene creato un token, salvato nella tabella personal_access_tokens e restituisce una response del tipo {"token": "<id_numerico>|<48 caratteri>"}; viene restituito un 200
  - se manca uno dei campi, viene restituito un errore 422
  - se la mail non esiste o la password è sbagliata, viene restituita un errore 401

## Dati utente
- la rotta GET /user/me, autorizzata col token ottenuto dalla login, restituisce i dati dell'utente a cui appartiene il token
### Possibili esiti
- se il token è valido, l'api risponde con 200 e un oggetto del tipo `{"user": {"name": "Mario", "lastname": "Rossi", "email": "e2e_<timestamp>@test.it"}}`
- i tre valori dentro `user` devono coincidere con `name`, `lastname` e `username` inviati alla register; né in `user` né al primo livello devono comparire altri campi (in particolare `password` e `id`)
- con il token di un secondo utente di test, l'api deve restituire i dati del secondo utente e non quelli del primo
- se l'api viene contattata senza token o con un token non valido, risponde con 401

## Lista ristoranti
- la rotta GET /restaurants/list, autorizzata col token ottenuto in precedenza, restituisce l'elenco di ristoranti presenti a sistema, ognuno identificato dal proprio id. 
### Possibili esiti
- La risposta è del tipo `{"restaurants": [{"id", "type", "name", "address"}]}` con code 200.
- se nella response ci sono ristoranti, andrà preso l'id di un ristorante da usare nelle chiamate successive; se vuota fermarsi qui, in quanto bisogna fare la config dei dati lato filament
- nel caso in cui non si usi alcun token o venga usato un token non valido, l'api risponderà con un code 401

## Menu ristorante
- la rotta GET /restaurants/{id}/menu, autorizzata col solito token già usato in precedenza, restituisce l'elenco dei piatti offerti dal ristorante, raggruppati per categoria
### Possibili esiti
- l'api, se il ristorante non esiste, risponde con un 404, oppure con 422 se l'id non è un numero
- se il ristorante esiste e il token è valido, l'api risponde con 200 e un oggetto del seguente tipo (i valori sono solo un esempio preso dal DB: controlla le chiavi e i tipi, non i valori; in particolare `price` deve essere una stringa, es. `"8.00"`, non un numero)
```
{
  "menu": [
    {
      "id": 1,
      "category": "pizza",
      "dishes": [
        {"id": 2, "name": "margherita", "price": "8.00", "price_id": "price_1UcvxnK8R2GXUoWqNsKmE13D"}
      ]
    }
  ],
  "restaurant": {
    "name": "chez Gae",
    "type": "pizzeria",
    "address": "via don minzoni 6",
    "city": "Cesano Boscone",
    "CAP": "20090"
  }
}
```
- se il ristorante non ha piatti, la chiave "menu" è un array vuoto; altrimenti contiene tutti i piatti collegati al ristorante
- se il menu è vuoto, riprova con gli id degli altri ristoranti della lista, finché non ne trovi uno con almeno un piatto; se nessun ristorante ha piatti fermati qui, perché bisogna configurare i dati lato filament
- dai piatti del menu trovato andranno presi i `price_id` da usare nel carrello dell'ordine
- se l'api viene contattata senza token o con un token non valido, risponde con 401

## Creazione ordine
- la rotta POST /order/place, autorizzata dal solito token, è quella che riceve i dati dei piatti da ordinare e contatta le api di Stripe per creare la sessione di pagamento
- il body della request è il seguente
```
{
  "cart": [
    {"price_id": "price_1UcvxnK8R2GXUoWqNsKmE13D", "quantity": 2}
  ],
  "restaurant_id": 1
}
```
- se Stripe crea correttamente l'ordine, risponde con una url a cui fare redirect per completare il pagamento
- non aprire quella url e non tentare il pagamento

## Lista ordini
- la rotta GET /user/getorder, autorizzata dal solito token, è quella che restituisce l'elenco degli ordini effettuati dall'utente
- il body della response deve contenere una lista di ordini effettuati dall'utente, il più recente di questi devono corrispondere qta e piatti ordinati con quanto inviato alla placeorder
### Possibili esiti
- l'api, se l'utente non ha mai effettuato ordini, risponderà così
```
{"orders":[]}
```
- se un utente ha invece effettuato almeno un ordine, riceverà una response del seguente tipo
```
{"orders":[{"id":9,"dishes":[{"id_dish":2,"name":"margherita","price":8.0,"quantity":2}],"restaurant":"chez Gae","order_date":"2026-11-21T11:15:27"},{"id":39,"dishes":[{"id_dish":2,"name":"margherita","price":8.0,"quantity":2}],"restaurant":"chez Gae","order_date":"2026-12-13T14:48:57"},{"id":40,"dishes":[{"id_dish":2,"name":"margherita","price":8.0,"quantity":2}],"restaurant":"chez Gae","order_date":"2026-12-13T15:22:26"},{"id":41,"dishes":[{"id_dish":2,"name":"margherita","price":8.0,"quantity":2}],"restaurant":"chez Gae","order_date":"2026-12-13T15:22:54"}]}
```
- un utente appena registrato non potrà mai avere una cronologia di ordini già presenti
- un utente potrà vedere solo ed esclusivamente i suoi ordini: crea un altro utente di test e verifica che non debba vedere alcun ordine nella sua cronologia
- se l'api viene contattata senza token o con un token non valido, risponde con 401

## Logout
- la rotta POST /user/logout, autorizzata dal solito token e senza body, cancella dal DB il token usato nella richiesta
- prima del logout fai una seconda login con lo stesso utente: avrai due token, A (quello usato finora) e B
### Possibili esiti
- logout con il token A: risponde 200 con `{"ok": "Logout effettuato"}`
- dopo il logout, il token A non vale più: GET /user/me con A risponde 401
- un secondo logout con A risponde 401
- il token B, cioè l'altra sessione dello stesso utente, resta valido: GET /user/me con B risponde 200
- senza token o con un token non valido risponde 401; con GET al posto di POST risponde 405

## Pulizia
Al termine di questo giro di test, i dati creati (utenti e loro ordini effettuati) dovranno essere cancellati; la pulizia è da fare a prescindere dall'esito positivo/negativo del test
