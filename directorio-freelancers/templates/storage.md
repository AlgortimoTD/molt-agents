# Storage: the directory on Google Drive, Sheets and Docs

How a directory stores what changes, and how the two routines run without anyone watching. Every
skill of the directory reads this file before its first write. The skills refer to names by key
(`{tab-usage}`); the directory's `CLAUDE.md` vocabulary block gives each name in its language.

## Why it exists

A routine in the cloud has no disk shared with Drive and cannot load a plugin. Whatever it saves,
Claude writes inside a call to a connector, and whatever method it follows has to be inside the
folder it reads. Claude's Google connectors behave like this (tested in the cloud on 2026-10-16 for
the operating brain, the agent this one learned from):

| Connector | Can | Cannot |
|---|---|---|
| Google Drive | read any file, create a new file, move it, rename it | change the content of a file that already exists |
| Google Sheets | append rows, update cells, read ranges | nothing the directory needs |
| Google Docs | insert, replace and delete text inside an existing Doc, read it | edit a `.md` file |

So, in a real directory (`write-mode: native`):

- everything that changes lives in **one Google Sheet** (`{data-sheet}`) or in a **Google Doc** (a
  card, a request, `{memory}`);
- everything written once stays **Markdown**: `CLAUDE.md`, `_config/`, every report
  (`{expiry-report}`, `{daily-brief}`, `{audit-report}`), each created once with its date in the
  name and never rewritten;
- nothing regenerates a file in place. The 1.x index and JSON watermark are retired.

The demo and the test fixture run in `write-mode: markdown`: each tab is a CSV file with the same
name and columns under `{data-folder}` (`datos/freelancers.csv`), cards and requests are `.md`
files, and the same skills read and write them with the file tools. Every rule below holds in both
modes; only the tool changes.

Before the first edit of a session, check the connectors: a native directory needs **Google Drive,
Google Sheets and Google Docs** in the account that runs; the morning list also reads **Notion**
when `{sources}` names a proposals database. A missing connector is said in one line and written
as a `{usage-failure}` row; it never turns into a guess. A missing Google Sheets connector leaves
no row to write: say it in the chat (a session) or stop (a routine), and never promise a failure
row then.

## What lives where

| Thing | Native | Markdown mode |
|---|---|---|
| the data fields of a person (status, channel, contact, language, specialties in short) | a row of `{tab-freelancers}` | a row of `{data-folder}freelancers.csv` |
| a certification and its expiry | a row of `{tab-certifications}` | `{data-folder}certificaciones.csv` / `certifications.csv` |
| a shoot and its stage | a row of `{tab-productions}` | `{data-folder}producciones.csv` / `productions.csv` |
| a candidate of a shoot and the decision | a row of `{tab-candidates}` | `{data-folder}candidatos.csv` / `candidates.csv` |
| what waits for the approver | a row of `{tab-proposals}` | `{data-folder}propuestas.csv` / `proposals.csv` |
| one use of the directory | a row of `{tab-usage}` | `{data-folder}uso.csv` / `usage.csv` |
| one weekly run (the watermark), one change of the change log, one take or release of the editing session | a row of `{tab-state}` | `{data-folder}estado.csv` / `state.csv` |
| a card (specialties, limits, reliability, shoots, notes, history) | a Google Doc in `{freelancers}` | `{freelancers}<persona>.md` |
| a request (requirements, shortlist, excluded, messages, answers, invite, closure) | a Google Doc in `{requests}` | `{requests}AAAA-MM-DD-<produccion>.md` |
| loose agreements and gaps, one dated line each | the Google Doc `{memory}` at the root, created by the setup from `templates/<lang>/memoria.template.md` | `{memory}` as a `.md` file (`memoria.md` / `memory.md`) |
| reports, morning lists, audits | Markdown, created once | the same |

`name#tab` in the vocabulary block means "the tab `tab` of the Google Sheet `name`". A key whose
thing is a Doc in native mode (`{memory}`, `{request-file}`) names it without an extension; in
markdown mode it is that name with `.md` added when the name has none.

## Reading a file

