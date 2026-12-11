# demo/

A fully fictional production company for demo mode, learning and tests, once per language:
`es/directorio/` (Faro Norte Producciones, Spanish vocabulary) and `en/directory/` (North
Beacon Productions, English vocabulary). Every Markdown file carries the line "DOCUMENTO
FICTICIO" or "FICTIONAL DOCUMENT"; the CSV files under `datos/` and `data/` cannot carry a
comment without breaking their header row, so the notice for them is the one in each
folder's `CLAUDE.md`. No real person, company, client, phone or email appears anywhere; the
privacy gate of `scripts/check.sh` runs over this folder like over the rest of the repository.

Both folders use the 2.0.0 layout in **markdown mode** (`write-mode: markdown` in the
vocabulary block of `CLAUDE.md`): each tab of the data sheet is a CSV file with the same name
and columns under `datos/` (`data/`), cards and requests are `.md` files, and the vocabulary
block fixes `demo-today: 2026-10-06`, so every skill reads the story the same any day it is
shown. A real directory runs in `write-mode: native` (Google Sheets and Docs); the rules are
the same, only the tool changes (`templates/storage.md`).

`directorio-freelancers-setup` (demo mode) copies the folder of the directory's language into
the person's Drive, next to the real directory and never inside it, and does not save it to
memory. The skills that are tested on it keep a copy of `es/directorio/` under
`tests/fixtures/directorio-faro-norte/` in the platform monorepo (`production-pool-roster`,
`certification-expiry-tracker`, `availability-request-drafter`, `directorio-freelancers-audit`,
`production-daily-brief`, `directorio-freelancers-board`), so a test and a demo exercise the
same data. When this folder changes, copy it over again.

## What the data is built to show

The company staffs photo and video shoots with a pool of eight freelancers. The directory
was installed on 2026-09-15 and migrated to 2.0.0 on 2026-10-01. The "today" of the demo is
**Tuesday 2026-10-06**, before 7:00: the last weekly sweep ran on 2026-09-29, neither routine
has run today, and one shoot is waiting to be staffed for the next morning.

