---
name: verify-task
description: dato un task presente nel file TODO.md, verificare che sia stato implementato, se implementato lo spunta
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
  - in ogni caso, se devi usare utenze di test per il backend o il frontend, usa mail che corrispondano al pattern `e2e_<timestamp>@test.it`;
  - alla fine dei test, dovrai cancellare queste utenze insieme ai loro token e ordini dal db
- Se non è stato ancora implementato, segnala spiegando cosa debba essere fatto
- Se implementato quanto richiesto, controlla la correttezza di quanto fatto e segna il task 
come fatto se e solo se lo sviluppo chiude effettivamente quanto chiesto
- In ogni caso, non modificare nè cancellare file fuori dalla cartella del progetto
Dovrai sempre e solo seguire un task alla volta