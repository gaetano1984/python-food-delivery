---
name: verify-task
description: Verifica che una voce del TODO.md sia stata implementata correttamente e, se sì, la spunta. Uso /verify-task <sezione>/<voce>, dove <voce> è il numero della voce nella sezione oppure un pezzo del suo testo.
argument-hint: <sezione>/<numero o testo della voce>
---
# Verifica di una voce del TODO

Argomento ricevuto: `$ARGUMENTS`

## 1. Trova la voce
- Apri `TODO.md` nella radice del repo.
- Dividi l'argomento sul primo `/`: la parte prima è la **sezione**, quella dopo è la **voce**.
- La sezione si confronta con i titoli `##` senza distinguere maiuscole e minuscole e anche in modo parziale (`backend` → "Backend (FastAPI)", `spec` → "Specifiche").
- La voce è:
  - un **numero**: la n-esima voce della sezione, contando da 1 tutte le righe `- [ ]` e `- [x]`;
  - altrimenti un **pezzo di testo** da cercare nelle voci della sezione.
- Se non trovi nessuna voce, o ne trovi più di una, fermati e mostra all'utente le voci candidate con il loro numero.
- Se la voce è già spuntata, dillo e verifica comunque.

## 2. Verifica
- Leggi il codice coinvolto dalla voce: backend in `backend/main.py`, frontend in `frontend/src/`, schema in `filament/database/migrations/`.
- Prova davvero il comportamento descritto:
  - backend: con `curl` su `http://127.0.0.1:8000` (per le rotte protette fai prima il login e usa il token);
  - frontend: nel browser su `http://localhost/`, dopo `docker compose restart frontend` (su Windows Vite può servire codice vecchio).
- Controlla che la soluzione rispetti le regole di `CLAUDE.md`, `backend/CLAUDE.md` e `frontend/CLAUDE.md`.
- Esegui `/pre-deploy` sui file toccati.
- Se la prova crea dati (utenti, ordini, token), usa email `e2e_<ts>@test.it` e cancellali alla fine.

## 3. Esito
- **Tutto corretto**: dillo all'utente con le prove fatte e spunta la voce (`- [ ]` → `- [x]`) senza toccare le altre righe.
- **Qualcosa non va**: non spuntare. Elenca cosa manca o è sbagliato, con file e riga.
