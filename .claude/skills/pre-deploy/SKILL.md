---
name: pre-deploy
description: Controlla che i file modificati (Python, JS/JSX, PHP) siano corretti prima di un commit o deploy - sintassi, import, build del frontend, stile Laravel. Non modifica i file.
---
# Controlli pre-deploy

Tutti i comandi si lanciano dalla radice del repo e girano **nei container** (stesse versioni di produzione). Questa skill **non modifica file**: segnala i problemi e basta.

## 1. File coinvolti
Raccogli i file nuovi o modificati, compresi quelli non ancora tracciati:
```sh
{ git diff --name-only HEAD; git ls-files --others --exclude-standard; } | sort -u
```
Dividili per area. Nei container le cartelle sono montate così, quindi togli il prefisso:
| Prefisso nel repo | Container | Percorso nel container |
|---|---|---|
| `backend/` | `api` | `/app` |
| `frontend/` | `frontend` | `/app` |
| `filament/` | `filament` | `/var/www/html` |

Se un'area non ha file modificati, salta la sua sezione.

## 2. Backend (`backend/*.py`)
- Sintassi, per ogni file: `docker compose exec -T api uv run python -m py_compile <file>`
- Import: `docker compose exec -T api uv run python -c "import main"`. Trova anche errori che `py_compile` non vede (un nome non importato, una dipendenza mancante). Usa sempre `uv run`: le dipendenze stanno nell'ambiente di `uv`, non nel Python di sistema.
- `backend/__main.py` non viene eseguito: basta la sintassi.

## 3. Frontend (`frontend/src/**`, `package.json`)
- Build di prova, fuori dalla cartella del progetto:
  `MSYS_NO_PATHCONV=1 docker compose exec -T frontend npx vite build --outDir /tmp/predeploy-build --emptyOutDir --logLevel error`
- `MSYS_NO_PATHCONV=1` è obbligatorio da Git Bash: senza, `/tmp/...` viene convertito in `C:/Users/.../Temp/...` e nel container diventa una cartella `C:` dentro `frontend/`. Se compare una cartella del genere, **non cancellarla con `rm` da Git Bash** (`C:/` è la radice del disco): segnalala all'utente.
- Fallisce su errori di sintassi JSX e import rotti.

## 4. Filament (`filament/**/*.php`)
- Sintassi, per ogni file: `docker compose exec -T filament php -l <file>`. Fallisce se l'output non contiene "No syntax errors detected".
- Stile, solo se `php -l` è passato su tutti i file: `docker compose exec -T filament vendor/bin/pint --test <file1> <file2> ...`. Riporta i file e le regole segnalate. Per correggerli l'utente può lanciare lo stesso comando senza `--test`.
- Se c'è almeno un `.blade.php`: `docker compose exec -T filament php artisan view:cache`
- Caricamento delle classi (incluse le risorse Filament): `docker compose exec -T filament php artisan route:list`

## Esito
Riporta una tabella area → controllo → esito, con l'output degli errori. Se tutto passa, dillo in una riga.
