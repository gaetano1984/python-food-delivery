---
name: pre-deploy
description: controlla che i file modificati siano sintatticamente corretti
---
# verify file
- esegui `git status .` per estrarre la lista dei file python nuovi/modificati
- se esistono dei file .py modificati, entra nella cartella del backend
- per ognuno dei file modificati esegui il comando `uv run python -m py_compile <file>`