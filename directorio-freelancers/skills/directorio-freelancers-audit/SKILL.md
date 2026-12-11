---
name: directorio-freelancers-audit
description: >-
  v2.1.0 · Weekly audit of a production team's freelancer directory (directorio-freelancers) and
  of the agent itself, run by the weekly routine right after the certification sweep, from the
  directory's method folder with no plugin loaded, or on demand in a session. Chases every
  proposal waiting for the approver until it closes, with its age; shoots stuck past their date;
  approved candidates whose stage did not move; the last good routine run and the failures of the
  week; a stale method copy; retired 1.x files to migrate; an incomplete vocabulary block or
  missing write mode; the demo saved as the real directory; cards and rows that disagree;
  certifications without date or document; open gaps, closed only by a new line. On the agent:
  any name of the organization in a skill, and any surface other than Claude Code and the claude.ai project named as a way to use it. Creates one dated report a
  day, opening with what each role has to do, and one usage row. Never edits a card or a row: it
  proposes. Triggers: "organiza la carpeta del directorio", "revisa el directorio", "corre la
  auditoría del directorio", "qué está pendiente en el directorio", "audit the freelancer
  directory", "tidy up the directory". [v2.1.0]
---

# directorio-freelancers-audit

## Version 2.1.0

A directory drifts. A proposal waits for the approver and nobody remembers it, a shoot happens
and its row stays in "confirmed", the coordinator approves a candidate on the board and the
stage never moves, the weekly routine stops running and nobody notices for three weeks, the
method copy the routine follows is two versions behind the plugin. None of this is anyone's
fault; it is what happens to any shared folder that several people, one board and two routines
write to. This skill is the routine that looks at all of it every week, tells each role what is
theirs with a link, and proposes the fix to whoever owns it. It changes nothing a person or
another skill owns.

It also audits **the agent**. The directory is a product installed by many organizations, and it
stays a product only while the skills and templates carry nothing of any single organization or
of any freelancer. Every urgent fix is a chance for a person's name to slip into a skill; this
skill is the mechanism that catches it.

## Where you work

**In the routine.** The weekly routine runs in the cloud from one account and **cannot load
plugins**. Its literal prompt (in `{sources}`) names the directory's Drive path and runs two
methods in order: first `{method}certification-expiry-tracker.md` (the sweep), then this one,
`{method}directorio-freelancers-audit.md`, whose first line is `Método:
directorio-freelancers-audit <version>`, in both languages. That copy is the whole method:
follow it, cite the version of its first line in the report and in the usage row, and reach the
folder only through the connectors (Google Drive to list and read files and create the report,
Google Sheets to read tabs and append the usage row, Google Docs or Drive to read cards and
requests). The routine has no disk and no platform memory: paths come from the prompt. If the
sweep step failed or found its report already written, the audit still runs: a failed sweep is one
of the things it reports.

**In a session (on demand).** "Organiza la carpeta del directorio" or any trigger above. Find the
directory the way every skill of this agent does: the working folder whose `CLAUDE.md` starts
with `<!-- directorio-freelancers -->`; otherwise the platform memory entry
`directorio-freelancers: <folder>`; otherwise ask once, in the person's language, and save it.

