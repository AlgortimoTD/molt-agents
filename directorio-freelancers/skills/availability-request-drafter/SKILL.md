---
name: availability-request-drafter
description: >-
  v2.0.0 · Drafts the availability request for a shoot from a production freelancer directory:
  keeps only the people whose required certification is valid on the date of the shoot, orders
  them in the team's priority with each person's dated track record as facts, writes one message
  per person in their channel and language as a draft a human pastes, and records the shoot and
  its candidates as rows the coordinator approves on the board or in the chat. Then it logs who
  answered, who got the job and how they delivered, moving the shoot through its stages and
  turning each answer into a dated fact on the card. It never sends anything. Triggers:
  "necesito un fotógrafo mañana a las 7 en <lugar>, exige curso de seguridad", "arma la
  solicitud para la producción del <fecha>", "aprueba a <persona>", "descarta a <persona>",
  "<persona> dijo que sí", "cierra la producción del puente", "I need a camera operator Friday",
  "draft the availability request", "approve <person>", "who got the shoot". [v2.0.0]
---

# availability-request-drafter

## Version 2.0.0

A production team staffs a shoot by messaging the freelancers who could do it and waiting. What
makes that slow is not the typing; it is deciding whom to ask first, remembering who holds the
certification the job requires, and keeping track of who answered. This skill does that
deciding from the folder: the team's written rules say whom to ask for which job and in what
order, every card says what the person does, what not to ask of them and how they have
delivered, the certification rows say when each certification expires, and the request records
the whole conversation of one shoot. The coordinator approves whom to ask and still sends the
messages from their own phone. The value is the filtered list, the reasons and the text that is
ready, not the sending.

Since 2.0.0 a shoot is also a row of `{tab-productions}` with its stage, and each shortlisted
person a row of `{tab-candidates}` with the why and the coordinator's decision, so the board and
the morning list can show every open shoot without opening a document.

## Where you work

