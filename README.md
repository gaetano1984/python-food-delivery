# Food Delivery

## Descrizione

Questo è un progetto demo fullstack per la gestione e uso di una piattaforma di delivery.
L'amministratore della piattaforma può aggiungere ristoranti e configurarne i menu, mentre i clienti 
possono, previa iscrizione, consultare i ristoranti e ordinare i piatti da consumare.

## Scelte architetturali
Il progetto nasce come evoluzione di una versione precedente interamente in Laravel. Ho riscritto in FastAPI le API usate dal frontend, per approfondire Python, mantenendo Laravel/Filament per il pannello di amministrazione.

- Schema DB unico: le tabelle sono definite solo dalle migration Laravel; FastAPI le legge e scrive con query SQL esplicite (SQLAlchemy `text()`), senza duplicare i modelli.
- Autenticazione condivisa: FastAPI genera i token nello stesso formato di Laravel Sanctum (`id|token`, salvati come hash SHA-256 in `personal_access_tokens`), quindi un token emesso da un backend è valido anche sull'altro.
- Password compatibili: gli hash bcrypt di Laravel (`$2y$`) vengono convertiti nel formato atteso dalla libreria Python (`$2b$`) prima della verifica.
- Reverse proxy: nginx espone tutto sulla porta 80 e instrada `/api` verso FastAPI; tornare alle API Laravel richiede di cambiare una sola riga di configurazione.

## Containers

Il progetto è basato su Docker ed è diviso in 5 container.

- backend: container che contiene un'installazione del framework FastAPI, contiene tutte le API utili al frontend per fruire di: 
    - ristoranti
    - menu/piatti
    - carrello
    - pagamenti
- filament: container che contiene un'installazione di Laravel con in più il pacchetto Filament, viene utilizzato come gestionale/backoffice per gestire le configurazioni di ristoranti, dei loro menu e consultazione degli ordini effettuati
- frontend: realizzato con React, contiene tutte le viste per fruire del sito lato utente finale
- nginx: webserver
- db: database MySQL per lo storage dei dati

## Integrazioni 

È stato integrato Stripe per la gestione dei pagamenti; una volta che l'utente completa l'ordine, il sistema contatta le API di Stripe per creare una pagina di checkout a cui si viene rimandati per completare l'ordine.

## Avvio

```sh
cp .env.example .env          # inserire le chiavi Stripe di test
docker compose up -d --build
docker compose exec filament php artisan make:filament-user
```

Al primo avvio il container `filament` prepara Laravel da solo (`.env`, dipendenze Composer, chiave applicativa, migration): può richiedere qualche minuto, l'avanzamento si segue con `docker compose logs -f filament`.

## Url

| url | descrizione | 
| --- | --- |
|http://localhost/|sito principale|
|http://localhost:8000/docs|documentazione swagger|
|http://localhost:8001/admin|backoffice|