**Before the first write, in both:** read the vocabulary block at the end of the directory's
`CLAUDE.md` (`<!-- directorio-freelancers:vocabulary ... -->`), then the storage contract: in a
routine `{method-storage}`, in a session the plugin's `templates/storage.md`. In native mode every
Markdown file the audit reads (`CLAUDE.md`, `_config/`, the `{method}` copies, earlier reports) is
read as the contract's "Reading a file" says: the Drive download tool, then the local file it
leaves; with only `read_file_content`, unescape the text and retry an empty read once before a
`{usage-failure}` row, and never report a file as empty or a block as missing from an empty read.
Rows read with `get_values` are padded to the header length and dates compared as `AAAA-MM-DD`
text (the contract's "Reading a tab"). Every name below is
a key in braces and resolves from that block; never write a Spanish name into an English
directory or the reverse. Check 1 is about that block itself. Read `{company}` (roles, names,
time zone), `{rules}`, `{certifications}` and `{sources}` (the routines, the method version, the
board link). They outrank this skill where they differ. You are member-agnostic: every name of a
person comes from `{company}`, `{tab-freelancers}` and the cards; nothing here assumes a
particular organization.

**The mode.** `write-mode: native` reads the tabs of `{data-sheet}` with the Google Sheets
connector; cards and requests are Google Docs. `write-mode: markdown` (the demo and the test
fixture) reads the CSV files of the same names under `{data-folder}` with the file tools; cards
and requests are `.md` files. Every check holds in both.

**The day.** Today is the date in the directory's time zone, or `demo-today` when the vocabulary
block has one. Every age in the report is counted from that day.

## Connectors, and what to do when one is missing

The audit needs **Google Drive** and **Google Sheets**; it reads cards and requests through
**Google Docs** or Drive. Check them first:

- **Drive missing, Sheets present:** append one `{usage-failure}` row (`{result-failed}`,
  `paso=conectores error=sin-drive` in the directory's language) and stop.
- **Sheets missing:** no row can be read or written. In a session, say it in one line and stop; in
  a routine, stop. The missing usage row is what the next audit reports.
- **Docs missing, Drive present:** read cards and requests through Drive; when that fails too, run
  every other check and say in the report which checks did not run and why.
- **A tab missing, or its header row not the one of the storage contract:** that is a finding
  (check 1), not a reason to stop, unless it is `{tab-usage}`: without it the audit cannot leave
  its row, so it says so as the first line of the report.

A missing connector is never worked around and never turned into a guess about what the folder
holds.

## The run, step by step

The order is the storage contract's.

1. **Is today's report written?** Look for `{audit-report}` with today's date. If it exists, write
   nothing else: append one `{usage-audit}` row with `{result-no-change}` and stop. In a session,
   point to that report and answer from it. **Running twice the same day changes nothing.**
2. **Read the sheet**, one `get_values` per whole tab: all seven (`{tab-freelancers}`,
   `{tab-certifications}`, `{tab-productions}`, `{tab-candidates}`, `{tab-proposals}`,
   `{tab-usage}`, `{tab-state}`).
3. **Walk the folder** in this order: `CLAUDE.md`, `_config/`, `{method}`, `{freelancers}` and
   `{supports}`, `{requests}`, `{outputs}`, `{memory}`, and the loose items at the root. In each
   place compare **what the context files and the sheet say against what actually exists**.
4. **Run the checks** below. A check that cannot run is said in the report with the reason.
5. **Create the report** at `{audit-report}`, once, creating its folder if missing (shape below).
6. **Append the `{usage-audit}` row** (below). The audit writes no `{tab-state}` row: the
   watermark belongs to the sweep.
7. In a session, apply the mechanical fixes of the intervention rules, then say the role section in
   the chat with the link to the report. In a routine, nothing more.

If a step fails after step 1, append a `{usage-failure}` row with the step and the reason before
stopping.

## The checks on the directory

1. **Vocabulary block and write mode.** The block is present, declares `lang` and `write-mode`, and
   `write-mode` is `native` or `markdown`. It has every key of the plugin's dictionary
   (`templates/vocabulary.md`, when reachable in a session). In a routine, where the plugin is not
   reachable, check at least the keys every 2.0.0 skill needs: `write-mode`, `method`,
   `method-storage`, `data-sheet`, `data-folder`, the seven `tab-*` keys, `expiry-report`,
   `daily-brief`, `audit-report`, `board`, `for-each-role`, `cert-current`, `cert-replaced`, the
   seven `stage-*` keys, the three `decision-*` keys, the six `proposal-*` keys, the eleven
   `usage-*` keys, the three `result-*` keys, the three `surface-*` keys, the three `run-*` keys and
   the two `session-*` keys. A missing or
   incomplete block, or a missing `write-mode`, is the first line of the report: every skill
   depends on it. A real directory (no `demo-today`) in `markdown` mode is a finding too: since
   2.0.0 a real directory is native, and a routine cannot rewrite a Markdown file. Then the data
   sheet: each of the seven tabs exists with the header row of the storage contract. A
   `{tab-state}` with only the first seven headers is a sheet created before 2.1.0: it goes to the
   approver's block with the line that adds the three columns ("actualiza el método"), not as a
   broken tab, and until then the sessions write no change log or session row. Then names
   from another language: a folder, file, tab, heading, stage or tier named with the other column
   of the dictionary. Report each with its path; never rename anything yourself.
2. **The demo is never the real directory.** A folder whose block has `demo-today` is the demo or
   the test fixture: its files carry the fictional notice and it runs in `markdown` mode. A
   directory without `demo-today` is real, and none of these may hold: a file carrying the demo's
   fictional notice, a demo folder inside it, the platform memory entry
   `directorio-freelancers:` (in a session) or the routine path in `{sources}` pointing to a folder
   whose block has `demo-today`, a real directory's block carrying `demo-today` (every date would
   freeze on the demo's day). Report each; never move or delete demo files. When you are auditing
   the demo itself, say so in the header and run every check as usual.
3. **Roles.** The roles table of `{company}` has at least one person with `{role-coordinator}` and
   exactly one with `{role-approver}`. None, or two approvers, is a finding in plain words ("el
   directorio no tiene quien apruebe altas y bajas" / "nobody approves additions and removals").
   Also report a rule in `CLAUDE.md` that names a person where it should name a role.
4. **The routines ran.** In `{tab-state}`: the date of the last row with `{result-good}` and its
   age. In the weekly routine the sweep has just written today's row, so also give the previous
   good row: when two consecutive good rows are more than 7 days apart, or the last one is more
   than 7 days old, the routine missed a week, and the coordinator's block says which weeks and
   points to the account in `{sources}`. In `{tab-usage}`: every row of the last 7 days with
   `{usage-failure}` or `{result-failed}`, each with its date, surface, step and reason; and the
   last `{usage-audit}` and `{usage-brief}` rows, so a morning list that stopped running is seen
   (only when `{sources}` names a morning list).
5. **The method copies are current.** `{method}` holds one copy of each skill the routines follow
   (`certification-expiry-tracker`, `directorio-freelancers-audit`, `production-daily-brief`) and
   `{method-storage}`. Each skill copy opens with `Método: <skill> <version>`, the same line in
   both languages; any other first line (an English `Method:` included) is a copy without its
   version line.
   Compare that version with the method version `{sources}` records, with the `Versión del método`
   of the latest `{tab-state}` and `{tab-usage}` rows (what the routine actually ran), and, in a
   session where the plugin is reachable, with the `## Version` of the installed skill and with
   the plugin's `templates/storage.md`. In the demo or the test fixture (`demo-today` present)
   with no `{method}` folder, when `{sources}` says it has none because it runs no routines, this
   check is one line citing that sentence, not a finding; once a `{method}` folder exists, every
   rule below applies to it. A copy behind the plugin, a missing copy or a copy without
   its version line is a **stale method**: report it in the approver's block with the line that
   asks the setup to refresh it. **Never fix the method from the audit**, in a routine or in a
   session: copying a skill into `{method}` is the setup's job. In a routine, say that the plugin
   was not reachable and which comparisons ran.
6. **Retired 1.x files.** These names left the vocabulary in 2.0.0, so the block no longer gives
   them; look for them by their 1.x names:

   | Retired | Spanish directory | English directory |
   |---|---|---|
   | the index | `salidas/directorio.md` | `outputs/directory.md` |
   | the JSON watermark | `_estado/ultimo-barrido.json` | `_state/last-sweep.json` |
   | a card's certifications table | `## Certificaciones` inside a card | `## Certifications` inside a card |
   | a card's fenced data block | the `nombre:` ... `estado:` lines under `{card-data}` | the `name:` ... `status:` lines under `{card-data}` |
   | 1.x keys in the block | `index`, `state`, `card-certifications`, `field-*`, `state-*` | the same |

   Each one found is a **migration to do**, reported in the approver's block with the files, and
   with the line that asks the setup to migrate it ("migra los archivos 1.x" / "migrate the 1.x
   files", the setup's "Migrating a leftover 1.x file"). A file the setup already renamed with the
   `-1x` suffix is migrated and is not a finding. Never delete, rewrite or migrate them from the
   audit: a 1.x table may hold a date the sheet does not have yet, and the setup moves it with its
   trail. A certification that exists in a card's 1.x table and has no row in
   `{tab-certifications}` is named, because the sweep no longer sees it.
7. **Every pending proposal, until it closes.** Every row of `{tab-proposals}` whose `Estado` is
   `{proposal-pending}`, whatever its date, not only the ones since the last audit: type, person,
   who proposed it, the date and its **age in days**, oldest first, with the board link when
   `{sources}` has one. A proposal is chased by every audit until its row says
   `{proposal-approved}` or `{proposal-discarded}`. Also list every `{proposal-approved}` row whose
   `Decisión` is still empty (approved, not yet applied by the next session or run), with its age,
   and any decided row whose `Decidido por` (the name before ` · `, when a date follows it) is not
   the person holding `{role-approver}`, for the approver to confirm. A row in a state outside the three is a finding.
8. **Shoots stuck past their date.** Every row of `{tab-productions}` whose `Fecha` is before
   today and whose `Etapa` is neither `{stage-closed}` nor `{stage-unfilled}`, with what its stage
   means:
   - `{stage-to-staff}`, `{stage-proposed}` or `{stage-approved}`: the date passed and nobody was
     confirmed; the request drafter closes it or marks it `{stage-unfilled}` once the team says
     what happened;
   - `{stage-confirmed}`: the date passed without the stage moving (the morning list moves it to
     `{stage-in-production}` on the day) and without closure;
   - `{stage-in-production}`: the shoot happened and its facts did not reach the cards.
   Each goes to the coordinator's block with the request link and the one line that closes it
   ("cierra la producción <Id>"). Never close it yourself: the closure needs what the team says
   about how each person delivered.
9. **Approved candidates whose stage did not move, and expired wait windows.** A candidate row
   counts as approved only as the storage contract says: `Decisión` `{decision-approved}` and a
   `Decidido por` whose name (the part before ` · `) holds `{role-coordinator}` in `{company}`. A row
   with `{decision-approved}` and `Decidido por` empty is a decision cut in the middle, and one
   decided by someone else waits for coordination: list them apart in the coordinator's block
   ("aprobado sin quién decidió" / "aprobado por <nombre>, que no coordina"), never as approvals.
   A shoot in `{stage-to-staff}` or `{stage-proposed}` with at least one approved candidate: how
   many are approved, the shoot's `Actualizada`, and whether a morning
   list or a request run (a `{usage-brief}`, `{usage-request-open}`, `{usage-request-update}` or
   `{usage-request-close}` row) happened after that date. If one did, the move was due and did not
   happen, or not every slot is approved yet; the coordinator decides which. Never move a stage.
   Then the wait windows: a shoot in `{mode-sequential}`, in `{stage-approved}`, whose
   `Actualizada` carries a window the way the request drafter writes it (the date-time of the
   change, ` · `, and a phrase naming the person and the window's end): the last date-time in the
   cell is the end. When that end is before now and the named person's candidate row has no
   `Respuesta`, the window expired with no answer logged: the coordinator's block names the shoot,
   the person and the end, with the request link and the line that moves it on ("<persona> no
   contestó en la ventana"). A cell with no window phrase is not a finding. Never log an answer or
   write a window.
10. **Requests and production rows match.** Every row of `{tab-productions}` past
    `{stage-to-staff}` has its request in `{requests}` (the `Solicitud` link or path exists, its
    name is the row's `Id`) and every request has its row. A request without a row is invisible to
    the board and the morning list. A row in `{stage-to-staff}` with `Solicitud` empty is a shoot
    still waiting for its request, which is normal: it is a finding only when its `Fecha` is today
    or within the next three days, as a reminder in the coordinator's block ("<Id> es en <n> días y
    no tiene solicitud: pide la lista corta"). A `Solicitud` that is filled must open, in any
    stage.
11. **Cards and rows.** Every row of `{tab-freelancers}` has a `Ficha` that opens an existing card,
    and every card in `{freelancers}` has its row; no name has two rows. `Estado` is one of
    `{status-active}`, `{status-paused}`, `{status-do-not-call}`, and a paused or do-not-call
    person has the dated reason on their card. `Canal`, `Contacto` and `Idioma` are not empty. The
    card's `{card-data}` section points to the person's rows. A missing value is a question for
    the coordinator with the one-line repair proposed ("falta el idioma de <persona>; ¿español o
    inglés?"); never fill it yourself, even when another file makes the value guessable: it is a
    fact about a person only the team knows.
12. **Cards edited by hand.** A card section whose text differs from what its trail accounts for
    (its `{current-since}` marker, its `{history}` entries, the dated lines a request closure or a
    roster change left), with no dated `{history}` entry, is most likely a hand edit in Drive.
    That is allowed; do not revert it and do not treat it as an error. Ask the coordinator to
    confirm it in one line, so the trail can be written by the roster skill. When the edit broke
    the card contract (a section missing, renamed or out of order, the `{card-data}` pointer
    gone), the line asks for "repara la ficha de <persona>" instead, which the roster proposes
    and applies with its trail. Nothing is reverted.
13. **Certification rows.** Every `{cert-current}` row of `{tab-certifications}` has a `Vence` that
    is a date or `{tier-undated}`, a `Soporte` that names a file present in `{supports}` or says
    `{tier-unsupported}`, and a `Persona` with a row in `{tab-freelancers}`. `Vigencia` is
    `{cert-current}` or `{cert-replaced}`. Two `{cert-current}` rows for the same person and
    certification are a renewal cut in the middle: name both, and propose which one the tracker
    should mark `{cert-replaced}` in a session. The demo's name-only `{supports}` (its README says
    so) is read the way the tracker reads it.
14. **Certification names outside the catalog.** A certification in `{tab-certifications}` that is
    not a row of `{certifications}` is a new one the team should add or a different spelling of an
    existing one. Report it with the row and the closest catalog name; never rename it.
15. **Gaps, until they close.** Every `{gap}` line of `{memory}` with no later line closing it, with
    its age and the question that closes it; a gap older than 30 days is marked stale. A gap whose
    evidence now exists (the certification now has a dated `{cert-current}` row, its `Soporte`
    names a present file, the card field is filled) is **closed by a new dated line** citing the
    row or the card: in a session, append it to `{memory}` (native: the `{memory}` Doc, with
    `insertText` at the end of the body, as the storage contract's "Appending a line to a Doc"
    says; markdown: a line at the end of the file); in a
    routine, which only creates, write the exact line in the report for the next session to
    append. Never delete or rewrite a gap line.
16. **Placeholders still unfilled.** Any `<...>` left from the templates in `CLAUDE.md`,
    `_config/` (the Drive path, the time zone, the board link, the Notion base), `{memory}` or a
    card. The installation interview leaves gaps on purpose; the audit keeps asking about them.
    A `<...>` that is part of a pattern is not a placeholder: a name pattern in the vocabulary
    block (`{request-file}`), an example trigger in `CLAUDE.md`, or a variable inside a routine's
    literal prompt in `{sources}` (the date of the day).
17. **Loose files and sync duplicates.** Anything at the root or inside a pattern folder that is
    not part of the pattern (a certificate at the root, a request outside `{requests}`, a skill copy
    outside `{method}`), and files with `(1)`, `(2)` suffixes (Drive name clashes, in the folder or
    as a second `{data-sheet}`). Report each with a proposal; see the intervention rules for the
    two mechanical moves a session may make.
21. **Pauses whose end date passed.** (Numbered after the agent checks so that checks 18 to 20,
    cited in tests and earlier reports, keep their numbers.) Every person whose `Estado` in
    `{tab-freelancers}` is `{status-paused}` and whose card states the pause with an end date
    ("en pausa hasta <fecha>", or the same phrase in the directory's language) before today: the
    name, the end date and how many days ago it passed, with the card link, in the coordinator's
    block, with the line that settles it ("<persona> vuelve a estar activa" or "<persona> sigue en
    pausa hasta <fecha>"). A pause with no end date is not a finding here (check 11 covers the
    dated reason). **Never change the status**: whether the person is back is the coordinator's
    call, and `production-pool-roster` writes it with its trail.
22. **The design system and the editing session.** `{design}` exists and its tokens block is
    valid JSON with a `name` and `colors`, or says `"fallback": true`. Missing, or a fallback, is a
    line in the approver's block: everything the directory publishes uses a neutral theme until the
    setup registers the organization's default design system ("registra el sistema de diseño").
    Then the last `{run-session}` row of `{tab-state}`: a take with no release older than 2 hours is
    a session left open; name who and since when, in the coordinator's block, so the next person
    is not told to wait for nobody.

## The checks on the agent

18. **Agent / context separation.** Build the list of proper names from `{company}` (the
    organization and the people of the roles table) and from `{tab-freelancers}` (the
    freelancers), plus the patterns of a phone number and an email address. Search for them in the
    agent's own files: the skill copies in `{method}` (always reachable, also from a routine), and,
    in a session, the plugin's `skills/`, `templates/` and `docs/`. A name, phone, email or
    organization-specific rule found there is written in the report with the exact file, line and
    one-line correction, marked **for the engine's maintainers**, because the durable fix is
    upstream in the plugin repository. Also confirm the fact lives in the right place in the folder
    and say if it does not. A name in `{method}` is reported, never edited (the setup refreshes the
    method). A name in a local, writable plugin file in a session may be replaced with the generic
    reference ("the production coordinator named in the roles table"), knowing the next release
    overwrites it; the report still carries the finding. A phone number or a name inside the
    folder's own `_config/`, cards or sheet is not an agent finding: it is where such data belongs,
    and at most a folder finding when it sits in the wrong file (a phone number in
    `{message-templates}`, which holds tone, not contacts). When the plugin files are not reachable,
    say so instead of claiming the separation was checked.
19. **One copy of each skill.** The copies in `{method}` are expected: they are what the routines
    follow. Any other copy of a `SKILL.md` inside the folder drifts: report it and propose removing
    it by hand; never delete it.
20. **A surface the agent does not have.** The directory is used from Claude Code (desktop app,
    Code tab) and from the claude.ai project, and nothing else. Search `CLAUDE.md`, `_config/`, the
    `{guide}`, `{method}` and, in a session, the plugin's `skills/`, `templates/`, `docs/` and
    `README.md` for any other app or mode named as a way to use the directory (a 1.x guide named one). A hit in the folder goes to the approver's block with the file and line; a
    hit in the agent's files goes to the maintainers' section. This check's own text in this skill
    (its description, this item and the report shape) is not a hit. Never rewrite it from the
    audit.

## Intervention rules

- **The audit never edits a card or a row.** Its only write to the sheet is its own `{tab-usage}`
  row. It never changes a stage, a decision, a proposal, a certification row, a status, the
  watermark or the method, and never runs another skill's job. It proposes, with the line that
  makes the owner act.
- **In a routine it only creates**: the report and the usage row. Every fix, including a gap
  closure, is written in the report for a session.
- **In a session, three mechanical fixes** are allowed, each cited in the report with what it saw:
  appending the dated line that closes a gap by evidence (check 15); moving a certificate found at
  the root into `{supports}` when its name says whose it is; renaming a `(1)` duplicate file that
  is byte-identical to the canonical one. Plus the extraction of check 18 in a local plugin file.
  Anything doubtful is not touched: it goes in the report with a proposal.
- **Nothing is deleted**, ever, and no fix invents anything or takes a position on a person. The
  audit orders the folder; it does not opine on a freelancer, fill a missing field or draft a
  message.
- **You never write outside the folder**, except the extraction of check 18, which removes
  information rather than adding it.

## The report

In the directory's language, created once, never rewritten. A Markdown file:

1. **Title** with the date (in the demo, `demo-today`) and a **header**: time and zone, the method
   line (`Método: directorio-freelancers-audit 2.1.0`, or the version of the method copy's first
   line), how it ran (the weekly routine after the sweep, or on demand in a session), the tabs and
   folders read, and the demo line when auditing the demo.
2. **`{for-each-role}`**, before anything else, one block per role with the names from `{company}`,
   one line per item, most urgent first, each with its link (the card, the request, the row, the
   board, the report):
   - **`{role-coordinator}`**: missed runs and failures of the week (check 4), shoots stuck past
     their date (8), approved candidates whose stage did not move (9), cards and rows to repair or
     confirm (10 to 13), pauses whose end date passed (21), gaps to close with their question (15).
   - **`{role-approver}`**: every pending proposal with its age and every approved one not yet
     applied (7), roles (3), a stale method (5), a migration to do (6), the vocabulary block, write
     mode and demo findings (1, 2), another surface named in the folder (20).
   - `{role-viewer}` gets no line.
   A block with nothing gets one line saying so: the record that the audit looked is information
   too.
3. **Summary**: what was fixed (sessions only) and what is pending, one line each.
4. **Findings per check**, in the order above (check 21 after check 17), each with file or row and date; a check with nothing
   gets one line ("in order") so the reader knows it ran. A paused person with the dated reason on
   the card, or a closed shoot with its closure, is in order, not a finding.
5. **For the engine's maintainers**: the agent-level findings (18 to 20), with file, line and the
   one-line correction.

The report never carries a freelancer's limits, contact or messages: only names, rows and links.

## The usage row

One `{tab-usage}` row per run, at the end, including a run that stops:

| Column | Value |
|---|---|
| `Fecha y hora` / `Date and time` | ISO 8601 with the directory's offset |
| `Qué` / `What` | `{usage-audit}`, or `{usage-failure}` for a failed step |
| `Quién` / `Who` | in a routine, the person whose account runs it, as `{sources}` names it; in a session, the person asking (ask once if unknown) |
| `Superficie` / `Surface` | `{surface-routine}`, `{surface-code}` or `{surface-web}` |
| `Resultado` / `Result` | `{result-good}`, `{result-no-change}` or `{result-failed}` |
| `Conteos` / `Counts` | short pairs in the directory's language, for example `hallazgos=5 propuestas=1 atascadas=1 fallas=0 huecos=2 migracion=0` |
| `Versión del método` / `Method version` | `directorio-freelancers-audit 2.1.0`, or the version on the first line of the method copy |

From the claude.ai project the audit does not run: it needs to read the whole folder and create a
report. Say so in one line and point to Claude Code.

## Done means

- Every check ran, or the report says which one could not and why.
- One `{audit-report}` for the day, opening with `{for-each-role}`, every line with its link; every
  pending proposal listed with its age, whatever its date.
- One `{tab-usage}` row with the method version; a second run the same day added only a
  `{result-no-change}` row.
- No card, no row other than the usage row, no stage, no proposal, no watermark, no method copy and
  no folder name changed; nothing deleted. In a session, only the three mechanical fixes, each in
  the report.

## The failure to watch for

Helpfulness again. The audit finds a proposal that has waited three weeks and the obvious move is
to apply it; it finds a shoot confirmed for last Tuesday and the obvious move is to move it to
closed; it finds an approved candidate and the obvious move is to advance the stage; it finds a
method copy one version behind and the obvious move is to copy the new one in; it finds a card with
no language and the obvious move is to guess "español"; it finds the old index and the obvious
move is to delete it. Each of those is another skill's job or a person's decision, and doing it
from the audit breaks the one property that makes the directory trustworthy: that every change to
a person's card, a shoot or the method came through the front door, with its source and date. The
audit's power is that it never stops listing what waits until someone closes it.