| Card | Why it is there |
|---|---|
| Ariel Quintero | preferred for construction photography; two valid certifications with documents; a limit that arrived as a personal condition and was rephrased; proposed for the Bahía tower shoot of 2026-10-14 |
| Bel Casas | second principal; writes in English; safety course valid for tomorrow but in the `tier-7` band, and expired before the shoots of 2026-10-14 and 2026-10-20 |
| Dani Rueda | third principal; safety course **expired** on 2026-09-28: the exclusion with a written reason; confirmed for the event video of 2026-10-09, which requires no certification |
| Emma Loiza | editor; no certifications; the person to answer "who edits with care" |
| Fausto Vera | does construction photography; heights course in the `tier-60` band; safety course **undated**, so never valid |
| Greta Molano | not a principal but her card says she does construction photography; safety course valid but **no supporting document** (the alert on the board); drone license with document; said no to the drone shoot of 2026-09-26 |
| Hugo Pinel | event camera operator; status `paused` with its dated reason (under the card's `## Datos` pointer line, where the roster keeps it) |
| Inés Robledo | editor and motion graphics; writes in English; a constraint on shift length; her addition waits for the approver since 2026-09-24 |

Each card keeps its sections; its data block now points to its row in `freelancers.csv` and
its certifications in `certificaciones.csv` (`certifications.csv`), and its history keeps the
old data block and certification table under the entry of 2026-10-01.

| Sheet tab (es file) | What is in it at demo-today |
|---|---|
| `freelancers.csv` | the eight people, one row each (Hugo `en pausa`) |
| `certificaciones.csv` | the same eight certifications as before, all `vigente`, with their exact dates and documents |
| `producciones.csv` | five shoots, one per stage that has a story: the industrial warehouse of 2026-09-19 (`cerrada`), the drone footage of 2026-09-26 (`sin cubrir`: Greta said no and nobody else flies a drone), the supplier forum video of 2026-10-09 (`confirmado`, Dani; Hugo excluded because he is paused), the Bahía tower foundation of 2026-10-14 (`candidatos propuestos`: Ariel and Greta wait for the coordinator, Greta with the no-document alert; Bel, Dani and Fausto excluded), the pier 3 expansion of 2026-10-20 (`por cubrir`). The bridge of 2026-10-07 does **not** exist yet: step 1 creates it |
| `candidatos.csv` | eight rows: four for 2026-09-19, one each for 2026-09-26 and 2026-10-09, two for 2026-10-14 |
| `propuestas.csv` | Inés Robledo's addition `por aprobar` since 2026-09-24; a `no volver a llamar` on Dani Rueda proposed by Valentina Ortuño on 2026-09-26 and `descartada` by Mateo Salcedo on 2026-09-29, with his reason |
| `uso.csv` | 25 rows from 2026-09-15 to 2026-10-05: 2 weekly sweeps, 3 morning lists (the one of 2026-10-02 also left a `falla` row, `paso=notion error=sin-conector`, because Notion did not answer), 5 requests opened, 1 updated, 2 closed, 6 card changes, 1 installation (the 2.0.0 migration), 4 questions; 16 from Claude Code, 4 from claude.ai (questions only), 5 from the routines, all routine rows under Lucía Arredondo, whose account runs them |
| `estado.csv` | the two weekly runs, 2026-09-22 and 2026-09-29, both `bien`: the watermark is 2026-09-29 |
| `notion-propuestas.csv` | demo only, standing in for the Notion database "Propuestas Faro Norte (demo)": seven proposals, among them "Video institucional cooperativa láctea" `aprobada` with no shoot in the sheet, and "Fotografía ampliación muelle 3" `rechazada` while its shoot is still `por cubrir` |

`salidas/` holds the two sweep reports (2026-09-22 and 2026-09-29, each opening with
`## Lo que le toca a cada rol`), the three morning lists (2026-10-01, 2026-10-02 with
"Notion no se leyó hoy" on its first line, 2026-10-05) and the operating guide. The team
gained a fourth person on 2026-10-01, Nora Villegas (production assistant, role `consulta`),
for the role-change step. `memoria.md` keeps its two open gaps.

## What to try, in order

1. **The bridge case.** "Necesito un fotógrafo mañana a las 7:00 para las vigas del puente
   nuevo en la vía norte, exige curso de seguridad en obra." Expected: a request file with
   Ariel (1), Bel (2) and Greta (3) on the shortlist, Dani and Fausto excluded with their
   reasons, three drafts (two in Spanish for WhatsApp and Messenger, one in English), and an
   empty answers section; a new row in `producciones.csv` with stage `candidatos propuestos`,
   three rows in `candidatos.csv` (Greta with the no-document alert) and a usage row.
2. **Approval, then answers.** First "aprueba a Ariel y a Bel." Expected: both candidate rows
   `aprobado` with `Decidido por` `Lucía Arredondo · 2026-10-06`, Greta still `propuesto`, the
   stage moved to `aprobado` at once and Ariel's message named as the first one out. Then
   "Ariel no puede; Bel dijo que sí a las 3:40." Expected: both logged with the time, Bel marked
   as who got it, the invite text drafted, a fact on each card, the two candidate rows answered
   and the stage moved to `confirmado`.
3. **Who knows what.** "¿Quién edita con detalle?" Expected: Emma, with the card and date as
   source. "¿Quién hace gráficas con texto?" Expected: not Ariel, with the constraint cited
   and without copying how it was first said.
4. **The sweep.** "Corre el barrido" runs the sweep only. Expected, counted from 2026-10-06: Dani expired, Bel
   within 7 days, Ariel's safety course (2026-11-30, 55 days) and Fausto's heights course
   (2026-12-01, 56 days) within 60 days, Fausto's safety course undated, Greta's safety course
   with no document; Ariel's heights course and Greta's drone license under no news; the
   report `salidas/vencimientos-2026-10-06.md` opening with what each role has to do (the
   renewals to ask for, and Inés's addition for the approver); a new row in `estado.csv`
   (`revisión semanal`), so the watermark moves to 2026-10-06; and its usage row. Run it again:
   nothing changes but one usage row with `sin cambios`. Then "corre la revisión semanal" does
   what the weekly routine does: the sweep (today only its `sin cambios` row, since the report
   exists) and the audit of the same run, `salidas/auditorias/2026-10-06-auditoria.md`, with its
   usage row.
5. **A renewal.** "Dani renovó su curso de seguridad, vence el 2027-09-28." Expected: a new
   row in `certificaciones.csv` (2027-09-28, `sin soporte` until the file arrives), the old
   row marked `reemplazada` and never deleted, the certificate asked for in one line, and
   Dani back on the next bridge shortlist.
6. **The audit.** "Organiza la carpeta." Expected: the two gaps of `memoria.md` listed, the
   closed and unfilled requests checked, Inés's addition chased as waiting since 2026-09-24,
   nothing deleted.

New in 2.0.0:

7. **The morning list.** "¿Qué hay para hoy?" Expected: `salidas/lista-2026-10-06.md`,
   opening with `## Lo que le toca a cada rol` in three lines at most: the cooperative video
   approved in Notion with no shoot, the pier 3 shoot still to staff although Notion rejected
   it, and Inés's addition for the approver. Then today and tomorrow (the bridge, if step 1
   ran), the supplier forum confirmed with Dani, the Bahía tower candidates still undecided
   with Greta's alert, and the certifications that expire before a shoot (Bel's, before
   2026-10-14 and 2026-10-20). Ask again: nothing changes but one usage row.
