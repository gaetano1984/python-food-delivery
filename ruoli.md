# Ruoli utente

Chi può entrare nel frontend e chi nel pannello admin (Filament), e cosa può fare ciascuno.

## Situazione attuale

- La tabella `users` non ha un ruolo: tutti gli utenti sono uguali.
- Chiunque si registri dal frontend può entrare nel pannello (`:8001/admin`) con le stesse credenziali. `User` non implementa `FilamentUser`, e in quel caso Filament lascia entrare tutti quando `APP_ENV=local`.
- Con `APP_ENV` diverso da `local` (es. in produzione) Filament risponde 403 a **tutti**, admin compresi.
- I token valgono per ogni rotta (`abilities = ["*"]`). `check_token` verifica che il token esista, non chi è l'utente.
- `restaurants` non ha un legame con gli utenti.
- Il primo utente del pannello si crea a mano con `php artisan make:filament-user` (README, sezione Avvio).

## Decisioni

### Ruoli

| Ruolo | Chi è |
|---|---|
| `customer` | Chi ordina dal sito |
| `restaurateur` | Gestisce uno o più ristoranti |
| `rider` | Consegna gli ordini |
| `admin` | Gestisce tutta la piattaforma |

- Ogni utente ha **un solo ruolo**.

### Chi entra dove

| | Frontend | Pannello Filament |
|---|---|---|
| `customer` | Sì | **Mai** |
| `restaurateur` | No | Sì |
| `rider` | No | Sì |
| `admin` | No | Sì |

- Il login del frontend accetta solo i clienti. Agli altri risponde 401, come per le credenziali errate, così non si scopre che l'account esiste.
- Chi non è cliente e vuole ordinare usa un account cliente separato, con un'altra email.

### Creazione degli account

- La registrazione dal sito crea sempre e solo clienti.
- Ristoratori e rider li crea l'admin dal pannello (risorsa Utenti).
- Il primo admin si crea con un comando artisan dedicato, che chiede nome, email e password e assegna il ruolo `admin`. Nel README sostituisce `make:filament-user`.

### Ristoratore

- Un ristorante può avere **più gestori**, e un ristoratore può gestire più ristoranti.
- Sui propri ristoranti può fare tutto: crearli, modificarli e cancellarli (la cancellazione è una disattivazione, vedi sotto).
- Gestisce i piatti dei propri ristoranti.
- Categorie e ingredienti sono comuni e li gestisce l'admin. Il ristoratore li sceglie dalla lista.
- Sugli ordini dei propri ristoranti può fare tutto:
  - cambiarne lo stato, secondo le regole degli ordini;
  - annullarli (`error`), con il rimborso su Stripe se l'ordine era già pagato;
  - cancellarli dal DB, ma **solo** se sono `placed` o `error`. Un ordine pagato si annulla (e si rimborsa), non si cancella.

### Rider

- Non è legato a nessun ristorante.
- Nel suo elenco vede gli ordini ancora liberi, quelli che ha preso lui e lo storico delle sue consegne. Gli ordini presi da altri rider non li vede.
- Prende in consegna un ordine: da quel momento l'ordine è suo.
- Non può rilasciare un ordine preso: resta suo fino alla consegna.
- Segna come consegnato l'ordine.

### Admin

- Può fare tutto su tutte le risorse, compresa la gestione degli utenti e dei loro ruoli.

### Ordini

Stati: `placed → paid → shipping → delivered`, più `error`. `shipping` è nuovo e va aggiunto all'enum `status` con una migration.

| Stato | Significato |
|---|---|
| `placed` | Ordine creato, in attesa del pagamento |
| `paid` | Pagato (lo imposta il webhook Stripe); libero, nessun rider l'ha preso |
| `shipping` | Un rider l'ha preso in consegna (`rider_id` valorizzato) |
| `delivered` | Consegnato |
| `error` | Annullato o pagamento fallito |

- `delivered` ed `error` sono **stati finali**: non si cambiano mai, nemmeno l'admin.
- Presa in consegna: vince il primo rider. L'aggiornamento è condizionato (`UPDATE ... WHERE rider_id IS NULL`); il secondo rider riceve "ordine già preso da un altro rider".
- L'ordine ha un nuovo campo `rider_id` (utente con ruolo `rider`).

### Ristoranti

- Un ristorante non si cancella davvero: si **disattiva**. Sparisce dal sito, mentre piatti e storico ordini restano intatti.
- Alla disattivazione, gli ordini `paid` e `shipping` del ristorante passano a `error` e parte il rimborso Stripe.

### Dashboard: ordini e incasso del giorno

| Ruolo | Cosa vede |
|---|---|
| `admin` | Ordini e incasso di tutti i ristoranti |
| `restaurateur` | Ordini e incasso solo dei propri ristoranti |
| `rider` | Niente: il widget non compare |

- L'incasso conta gli ordini `paid`, `shipping` e `delivered`. `placed` ed `error` sono esclusi.

### Indirizzo di consegna

- Il cliente gestisce il proprio indirizzo nell'area personale del frontend (`/account`), con `PUT /user/address`.
- L'indirizzo ha quattro campi: via, città, CAP e note per il rider (citofono, piano, scala).
- Al momento dell'ordine l'indirizzo del profilo viene **copiato** in `orders`: se il cliente lo cambia dopo, la consegna in corso e lo storico restano con quello vecchio.
- Senza indirizzo nel profilo il cliente non può ordinare:
  - il frontend, al click su "Ordina", lo manda a inserirlo nel profilo;
  - `/order/place` rifiuta comunque l'ordine se l'indirizzo manca.

## Ordine di lavoro

I passi sono nel `TODO.md`, con prefisso "Ruoli A" ... "Ruoli E".

| Blocco | Contenuto | Dipende da |
|---|---|---|
| A. Ruoli base | Colonna `role`, accesso al pannello, comando `app:create-admin`, login FastAPI solo per i clienti | niente |
| B. Ristoratore | Pivot `restaurant_users`, risorsa Utenti, Policy, risorse filtrate | A |
| C. Rider e stati | Stato `shipping`, `rider_id`, azioni del rider | A, webhook Stripe |
| D. Indirizzo | Indirizzo nel profilo e copia nell'ordine | niente |
| E. Annullamenti | Rimborsi Stripe, disattivazione dei ristoranti | B, webhook Stripe |
