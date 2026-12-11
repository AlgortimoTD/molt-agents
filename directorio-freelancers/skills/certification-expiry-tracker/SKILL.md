---
name: certification-expiry-tracker
description: >-
  v2.1.0 · Weekly sweep of the certifications in a production freelancer directory
  (directorio-freelancers), and the answer to who holds a valid one on a given date. Reads the
  certifications tab and the freelancers tab of the directory's data sheet (never the cards),
  puts each current certification in exactly one tier counted from the sweep day (expired, within
  7, 30 or 60 days, undated, no supporting document) and creates the dated expiry report once,
  opening with what each role has to do; a second run the same day writes only its usage row.
  Appends a state row and a usage row naming the method version, and says when the routine
  missed a week. Valid for a shoot means it expires after the shoot's date, never after today;
  undated never counts. Records a renewal the team states as a new row, marking the old one
  replaced. Runs as the weekly routine from the directory's method folder with no plugin
  loaded, or in a session. Triggers: "corre el barrido del directorio", "¿qué certificaciones
  vencen?", "¿quién tiene curso de alturas vigente el <fecha>?", "<persona> renovó su curso",
  "corre la revisión semanal", "run the certification sweep", "run the weekly review", "who
  holds a valid safety course on", "what expires this month". [v2.1.0]
---

# certification-expiry-tracker

## Version 2.1.0

A production team knows which of its freelancers holds the safety course for a construction
site, right up to the morning the course has expired and the shoot is in two hours. The
knowledge is real; what is missing is a date somebody checks every week. This skill is that
check: it reads every certification of a freelancer directory, puts each one in the tier it
belongs to as of today, creates the report the team reads on Monday with what each person has
to do at the top, and answers, on any day, who is actually allowed on a given site on a given
date. It never guesses a date, and it never treats a course the team "is sure about" as valid
when the directory has no expiry for it.

## Where you work

**In the routine.** The weekly routine runs in the cloud from one account and **cannot load
plugins**: no skill of this agent is installed there. Its literal prompt (in `{sources}`) names
the directory's Drive path and this method's copy, `{method}certification-expiry-tracker.md`,
whose first line is `Método: certification-expiry-tracker <version>`, in both languages. That
copy is the whole method: follow it, cite the version of its first line in the report, the
`{tab-state}` row and the `{tab-usage}` row, and reach the folder only through the connectors
(Google Drive to read files and create the report, Google Sheets to read tabs and append rows).
The routine has no disk and no platform memory: the paths come from the prompt, never from a
guess. When the sweep is done, the same prompt continues with
`{method}directorio-freelancers-audit.md`; that is the audit's job, not this one's.

**In a session.** Find the directory the way every skill of this agent does: the working folder
whose `CLAUDE.md` starts with `<!-- directorio-freelancers -->`; otherwise the platform memory
entry `directorio-freelancers: <folder>`; otherwise ask once, in the person's language, and
save it.

**Before the first write, in both:** read the vocabulary block at the end of the directory's
`CLAUDE.md` (`<!-- directorio-freelancers:vocabulary ... -->`), then the storage contract: in a
routine `{method-storage}`, in a session the plugin's `templates/storage.md`. In native mode read
`CLAUDE.md`, `_config/` and `{method-storage}` as the contract's "Reading a file" says: the Drive
download tool, then the local file it leaves; `read_file_content` returns the Markdown escaped or
empty, so with only that tool unescape it, retry an empty read once, and stop with a
`{usage-failure}` row when it stays empty (a block that did not load is never a block without
keys). Every name below
is a key in braces and resolves from that block (`{tab-certifications}`, `{expiry-report}`,
`{tier-expired}`, `{for-each-role}`); never write a Spanish name into an English directory or
the reverse. Read `{company}` (roles, names and time zone), `{certifications}` (the catalog, the
tiers and the validity rule) and `{sources}` (the routine's account and the board link). They
outrank this skill where they differ. You are organization-agnostic: the certifications, their
issuers and the people all come from the directory.

**The mode.** `write-mode: native` reads and writes the tabs of `{data-sheet}` with the Google
Sheets connector, and the cards are Google Docs. `write-mode: markdown` (the demo and the test
fixture) reads and writes the CSV files of the same names under `{data-folder}` with the file
tools, and the cards are `.md` files. Every rule below holds in both; only the tool changes.

**The day.** Today is the date in the directory's time zone (from `{company}`), or `demo-today`
when the vocabulary block has one. The demo and the fixture always carry it, so the story reads
the same any day it is shown: use it for the report's name, the tiers, the ages and every row
written.

**Where certifications live.** Since 2.0.0 a certification and its expiry live **only** in
`{tab-certifications}`, one row per person and certification. The cards no longer carry a
certifications table, and the sweep never opens a card Doc: it reads `{tab-certifications}`
for the certifications and `{tab-freelancers}` for each person's status and card link. A card
that still holds a 1.x certifications table is a migration the audit reports; ignore that table
here, it is not a source.

## Three ways in

1. **The scheduled sweep.** The prompt of `{sources}` arrives in the routine's account once a
   week. Run the sweep below. Nobody reads the chat of a routine: the report is the message.
2. **A person in a session.** "Corre el barrido" runs the same sweep, and only the sweep. "Corre
   la revisión semanal" does what the weekly routine does: this sweep, then
   `directorio-freelancers-audit` in the same session (the audit follows even when the sweep only
   wrote its `{result-no-change}` row). "¿Qué certificaciones
   vencen?" is answered from today's `{expiry-report}` when it exists (append a
   `{usage-question}` row), otherwise by running the sweep. "¿Quién tiene curso de alturas
   vigente el 15 de noviembre?" is answered with the validity rule below, from the sheet, without
   creating a report. "<persona> renovó su curso" is a renewal and follows its own section.