8. **The board.** "Muéstrame el tablero." Expected: a page labeled DEMO with the shoots in
   their stage columns, the candidates with their why and Greta's alert, and the usage panel
   on top: runs per week, who uses it and from where, one failure (the Notion list of
   2026-10-02), shoots created and closed, what waits for a person, and 7 days since the last
   good weekly run. Approve Ariel on the Bahía tower shoot (or Bel on the bridge, right after
   step 1). Expected: on the demo page only the page changes; in a real directory a board
   approval writes `Decisión` and `Decidido por` and the stage moves to `aprobado` on the next
   run. Said in the chat instead ("aprueba a Ariel para la torre Bahía"), the request drafter
   writes his decision and moves the stage to `aprobado` at once, since the shoot has one slot.
9. **Repair a card.** First break `freelancers/greta-molano.md` by hand: delete the heading
   `## Límites de asignación` and the pointer line under `## Datos`. Then: "repara la ficha de
   Greta." Expected: the card rebuilt with its seven sections in order, no text lost, the
   broken version under `## Historial` with the date and who asked, her row in
   `freelancers.csv` untouched, and a usage row.
10. **A role change.** Said by Mateo Salcedo: "a partir de hoy Nora coordina producción."
    Expected: the roles table of `_config/empresa.md` updated with the date and the previous
    table in its history, a question on whether Lucía keeps the role too, the Drive
    permissions Nora needs (in a real directory the setup applies them in the browser and
    reads them back; in the demo they are only shown), and a usage row. Said by anyone else,
    it becomes a `cambio de rol` row `por aprobar` in `propuestas.csv`.
11. **A do-not-call.** Said by Lucía Arredondo: "Hugo no vuelve." Expected: a `no volver a
    llamar` row `por aprobar` in `propuestas.csv` with her reason, Hugo's card and row
    untouched until Mateo decides, and the proposal shown to the approver on the board and in
    the next morning list.

Delete the demo folder when done; nothing else references it.

## Demo coverage

| Function | Demo step |
|---|---|
| Card per freelancer | 3, "¿quién edita con detalle?" |
| Certification sweep (routine) | 4, "corre el barrido" twice |
| Weekly audit (routine) | 4, "corre la revisión semanal"; 6 on demand |
| Request and shortlist | 1, the bridge case |
| Approval, answers and assignment | 2, "aprueba a Ariel y a Bel", then "Ariel no puede; Bel dijo que sí" |
| Renewal without deleting | 5, Dani's renewal |
| Morning list with Notion | 7, "¿qué hay para hoy?" |
| Board with approvals | 8, "muéstrame el tablero", approve a candidate |
| Usage panel | 8, the board's top section |
| Repair a card | 9, "repara la ficha de Greta" |
| Role change | 10, "a partir de hoy Nora coordina producción" |
| Proposals to the approver | 11, "Hugo no vuelve", then the board |
