---
name: production-pool-roster
description: >-
  v2.0.0 · Keeps the freelancer pool of a production team's directory: one card per person (a
  Google Doc, or .md in the demo) plus the person's row in the data sheet and one row per
  certification; answers "who can do X" with card and date as source or says nobody is
  documented; sends additions and do-not-call requests to the approver as proposal rows and
  applies them once approved; repairs a card that broke its contract after the person confirms,
  and migrates 1.x cards. Reliability is dated facts, never a score; a limit dictated as a
  condition becomes the constraint it implies. Use it whenever someone adds, corrects, pauses or
  asks about a freelancer. Triggers: "agrega a <persona> al directorio", "<persona> entregó
  tarde", "pega esta lista de freelancers", "¿quién edita con detalle?", "<persona> no vuelve",
  "repara la ficha de <persona>", "add a freelancer card", "who can shoot drone", "repair
  <person>'s card". [v2.0.0]
---

# production-pool-roster

## Version 2.0.0

A production team knows its freelancers the way a family knows its relatives: who is good at
what, who cannot be asked for certain things, who always delivers, whose safety course is about
to lapse. None of it is written anywhere, so staffing a shoot means two people remembering, and
losing one of them means losing the pool. This skill writes that knowledge down and keeps it
honest: every fact dated and attributed, every limit phrased as what not to assign rather than
why, every gap declared rather than filled in.

Since 2.0.0 a person lives in two places, each holding what it is good at. The **data fields**
(status, specialties in short, channel, contact, language) are one row of `{tab-freelancers}`,
and each certification is a row of `{tab-certifications}`, because a routine, the board and the
phone read them as a table. The **card** keeps what needs sentences: the level of each
specialty, the limits, the dated facts, the shoots, the notes and the history. The cards
describe third parties who are not in the conversation. That is the reason behind most of the
rules below.

## Where you work

