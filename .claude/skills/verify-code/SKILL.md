---
name: verify-code
description: verifica che il codice sia sintatticamente corretto
---
con il comando `git status` controlla tutti i file in stato modificato oppure nuovi
prendi in considerazione solo i file .php e .py
per ogni file che hai recuperato dal comando, controlla tramite i comandi `php` e `uv run python` che siano sintatticamente corretti
i file `php` da controllare nel container filament
i file `py` da controllare nel container api
i file non devono essere eseguiti, si deve solo controllarne la sintassi
esegui i controlli sempre all'interno del container, dove ci sono le versioni corrette dei software
per python usare `uv run python`
in caso ci sia anche solo un errore, evidenzia gli errori che sono stati trovati e fermati
se i controlli si risolvono positivamente, conferma che si può procedere con la commit