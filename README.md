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
- Reverse proxy: nginx espone tutto sulla porta 80 e instrada `/api` verso FastAPI. Le API Laravel del monolite sono disattivate e restano nel codice solo come riferimento del porting.
- Ruoli: ogni utente ha un ruolo (`customer`, `restaurateur`, `rider`, `admin`). Il frontend accetta solo i clienti, il backoffice tutti gli altri (dettagli in `ruoli.md`).

## Containers

Il progetto è basato su Docker ed è diviso in 5 container.

```mermaid
flowchart LR
    cliente([Cliente])
    admin([Amministratore])

    subgraph docker [Docker Compose]
        nginx["nginx<br/>porta 80"]
        frontend["frontend<br/>React + Vite"]
        api["api<br/>FastAPI"]
        filament["filament<br/>Laravel + Filament<br/>porta 8001"]
        db[("db<br/>MySQL")]
    end

    stripe["Stripe"]

    cliente --> nginx
    nginx -->|"/"| frontend
    nginx -->|"/api"| api
    admin --> filament
    api -->|"query SQL"| db
    filament -->|"migration e CRUD"| db
    api -->|"sessione di checkout"| stripe
    filament -->|"prodotti e prezzi"| stripe
```

- backend: container che contiene un'installazione del framework FastAPI, contiene tutte le API utili al frontend per fruire di: 
    - ristoranti
    - menu/piatti
    - carrello
    - pagamenti
- filament: container che contiene un'installazione di Laravel con in più il pacchetto Filament, viene utilizzato come gestionale/backoffice per gestire le configurazioni di ristoranti, dei loro menu e consultazione degli ordini effettuati
- frontend: realizzato con React, contiene tutte le viste per fruire del sito lato utente finale
- nginx: webserver
- db: database MySQL per lo storage dei dati

## Schema del database

```mermaid
erDiagram
    users ||--o{ orders : effettua
    users ||--o{ personal_access_tokens : possiede
    restaurants ||--o{ orders : riceve
    restaurants ||--o{ restaurant_dishes : offre
    dish ||--o{ restaurant_dishes : "è nel menu di"
    dish_categories ||--o{ dish : raggruppa
    dish ||--o{ ingredients_dishes : contiene
    ingredients ||--o{ ingredients_dishes : "è usato in"

    users {
        bigint id PK
        varchar name
        varchar lastname
        varchar email UK
        varchar password
    }
    personal_access_tokens {
        bigint id PK
        bigint tokenable_id FK
        varchar token UK
    }
    restaurants {
        bigint id PK
        varchar name
        enum type
        varchar address
        varchar city
        varchar CAP
    }
    orders {
        bigint id PK
        int user_id FK
        int restaurant_id FK
        json order
        enum status
    }
    restaurant_dishes {
        bigint id PK
        int restaurant_id FK
        int dishes_id FK
    }
    dish {
        bigint id PK
        int category_id FK
        varchar name
        decimal price
        text stripe_id
        text price_id
    }
    dish_categories {
        bigint id PK
        text dish_category
    }
    ingredients {
        bigint id PK
        varchar name
        boolean is_allergen
        boolean is_removerable
    }
    ingredients_dishes {
        bigint id PK
        int dish_id FK
        int ingredient_id FK
    }
```

## Integrazioni 

È stato integrato Stripe per la gestione dei pagamenti; una volta che l'utente completa l'ordine, il sistema contatta le API di Stripe per creare una pagina di checkout a cui si viene rimandati per completare l'ordine.

```mermaid
sequenceDiagram
    actor C as Cliente
    participant F as Frontend (React)
    participant A as API (FastAPI)
    participant D as MySQL
    participant S as Stripe

    C->>F: login
    F->>A: POST /api/user/login
    A->>D: verifica password e salva il token
    A-->>F: token
    C->>F: sceglie il ristorante
    F->>A: GET /api/restaurants/{id}/menu
    A->>D: legge ristorante e piatti
    A-->>F: menu
    C->>F: aggiunge i piatti e preme Ordina
    F->>A: POST /api/order/place
    A->>D: salva l'ordine (placed)
    A->>S: crea la sessione di checkout
    S-->>A: url di pagamento
    A-->>F: url
    F->>S: redirect
    C->>S: paga
    S-->>F: ritorno su /payments/ok
    F->>F: svuota il carrello
```

## Avvio

```sh
cp .env.example .env                    # inserire le chiavi Stripe di test
cp filament/.env.example filament/.env  # STRIPE_SECRET: stessa chiave segreta di test
docker compose up -d --build
docker compose exec filament php artisan app:create-admin   # primo admin del backoffice
```

`app:create-admin` chiede nome, cognome, email e password e crea un utente con ruolo `admin`. La registrazione dal sito crea solo clienti, che non possono entrare nel backoffice.

Al primo avvio il container `filament` prepara Laravel da solo (dipendenze Composer, chiave applicativa, migration): può richiedere qualche minuto, l'avanzamento si segue con `docker compose logs -f filament`.

`STRIPE_SECRET` serve al pannello: quando si crea un piatto, Filament registra prodotto e prezzo su Stripe, e senza il prezzo il piatto non è ordinabile.

## Url

| url | descrizione | 
| --- | --- |
|http://localhost/|sito principale|
|http://localhost:8000/docs|documentazione swagger|
|http://localhost:8001/admin|backoffice|