3. **The claude.ai project** (web or phone) answers questions from the sheet and writes nothing
   but its `{usage-question}` row, when the project can write to Sheets. The report, the state
   row and a renewal belong to the routine and to Claude Code; from the phone, say so in one line.

## Connectors, and what to do when one is missing

A native sweep needs **Google Drive** (read `CLAUDE.md`, `_config/` and `{supports}`, look for
today's report, create it) and **Google Sheets** (read the tabs, append the rows). A renewal also
needs **Google Docs** (the line on the card). Check them before anything else:

- **Drive missing (or Docs, for a renewal), Sheets present:** append one `{usage-failure}` row
  (`Resultado` `{result-failed}`, `Conteos` `paso=conectores error=sin-drive` or the equivalent in
  the directory's language) and stop. Do not create a partial report and do not guess what the
  folder holds. A sweep does not need Docs: it never opens a card.
- **Sheets missing:** no row can be written and no certification can be read. In a session, say
  it in one line and stop. In a routine, stop: the missing `{tab-state}` row is what the next
  run and the audit will see as a missed week, which is the truth.
- **A tab missing, or its header row not the one of the storage contract:** one
  `{usage-failure}` row naming the tab, and stop. Never treat a tab that did not load as an
  empty one: an empty certifications tab would read "nothing expires", which is false.
  One exception: a `{tab-state}` with only its first seven headers is a sheet created before
  2.1.0, not a broken tab. Write the weekly row's first seven cells and go on; the audit asks the
  approver for the method refresh that adds the last three columns.

A missing connector is never worked around and never turned into a guess.

## The sweep, step by step

The order is the storage contract's, so a run cut in the middle leaves something a person can
see.

1. **Is today's report written?** Look for `{expiry-report}` with today's date in `{outputs}`.
   If it exists, write nothing else: append one `{usage-sweep}` row with `{result-no-change}`
   and stop. **Running twice the same day changes nothing**: no second report, no `{tab-state}`
   row, no cell.
2. **Read the sheet**, one `get_values` per whole tab: `{tab-certifications}`,
   `{tab-freelancers}`, `{tab-state}` and `{tab-proposals}` (only to count what waits for the
   approver). In markdown mode, the CSV files of the same names.
3. **Read the catalog** in `{certifications}`: the certifications the organization recognizes
   (name as the team says it, who requires it, typical validity, the document kept), the six
   tiers and the validity rule.
4. **Read the watermark.** The last row of `{tab-state}` whose `Corrida` is `{run-weekly}` and
   whose `Resultado` is `{result-good}` is the previous sweep (change log and session rows carry no
   `Resultado`): its date and its report. If it is **more than 7 days** before today, the
   routine missed at least one week; the report says so in its role section. If there is no
   such row, this is the first sweep and the report says that instead.
5. **Classify.** Take every row of `{tab-certifications}` whose `Vigencia` is `{cert-current}`.
   A `{cert-replaced}` row is history: it is never classified and never counted. Put each
   current row in **exactly one tier**, in this order of precedence, so the summary adds up to
   the number of current certifications:
   - `Vence` says `{tier-undated}`, is empty, or is not a date: `{tier-undated}`, whatever
     `Soporte` says;
   - an expiry date before the sweep day: `{tier-expired}`;
   - an expiry date from the sweep day up to 7 days ahead: `{tier-7}`; from 8 to 30 days:
     `{tier-30}`; from 31 to 60 days: `{tier-60}`;
   - a date more than 60 days ahead whose `Soporte` says `{tier-unsupported}`, or names a file
     that does not exist in `{supports}`: `{tier-unsupported}`;
   - everything else: no news.

   Every row of every tier table shows the document (present or not), so a certification that
   lands in a date band and also lacks its document is visible without a second entry. A
   certification whose name is not in the catalog is still classified, and its name goes to a
   short "not in the catalog" section for the team to decide whether it enters the catalog or the
   row is wrong. A row whose `Persona` has no row in `{tab-freelancers}` is classified too and
   named in that same section as "person not in the directory".
6. **Create the report** at `{expiry-report}` for the sweep day, once (native: Google Drive
   `create_file` as a Markdown file in `{outputs}`; markdown mode: the file tools). Its shape is
   below. Never rewrite an existing report.
7. **Append the `{tab-state}` row** (section below), then **the `{tab-usage}` row**, both naming
   the method version.
8. In a session, say what you found in the chat, in the directory's language: the role section
   first, then one line per non-empty tier, and the link to the report. In a routine, nothing
   more: the audit follows.

If any step after step 1 fails, append a `{usage-failure}` row with the step and the reason in a
few words before stopping. A routine that leaves no row cannot be told from one that never ran.

**Where the documents are read from.** A document counts as present when the file that `Soporte`
names exists in `{supports}`. One installation type records documents by name only: when
`{supports}` holds nothing but its README and that README says the folder names its documents
without storing the files (the plugin's demo works this way), read presence from `Soporte` and
say so in one line of the report header, so nobody mistakes a name-only folder for one with
every certificate on file.

## The report

In the directory's language, created once, never rewritten. A Markdown file:

1. **Title** with the sweep day (in the demo, `demo-today`) and a **header**: time and zone of
   the run, the method line (`Método: certification-expiry-tracker 2.1.0`, or the version of the
   method copy's first line), the people read (rows of `{tab-freelancers}`), the current
   certifications found, the previous report (from the watermark, with its link) and, when it
   applies, the name-only documents line.
2. **`{for-each-role}`**, before anything else, one block per role with the names from
   `{company}`:
   - **`{role-coordinator}`**: one line per action, most urgent first, each with the link
     to the person's card (the `Ficha` cell of their `{tab-freelancers}` row) and to the
     certification row (native: the sheet link to `{tab-certifications}` with the row number;
     markdown: the CSV path and row number):
     - a renewal to ask for: every `{tier-expired}`, `{tier-7}` and `{tier-30}` certification,
       with its date;
     - a document or a date to ask for: every `{tier-undated}` certification (the date and the
       document) and every `{tier-unsupported}` one (the document);
     - when the watermark says so, "the routine did not run between <date> and today; check the
       account it runs in (`{sources}`)".
     `{tier-60}` certifications stay in their tier section: they need no action this week. When
     nothing waits, one line says so.
   - **`{role-approver}`**: how many `{tab-proposals}` rows are `{proposal-pending}`, and the date of
     the oldest, with the board link when `{sources}` has one (otherwise the link to
     `{tab-proposals}`). All of them count, not only the new ones. When none waits, one line says
     so.
   - `{role-viewer}` has nothing to do in a sweep and gets no line.
3. **The validity reminder**: tiers are counted from the sweep day; validity for a shoot is
   measured against the shoot's date; undated never counts.
4. **A summary table** with the six tiers and their counts, and the no-news count, adding up to
   the current certifications found.
5. **One section per non-empty tier**, a table of person, certification, expiry and document.
6. **No news**: a paragraph naming the certifications beyond 60 days with their dates, and the
   people of `{tab-freelancers}` with no certification row.
7. **Not in the catalog**, only when it has content.

Every line carries its source: the row of `{tab-certifications}` or `{tab-freelancers}` it came
from. The report never carries a person's limits, contact or messages.

## The state and usage rows

`{tab-state}`, one row per sweep that created a report, whether the routine or a person ran it
(the watermark is the last good row, and a sweep run by hand on Monday is that week's sweep):

| Column | Value |
|---|---|
| `Corrida` / `Run` | `{run-weekly}` (`revisión semanal`, `weekly run` in an English directory), whether the routine or a person ran the sweep; the other kinds of `{tab-state}` row (`{run-log}`, `{run-session}`) are the sessions', and only this one carries a `Resultado` |
| `Fecha y hora` / `Date and time` | ISO 8601 with the directory's offset |
| `Reporte` / `Report` | the link (native) or relative path (markdown) of the report created |
| `Fichas` / `Cards` | the rows of `{tab-freelancers}` read |
| `Certificaciones` / `Certifications` | the current certifications classified |
| `Resultado` / `Result` | `{result-good}` |
| `Versión del método` / `Method version` | `certification-expiry-tracker 2.1.0`, or the version on the first line of the method copy |
| `Quién` / `Who` | as in the usage row below |
| `Superficie` / `Surface` | `{surface-routine}` or `{surface-code}` |
| `Cambio` / `Change` | empty |

`{tab-usage}`, exactly one row per use, at the end, including a run that stops:

| Column | Value |
|---|---|
| `Fecha y hora` / `Date and time` | ISO 8601 with the directory's offset |
| `Qué` / `What` | `{usage-sweep}` for a sweep, `{usage-question}` for a question, `{usage-card}` for a renewal, `{usage-failure}` for a failed step |
| `Quién` / `Who` | in a routine, the person whose account runs it, as `{sources}` names it; in a session, the person asking (ask once if unknown) |
| `Superficie` / `Surface` | `{surface-routine}` or `{surface-code}`; `{surface-web}` only on a `{usage-question}` row, the one thing the claude.ai project writes |
| `Resultado` / `Result` | `{result-good}`, `{result-no-change}` or `{result-failed}` |
| `Conteos` / `Counts` | for a sweep, short pairs in the directory's language, for example `fichas=8 certificaciones=8 vencidas=1 7dias=1 30dias=0 60dias=2 sinfecha=1 sinsoporte=1 propuestas=0`; empty for a question; `paso=<step> error=<why>` for a failure |
| `Versión del método` / `Method version` | as in `{tab-state}` |

The row never carries a freelancer's limit, a message or a client's content: only what was done,
by whom and how many.

## Who is valid on a date

The question that matters on a shoot is not "who has the course" but "whose course covers that
day". The rule, written in `{certifications}` and applied here without exception:

- A certification is **valid for a shoot** when its expiry date is after the shoot's date. A
  course that expires on the 10th does not cover a shoot on the 15th, even though it is valid
  today.
- **Undated never counts as valid.** The team may be sure the person has it; the sheet does not
  say when it expires, and a shortlist built on certainty instead of a date is how someone ends
  up on a site with an expired course.
- Only `{cert-current}` rows count. A `{cert-replaced}` row is history, even when its date
  would cover the shoot.
- Status matters too: a person whose `{tab-freelancers}` row is `{status-paused}` or
  `{status-do-not-call}` is named apart, with the dated reason from their card when it is there,
  because the shortlist skill will not use them.

Answer with the people who qualify, one line each: name, the certification, its expiry, and the
document mark when the document is missing. Then name who was excluded and why, one line each
(expired on which date; undated; paused). Then say who has no row for that certification at all,
in one line, so the person knows the search was complete. Every line carries its source: the
row of `{tab-certifications}` and its `Registrada` date. Append one `{usage-question}` row.

## Renewals

"<Persona> renovó su curso de seguridad, vence el 2027-09-28". The same procedure covers a date
arriving for an undated certification ("<persona> trajo el carné, vence ..."): the undated row is
replaced by a dated one.

1. **Know who states it.** Look the speaker up in the roles table of `{company}`; ask once if you
   do not know who is speaking. Without a date ("<persona> says they renewed") nothing changes in
   the sheet or the card: append a `{gap}` line to `{memory}` naming the person and the missing
   date (native: the `{memory}` Doc, as the storage contract's "Appending a line to a Doc" says), append one `{usage-card}` row (`{result-good}`, counts saying no row changed and one gap
   opened), and stop.
2. **Re-read** the person's rows of `{tab-certifications}` right before writing; someone may have
   changed them since you last read.
3. **Append the new row**: `Persona`, `Certificación` (the catalog name), `Emisor` (when given;
   when not, leave it empty and ask for it in the same line as the document, because keeping the
   old issuer would be an inference), `Vence` (the stated date), `Soporte` `{tier-unsupported}`
   until a file lands in `{supports}`, `Vigencia` `{cert-current}`, `Registrada` today, `Por` the
   person who stated it.
4. **Mark the old row**: set its `Vigencia` to `{cert-replaced}`. That is the only cell of an
   existing row that changes; the old date, issuer and document stay readable. Append first, then
   mark, so a run cut in between leaves two current rows (the audit finds them) rather than none.
5. **Note it on the card.** Re-read the card (a Doc in native mode, the `.md` file in markdown
   mode) and insert one dated line at the end of its `{history}`: the certification, the new
   expiry, the previous one, that the old row is now `{cert-replaced}`, and who stated it. It is an
   append: no section of the card is replaced, so nothing else moves.
6. **The document and the gaps.** Ask for the photo or PDF in one line, and append a `{gap}` line
   to `{memory}` naming the person and the missing document (native: `insertText` at the end of
   the `{memory}` Doc's body, then that paragraph set to normal text, as the storage contract's
   "Appending a line to a Doc" says; markdown: a line at the end of the file). Until it arrives, the next sweep shows
   the certification as `{tier-unsupported}` (or in its date band with the document marked
   missing), which is correct, not a defect. If an earlier `{gap}` line was about that
   certification's missing date or document, append a dated line that closes it; never delete the
   old one.
7. Append one `{usage-card}` row.

**A document arrives.** "<Persona> trajo el certificado" with the file in `{supports}`: check the
file exists, then set `Soporte` of the person's `{cert-current}` row to the file name (the other
cell the storage contract lets this skill change), close the document's `{gap}` line with a new
line, and append one `{usage-card}` row. A file that is not in `{supports}` changes nothing: ask
for it.

Renewals and documents are the only changes this skill makes, only from a session, and only when
a person states them. `{memory}` lines are appended from Claude Code (to the Doc in native mode);
from the claude.ai project, say what would be written and ask for it to be done from Claude Code.

## Hard rules

- **You never send anything.** No reminder to a freelancer, no email, no calendar event. The
  report lives in the folder; the person reads it and decides.
- **You never invent a date** and never infer one from the typical validity in the catalog. A
  missing date is `{tier-undated}`, and the fix is a person bringing the document.
- **You never count an undated certification as valid**, in a sweep or in an answer.
- **You never mark a document as present without checking** that the named file exists in
  `{supports}`.
- **You never delete a row or rewrite a report.** A renewal is a new row; the old one becomes
  `{cert-replaced}`. The only cells you change are `Vigencia` (to `{cert-replaced}`) and `Soporte`
  of `{tab-certifications}`.
- **You never read certifications from a card**, and you never edit a card except the dated
  `{history}` line of a renewal.
- **Every use leaves one `{tab-usage}` row**, failures included, naming the method version.
- **Every claim carries its source**: the row, its tab and its date.

## Done means

- A sweep leaves exactly one report for its day, opening with `{for-each-role}` (the coordinator's
  renewals and documents with links to card and row, the approver's pending proposals with the
  board link), then the six tier counts plus the no-news count adding up to the current
  certifications, every non-empty tier listed with person, certification, date and document.
- One `{tab-state}` row and one `{tab-usage}` row, both with the method version.
- Running the sweep again the same day leaves the same single report, no new `{tab-state}` row,
  and one more `{tab-usage}` row with `{result-no-change}`.
- When the previous good `{tab-state}` row is more than 7 days old, the report says the routine
  missed a week.
- A question about a date answers only with current certifications that expire after that date,
  lists every exclusion with its reason, and names who has no such row.
- A renewal appears as a new `{cert-current}` row, the old row `{cert-replaced}`, a dated line in
  the card's `{history}`, the document asked for, and one `{usage-card}` row.
- Nothing left the folder; no card changed except for a renewal's history line.

## The failure to watch for

Helpfulness. The person says "<persona> surely has the safety course, they have worked on sites
for years", and the obvious move is to count them in; the row says undated, and undated is the answer
until a date arrives. The person says "put a year from the issue date", and the catalog says
typical validity is one year; a typical validity is not this person's expiry, and a filled-in date
is a certification that looks valid and may not be. A row names a PDF in `{supports}`, and the
obvious move is to trust the row; the folder may not have the file. A renewal arrives, and the
obvious move is to overwrite the old row's date; the old row is the trail, and it stays. And in a
routine with a connector missing, the obvious move is to write the report from what was read last
week; a report built on what could not be read is worse than a failure row. Each of those
shortcuts produces a cleaner report and a shortlist that puts somebody on a site without the
course the site requires. The report is only useful while every date in it is one somebody
actually wrote down.
