# Agenti e skill di Claude Code

Decisioni sul flusso di sviluppo con Claude Code. I task per implementarlo sono in `TODO.md`, paragrafo **Agents**.

## Obiettivo
Scelgo un task di `TODO.md`, scrivo `/verify-task <riga>` e parte un flusso ripetibile: verifica del codice, test e2e, spunta del task, commit.

Vincolo di Claude Code: un subagent non può lanciare altri subagent. La regia sta quindi nella sessione principale, in una skill che lancio io.

## Componenti

| Nome | Tipo | Compito |
|---|---|---|
| `verify-task` | skill (regia) | lancia il flusso completo su una riga di `TODO.md` |
| `check-task` | skill | lancia solo `task-checker`, per sapere a che punto è un task |
| `task-checker` | agente | legge task e codice e dice se il task è implementato (ex agente `verify-task`) |
| `e2e-api` | skill + agente | flusso completo via API |
| `e2e-frontend` | skill + agente | flusso completo nel browser, sito cliente |
| `e2e-backoffice` | skill + agente | controlli nel pannello Filament |
| `e2e-cleanup` | skill | pulizia dei dati di test |
| `committer` | agente | crea il branch del task e fa il commit |

## Avvio
- Si lancia con `/verify-task <numero di riga di TODO.md>`, per esempio `/verify-task 131`.
- Parte senza chiedere conferma, ma si ferma se la riga non è un task aperto (`- [ ]`): un titolo, una riga vuota o un task già spuntato.
- Come prima cosa mostra il testo del task, perché i numeri di riga cambiano quando il file viene modificato.

## Ordine dei passi
1. `task-checker` legge il task e il codice e dice se è implementato. Lavora in sola lettura e non spunta niente.
2. Se il task non è implementato, il flusso si ferma: nessuna e2e.
3. Se è implementato, partono le e2e della combinazione scelta, in sequenza.
4. Se passano tutte, la regia spunta la riga in `TODO.md`.
5. `e2e-cleanup` parte sempre alla fine, sia che il flusso sia passato sia che si sia fermato.
6. `committer` prepara il commit e aspetta la mia conferma.

## Quali e2e lanciare
La regia sceglie la combinazione in base al task:

| Task | E2e |
|---|---|
| solo backend FastAPI | `e2e-api` |
| solo frontend (grafica, layout, nessuna API toccata) | `e2e-frontend` |
| solo Filament | `e2e-backoffice` |
| frontend che usa API nuove o cambiate | `e2e-api` + `e2e-frontend` |
| Filament che tocca dati letti anche dalle API | `e2e-api` + `e2e-backoffice` |
| sito + Filament insieme, oppure caso non chiaro | tutte e tre |

- Le e2e girano sempre in sequenza, nell'ordine `e2e-api`, `e2e-frontend`, `e2e-backoffice`, lanciando solo quelle della combinazione.
- Ogni skill e2e ha il suo agente.
- Se una e2e fallisce, la regia si ferma subito e non lancia le successive.
- Per ora `e2e-backoffice` usa solo un admin di test, `e2e_<timestamp>_admin@test.it`. Ristoratore e rider si aggiungono dopo Ruoli B.

## Report
Gli agenti non si parlano tra loro: ogni report torna alla regia.
- **E2e:** `<nome>: PASSATA | FALLITA`, i passi con ✓/✗ (per esempio `✗ order/place 422`), l'errore con file e riga se c'è, le utenze create e se sono state pulite.
- **`task-checker`:** `IMPLEMENTATO | NON IMPLEMENTATO`, con la motivazione: cosa c'è e cosa manca, con file e righe.

## Quando spuntare e quando fermarsi
- Un task si spunta solo se il codice è implementato **e** tutte le e2e della combinazione sono passate.
- Un errore di ambiente (container spento, Stripe CLI non avviato, connessione rifiutata) non conta come errore del task. Diventa un **warning** "ambiente non pronto": la regia si ferma, non spunta e chiede di verificare il sistema prima di rilanciare.
- Quando il flusso si ferma, codice e `TODO.md` restano come sono. La regia mostra il report dell'agente che si è fermato e a che punto si è arrivati, per esempio "checker ✓, e2e-api ✗ al passo order/place".

## Pulizia dei dati di test
- `e2e-cleanup` parte in automatico alla fine di ogni `/verify-task`, e si può lanciare anche a mano.
- Cancella tutte le utenze di test `e2e_%@test.it` con i loro token e ordini, senza chiedere conferma.
- Usa uno script SQL fisso: conta, cancella nell'ordine ordini → token → utenti, ricontrolla che il conteggio sia a zero e riporta i record tolti.
- Se il DB non risponde, la regia segnala le utenze rimaste da cancellare.
- Le e2e continuano a pulire anche da sole, secondo la sezione "Dati di test" del `CLAUDE.md`.

## Commit
- Lo fa l'agente `committer`, che prima mi mostra file e messaggio e aspetta il mio ok.
- **File:** tutti quelli modificati secondo `git status`, mai con `git add .`. `terraform.md` è sempre escluso, e alla conferma posso escluderne altri.
- **Messaggio:** lo stile attuale, sezione del TODO più descrizione, per esempio "Ruoli B: Policy per ristoranti e piatti".
- **Branch:** uno per ogni task, `task/<riga>-<descrizione-breve>` (per esempio `task/131-rotta-404`), sempre da `main`. Lo crea il `committer` al momento del commit e ci porta le modifiche non salvate: io lavoro su `main` senza fare commit. Se non sono su `main`, si ferma e mi chiede.
- **Se il pre-commit blocca il commit:** il committer si ferma e mi mostra l'errore, senza correggere niente.
- **Il push lo faccio sempre io**, mai l'agente.

## Permessi
Regole `deny` in `.claude/settings.json`, che valgono per tutto Claude Code nel progetto:
- `git push`, `git add .`, `git add -A`, `git reset --hard`, `git checkout -- .`, `git merge`, `rm -rf`
- lettura e modifica dei file `.env`

Le altre operazioni git che modificano il repo le faccio io. Il divieto di commit su `main` non si può scrivere come regola, perché i permessi guardano solo il testo del comando: lo garantisce la regola del `committer`.

## Da verificare
- Un agente può caricare una skill con `disable-model-invocation: true` tramite il campo `skills:` del suo frontmatter? Se non funziona, si toglie `disable-model-invocation` dalle skill e2e, visto che a lanciarle è sempre la regia.

## Idee da approfondire
- **`/start-task <riga>`**: prima del codice, `docs-sync` scrive il contratto del task nelle spec (che approvo io), poi `test-writer` scrive i test pytest che falliscono, poi si implementa finché passano. In `/verify-task`, `task-checker` può lanciare pytest e `docs-sync` controlla che spec e codice siano ancora allineati. Vale soprattutto per i task di backend. Prerequisito: la base dei test (`backend/tests/`).
- **Harness**: un ciclo che sceglie un task "pronto", lo implementa con un agente `implementer`, lancia `/verify-task` e apre una pull request. Ha limiti su numero di task, spesa e tentativi, e si ferma al primo errore o warning. Va costruito dopo il flusso Agents.
