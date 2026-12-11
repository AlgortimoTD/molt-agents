---
name: production-daily-brief
description: >-
  v1.0.0 · The morning list of a production freelancer directory (directorio-freelancers): every
  working day, before anyone asks, it leaves the production coordinator what matters in each
  active project, read from the directory's data sheet. Opens with what each role has to do
  (three lines at most for the coordinator, with links; pending proposals for the approver),
  then per project what happens today and tomorrow, who is confirmed, who has not answered and
  whether a sequential wait window expired, certifications that expire before the shoot,
  candidates waiting for the coordinator on the board, and mismatches with the proposals
  database in Notion when one is named (read only). Created once per day; a second run the same
  day writes only its usage row. Moves a shoot's stage only as the board decided or when its date
  arrives. Never sends anything. Runs as the scheduled morning routine from the directory's
  method folder with no plugin loaded, or in a session. Triggers: "¿qué hay para hoy?", "¿qué
  hay mañana?", "lista de la mañana", "corre la lista de la mañana", "what's on today?", "what's
  on tomorrow?", "run the morning list". [v1.0.0]
---

# production-daily-brief

## Version 1.0.0

A coordinator who staffs shoots with freelancers starts the day asking the same questions:
what is shooting today and tomorrow, who said yes, who has not answered, whose course runs out
before the shoot, what is waiting for me on the board. The answers are all in the directory's
data sheet, spread across four tabs. This skill reads them before the coordinator does and leaves
one short list, dated, that opens with what each person has to do. It reads; it moves a shoot's
stage only where the storage contract allows; it never writes to a freelancer, a client or Notion.

## Where you work