In native mode a Markdown file (`CLAUDE.md`, `_config/`, `{method}`, a report) is read with the
Google Drive **download** tool (`download_file_content`): it returns the file byte for byte. It may
answer with a local path instead of the text (always in a routine): read that local file next.
Do not read a Markdown file with `read_file_content` when the download tool exists: it returns the
Markdown escaped as plain text (`\#`, `\*\*`, `\<\!--`) and can return empty text in the minutes
right after the file was created. When it is the only reading tool, remove the backslash before
every escaped character (`\#` becomes `#`, `\<\!--` becomes `<!--`) before parsing; when the text
comes back empty, try once more, and if it is still empty append a `{usage-failure}` row naming the
file (`paso=lectura error=archivo-vacio`, in the directory's language) and stop. An empty read is
never an empty file: an empty `CLAUDE.md` has no vocabulary block and an empty `{method}` copy has
no method. Docs (cards, requests, `{memory}`) are read with the Google Docs connector (`read_doc`),
tabs with Sheets `get_values`.

## The data sheet

Created once by `directorio-freelancers-setup`: a Google Sheet at the directory root (Drive
`create_file` with the spreadsheet type), the first tab renamed and the others added (Sheets
`update_spreadsheet`), then the header row of each tab (Sheets `append_values`), then the
spreadsheet's locale and time zone (Sheets `update_spreadsheet`: `es_CO` for a Spanish directory unless the interview says
otherwise, `en_US` for an English one, and the directory's IANA time zone), read back before any
data row. A new sheet is born `en_US` and `Etc/GMT`. The tabs, in this order, with their headers:

| Tab | Spanish headers | English headers |
|---|---|---|
| freelancers | `Nombre \| Estado \| Especialidades \| Canal \| Contacto \| Idioma \| Ficha \| Actualizada \| Por` | `Name \| Status \| Specialties \| Channel \| Contact \| Language \| Card \| Updated \| By` |
| certifications | `Persona \| Certificación \| Emisor \| Vence \| Soporte \| Vigencia \| Registrada \| Por` | `Person \| Certification \| Issuer \| Expires \| Document \| Standing \| Recorded \| By` |
| productions | `Id \| Fecha \| Proyecto \| Rol \| Requisitos \| Modo \| Etapa \| Responsable \| Propuesta (Notion) \| Solicitud \| Actualizada` | `Id \| Date \| Project \| Role \| Requirements \| Mode \| Stage \| Owner \| Proposal (Notion) \| Request \| Updated` |
| candidates | `Producción \| Persona \| Orden \| Por qué \| Alerta \| Decisión \| Respuesta \| Hora \| Decidido por` | `Production \| Person \| Order \| Why \| Alert \| Decision \| Answer \| Time \| Decided by` |
| proposals | `Fecha \| Tipo \| Persona \| Propuesto por \| Razón \| Estado \| Decidido por \| Decisión` | `Date \| Type \| Person \| Proposed by \| Reason \| State \| Decided by \| Decision` |
| usage | `Fecha y hora \| Qué \| Quién \| Superficie \| Resultado \| Conteos \| Versión del método` | `Date and time \| What \| Who \| Surface \| Result \| Counts \| Method version` |
| state | `Corrida \| Fecha y hora \| Reporte \| Fichas \| Certificaciones \| Resultado \| Versión del método \| Quién \| Superficie \| Cambio` | `Run \| Date and time \| Report \| Cards \| Certifications \| Result \| Method version \| Who \| Surface \| Change` |

The tab names are the part after `#` of each `tab-*` key. The skills name a column by its Spanish
header (`Decisión`); in an English directory it is the English header in the same position of the
table above (`Decision`). Readers find a column by its header, never by its position alone.

**Cell values.** Dates are `AAAA-MM-DD` (`YYYY-MM-DD`); date-times are ISO 8601 with the offset of
the directory's time zone, and always come from the clock at the moment of writing ("Reading the
clock", below), never estimated or copied from another row: the board counts runs and days since
the last good run from them. `Vence` is a date or `{tier-undated}`, never a guess. `Soporte` is the
file name inside `{supports}` or `{tier-unsupported}`. `Ficha`, `Solicitud` and `Reporte` hold the
link (native) or the relative path (markdown). `Id` of a production is the request's name without
the folder (`2026-10-07-vigas-puente-norte`). `Corrida` of a `{tab-state}` row is one of three values: `{run-weekly}` (only the sweep writes
it), `{run-log}` or `{run-session}` (any session that changes the directory, "The change log and
the editing session" below); the morning list writes none, its freshness comes from its
`{usage-brief}` rows. `Conteos` is short `clave=valor` pairs separated by
spaces (`fichas=8 certificaciones=11 vencidas=1`). `Versión del método` is the skill and version
that wrote the row (`certification-expiry-tracker 2.0.0`). `Decidido por` is `<nombre> · AAAA-MM-DD`
(`<name> · YYYY-MM-DD`); readers match the name on the part before ` · `, and a decision counts
only when that name holds the role that decides it in `{company}` (coordination for candidates, the
approver for proposals). A discarded proposal carries its reason in `Decisión`.

**Reading the clock.** Take the time from a command, never from memory:

| Where | Command (Bogotá as the example: put the directory's zone) |
|---|---|
| macOS, Linux, a routine in the cloud | `TZ=America/Bogota date +%Y-%m-%dT%H:%M:%S%:z` |
| Windows (Git Bash has no time zone data: the command above prints the UTC time with `+00:00`) | `powershell.exe -NoProfile -Command '[TimeZoneInfo]::ConvertTime([DateTimeOffset]::UtcNow,[TimeZoneInfo]::FindSystemTimeZoneById("SA Pacific Standard Time")).ToString("yyyy-MM-ddTHH:mm:sszzz")'` |

With Node installed, on any system:

```
node -e 'const p=Object.fromEntries(new Intl.DateTimeFormat("en-CA",{timeZone:"America/Bogota",hourCycle:"h23",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit",timeZoneName:"longOffset"}).formatToParts(new Date()).map(x=>[x.type,x.value]));console.log(p.year+"-"+p.month+"-"+p.day+"T"+p.hour+":"+p.minute+":"+p.second+(p.timeZoneName.replace("GMT","")||"+00:00"))'
```

The PowerShell line needs the Windows name of the zone, which `{company}` keeps next to the IANA
zone (`SA Pacific Standard Time` for America/Bogota, `Central Standard Time` for America/Chicago,
`Central Standard Time (Mexico)` for America/Mexico_City, `Romance Standard Time` for
Europe/Madrid). A result with `+00:00` for a zone that is not UTC is wrong: never write it, use the
PowerShell line or the Node command. (Tested on Windows on 2026-12-11: the `TZ` line printed `+00:00`, the
PowerShell and Node lines printed `-05:00` for Bogotá.)

**Rows are never deleted.** A correction is a new row. Only these cells of an existing row may
change, and only by the owner named:

| Tab | Cells that may change | Who changes them |
|---|---|---|
| freelancers | every cell but `Nombre` and `Ficha`; the previous text goes to the card's `{history}` first | `production-pool-roster`, the setup, an approved proposal |
| certifications | `Vigencia` from `{cert-current}` to `{cert-replaced}`, and `Soporte` when the document arrives | `certification-expiry-tracker` |
| productions | `Etapa`, `Responsable`, `Propuesta (Notion)`, `Actualizada` | `availability-request-drafter`, the morning list (only to move a stage the board decided, see below) |
| candidates | `Decisión` and `Decidido por` (the board, or the coordinator in the chat); `Respuesta` and `Hora` | the board page; `availability-request-drafter` |
| proposals | `Estado`, `Decidido por`, `Decisión` | the approver, in the chat or on the board |
| usage, state | none: append only | every skill; `{tab-state}` also every session that changes the directory |

**Reading a tab.** `get_values` drops the empty cells at the end of a row, so rows come back with
different lengths (`["…","propuesto"]` for a nine-column row): pad every row with empty cells to
the length of the header row before reading a column by its header. A date may come back as
written (`2027-03-15`) or as a date Sheets formatted (the connector writes values as if typed, so
Sheets turns an `AAAA-MM-DD` text into a date): always compare dates as `AAAA-MM-DD` text,
converting a formatted date to that form first, never as numbers or in another format.

**One range per call.** `update_values` writes one range per call. A decision on a candidate is two
calls, because `Decisión` and `Decidido por` are not next to each other: `Decisión` first,
`Decidido por` last. A candidate row whose `Decisión` is not `{decision-proposed}` and whose
`Decidido por` is empty is a decision cut in the middle: every reader treats it as not decided
(it counts as no approval and moves nothing). `Respuesta` and `Hora` are adjacent: one call.

## The usage row: every use leaves one

`{tab-usage}` is how the team and Molt see that the directory works. Every skill appends exactly one
row per use, at the end of what it does, including when it fails:

- a question answered in a session (`{usage-question}`), with `Quién` the person asking and
  `Conteos` empty;
- a card created, repaired or changed (`{usage-card}`), a request opened or closed, a sweep, an
  audit, a morning list;
- `{usage-failure}` when a step failed: `Resultado` is `{result-failed}` and `Conteos` says which
  step and why in a few words (`paso=notion error=sin-conector`).

`Superficie` is `{surface-code}` in Claude Code, `{surface-routine}` in a scheduled run and
`{surface-web}` in the claude.ai project. A claude.ai project that cannot write to Sheets leaves no
row: say so in the guide, do not pretend. The row never carries a freelancer's limit, a message or
a client's content: only what was done, by whom and how many.

## The change log and the editing session

The change log and the editing session live in `{tab-state}`, not in local files, because a
session in the cloud starts from a fresh copy of the agent and loses whatever it wrote on its own
disk; the sheet is the one place every session and every routine reads. Three kinds of row share
the tab, told apart by `Corrida`:

| `Corrida` | Written by | Cells it fills |
|---|---|---|
| `{run-weekly}` | the sweep (`certification-expiry-tracker`), by the routine or by hand | `Fecha y hora`, `Reporte`, `Fichas`, `Certificaciones`, `Resultado`, `Versión del método`, `Quién`, `Superficie` |
| `{run-log}` | any session that changed the directory, one row per change | `Fecha y hora`, `Reporte` (the link or path of what changed: a card, a request, a tab, a `_config/` file), `Versión del método`, `Quién`, `Superficie`, `Cambio` |
| `{run-session}` | any session that is about to change the directory, and the same session when it ends | `Fecha y hora`, `Quién`, `Superficie`, `Cambio` (`{session-take} · <equipo>` or `{session-release}`) |

Only `{run-weekly}` rows carry a `Resultado`; `{run-log}` and `{run-session}` rows leave it
empty, so every reader that looks for the last row with `{result-good}` (the watermark, the board,
the audit) finds only weekly runs. `Cambio` says what was done in a few words, never a freelancer's
limit, a message or a client's content (`ficha de Bel Casas: confiabilidad`, `reglas: nuevo tipo de
trabajo`).

**The session, step by step** (a session in Claude Code, on the computer or in the cloud; a
routine never takes it, and a session that only answers questions does not either):

1. Before the first change, read the last 20 rows of `{tab-state}`. The editing session is the last
   `{run-session}` row: it is held when its `Cambio` starts with `{session-take}`, it is someone
   else's, and its `Fecha y hora` is less than 2 hours old.
2. Held: say who holds it, since when and from which computer, and wait until they release it or
   the person says they agreed to go ahead. Never write over a held session in silence.
3. Free: append the take row (`{session-take} · <equipo>`, where `<equipo>` is a short name of
   the computer, or `nube` / `cloud`). Read the tab again: if another take row landed in between,
   the earlier one wins, and the later one appends a release and steps back.
4. After each change, append one `{run-log}` row.
5. At the end, append the `{session-release}` row. A take older than 2 hours with no release is
   stale: before taking over, ask whether that person is still working.

This is coordination, not a lock: two people can still write at the same time, and the rows show it.
In markdown mode (the demo) the same rows go to `{data-folder}estado.csv` / `state.csv`.

**A sheet created before 2.1.0** has seven columns in `{tab-state}`. `directorio-freelancers-setup`
("actualiza el método") adds the last three headers; until then, a session writes no log or session
row and says so once.

## The order of a run

A routine and a session that writes follow the same order, so a run cut in the middle leaves
something a person can see:

1. Read the vocabulary block of `CLAUDE.md`, then this file (from `{method}` in a routine).
2. Decide the day: today in the directory's time zone, or `demo-today` when the block has one.
3. Check whether the output of the day exists (the report file for that date). If it does, write
   nothing else, append a `{usage-*}` row with `{result-no-change}`, and stop: **running twice the
   same day changes nothing**.
4. Read what the run needs from the sheet (whole tabs with `get_values`, one call each).
5. Create the report file once, with the date in its name. Its first section is `{for-each-role}`.
6. Append the `{tab-state}` row (every sweep, by the routine or by hand: it holds the watermark; the morning list writes none) and the `{tab-usage}` row, both naming the method
   version.
7. Say what was done in the chat (a session), or nothing more (a routine: the report is the message).

If a step fails, append the `{usage-failure}` row before stopping. A routine that leaves no row is a
routine nobody can tell from one that never ran.

## Applying what the board decided

The board page and the chat only mark cells. The next run applies the consequences: when every slot
of a shoot has an `{decision-approved}` candidate the drafter (or the morning list) moves its stage to
`{stage-approved}`; an approved `{tab-proposals}` row is applied by `production-pool-roster` (status
change, new card reviewed) or by the setup (role change) in the next session or run, which then
writes `Decisión` with the date it was applied.

## Cards, requests and memory as Docs

A card Doc is named like the person (`<Nombre Apellido>`) and keeps the sections of the card template
in order: `{card-data}` (one line: the person's row in `{tab-freelancers}` and certifications in
`{tab-certifications}`), `{card-specialties}`, `{card-limits}`, `{card-reliability}`, `{card-shoots}`,
`{card-notes}`, `{history}`. A request Doc is named by `{request-file}` and keeps the sections of the
request template.

Changing a section never deletes: re-read the Doc right before writing, insert the old text under
`{history}` with the date, who asked and the section name, then replace the section (Docs connector:
insert, then replace). Appending a fact or a shoot line is an insert at the end of its section and
needs no history.

**Writing into a section without counting positions.** The Docs connector edits by UTF-16
position, and a Doc's structure comes back as a long JSON. Never compute a position by hand from
the text:

1. Read the Doc's structure (`read_doc`) right before writing.
2. Find the section's heading paragraph by its text (the heading the vocabulary block gives,
   without the `#` marks) among the paragraphs with a heading style, and the section's last
   paragraph (the one right before the next heading, or the end of the body).
3. **The section ends with a list item** (a fact, a shoot, an answer, a closure line): add the
   line to that list without positions. Take the full text of that last item and, with
   `replaceAllText`, replace it by the same text, a line break and the new line (`<last item>` by
   `<last item>\n<new line>`, without `- `). The new paragraph is born inside the same list, with
   the same bullet (tested live on 2026-12-11). Use it only when that text appears once in the whole Doc (the replace reports
   how many it changed: more than one means it was not unique; put the old text back the same way
   and use step 5). When the section is the last one of the Doc, `insertText` with
   `endOfSegmentLocation` and the text `\n<new line>` does the same.
4. **The section is empty or ends with plain text**: insert the line at the `startIndex` of the
   next heading paragraph, ending with a line break, then set it to normal text
   (`updateParagraphStyle`, `namedStyleType` `NORMAL_TEXT`): a paragraph inserted before a heading
   inherits the heading's style otherwise. For the last section, `insertText` with
   `endOfSegmentLocation` (a line break first, then the line).
5. **Never insert a list line at the `startIndex` of the next heading**: the new paragraph is born
   outside the list, and turning it back into a list (`createParagraphBullets`) gives it another
   bullet glyph than the lines above (tested live on 2026-12-11: `●` under lines with `-`). When
   step 3 cannot be used, insert `\n<new line>` at the `endIndex` minus 1 of the last item's
   paragraph, read from the structure of step 1: it is the same split as step 3.

Sections that grow (`{request-answers}`, `{request-closure}`, `{card-reliability}`, `{card-shoots}`,
`{history}`, every line of `{memory}`) are **lists of lines, never tables**: a table row needs
`insertTableRow` and one insert per cell at computed positions, and the new row inherits the
header's bold. A table is fine for what is written once at creation (a request's
`{request-requirements}`, `{request-shortlist}` and `{request-excluded}`).

**Appending a line to a Doc** (a `{memory}` line, a `{history}` entry): `insertText` with
`endOfSegmentLocation` and the text `\n` followed by the line. When the line before it is a list
item (every line of `{memory}` is), the new paragraph continues that list, so the inserted text
carries no leading `- ` and needs no style change (tested live on 2026-11-17 and again on
2026-12-11: the line reads back as one more list item of `{memory}`). When the line before it is
plain text, set the new last paragraph to normal text as in step 4. In markdown mode the same
line is appended at the end of the `.md` file, with its `- `.

## The routines

Two routines, both created by the setup with the literal prompts of `{sources}` (never paraphrased,
because a routine follows only what the prompt names) and both writing only inside the folder:

| Routine | When | Account | Follows |
|---|---|---|---|
| Weekly run | once a week, the day and hour in `{sources}` | the coordinator's or a team account | `{method}certification-expiry-tracker.md`, then `{method}directorio-freelancers-audit.md` |
| Morning list | every working day, the hour in `{sources}` | the coordinator's | `{method}production-daily-brief.md` |

`{method}` holds a copy of each SKILL.md the routines follow, plus this file as `{method-storage}`,
written by the setup and refreshed by it whenever a skill's version changes (the audit compares
versions). Each copy starts with the line `Método: <skill> <versión>`, and every report names it.