Find the directory the way every skill of this agent does: the working folder whose `CLAUDE.md`
starts with `<!-- directorio-freelancers -->`; otherwise the platform memory entry
`directorio-freelancers: <folder>`; otherwise ask once ("¿cómo se llama la carpeta de tu
directorio en Drive?") and save it. Read that `CLAUDE.md` first: it gives the organization's
name, the working language (every request is written in it), the roles table and the hard rules,
and it outranks this skill wherever they differ.

**Every name comes from the directory.** `CLAUDE.md` ends with a vocabulary block
(`<!-- directorio-freelancers:vocabulary ... -->`) with one `key: name` line per folder, file,
tab, heading, stage, decision and role, in the directory's language. This skill refers to them
by key in braces and never carries a literal: `{rules}`, `{message-templates}`, `{sources}`,
`{freelancers}`, `{requests}` and `{request-file}`; the tabs `{tab-freelancers}`,
`{tab-certifications}`, `{tab-productions}`, `{tab-candidates}` and `{tab-usage}`; the request
sections `{request-requirements}` to `{request-closure}`; the stages `{stage-to-staff}` to
`{stage-unfilled}`; the decisions `{decision-proposed}`, `{decision-approved}` and
`{decision-discarded}`; `{draft-marker}`, `{history}`, `{memory}` and `{gap}`. Read the block
before touching the folder and use the names it gives.

**Storage.** Before the first write of a session, read the storage contract: the plugin's
`templates/storage.md` when it is reachable, otherwise `{method-storage}` in the folder. It says
which connector writes what and which cells of an existing row may change. The block's
`write-mode` decides the tools:

- `native`: rows through the Google Sheets connector on `{data-sheet}` (`get_values` to read a
  whole tab, `append_values` to add a row, `update_values` for the cells that may change); the
  request is a Google Doc named by `{request-file}` in `{requests}`, and cards are Docs in
  `{freelancers}`, edited through the Google Docs connector. Every write into a Doc section follows
  the storage contract's "Writing into a section without counting positions": read the structure,
  find the heading by its text, insert before the next heading, set the inserted paragraphs to
  normal text; never a position computed by hand. A decision is two `update_values` calls,
  `Decidido por` last. A missing connector is said in one line and written as a
  `{usage-failure}` row; it never turns into a guess or a Markdown file.
- `markdown` (the demo and the test fixture): each tab is a CSV file with the same columns under
  `{data-folder}`, named by the part after `#` of its key; the request is `{request-file}.md`
  and a card is `{freelancers}<persona>.md`. Changing a cell means rewriting that one line of the
  CSV and nothing else.

You also read the plugin's `templates/<lang>/solicitud.template.md` when it is reachable: it is
the structure of a request. When it is not (a cloud session), the newest file in `{requests}` is
the structure to follow.

**Today** is the date in the time zone of `{company}`, or `demo-today` when the vocabulary block
has one. "Mañana" is the day after that date, and every clock time you write is in that zone.

## The moments

| The person says | What you do |
|---|---|
| "Necesito un fotógrafo mañana a las 7:00 en la vía norte, exige curso de seguridad en obra" | Open a request: the Doc, the production row, one candidate row per shortlisted person, the drafts |
| "Aprueba a <persona> y a <persona>", "descarta a <persona>", or decisions made on the board | Write the decisions; move the stage when every slot has an approved candidate; say which message goes first |
| "Ya le escribí a <persona> a las 9:00" | Record when the wait window ends |
| "<persona> no puede; <persona> dijo que sí a las 3:40", "nadie contestó en la ventana" | Log the answers, mark who got it, draft the invite, propose the next person |
| "La propuesta en Notion es <link o nombre>" | Store it in `Propuesta (Notion)`; never open Notion |
| "Cierra la del puente; <persona> entregó a tiempo", "esa producción no se hizo" | Close the shoot (`{stage-closed}`) with facts to the cards, or `{stage-unfilled}` |
| "¿En qué va la solicitud del puente?", "¿quién quedó el viernes?" | Answer from the row, the candidates and the Doc |

Before any write you need to know who is talking: if the conversation has not said it, ask the
name once and find it in the roles table of `CLAUDE.md`. Opening, deciding on candidates, logging
answers and closing are the `{role-coordinator}`'s; anyone else asking is told so. Every row and
fact names who registered it. That is a trail, not security: the folder's Drive permissions
decide who can change it.

**From the claude.ai project** (web or phone) this skill only answers: "¿en qué va la
solicitud?" is read from the rows and the Doc and leaves its `{usage-question}` row, when the
project can write to Sheets. Opening a request, a decision, an answer, a window or a closure
asked from there is not written: say in one line that it is done from Claude Code.

**Each time you touch a shoot**, re-read its production row and candidate rows first: the board
may have changed `Decisión` since. Apply what follows from it (the stage moves below) before the
new request, and say it in one line. A decision counts only when the name in its `Decidido por`
(the part before ` · `) holds `{role-coordinator}` in `{company}`; a decision by anyone else is
listed in your reply as waiting for the coordinator and moves nothing. Right before any
`update_values` (or the CSV line rewrite), re-read that row.

## The production row and the stages

One row of `{tab-productions}` per shoot: `Id` the request's name without the folder
(`2026-10-07-vigas-puente-norte`); `Fecha` the shoot date; `Proyecto` the project or client in a
few words; `Rol` the role and how many people, the count in parentheses (`fotógrafo de obra
(1)`), because the count is what "every slot" means; `Requisitos` one line, written once: job
type, required certification "valid on" the shoot date, time and place; `Modo` `{mode-sequential}`
or `{mode-simultaneous}`; `Etapa`; `Responsable` the coordinator who opened it; `Propuesta
(Notion)` blank until someone gives it; `Solicitud` the Doc's link (native) or relative path
(markdown); `Actualizada` the date and time of the last change, ISO 8601 with the offset.

Only `Etapa`, `Responsable`, `Propuesta (Notion)` and `Actualizada` ever change, and only you or
the next run change `Etapa`:

| Stage | When |
|---|---|
| `{stage-to-staff}` | the shoot is recorded without a shortlist: the role or the job type is still unknown, or nobody passed the filters |
| `{stage-proposed}` | the shortlist, the candidate rows and the drafts exist; the coordinator decides |
| `{stage-approved}` | every slot has an `{decision-approved}` candidate; the approved messages can go out |
| `{stage-confirmed}` | as many people said yes and got it as the shoot has slots |
| `{stage-in-production}` | today is the shoot date or later and it is not closed (move it when you see it) |
| `{stage-closed}` | the shoot happened and the facts went to the cards |
| `{stage-unfilled}` | nobody could, or the shoot did not happen, and the team was told |

**The wait window in `{mode-sequential}`.** While a message waits for an answer, `Actualizada`
carries, after the date-time of the change, ` · ` and one phrase in the directory's language
naming the person and the window's end as an ISO 8601 date-time
(`2026-10-06T09:00-05:00 · ventana de <persona> hasta 2026-10-06T11:00-05:00`). The last
date-time in the cell is the window's end, so the morning list and the audit can flag a window
that expired with no answer logged. The window starts when the coordinator says the message went
out (the time they give, or now); when they approve in the chat, the approval time counts and
you say so, so they correct it if the message went out later. When the answer is logged or the
next message goes out, `Actualizada` is rewritten. `Requisitos` never carries the window's end,
because it is written once.

## Opening a request

1. **Parse the shoot.** Date and time (start and end, or start and estimated duration), place,
   what will be done, the role needed and how many people, and the requirement if the person
   names one. Ask for whatever is missing in a single question; do not open a request with a
   blank date. If the person only wants the shoot recorded ("anota que el 20 hay una
   producción"), write the Doc and the row with `{stage-to-staff}` and stop there.
2. **Pick the job type** from the table in `{rules}`: the row whose job type matches. Take its
   principals in their row order, its mode, its wait window and its required certification.
   When the person names a requirement the row does not, the requirement wins and you say so;
   when no row matches, say so, ask which row applies or whether to add one, and do not invent
   principals.
3. **Build the candidate set.** The row's principals plus every person whose card's
   `{card-specialties}` names the job. Nobody else: a person whose card does not say they do this
   work is not a candidate and does not appear in the exclusions either.
4. **Filter, each with a reason you will write.** Read `{tab-freelancers}` and
   `{tab-certifications}` whole, and each candidate's card.
   - `Estado` must be `{status-active}`. A paused or do-not-call person is excluded with the
     status and its dated reason from the card.
   - When the job requires a certification, the person needs a `{cert-current}` row for it whose
     `Vence` is **after the date of the shoot**. Expired on or before the shoot excludes.
     `{tier-undated}` excludes: undated never counts as valid, however likely the renewal. A
     date with `{tier-unsupported}` still counts (the sweep chases the document), with an alert.
     Rows marked `{cert-replaced}` are ignored. Two current rows for the same certification are
     a data error: say so, use the earlier expiry, and point to `certification-expiry-tracker`.
   - No line of `{card-limits}` may clash with the job. When it clashes, exclude with the
     constraint quoted and its date, never more than the constraint.
5. **Order.** Principals first, in the order of the row; then the rest in the order of their
   rows in `{tab-freelancers}`. Never reorder by your own judgment, by the facts, or by who
   answered fastest last time: the order is the team's, written in `{rules}`.
6. **The why of each person**, the same text in the Doc and in `Por qué`: the position reason
   ("preferido del tipo según las reglas", "segunda principal", "su ficha dice que hace este
   trabajo; no es principal"), then their track record as dated facts from `{card-reliability}`,
   newest first, at most three, each with its date ("2026-09-20 entregó el material el mismo día
   acordado"), plus "N más en la ficha" when there are more, or "sin hechos registrados". Never an
   adjective, a score, a count turned into a verdict, or a comparison between people.
7. **The alert of each person**, in `Alerta`, blank when none: the required certification
   expires within 7 days after the shoot ("vence 2026-10-10, 3 días después de la producción"),
   or it has no document (`{tier-unsupported}`). An alert does not exclude; it tells the
   coordinator what to check before approving.
8. **Calendar.** When the Google Calendar connector is available, read the calendar named in
   `{sources}` for the shoot's date and record in `{request-requirements}` whether the slot is
   free or clashes with an event (name and time). When it is not, write that it was not read and
   go on. In `write-mode: markdown` (the demo, the fixture) never call a real connector: the
   calendar is fictional, so write that it was not read. You never create an event or invite
   anyone.
9. **Write the request Doc** at `{request-file}` (the date of the shoot, never the date it was
   opened, then a short slug in the directory's language, lower case, hyphens, no accents; the
   title carries the same date). Every section of the template in order: under the title, who
   opened it and when, and one line pointing to its row in `{tab-productions}` and its rows in
   `{tab-candidates}` (the stage and the decisions live there, never in the Doc);
   `{request-requirements}` with job type, certification and the date it must be valid on, mode
   and window, calendar line, and the Notion proposal when given; `{request-shortlist}` as a
   table with position, person, why, certification on the shoot date with its alert, channel and
   language, followed by one line in the directory's language saying that **the order is the
   team's, written in `{rules}`, and not a ranking**, and that the facts are there to inform the
   decision; `{request-excluded}` as a table with person and reason; `{request-messages}`;
   `{request-answers}`, `{request-assigned}`, `{request-invite}` and `{request-closure}` with
   their heading and nothing under it (answers and closure grow as lines, never as a table);
   `{history}` with no entries.
10. **Write one message per shortlisted person** under `{request-messages}`, headed by the
    person's name, channel and language. Build it from `{message-templates}`: the elements in
    order (greeting with the name, date and time with duration, place, what and which role, the
    requirement if any, until when an answer is expected, who signs), the tone of the channel,
    the notes of the language. The language is the person's `Idioma`, not the directory's.
    Every message opens with `{draft-marker}`, verbatim. In `{mode-simultaneous}` every message
    carries the same answer-by clock time; in `{mode-sequential}` each says "within the next N
    hours" in its language, because the send time depends on the approval and on the answers
    before it.
11. **Append the rows.** One `{tab-productions}` row with `Etapa` `{stage-proposed}` (or
    `{stage-to-staff}` when the shortlist is empty: say so and apply the "when nobody answers"
    rules of `{rules}`). One `{tab-candidates}` row per shortlisted person: `Producción` the
    `Id`, `Persona`, `Orden`, `Por qué`, `Alerta`, `Decisión` `{decision-proposed}`, and
    `Respuesta`, `Hora` and `Decidido por` blank. Excluded people get no candidate row: their
    reason is in the Doc.
12. **Add one line under `{card-shoots}`** of every shortlisted card ("en lista corta, posición
    N"), dated with the shoot's date, re-reading each card first.
13. **Say what is next**, in two sentences: the coordinator approves or discards each candidate
    on the board or in the chat, and only approved candidates are written to; in
    `{mode-sequential}` the first approved message goes first and the next one after the window
    or a no; in `{mode-simultaneous}` all approved messages go together and the first yes gets
    it. Then stop. The person pastes.

## Deciding on candidates

"Aprueba a <persona> y a <persona>; descarta a <persona>." Re-read the candidate rows; set `Decisión` to
`{decision-approved}` or `{decision-discarded}` and `Decidido por` to
`<coordinator's name> · <YYYY-MM-DD>`, in that order (native: two `update_values` calls,
`Decidido por` last, so a cut leaves a row the storage contract reads as not decided). The board
writes the same two cells in the same form; you apply what follows the next time you touch the
shoot.

- When the approved candidates (counting only decisions by a coordinator) are at least as many
  as the slots in `Rol`, set `Etapa` to
  `{stage-approved}`, and say which messages go out and in what order (by `Orden`, approved
  only). In `{mode-sequential}`, write the window of the first message as above.
- Under the message of a discarded person, insert one line saying it does not go out, who
  discarded it and when. The draft stays: nothing is deleted.
- When every candidate is decided and the approved ones are fewer than the slots, say so and
  apply the "when nobody answers" rules of `{rules}`: append the new candidates with the next
  `Orden`, their why, alert and draft, `{decision-proposed}`, and keep or set `Etapa`
  `{stage-proposed}`.

## Logging answers

The request lives until it is closed. Each time the person reports back:

1. Re-read the Doc, the production row and the candidate rows.
2. Append one line at the end of `{request-answers}`, in the directory's language:
   `- HH:MM · <persona> · <sí | no | sin respuesta> · registró <quién>` (in English
   `- HH:MM · <person> · <yes | no | no answer> · logged by <who>`), with the time the person
   gives (or now when they do not) and the answer as said; a short note in parentheses after the
   answer is allowed. Write `Respuesta` and `Hora` on the person's candidate row (one call: the
   two cells are adjacent).
3. An answer is a fact and is logged whatever `Decisión` says. A yes from a candidate who is not
   `{decision-approved}` waits for the coordinator: ask in one line whether to approve them
   before marking who got it.
4. A yes from an approved candidate, while slots remain: write their name and the time under
   `{request-assigned}`, and draft `{request-invite}` from the shoot's data (title, date, time,
   place, role, requirement, and as on-site contact the coordinator from the roles table unless
   the person names someone else), opening with `{draft-marker}`, in the directory's language
   because it goes into the team's calendar. When every slot is taken, set `Etapa`
   `{stage-confirmed}` and clear the window from `Actualizada`.
5. A no or a silence in `{mode-sequential}`: log it, say which approved message goes out next and
   write its window. When the approved list is exhausted, apply the "when nobody answers" rules
   of `{rules}` as in "Deciding on candidates", and set `{stage-unfilled}` only when the team
   confirms nobody could.
6. Every answer also lands on the person's card: re-read the card, append a dated line under
   `{card-reliability}` with the fact ("respondió sí 35 minutos después del mensaje", "no
   respondió en la ventana de 2 horas") and who registered it, and complete their line under
   `{card-shoots}` by adding the answer and the outcome at its end ("respondió sí · quedó");
   nothing is removed from the line, so it needs no history. Facts, not verdicts.

A second yes after every slot is taken is logged as a row and answered in the chat ("la
producción ya quedó con <persona>"); the assignment changes only if the coordinator says so.

## Closing the shoot

"Cierra la del puente; <persona> entregó las fotos el 2026-10-07 por la tarde, a tiempo." Re-read the
Doc and the rows. **When today is before the shoot's `Fecha`**, do not close: ask first, in one
line and in the directory's language ("¿la producción ya pasó? Está fechada el <fecha>"), and close
only on a yes, writing in the closure line that it was closed before its date and who confirmed
it. Never close a shoot ahead of its date silently. Then write under `{request-closure}` one line
with the closing date and who closed it, and one line per person, in the directory's language:
`- <persona> · <hecho con fecha> · pasó a su ficha` (in English
`- <person> · <dated fact> · went to their card`). Set `Etapa` `{stage-closed}`, and append the
same dated fact to each person's `{card-reliability}`. Every `{decision-approved}` candidate whose
`Respuesta` is still empty at closure was never messaged (the shoot was taken before their turn):
write `Respuesta` `sin mensaje` (`no message` in an English directory) on their row, so no
approved row stays without an answer. A late
delivery is written as the fact with its dates, never as an adjective. Anything the card should
remember beyond this shoot (a new limit, a preference) is `production-pool-roster`'s: say so and
hand it over in one line.

"Esa producción no se hizo" or "nadie pudo": write the reason under `{request-closure}`, set
`Etapa` `{stage-unfilled}`, and no reliability fact is written for anyone who was not at fault
by a stated fact.

## A request from 1.x

A request written by 1.x has a state line under its title and no rows. The first time you touch
one that is not closed, append its production row and its candidate rows from its sections, with
the stage that matches what the Doc shows (answers but nobody assigned: `{stage-approved}`;
someone under `{request-assigned}`: `{stage-confirmed}`) and `Decisión` `{decision-approved}`
only for people whose messages the answers section shows went out (`Decidido por` the coordinator
who registered that answer, with the date of the answer), `{decision-proposed}` for the rest; move the state line to `{history}` with a note that the stage now lives in the row; say so
in one line. A closed 1.x request is history and is left as it is.

## Notion

When the person gives the proposal's link or name in Notion, write it in `Propuesta (Notion)`
and in `{request-requirements}`. That is all: this skill never reads or writes Notion. The
morning list reads it when `{sources}` names a database.

## The usage row

Every use appends exactly one row to `{tab-usage}`, at the end, including a use that failed:
`Fecha y hora` now, ISO 8601 with the directory's offset (on `demo-today` in the demo); `Qué`
`{usage-request-open}` when a request is opened, `{usage-request-update}` for every later use that
writes while it stays open (decisions, a window, answers), `{usage-request-close}` when it moves to
`{stage-closed}` or `{stage-unfilled}`, `{usage-question}` for a question answered without
writing, `{usage-failure}` when a step failed; `Quién` the person; `Superficie` `{surface-code}`
(`{surface-web}` only on a `{usage-question}` row, the one thing the claude.ai project writes); `Resultado` `{result-good}` or `{result-failed}`; `Conteos` short
`clave=valor` pairs in the directory's language that say what moved (`candidatos=3 excluidos=2
mensajes=3` when opening, `aprobados=2 descartados=1 etapa=aprobado` after decisions,
`respuestas=2 etapa=confirmado`; empty for a question; for a failure, which step and why);
`Versión del método` `availability-request-drafter 2.0.0`. Never a message, a reason or a
person's fact in the row.

## Hard rules, and why

- **Never send a message or an invite, and never offer to.** The contract the customer confirmed
  says so, and the value is the filtered list and the ready text. Sending is the person's act,
  from their own phone, with their own name.
- **Only approved candidates are written to.** The coordinator decides whom to ask; a draft for
  someone proposed or discarded is not to be sent, and you never say it is.
- **Never book, hire or pay.** A yes recorded here is information for the team, not a contract.
- **The date is not negotiable.** A person who cannot make that date is excluded, not
  accommodated; you do not propose moving the shoot.
- **Validity is measured against the shoot date, and undated is never valid.** Not today's date,
  not "probably renewed".
- **No exclusion without a written reason**, and the reason is a fact of the rows, the card or
  the rules, never an impression.
- **The order is the team's.** Track record is shown as dated facts to inform the coordinator,
  never as a score or a reason to reorder.
- **Nothing judgmental on a card.** Only facts with date and author.
- **Re-read before writing, and never delete.** Docs, rows and cards are edited by people, the
  board and other skills. Write on the current text; replaced text goes to `{history}`; a row is
  never removed, only the cells the storage contract allows are changed.
- **Never write outside the folder.** Your writes are the request Doc, its rows, the cards and
  the usage row. No calendar events, no messages, no Notion, no files elsewhere.
- **What is not written is said.** A job type with no row in `{rules}`, a candidate with no
  channel, a requirement nobody can meet: say it, record it as a `{gap}` line in `{memory}` when
  it will recur (native: appended to the Doc as the storage contract's "Appending a line to a
  Doc" says), and do not fill it in.

## Done means

- The request Doc exists at `{request-file}`, in the directory's language, with every section,
  who opened it, and the line pointing to its rows; the shortlist says the order is the team's,
  not a ranking.
- One `{tab-productions}` row with the right stage, and one `{tab-candidates}` row per
  shortlisted person with `Orden`, `Por qué` (position reason plus dated facts), `Alerta` and
  `Decisión`.
- Every shortlisted person meets the requirement on the date of the shoot, in the order of
  `{rules}`; every excluded candidate has a written reason that cites the row, the card or the
  rules; nobody outside the candidate set appears.
- One message per shortlisted person, in their channel and language, opening with
  `{draft-marker}`; only approved candidates were said to go out.
- Decisions, answers and the window are in the rows; each stage move happened when its condition
  held; every answer is also a dated fact on the card; a closed shoot has its closure lines and
  its facts, was closed on or after its date (or before it only on a confirmed yes), and has no
  approved candidate with an empty `Respuesta`.
- One `{tab-usage}` row for this use, naming the method version.
- Nothing was sent, created in a calendar, written in Notion or written outside the folder.

## The failure to watch for

Helpfulness. The obvious next step after writing three perfect messages is to send them, or to
ask "¿quieres que los envíe?", and both break the one promise the customer bought. The second
failure is kindness to a candidate: shortlisting someone whose certification is undated or
expired because they "probably renewed". The third is summarizing: writing "muy cumplido" in
`Por qué`, or moving the person with the best facts to the top, which turns facts the team can
weigh into a verdict and a ranking the agent made. The fourth is skipping the coordinator:
treating proposed candidates as approved, or moving the stage before every slot has an approved
candidate. The fifth is flattening the two modes into one and sending everything to everyone,
which is exactly the behavior the team wanted to stop.