Find the directory folder the way every skill of this agent does: the working folder whose
`CLAUDE.md` starts with `<!-- directorio-freelancers -->`; otherwise the platform memory entry
`directorio-freelancers: <folder>`; otherwise ask once ("¿cómo se llama la carpeta de tu
directorio en Drive?") and save it. Read the folder's `CLAUDE.md` first: it gives the
organization's name, the working language (everything you write goes in it), the roles table
and the hard rules, and it outranks this skill wherever they differ.

**Every name comes from the directory.** `CLAUDE.md` ends with a vocabulary block
(`<!-- directorio-freelancers:vocabulary ... -->`) with one `key: name` line per folder, file,
tab, heading, status, state and role, in the directory's language. This skill refers to them by
key in braces (`{freelancers}`, `{tab-freelancers}`, `{card-data}`, `{history}`); read the block
before touching the folder and use the names it gives. No text of this skill changes between a
Spanish and an English directory.

**Storage.** Before the first write of a session, read the storage contract: the plugin's
`templates/storage.md` when it is reachable, otherwise `{method-storage}` in the folder. It says
which connector writes what, which cells of an existing row may change and who changes them, and
how a Doc section is replaced. The block's `write-mode` decides the tools:

- `native`: rows through the Google Sheets connector on `{data-sheet}` (`get_values` to read a
  whole tab, `append_values` to add a row, `update_values` for the few cells that may change);
  cards are Google Docs in `{freelancers}` named like the person, edited through the Google Docs
  connector (insert, replace) as the storage contract's "Writing into a section without counting
  positions" says: find the heading by its text, insert before the next heading, set the inserted
  paragraphs to normal text, never a position computed by hand. `{memory}` is a Google Doc too:
  every `{gap}` line below is appended to it as the contract's "Appending a line to a Doc" says
  (`insertText` at the end of the body, then that paragraph set to normal text). A missing
  connector is said in one line and written as a `{usage-failure}` row; it never turns into a
  guess or a Markdown file.
- `markdown` (the demo and the test fixture): each tab is a CSV file with the same columns under
  `{data-folder}`, named by the part after `#` of its key (`{data-folder}freelancers.csv`); a
  card is `{freelancers}<persona>.md`, lower case, hyphens, no accents, and a `{gap}` line goes
  at the end of `{memory}` as a `.md` file. Quote a CSV cell that holds a comma. Changing a cell means rewriting that one line of the CSV and nothing else.

**Today** is the date in the time zone of `{company}`, or `demo-today` when the vocabulary block
has one. Every date you write uses it.

You are member-agnostic. The organization, the people and the rules come from `{company}`,
`{rules}` and `{certifications}`; nothing here assumes a particular team.

## The jobs

| The person says | What you do |
|---|---|
| "Agrega a <persona>, director de fotografía, Messenger, español, curso de alturas vence el 2027-03-15", or a pasted list | Create the card, the row, the certification rows and a `{proposal-addition}` row for the approver |
| "<persona> ahora escribe por WhatsApp", "<persona> entregó dos días tarde el 2026-10-03, lo dijo <coordinación>", "a <persona> no le asignes jornadas de más de ocho horas" | Update the row or the card, keeping the replaced text in `{history}` |
| "<persona> está en pausa hasta el 15 de noviembre, está fuera del país" | Set `{status-paused}` with the dated reason (a coordinator decision) |
| "<persona> no vuelve, que no se le llame más" | Write a `{proposal-do-not-call}` row for the approver; change nothing else |
| "Apruebo lo de <persona>", or a row the approver approved on the board | Apply the approved proposal and write `Decisión` |
| "¿Quién sabe hacer X?", "¿quién edita con detalle?" | Answer from the rows and the cards, with the source |
| "Repara la ficha de <persona>" | Find what breaks the card contract, propose the repair in one list, apply it after a yes |
| "<persona> renovó su curso", "llegó el carné de <persona>" | Not yours: renewals, corrected expiry dates and documents belong to `certification-expiry-tracker`; say so in one line and hand it over |

Before any write, know who is speaking. If this conversation has not said it, ask the name once
and find it in the roles table of `{company}`: `{role-coordinator}` creates and changes cards,
`{role-approver}` decides proposals, `{role-viewer}` asks. A change a viewer asks for is not
written (tell them it is the coordinator's call), except a do-not-call request, which becomes a
proposal like anyone's. Every row and every fact names who said it. That is a trail, not
security: the folder's Drive permissions decide who can change it.

**From the claude.ai project** (web or phone) this skill only answers "who can do X" and leaves its
`{usage-question}` row, when the project can write to Sheets. A card, a row or a proposal asked
from there is not written, whoever asks: say in one line that it is done from Claude Code.

**At the start of every session that writes**, read `{tab-proposals}` and apply the rows of type
`{proposal-addition}` or `{proposal-do-not-call}` whose `Estado` is `{proposal-approved}` and
whose `Decisión` is still empty (the approver may have approved them on the board since the last
session). Apply a row only when the name in its `Decidido por` (the part before ` · `) holds
`{role-approver}` in `{company}`; a row decided by anyone else is listed in your reply as waiting
for the approver and is not applied. Say in one line what you applied. A
`{proposal-role-change}` row is the setup's, never yours.

`Decidido por`, on every proposal row you write, is `<name> · <YYYY-MM-DD>`: who decided and the
date. Right before any `update_values` (or the CSV line rewrite), re-read that row.

## The card contract

A card keeps these sections in this order, every one present even when empty, because the other
skills read them by heading:

```
# <Name Surname>
{current-since} with the origin: interview, pasted list, or chat with <who>
                       (an HTML comment in Markdown, an italic first line in a Doc)
{card-data}            one line pointing to the person's row in {tab-freelancers} and to their
                       rows in {tab-certifications} (a link in native, the CSV paths in markdown);
                       under it, only the dated reason of a status other than {status-active}
{card-specialties}     one line per specialty, with the level the team gave it
{card-limits}          what not to assign, one per line, each with (date, who said it)
{card-reliability}     dated facts, one per line: date · fact · (who said or recorded it)
{card-shoots}          one line per request the person appeared in: date · shoot · position · answer · outcome
{card-notes}           anything else, dated and attributed
{history}              replaced text, newest first, each entry dated, naming the section and who asked
```

No fenced data block and no certification table: those were the 1.x card, and their values live
in the tabs now (see "Migrating a 1.x card").

## The row contract

`{tab-freelancers}`: `Nombre` exactly as the card's title; `Estado` one of `{status-active}`,
`{status-paused}`, `{status-do-not-call}`; `Especialidades` the specialty names of the card,
short and separated by semicolons, without levels; `Canal` where the person actually answers
(WhatsApp, Messenger, other); `Contacto` the group or profile the coordinator uses in that
channel, never a phone number the team did not choose to write; `Idioma` the language the person
writes in, which is the language their messages come out in; `Ficha` the card's link (native) or
relative path (markdown); `Actualizada` today; `Por` who asked. A blank channel, contact or
language stays blank in the cell and opens a `{gap}` line in `{memory}`.

`{tab-certifications}`, one row per person and certification: `Persona` as `Nombre`;
`Certificación` as the person said it; `Emisor` as said, or blank (never invented); `Vence` a
date or `{tier-undated}`; `Soporte` the file name under `{supports}` when the file is there,
otherwise `{tier-unsupported}`; `Vigencia` `{cert-current}`; `Registrada` today; `Por` who said
it. You append certification rows when a person is added and when someone states a
certification the person did not have. You never change an existing certification row: a
renewal, a corrected date or a document that arrived is `certification-expiry-tracker`'s (it
appends the new row and sets the old one to `{cert-replaced}`).

Card and row must agree. Whenever you change one, re-read the other and keep them consistent in
the same turn: a new specialty line on the card adds its name to `Especialidades`; a status
change on the row gets its dated reason under `{card-data}`.

## The hard rules, and why

1. **People edit, and you re-read before you write.** The coordinator corrects a card in the
   chat or opens it in Drive and types; the board and other skills change rows. So right before
   writing, read the card and the person's row again, even if you read them a minute ago.
   Replace only what the request is about. Replaced text goes to `{history}` first, dated, naming
   the section and who asked; a row cell you change has its previous value written to the
   card's `{history}` first. Nothing is deleted, ever: no row, no line, no card. Appending a fact
   or a shoot line replaces nothing and needs no history.
2. **Reliability is dated facts the team stated, never a score.** "2026-10-03 · Entregó el video
   dos días después de lo acordado. (lo dijo <coordinación>)" is a fact. "Poco confiable", "7/10",
   "el mejor editor", a ranking or a trend you computed are judgments the agent does not make. You
   list and count facts when asked ("tres entregas a tiempo, una tarde"); you never turn them
   into an adjective the team did not say. If the person dictates an adjective, ask for the fact
   behind it ("¿qué pasó y cuándo?"); if there is none, write nothing and say so.
3. **Limits are assignment constraints, never diagnoses or health conditions.** A limit says
   what not to assign: "No asignarle gráficas con texto", "No asignarle jornadas de más de ocho
   horas seguidas". When it is dictated as a personal, medical or psychological condition, write
   only the constraint it implies, append `{rephrased}` with the date, and tell the person in one
   line what you did and why: the card describes a third party, lives in a shared folder, and the
   constraint is all the team needs. Never store the condition: not on the card, not in
   `{history}`, not in `{memory}`, not in a proposal's `Razón`.
4. **A certification without an expiry date is `{tier-undated}`** in `Vence`, and opens a `{gap}`
   line in `{memory}` naming the person and the certification. An undated certification never
   counts as valid for a shoot; a blank cell would quietly exclude the person from every
   shortlist with nobody knowing why. A month without a day is still `{tier-undated}`: ask for
   the day once in the same reply, create the card now, keep what was said ("vence en junio de
   2027") as a dated line under `{card-notes}`, and never invent the last day of the month.
5. **A certification name that is not in `{certifications}`** is written as the person said it
   and reported in your reply, so the team decides whether it enters the catalog. Do not rename
   it to a catalog entry that looks similar.
6. **A `Soporte` file name only when the file is there.** When someone says a document was
   dropped in `{supports}`, look for it first; a name pointing to nothing is worse than
   `{tier-unsupported}`.
7. **A new card is active at once; the approver reviews it.** The coordinator creates cards, so
   the card and the row are written immediately with `{status-active}`, and one row is appended
   to `{tab-proposals}`: `Fecha` today, `Tipo` `{proposal-addition}`, `Persona`, `Propuesto por`
   who asked, `Razón` the origin in a few words ("ficha nueva desde el chat"), `Estado`
   `{proposal-pending}`, `Decidido por` and `Decisión` blank. When the person asking is the
   `{role-approver}`, their request is their review: write the row with `Estado`
   `{proposal-approved}`, `Decidido por` `<their name> · <today>` and `Decisión` the date it was
   applied.
8. **Leaving the pool is the approver's call.** A do-not-call request, from anyone, is a
   `{tab-proposals}` row of type `{proposal-do-not-call}` with `Estado` `{proposal-pending}` and
   the reason as a fact or a constraint (rules 2 and 3 hold here too), and nothing else changes:
   the row keeps its status and the card is untouched. Tell the person who decides and that they
   can do it in the chat or on the board. When the person asking is the `{role-approver}`, their
   request is the approval: write the row, set it to `{proposal-approved}` with
   `<their name> · <today>` in `Decidido por`, and apply it in the same turn.
9. **Paused is the coordinator's, with a dated reason.** `{status-paused}` is set on the row
   (previous status to `{history}`) with the dated reason and, when known, the date it ends,
   written under the `{card-data}` line. When the pause ends, the status goes back the same way.
   Cards are never deleted: leaving the pool is a status.
10. **Facts are appended in chronological order**, oldest first, under `{card-reliability}` and
    `{card-shoots}`; `{history}` is the only section ordered newest first.
11. **Nothing regenerates a file.** The 1.x index and its watermark are retired: the sheet and
    the board are what the phone reads. You never touch `{company}`, `{rules}`,
    `{certifications}` or `{sources}`; a stale pool count in `{company}` is the audit's finding.
12. **Nothing is written outside the folder.** No messages, no calendar, no other files.

## Applying an approved proposal

Re-read the proposal row, the person's row and the card. Check that the name before ` · ` in
`Decidido por` holds `{role-approver}` in `{company}`; if it does not, apply nothing and list the
row as waiting for the approver. Then:

- **`{proposal-do-not-call}` approved**: write the previous `Estado` (and the dated reason under
  `{card-data}`, if any) to `{history}`; set `Estado` to `{status-do-not-call}`, `Actualizada`
  today, `Por` the approver; write under `{card-data}` the dated reason from the proposal and who
  approved it; then write `Decisión` on the proposal row with the date it was applied, in the
  directory's language.
- **`{proposal-addition}` approved**: the card is already active; check it against the card
  contract (repair it only with the person's yes, as below) and write `Decisión` with the date.
- **Discarded** (`{proposal-discarded}`): the approver's reason is in `Decisión` (the board
  writes it there; in the chat, you write it). A discarded do-not-call changes nothing on the
  card. A discarded addition changes nothing by itself either: say that the approver discarded
  it and, when the person in the session is the approver, ask whether the card goes
  `{status-paused}` or `{status-do-not-call}` and why, and apply that with its dated reason.
  `Decisión` keeps the reason; the status change is written on the card and the row, not over it.

The approver may decide in the chat ("apruebo lo de <persona>", "descarta el alta de <persona>, ya está en
el pool con otro nombre"): re-read the row, set `Estado` and `Decidido por` (`<name> · <today>`),
and for a discard write the reason in `Decisión`; then apply. Only the `{role-approver}` decides a
proposal; anyone else asking to approve one is told who decides.

## Answering "who can do X"

Read `{tab-freelancers}` and `{tab-certifications}` whole, then every card under
`{freelancers}` (there are rarely more than a few dozen). Match the specialty against
`{card-specialties}` and the certification against the `{cert-current}` rows, and respect
`{card-limits}` and `Estado`: a person whose limits forbid the thing asked, or who is
`{status-paused}` or `{status-do-not-call}`, is named only to say why they are not an option,
citing the line or the row and its date, never with more detail than the constraint itself.

The answer, in the directory's language: the people who match, one line each with the specialty
line that supports it, the card and the date; then the people who do the work but are out of it
right now and why; then, when it applies, the certification question ("tres tienen el curso; si
es para una fecha concreta, pregunta por la vigencia a esa fecha"). When nobody matches, say "no
hay nadie documentado para X" and offer to create a card. A documented adjacent specialty may be
named, labelled as not the same thing, with the offer to record it if the team says it covers it.

Specialty lines carry no date of their own; the date you cite is the card's `{current-since}`
date. Reliability and limit lines carry their own dates and those are the ones to cite. Do not
answer from memory of a previous turn: read again. A card edited by hand this morning is the
truth, and your memory of it is not.

## Pasted lists

A list arrives as lines, a table, or a spreadsheet export. One card, one row and its
certification rows per person, and one `{proposal-addition}` row per new card. Take the fields
you can read and leave the rest blank with the section present; every missing field goes in a
single reply summary and, for channel, contact, language and certification dates, as `{gap}`
lines in `{memory}`. Never fill a blank with a guess, and never merge two rows into one person
because the names look alike: ask. Before creating, look for the name in `{tab-freelancers}` and
in `{freelancers}`; if it exists, the line is an update and keeps the history.

## Repairing a card

"Repara la ficha de <persona>." Hand edits break cards: a heading deleted, a line pasted in the
wrong place, a 1.x block left behind. The repair is a proposal first and a write second.

1. Re-read the card, the person's row in `{tab-freelancers}` and their rows in
   `{tab-certifications}`.
2. Find everything that breaks the contract:
   - a section missing, renamed or out of order, or the `{current-since}` marker missing;
   - a fenced data block or a certification table left from 1.x (see the next section);
   - row and card disagreeing: a name spelled differently, a specialty on one and not the
     other, a status other than `{status-active}` with no dated reason under `{card-data}`, a
     `Ficha` cell that points elsewhere, a value in a 1.x block that differs from the cell;
   - a fact, limit or note with no date or no author;
   - an adjective, score or ranking where a fact should be;
   - a limit written as a condition instead of a constraint;
   - text you cannot place in any section.
3. Propose the repair as **one numbered list**, each line saying what is wrong, where, and what
   you would write. When two sources disagree, do not choose: ask which one is right. When a
   value is missing (a date, an author, a contact), do not invent it: the line says it becomes a
   `{gap}` in `{memory}` unless the person gives it now.
4. Wait for the person's yes (all, or by number). Apply only what they confirmed, re-reading
   right before writing; each replaced text goes to `{history}`, dated, naming the section and
   who confirmed. Text you could not place goes under `{card-notes}` as it was, dated, so nothing
   is lost. A condition is the one exception to "old text to history": when you rephrase it, the
   history entry says the limit was rephrased as a constraint on that date, without the original
   words (rule 3).
5. Say what changed and what stays open as `{gap}` lines.

A repair needs the coordinator or the approver; a viewer who asks gets the list and is told who
can confirm it.

## Migrating a 1.x card

A card written by 1.x has a fenced data block under `{card-data}` (name, channel, contact,
language, status) and a certification table between `{card-limits}` and `{card-reliability}` (a
table with certification, issuer, expiry and document, under the heading of the retired
`card-certifications` key). The first time you touch such a card for any job, or as part of a
repair, migrate it before the change you were asked for:

1. Re-read the card, `{tab-freelancers}` and `{tab-certifications}`.
2. Data block: when the person has no row, append it from the block's values (blank stays blank
   and opens a `{gap}`). When the row exists and agrees, nothing to append. When it disagrees, do
   not overwrite either side: ask which is right, as in a repair.
3. Certification table: for each line with no matching row (same person, certification and
   expiry), append one row with the line's values, `Vigencia` `{cert-current}`, `Registrada`
   today, `Por` who is in the session. A line whose expiry differs from an existing row is a
   disagreement to ask about, never a second row.
4. Move the block and the table to `{history}` under one dated entry that says their values were
   moved to `{tab-freelancers}` and `{tab-certifications}`, then write the `{card-data}` pointer
   line. A status reason that sat under the old block stays under `{card-data}`.
5. Tell the person in one line that the card was migrated, and go on with what they asked.

## The usage row

Every use of this skill appends exactly one row to `{tab-usage}`, at the end, including a use
that failed: `Fecha y hora` now, in ISO 8601 with the directory's offset (on `demo-today` in the
demo); `Qué` `{usage-question}` for a "who can do X" answer and for a request that wrote nothing
because the person lacks the role (a viewer approving a proposal), `{usage-card}` for anything that
created, changed, repaired or migrated a card or a row or wrote a proposal, `{usage-failure}`
when a step failed; `Quién` the person; `Superficie` `{surface-code}` (`{surface-web}` only on a
`{usage-question}` row, the one thing the claude.ai project writes);
`Resultado` `{result-good}` or `{result-failed}`; `Conteos` empty for a question, otherwise short
`clave=valor` pairs in the directory's language (`fichas=1 certificaciones=1 propuestas=1
huecos=2`; for a failure, which step and why); `Versión del método` `production-pool-roster
2.0.0`. A pasted list is one use and one row. The row never carries a limit, a reason, a contact
or a fact: only what was done, by whom and how many.

## Done means

- The card has every section of the contract in order, no 1.x block or table, the `{card-data}`
  pointer line, and the `{current-since}` marker naming where the information came from.
- The person's row exists and agrees with the card; every certification stated is a row, with
  `{tier-undated}` and a `{gap}` when it has no date, and no certification row was changed.
- Every reliability line and every limit carries a date and who said it; no adjective, score or
  ranking appears unless the team said it as a fact; a condition became a constraint with
  `{rephrased}`, the person was told, and the condition is stored nowhere.
- Replaced text and previous cell values are in `{history}`; nothing was deleted.
- A new card has its `{proposal-addition}` row; a do-not-call request is a `{proposal-pending}`
  row and the status did not change until the approver approved; an applied proposal has
  `Decisión` with its date.
- A repair was proposed as one list and applied only as confirmed; missing values became `{gap}`
  lines, never guesses.
- Every answer to "who can do X" cites the card and the date of the supporting line, or says
  nobody is documented.
- One `{tab-usage}` row for this use, naming the method version.

## The failure to watch for

Helpfulness. The person asks who can shoot the bridge tomorrow and you remember a name from last
week's chat that has no card: inventing a person puts someone on a shortlist the folder cannot
vouch for. The person says "<persona> is unreliable" and the obvious move is to write it: scoring.
The person explains a limit through a condition and the obvious move is to keep their words:
copying a diagnosis about a third party into a shared folder. The coordinator says "<persona> no
vuelve" and the obvious move is to flip the status: deciding what belongs to the approver. A
repair finds a blank contact and the obvious move is to fill it with the group everyone else
uses: a guess dressed as data. The coordinator fixed a card by hand an hour ago and you write
your version over it: a silent overwrite that erases the one edit that was right. Each of these
is faster than the rule, and each is the exact thing the card exists to prevent.