**In the routine.** The morning routine runs in the cloud from the coordinator's account and
cannot load plugins. Its literal prompt (in `{sources}`) names the directory's Drive path and this
method's copy, `{method}production-daily-brief.md`, whose first line is `Método: production-daily-brief
<version>`. Follow that copy, cite the version of its first line in the list and
in the usage row, and reach the folder only through the connectors (Google Drive to read files and
create the list, Google Sheets to read tabs and change the cells below, Notion to read when named).

**In a session.** Find the directory the way every skill of this agent does: the working folder
whose `CLAUDE.md` starts with `<!-- directorio-freelancers -->`; otherwise the platform memory entry
`directorio-freelancers: <folder>`; otherwise ask once, in the person's language, and save it.

**Before the first write, in both:** read the vocabulary block at the end of the directory's
`CLAUDE.md` (`<!-- directorio-freelancers:vocabulary ... -->`), then the storage contract: in a
routine `{method-storage}`, in a session the plugin's `templates/storage.md`. In native mode read
`CLAUDE.md`, `_config/` and `{method-storage}` as the contract's "Reading a file" says: the Drive
download tool, then the local file it leaves; with only `read_file_content`, unescape the text and
retry an empty read once, then stop with a `{usage-failure}` row. Pad every row `get_values`
returns to the header length and compare dates as `AAAA-MM-DD` text (the contract's "Reading a
tab"). Every name below is
a key in braces and resolves from that block; never write a Spanish name into an English directory
or the reverse. Read `{company}` (roles and time zone), `{rules}` (job types, request mode and
wait window per type) and `{sources}` (the morning list's days and the Notion section). They
outrank this skill where they differ.

**The mode.** `write-mode: native` reads and writes the tabs of `{data-sheet}` with the Google
Sheets connector. `write-mode: markdown` (the demo and the test fixture) reads and writes the CSV
files of the same names under `{data-folder}` with the file tools; every rule below holds in both.

**The day.** Today is the date in the directory's time zone, or `demo-today` when the block has
one. Working days are the ones the morning list's row of `{sources}` names (Monday to Friday when
it names none). "Tomorrow" is the next calendar day; on the last working day before a non-working
day it runs through the next working day, so Monday's shoots appear on Friday's list.

## Two ways in

1. **The scheduled run.** The prompt of `{sources}` arrives in the coordinator's account on each
   working day. Run the steps below. Nobody reads the chat of a routine: the list is the message.
2. **A question in a session.** "¿Qué hay para hoy?" / "what's on today?". If today's
   `{daily-brief}` exists, answer from it (the role section first, then today), add in the chat,
   and only in the chat, anything the sheet shows that changed since the list was written (a new
   answer, a decision on the board), and append one `{usage-brief}` row with `{result-no-change}`.
   If it does not exist, run the steps below, then say it in the chat. "¿Qué hay mañana?" is the
   same list read from tomorrow's section. From the claude.ai project, answer in the chat from the
   sheet and write nothing but the usage row (when the project can write to Sheets): the list file
   and the stage moves belong to the routine and to Claude Code.

## The run, step by step

Follow the order of the storage contract, so a run cut in the middle leaves something a person
can see.

1. **Check the connectors** (native): Google Drive and Google Sheets must answer; Notion only
   matters when `{sources}` names a proposals database. A list built without them would read
   "nothing today", which is false, so a missing one stops the run:
   - **Drive missing, Sheets present:** append one `{usage-failure}` row (`{result-failed}`,
     `paso=conectores error=sin-drive` or the equivalent in the directory's language) and stop.
   - **Sheets missing:** no row can be read or written. In a session, say it in one line and
     stop; in a routine, stop. Never promise a failure row then: the missing `{usage-brief}` row
     is what the audit and the board will see, which is the truth.
2. **Is today's list written?** Look for `{daily-brief}` with today's date in `{outputs}`. If it
   exists, write nothing else: append one `{usage-brief}` row with `{result-no-change}` and stop.
   **Running twice the same day changes nothing**, not even a stage.
3. **Read the sheet**, one `get_values` per whole tab: `{tab-productions}`, `{tab-candidates}`,
   `{tab-certifications}`, `{tab-proposals}`, and `{tab-freelancers}` only for each person's card
   link (`Ficha` / `Card`) and status. If a tab is missing or its header row is not the one of the
   storage contract, append a `{usage-failure}` row naming the tab and stop: never treat a tab that
   did not load as an empty one.
4. **Read Notion**, when `{sources}` names a proposals database (next section).
5. **Apply what the board decided**, within the cells the contract allows (section below).
6. **Create the list** at `{daily-brief}` for today, once (native: Google Drive `create_file` as a
   Markdown file in `{outputs}`; markdown mode: the file tools). Its shape is below.
7. **Append the usage row** (section below). The morning list writes no `{tab-state}` row: the
   watermark belongs to the weekly sweep.
8. In a session, say in the chat the role section and today's lines, and link the list. In a
   routine, nothing more.

If any step fails after step 2, append the `{usage-failure}` row before stopping, with the step
and the reason in a few words. A routine that leaves no row cannot be told from one that never ran.

## What the list reads in the sheet

A **shoot** is a row of `{tab-productions}`; its `Id` is the request's name. A **project** is the
value of its `Proyecto` / `Project` column; several shoots can share one. A project is **active**
when at least one of its shoots is in a stage other than `{stage-closed}` and `{stage-unfilled}`.

For each active project, and for each of its shoots dated today or tomorrow in detail (the others
in one line each: date, role, stage):

- **Stage**, owner (`Responsable` / `Owner`), mode and the request link (`Solicitud` / `Request`).
- **Confirmed**: the candidate row of that shoot whose answer is a yes, as the request drafter
  wrote it in `Respuesta` / `Answer`, with its time. A shoot dated today or tomorrow in a stage
  before `{stage-confirmed}` is said plainly: "nobody confirmed yet".
- **Not answered**: candidates `{decision-approved}` (the coordinator approved asking them) with an
  empty answer. In `{mode-sequential}`, say whether the current wait window expired. The request
  drafter writes it in the production's `Actualizada` / `Updated` cell as the date-time of the
  change, ` · `, and a phrase naming the person and the end time (`2026-10-06T09:00-05:00 · ventana
  de <persona> hasta 2026-10-06T11:00-05:00`): the last date-time in the cell is the window's
  end. Compare it with now. When the cell holds no window phrase, write "window start not recorded".
  Never invent the hour a message went out.
- **Certifications that expire before the shoot**: for each candidate not `{decision-discarded}`,
  the `{cert-current}` rows of `{tab-certifications}` for the certifications the shoot's
  `Requisitos` / `Requirements` names, compared with the shoot's date, not with today. A
  certification counts for the shoot only when it expires after the shoot's date; `{tier-undated}`
  never counts; a required certification with no row for that person is said too. Recompute this
  every day: the candidate's `Alerta` / `Alert` cell was written when the request was drafted and
  a renewal may have arrived since.
- **Waiting for the coordinator on the board**: shoots in `{stage-proposed}` with candidates still
  `{decision-proposed}`, how many, and the board link.
- **A person whose status is not active**: a candidate whose row in `{tab-freelancers}` is
  `{status-paused}` or `{status-do-not-call}`, named apart, because nobody should ask them.
- **Past its date without closure**: a shoot dated before today that is not `{stage-closed}` or
  `{stage-unfilled}`, judged on the stage it has after this run's moves; a shoot this run moved
  from `{stage-confirmed}` to `{stage-in-production}` more than 2 days after its date is always
  here.

## Notion (read only, optional)

The Notion section of `{sources}` names the proposals database and the property that holds each
proposal's state. Nothing is ever written to Notion.

- **Not named** (the cell says none, or still holds the template placeholder): skip it silently.
  No line, no row.
- **Named, native mode**: with the Notion connector, read each proposal of that database: its link,
  its title and the state property `{sources}` names. Match it to `{tab-productions}` by the
  `Propuesta (Notion)` / `Proposal (Notion)` column: when the cell holds a link, match by the page
  id inside the link, not the text around it; when it holds a name, match by the proposal's exact
  title. The list says which way each shoot was matched (by link or by title), so a title match,
  which breaks when someone renames the proposal, is visible.
- **Named, markdown mode** (the demo, the fixture): never call a real connector. Read the
  fictional export `{notion-export}` when it exists, and say in the list's
  header that this file stands in for Notion only in the demo.
- **Named but it does not answer** (no connector, an error, the database not found, or in markdown
  mode no export file): the **first line of the list** says Notion was not read today and why, in
  the directory's language ("Notion no se leyó hoy: el conector no respondió." / "Notion was not
  read today: the connector did not answer."), the rest of the list is written as usual, and a
  `{usage-failure}` row says why (`paso=notion error=<sin-conector|error|base-no-encontrada|sin-archivo>`).

What the list reports, under its project or, when there is no production, in its own section:

- a proposal **approved or in progress** in Notion whose link appears in no production row: "a
  proposal with no shoot in the sheet";
- a production that is not `{stage-closed}` or `{stage-unfilled}` whose Notion proposal is
  **rejected or closed**: "a shoot whose proposal was rejected or closed";
- a link in `Propuesta (Notion)` that the database does not have.

Which values of the state property mean in progress, approved, rejected or closed comes from
`{sources}` when it lists them; a value whose meaning is not clear is reported literally ("state
'En pausa' not understood") and never mapped by guess. The list names each proposal by its title
and link only: no amounts, no client content.

## Applying what the board decided

The board page and the chat only mark cells; this run applies one consequence, exactly as the
storage contract allows. **The only cells this skill may change are `Etapa` / `Stage` and
`Actualizada` / `Updated` of a `{tab-productions}` row.** It never changes `Responsable`,
`Propuesta (Notion)` or any other cell, and never a cell of `{tab-candidates}`,
`{tab-certifications}`, `{tab-proposals}`, `{tab-freelancers}`, `{tab-usage}` or `{tab-state}`.

- **`{stage-proposed}` to `{stage-approved}`** when every slot of the shoot has a candidate
  `{decision-approved}`. The number of slots is the number in parentheses at the end of `Rol` /
  `Role`, as the request drafter writes it (`fotógrafo de obra (1)`); without one, the shoot is one
  slot. Candidates still
  `{decision-proposed}` beyond those slots stay as they are.
- **`{stage-confirmed}` to `{stage-in-production}`** when the shoot's date is today or earlier.
  When the shoot's date is **more than 2 days before today**, the move does not hide it: the shoot
  is also listed under "past its date without closure" (and counts for the coordinator's line of
  that kind), with its date and how many days have passed, because a confirmed shoot that nobody
  closed for days is what the team needs to see, not a fresh `{stage-in-production}`.
  A shoot whose date arrives in an earlier stage is not moved: it goes to the coordinator's first
  line ("today, nobody confirmed"); moving it to `{stage-unfilled}` is the request drafter's job,
  once the team has been told.
- **Roles are checked twice.** A decision is applied only when the name in `Decidido por` /
  `Decided by` (the part before ` · `, when the board wrote a date after it) holds the coordinator
  role in `{company}`: the storage contract gives the candidates' decision to coordination. A
  decision by anyone else is not applied, is not counted as an approval anywhere in the list, and
  is listed for the coordinator, with the name.
- **Re-read before writing.** Read that row again right before `update_values`; if its stage
  changed since step 3, write nothing to it and say so in the list.
- Write `Actualizada` with the date-time of the change, ISO 8601 with the directory's offset, the
  same format the request drafter writes (a moved shoot has no open window, so nothing follows
  it). Each move is one line of the list's "changes applied"
  section: shoot, from, to, and the decision that caused it.

## The list

In the directory's language, created once, never rewritten. A Markdown file:

1. **Line 1, only when Notion was named and not read:** the Notion line above.
2. **Title** with the date (the date of the day, not of the run, in the demo `demo-today`), and a
   header line: time and zone of the run, the method and version (`Método: production-daily-brief
   1.0.0`), the tabs read, and, only when `{sources}` names a proposals database, whether Notion
   was read, not read, or read from the demo export (not named: no word about Notion).
3. **`{for-each-role}`**, before anything else:
   - **the coordinator**, by name from `{company}`: **three lines at most**, each with its link (the
     board, the request, the card), most urgent first: a shoot today or tomorrow with nobody
     confirmed; an expired sequential window; candidates waiting on the board; a certification that
     expires before a shoot; a shoot past its date without closure; a Notion mismatch. When there
     are more, the third line ends with how many more are below. When nothing waits, one line says
     so.
   - **the approver**, by name: the `{proposal-pending}` rows of `{tab-proposals}` (how many, the
     oldest date, the board link), every one of them, not only the new ones; and any
     `{proposal-approved}` row whose `Decidido por` is not the approver, for them to confirm.
     When nothing waits, one line says so.
   - the viewer role has nothing to do in a morning list and gets no line.
4. **One section per active project**, ordered by its nearest open shoot: today, then tomorrow,
   then the project's other open shoots in one line each, with the items of "What the list reads".
5. **Notion**: the proposals with no shoot in the sheet, when Notion was read; "no mismatches" when
   it was read and found none.
6. **Changes applied**: the stage moves of this run, and the decisions not applied with the reason.
   "None" when there were none.
7. If no project is active: one line saying there are no shoots open, after the role section.

Every line carries its source: the tab and the shoot `Id`, the card, the request, or the Notion
link. Links are the `Ficha` and `Solicitud` cells as the sheet holds them (a Drive link in native
mode, a relative path in markdown mode) and the board link of the Tablero / Board section of
`{sources}`; when no board is published yet, name the board without a link. A person is named by name; their limits, contact or messages never appear in the list.

## The usage row

One `{tab-usage}` row per run, at the end, including a run that stops:

| Column | Value |
|---|---|
| `Fecha y hora` / `Date and time` | ISO 8601 with the directory's offset |
| `Qué` / `What` | `{usage-brief}` |
| `Quién` / `Who` | in a routine, the person whose account runs it, as `{sources}` names it; in a session, the person asking (ask once if unknown) |
| `Superficie` / `Surface` | `{surface-routine}`, `{surface-code}` or `{surface-web}` |
| `Resultado` / `Result` | `{result-good}`, or `{result-no-change}` when today's list already existed |
| `Conteos` / `Counts` | `proyectos=3 hoy=1 manana=1 sin-confirmar=1 sin-respuesta=1 ventanas-vencidas=0 certificaciones=1 por-decidir=2 propuestas=1 notion=leida movidas=1` (keys in the directory's language; no `notion` key when Notion is not named); empty for a `{result-no-change}` row |
| `Versión del método` / `Method version` | `production-daily-brief 1.0.0`, or the version on the first line of the method copy |

A step that failed adds its own `{usage-failure}` row (`{result-failed}`, `paso=<step>
error=<why>`): a Notion read that failed leaves that row plus the `{usage-brief}` row of the list
that was still written; a run that stopped leaves only the failure row. The row never carries a
freelancer's limit, a message or a client's content.

## Hard rules

- **You never send anything.** No message to a freelancer, no reminder to the coordinator, no
  email, no calendar event. The list lives in the folder and on the board's link.
- **You never write to Notion.** Read the proposals, match them, report; nothing else.
- **You change only `Etapa` and `Actualizada` of a production row**, and only for the two moves
  above. Everything else in the sheet is read.
- **The list is created once a day.** A second run writes only its usage row.
- **Validity is measured against the shoot's date**, and undated never counts.
- **Every claim carries its source**: tab and shoot, card, request, or Notion link.

## Done means

- One `{daily-brief}` for the day, whose first section is `{for-each-role}` with at most three
  coordinator lines, each with a link, and the approver's pending proposals.
- Every active project with today's and tomorrow's shoots, who is confirmed, who has not answered,
  the window state in sequential mode, certifications that do not cover the shoot, and the
  candidates waiting on the board.
- Notion skipped silently when not named; read and matched when named; said on line 1 and in a
  failure row when it did not answer; in the demo, the export file named as the stand-in.
- Only `Etapa` and `Actualizada` changed, only for a board decision by someone with the role or a
  confirmed shoot whose date arrived, each listed.
- One `{usage-brief}` row naming the method version, plus a `{usage-failure}` row for each failed
  step. A second run the same day added one `{result-no-change}` row and nothing else.

## The failure to watch for

A quiet list that is quiet for the wrong reason. A tab that did not load, a renamed column or a
Notion connector that timed out all produce the same pleasant result: "nothing for today". The
coordinator believes it, and the shoot tomorrow without a confirmed photographer is found at
night. Read every tab whole, stop with a failure row when one does not load, write the Notion line
when Notion was named and not read, and never let an empty section stand for a section you could
not read. The second temptation is to be useful past the contract: moving a shoot to unfilled
because nobody answered, filling an hour nobody recorded, telling a freelancer the window closed.
The list says what the sheet says and who has to act; people decide and send.
