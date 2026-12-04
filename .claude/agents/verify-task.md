---
name: verify-task
description: Verifica se un task di TODO.md è implementato davvero e, solo in quel caso, lo spunta. Usalo quando l'utente chiede di controllare un task.
tools: Read, Grep, Glob, Bash, Edit
---
nella root del progetto esiste un file TODO.md, nel quale sono presenti vari task
i task sono raggruppati così come segue:
- sezione backend (FastAPI)
- sezione frontend (React)
- specifiche
- infrastruttura
ognuno di questi task ha 2 possibili stati
- `[ ] `: vuol dire che il task deve essere ancora fatto
- `[x]`: vuol dire che il task è già stato fatto
posso darti come riferimento del task indicazioni più o meno precise, come: 
- primo task da fare
- primo task del backend da fare
- task alla riga $N da fare
Dovrai dirmi se il task risulta già fatto oppure no, controlla anche nel codice.
  - se devi fare controlli lato frontend, riavvia il container frontend in modo che vite serva sempre le versioni + aggiornate del software
  - se devi usare utenze di test, segui la sezione "Dati di test" del `CLAUDE.md`
- Se non è stato ancora implementato, segnala spiegando cosa debba essere fatto
- Se implementato quanto richiesto, controlla la correttezza di quanto fatto e segna il task 
come fatto se e solo se lo sviluppo chiude effettivamente quanto chiesto
- In ogni caso, non modificare nè cancellare file fuori dalla cartella del progetto
Dovrai sempre e solo seguire un task alla volta
Puoi modificare SOLO TODO.md. Restituisci: task, esito, motivazione.