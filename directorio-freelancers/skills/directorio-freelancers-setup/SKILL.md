---
name: directorio-freelancers-setup
description: >-
  v2.1.1 · Zero-command onboarding of a production team's freelancer directory in Spanish or
  English. Asks the language first (mandatory, final) and writes every name in it. Puts the
  directory in a Google shared drive with its data sheet (seven tabs) and one Google Doc per
  card, interviews the team (roles, the pool person by person, job types, certifications, tone,
  the two routines, the Notion proposals), copies into the folder the method the routines
  follow, schedules the weekly review and the morning list with their literal prompts and runs
  each twice as the heartbeat, applies every role's Drive permissions in the browser and reads
  them back, publishes the board, and says what the directory knows and does not. Also changes
  who holds a role (approver only), refreshes the method copy, migrates leftover 1.x files and
  seeds the demo company. The
  person never runs a command. Use it whenever someone wants to install, set up or try the
  freelancer directory, or when another skill cannot find a directory folder. Triggers: "quiero
  instalarlo", "instala el directorio de freelancers", "configura el directorio de producción",
  "puebla el directorio con la productora de ejemplo", "a partir de hoy <persona> coordina
  producción", "actualiza el método", "migra los archivos 1.x", "registra el sistema de diseño",
  "install the freelancer
  directory", "seed the demo production company", "<person> coordinates production from today",
  "update the method", "migrate the 1.x files", "register the design system".
  [v2.1.0]
---

# directorio-freelancers-setup

## Version 2.1.0

A production team's freelancer directory is a folder with memory: who they can call, for what,
with which certifications and how each person has delivered, kept where the team can read and
correct it. This skill creates that folder for a new organization, with the person doing
nothing but answering questions, pasting the list they already have, and clicking where their
own identity is needed. When it finishes, the directory lives in a shared drive of the
organization's Google Drive; what changes is in one Google Sheet and one Google Doc per card;
the method the routines follow is copied inside the folder; the weekly review and the morning
list are scheduled and have each run twice; every person has the Drive access of their role,
applied and read back; the board is published; and the person knows exactly what the directory
does not know yet.

## Guiding principle

**The person does not run commands, does not create folders and does not edit files.** You
execute everything executable and create every folder, file, sheet and Doc. The person only
does the clicks that require their identity (signing in, authorizing a connector, confirming a
routine's slot), hands over what they already have, and answers the interview. Sharing the
folder is not one of those clicks: you apply the Drive permissions yourself in the browser,
with the approver signed in (Phase 6). You never ask for or type a password.

**Plain language, always.** The person installing may know nothing about computers. Do not
name a language, package, repository, marketplace, connector protocol or error code to them;
say what the thing does. Whenever you find yourself about to ask the person to install or
configure something, install or configure it instead and ask only for the permission prompt.

**Idempotent.** Phase 0 detects what already exists and skips it. Running this skill on an
existing directory never creates a second one, a second data sheet or a second card for the
same person: search by name before every create.

**Nothing of any organization lives in this skill.** Names, channels, job types, certifications
and rules come from the interview and land in the directory's own files. Where this skill says
"the production coordinator" or "the approver", the directory's `{company}` says who that is.

## Where the pieces are

This skill ships with the `directorio-freelancers` agent, either as a plugin or as a package: the
agent's own copy (a repository cloned from GitHub into a normal folder of the computer, or opened
in a cloud session of Claude Code), with the skills in `.claude/skills/` and everything else in
`.claude/agentes/directorio-freelancers/`. The agent's copy never lives inside a folder that
Google Drive or OneDrive syncs: the directory is in Drive and the agent reaches it through the
connectors, so nothing of the agent needs syncing, and a synced copy of a repository breaks
(Drive duplicates files while they are being written, and a cloud session cannot see it). Look in
the package location first, then next to the plugin's `skills/` folder. In either place you will find:

- `templates/es/` and `templates/en/`: what you fill to create the directory. Read
  `templates/README.md` first: it lists what each template becomes.
- `templates/vocabulary.md`: the dictionary of every folder, file, tab, heading, state, tier and
  role name, by key, in each language.
- `templates/storage.md`: how the directory stores what changes (the data sheet, cards and
  requests as Docs, reports created once, the usage row, the order of a run, the routines).
  **Read it before your first write**, and follow it for every write of this skill.
- the SKILL.md of `certification-expiry-tracker`, `directorio-freelancers-audit` and
  `production-daily-brief`: the method you copy into the folder (Phase 3).
- `demo/es/directorio/` and `demo/en/directory/`: the fictional production company for demo
  mode, once per language.
- `docs/es/como-operar-el-directorio.md` and `docs/en/how-to-operate-the-directory.md`: the
  operating guide you copy into the directory.

If you cannot find them (this skill was installed alone), stop and tell the person the
directory comes as a plugin, then give them the one message to paste:

> Instala el directorio de freelancers de producción de mi empresa. Viene del marketplace
> AlgortimoTD/molt-agents, plugin directorio-freelancers. Deja listo todo lo que necesite para
> funcionar y avísame cuando esté, sin explicarme los detalles técnicos.

(In English: "Install my company's production freelancer directory. It comes from the
marketplace AlgortimoTD/molt-agents, plugin directorio-freelancers. Get everything it needs
ready and tell me when it is done, without explaining the technical details.")

## Where the directory is used

- **Claude Code, with the agent's copy open**: in the Claude desktop app (Code tab) on the
  computer, or in a cloud session on claude.ai/code. It is where the team works (cards, requests,
  questions) and where this skill runs. The directory itself is in Drive, reached through the
  connectors in both places.
- **A claude.ai project**: to consult from the phone. It reads the folder and the data sheet
  through the connectors and writes nothing but its own `{tab-usage}` row.
- **Two routines in the cloud**: the weekly review and the morning list, which run with every
  computer off and follow the method copied in `{method}`.

There is no other surface. Say it this way when the person asks where to use the directory.

## Language comes first, and it is final

The directory works in Spanish or in English, and the choice belongs to the organization, not
to you and not to the language of their website. It is the **first question of the
installation and it is mandatory**: nothing is created, no folder, no file, no interview block,
until it is answered.

1. **Detect** the language of the person's first message, and ask in it.
2. **Ask one explicit question** and say that the answer is final. In Spanish: "¿En qué idioma
   quieres que trabaje el directorio, español o inglés? Todo va a quedar en ese idioma: los
   nombres de las carpetas, las fichas, la hoja de datos, los reportes y mis respuestas.
   Después no se cambia." In English: "Which language should the directory work in, Spanish or
   English? Everything will be in that language: the folder names, the cards, the data sheet,
   the reports and my answers. It does not change later."
3. **Do not proceed on an unclear answer.** "Both", "whatever you think" or silence get the
   question again, once, with the reason: every file, tab and folder name depends on it.
4. **Do not ask a second language question.** The language each freelancer writes in is a
   column of that person's row, filled in the interview person by person, and the messages go
   out in it.

The answer picks the template set (`templates/es/` or `templates/en/`), the operating guide, the
vocabulary column and the column of headers in `storage.md`. Do not mix sets and do not
translate a template on the fly: a directory born in English gets every file from
`templates/en/`.

### The vocabulary

Every name in the directory comes from `templates/vocabulary.md`, in the chosen language. This
skill refers to them by key, in braces: `{freelancers}` is the folder of cards, `{data-sheet}`
the Google Sheet, `{tab-usage}` its usage tab, `{history}` the heading that keeps replaced text.
The root `CLAUDE.md` template already ends with the vocabulary block of its language, with
`write-mode: native`; copy it as it is. The block is generated from `vocabulary.md` by the
maintainers' tool (`scripts/gen-vocabulary-block.py` in the marketplace repository), never
written or edited by hand, and nobody runs that tool during an installation. The other skills
resolve every name from the block, including routines that cannot reach the plugin. The only
language-neutral pieces are the marker `<!-- directorio-freelancers -->` on line 1, the
`write-mode` value and the `demo-today` date (demo only).

## Phase 0: diagnosis (silent)

Before saying anything about steps, look:

- **An existing directory.** Is there a folder whose `CLAUDE.md` starts with
  `<!-- directorio-freelancers -->`? Check the working folder first, then the platform memory
  entry `directorio-freelancers: <Drive path>`. If there is one, the directory is mounted: offer
  the audit (`directorio-freelancers-audit`) or help with what is missing, and stop here. Never
  create a second directory. A folder named `Directorio (demo)` or `Directory (demo)` does not
  count: it is the sample company, and its presence never blocks a real install. Three requests
  on an existing directory are this skill's own and continue below: a role change ("Changing who
  holds a role"), "actualiza el método" (Phase 3) and "migra los archivos 1.x" ("Migrating a
  leftover 1.x file").
- **A directory from 1.x.** Its vocabulary block has no `write-mode` line, or it has an
  `_estado/ultimo-barrido.json` / `_state/last-sweep.json` and no `{data-sheet}`. Its routine
  cannot work from the cloud. Propose the move in one sentence ("tu directorio todavía guarda
  los datos en archivos que la revisión semanal no puede editar; los paso a una hoja de Google
  y a documentos, sin borrar nada") and, on a yes, follow "Moving a 1.x directory" below.
- **The demo comes first.** When the package is still in demo mode (`.orbital/mode.json` says
  `demo`, if the package has one) and the demo was never seeded (no `Directorio (demo)` or
  `Directory (demo)` folder), offer it once, before the real installation, in one sentence:
  "Antes de configurar tu directorio, ¿quieres verlo funcionar con una productora de ejemplo?
  Son unos minutos y después seguimos." If they skip it, do not offer it again in this
  conversation. If they accept, go to "Demo mode".
- **Where the agent's copy is.** If the working folder is inside a folder that Google Drive or
  OneDrive syncs (a path under the Google Drive drive letter or `My Drive` / `Mi unidad`, or under
  OneDrive), say so in one sentence and propose moving the copy to a normal folder before going
  on ("tu copia del agente está dentro de una carpeta que Drive sincroniza; la paso a una carpeta
  normal, tus datos siguen en Drive"). Google Drive for desktop is not needed: the directory is
  reached through the connectors.
- **The connectors.** Which connectors does the app have: **Google Drive, Google Sheets and
  Google Docs** (required), Notion and Google Calendar (optional)? A missing required one is
  connected in Phase 1, not a reason to stop.
- **A browser you can drive.** Claude in Chrome, or the Claude app's own browser. It is a
  requirement of the installation: the permissions of Phase 6 are applied with it. If neither
  answers, guide the install before Phase 1 in plain words: open a normal Chrome tab, search
  "Claude Chrome extension", open the result whose address is `chromewebstore.google.com` (say
  why: a look-alike page can install something else), add it, sign in with the organization's
  account, come back. Without either, stop and say why in one sentence.
- Then ask the language (above), and present the map in one sentence, in that language:
  "Vamos a hacer siete cosas: la carpeta en una unidad compartida de Drive, la entrevista sobre
  tu equipo y tus freelancers, las fichas y la hoja de datos, las dos rutinas (la revisión
  semanal y la lista de la mañana), los permisos de cada persona, el tablero y, al final, te
  digo qué sabe el directorio y qué le falta." Nothing more technical than that.

## Phase 1: the shared drive and the connectors

The directory lives in a **shared drive** of the organization's Google Drive, never in someone's
"My Drive". A folder in "My Drive" belongs to that person: when their account is suspended, the
directory goes with it, and its subfolders inherit every editor, so nobody can protect the
configuration. Say that in one sentence.

1. **Google account.** If they do not have one, guide its creation. Never handle the password.
2. **Google Drive for desktop is optional.** The agent reads and writes the directory through the
   connectors, on the computer and in the cloud. Install it only when the person wants to open
   the folder from their file explorer, and never put the agent's copy inside it.
3. **The shared drive.** Use the one the team already has for production, or create one in the
   browser (Drive, Shared drives, New) with the approver as its manager. If Shared drives does
   not appear (some Google plans do not offer it), say so, use the approver's "My Drive", and
   write the consequence in `{sources}` with its date: `_config/` and `{method}` cannot be
   limited, and the rule that only the approver changes `{method}` rests on the trail alone.
4. **The root folder**, created by you inside the shared drive. Ask only what name; suggest
   `Directorio de producción <Organización>` in Spanish, `<Organization> production directory`
   in English. Then **read back its full Drive path** through the Drive connector (shared drive
   name and every folder, for example `Unidades compartidas/Producción/Directorio de producción`)
   and confirm it with the person: the two routine prompts name that path, and a routine finds
   the folder only by it.
5. **Only with Drive for desktop installed**, mark the folder "available offline" (right-click,
   Make available offline), so the person can open the files without a connection.
6. **Connect Google Drive, Google Sheets and Google Docs** in the Claude app (Settings,
   Connectors, each one, authorize with the organization's account): the person's clicks. Say
   why in one sentence: Drive finds and creates the files, Sheets keeps the data that changes,
   Docs edits the cards and requests, and the routines can only write through them.
7. **Notion, only if the team keeps its proposals there.** Ask; on a yes, connect it (read
   only for the directory). The morning list reads each proposal's state and never writes in
   Notion. On a no, skip it and say nothing more.
8. **Google Calendar, optional**, read only, if the team keeps its shoots in a calendar: the
   request drafter reads the date, the duration and the clashes. If not, skip it.
9. Explain the sync contract in one sentence: the cloud wins on doubt, duplicates with `(1)` are
   name clashes, and nothing stays loose because everything that arrives gets filed.

Create `{supports}` right away with its README (`soportes-README.template.md`), so the person
has somewhere to drop certificate photos while you go on.

## Phase 2: the organization's context (the interview)

This is the heart of the install and the part Molt accompanies in person in the first
instances. Conduct it yourself in every instance, so the organization can repeat it alone
later. Ask in blocks, one round each, in the directory's language, and fill the templates as
you go. Every fact you write cites its source (interview and date, or the pasted list); nothing
is inferred silently. What they cannot say firmly becomes a `{gap}` line in `{memory}`, never a
guess.

| Block | Ask about | Fills |
|---|---|---|
| Who they are | what the organization produces, for whom, since when, how many people | `{company}` |
| The people and their roles | each person, their title and their Google account; then who is the **production coordinator** (at least one: operates daily, creates and edits cards, opens and closes requests, decides on the board), who is the **approver** (exactly one: decides the rows of `{tab-proposals}`, the only person who changes `{method}`; coordination also edits `_config/`, where it corrects the rules and the message templates), and who only **consults** | the roles table of `{company}` (the source) and the table in `CLAUDE.md` |
| The pool, person by person | for each freelancer: name, the channel they actually answer on, the handle or group the coordinator uses there, the language they write in, their specialties with a level in the team's words, what not to ask of them, their certifications with the expiry date and whether a document exists. Accept a pasted list, a spreadsheet export or a photo of a note; ask only for what the list does not say | one card Doc per freelancer, one row in `{tab-freelancers}`, one row per certification in `{tab-certifications}` (below) |
| Job types | the kinds of work they staff; for each, the principals in order (the first is the preferred one), `{mode-sequential}` with a wait window or `{mode-simultaneous}`, and which certification the job requires; what they do when nobody answers | `{rules}` |
| Certifications | every certification named so far, as the team calls it, who requires it, typical validity, which document they keep; confirm the notice tiers | `{certifications}` |
| How they write to freelancers | the tone per channel and per language, how long a message is, who signs; confirm the seven things a message always carries | `{message-templates}` |
| Time zone | their IANA time zone, and its Windows name (the storage contract's "Reading the clock" lists the usual ones) | `{company}`, `{sources}` |
| Design system | whether the organization has a design system marked as default in its Claude account, or a DESIGN.md; who can open it ("The organization's design system", below) | `{design}` |
| Where the folder lives | the full Drive path read back in Phase 1 | `{sources}`, section "where everything is" |
| The weekly review | whose account runs it (the coordinator's or a team account), the day and the hour | `{sources}`, the weekly routine table |
| The morning list | the coordinator's account, the working days and the hour (early, before the team starts) | `{sources}`, the morning list table |
| Notion | whether the proposals live in a Notion database; if so, its name or link and the property that holds each proposal's state; otherwise "ninguna" / "none" | `{sources}`, Notion section |
| Calendar | which calendar, if any, holds the shoots | `{sources}`, calendar section |

Three rules inside this interview carry the whole product:

- **Limits are constraints, never diagnoses.** When a limit arrives as a personal or medical
  condition ("no le pongan a hacer gráficas con texto porque es disléxico"), write only the
  constraint it implies ("no asignarle gráficas con texto"), add `{rephrased}` with the date
  next to it, and tell the person in one sentence why: the card describes a third party who is
  not in the room, and the constraint is all the directory needs to staff a shoot. The
  condition is never written, not even in `{history}`.
- **Reliability is dated facts.** If the team says "<persona> siempre entrega tarde", ask for the
  last time it happened and write that occurrence with its date and who said it. An adjective
  with no occurrence behind it is not written.
- **No date, no validity.** A certification the team believes exists but cannot date gets
  `Vence` = `{tier-undated}` in its row and a `{gap}` line in `{memory}`; it never counts as
  valid. A dated certification with no document gets `Soporte` = `{tier-unsupported}`.

The contact is the profile or group the coordinator writes to, not a phone number the person
did not want written: third-party data in its minimal useful form.

Do not leave the roles block without an approver. If nobody wants the role, explain in one
sentence why it exists (without someone who decides who is in and who is out, the pool grows by
accident and nobody can mark a person as not to be called) and ask again; if it still has no
owner, write a `{gap}` line and it becomes the first gap of Phase 6.

## Phase 2b: creating the directory

Follow `storage.md` for every write: search by name before creating, Docs created from Markdown
with Drive `create_file` (conversion on) after turning each `{current-since}` HTML comment into
a visible italic first line, rows appended with Sheets `append_values`.

1. **`CLAUDE.md`** from `CLAUDE.root.template.md`: line 1 is the marker, exactly
   `<!-- directorio-freelancers -->`; the roles table filled; the vocabulary block at the end,
   untouched. Write the marker even if nothing else were written: it is what every other skill
   and Phase 0 recognize.
2. **`_config/`**: `{company}`, `{rules}`, `{certifications}`, `{message-templates}`, `{design}`
   and `{sources}` from their templates, as Markdown (written once; later changes keep the old text
   under `{history}`). In `{sources}`, fill the full Drive path everywhere the template says
   `<ruta completa>` / `<full path>`, including inside both literal prompts, plus the zone, the
   accounts and hours, the Notion base and the calendar.
3. **`{data-sheet}`** at the root, once: Drive `create_file` with the spreadsheet type, the
   first tab renamed and the other six added (Sheets `update_spreadsheet`), then the header row
   of each tab (Sheets `append_values`), in the order and with the headers of `storage.md`, in
   the directory's language. Right after, set the spreadsheet's locale and time zone (Sheets
   `update_spreadsheet`): locale `es_CO` for a Spanish directory unless the interview says
   otherwise, `en_US` for an English one, and the directory's IANA time zone from the interview;
   a new sheet is born `en_US` and `Etc/GMT`, which shifts dates and times. Read back the seven
   header rows, the locale and the time zone (`get_spreadsheet`) and compare them with
   `storage.md` and the interview; a difference is fixed before any data row goes in. Write the
   sheet's link in `{sources}`.
4. **The cards.** For each freelancer, in this order: the card Doc in `{freelancers}`, named
   like the person, from `ficha.template.md` (its `{card-data}` section is the one line pointing
   to the rows, with the sheet's link); then the person's row in `{tab-freelancers}` (`Estado`
   `{status-active}` unless the team said otherwise, `Ficha` the Doc's link, `Actualizada` today,
   `Por` who gave the information); then one row per certification in `{tab-certifications}`
   (`Vigencia` `{cert-current}`, `Registrada` today, `Por` who said it). A pasted list you
   cannot fully read: create the cards you can, and list the rest as gaps instead of guessing a
   channel or a date.
5. **The rest**: `{memory}` as a **Google Doc** at the root (Drive `create_file` from
   `memoria.template.md` with conversion on, named exactly as the block gives it, without `.md`),
   with its first dated line in place of the template's example lines; every later line is
   appended as `storage.md` says ("Appending a line to a Doc"). Then `{requests}` empty,
   the READMEs of `{supports}` and `{outputs}`, and the operating guide of the chosen language
   copied to `{guide}`.

**Save the folder to memory** as `directorio-freelancers: <full Drive path>`, so a session
opened elsewhere finds it without asking twice.

From the moment `{data-sheet}` exists, this skill keeps the change log and the editing session
like every session that changes the directory (storage contract, "The change log and the editing
session"): it takes the session, appends one `{run-log}` row per file or tab it creates or
changes, and releases it at the end. The change log replaces any local log file: a cloud session
loses its disk, the sheet does not.

### The organization's design system

Everything the directory publishes (the board today, any page tomorrow) wears the design system
of the organization where it is installed, never the brand of Molt, of Orbital or of whoever
installs it, unless the organization is that one. Find it, read it and register it in `{design}`;
"registra el sistema de diseño" runs this part alone on an existing directory, in the approver's
session.

1. **Where it lives.** Ask the approver, in one sentence, whether the organization has a design
   system marked as default in its Claude account. In Claude it is under the organization's
   settings (Design systems) or among the artifacts, filtered by the design system type; the
   default one is marked. Ask for its link. A DESIGN.md of the organization in Drive (a brand
   profile with colours by role, heading and body fonts and logo files) counts too. Never take
   one from another organization, another client or the agent's own makers, and never build one
   from the website by guessing.
2. **Read it** with the Artifact tool (the design system is an artifact: read its README, its
   tokens file and its logos) or, for a DESIGN.md, with the Drive download tool. Take only values
   it states.
3. **Map the tokens** into the block of `diseno.template.md`: `page` the background, `raised` the
   surface or card colour, `ink` the main text colour, `ink2` and `ink3` the secondary and muted
   text, `line` the border, `accent` the primary brand colour used for actions, `accentInk` the
   text on that colour (its foreground; `#ffffff` only when the system says so); `fonts.heading`
   and `fonts.body` the families, `fonts.css` a Google Fonts stylesheet only when the font is
   free to use (a commercial font is left out and the page falls back to the system font, which
   you say); `logo` the primary logo for light backgrounds as a `data:image/svg+xml;base64,` (or
   PNG) URI, under 50 KB. A value the source does not give stays out.
4. **Show it** to the approver: the source, the colours with their role, the fonts and the logo,
   and say that every text colour is checked for contrast when a page uses it. On a yes, write
   `{design}` from the template with the source, who confirmed it and the date, and append its
   `{run-log}` row.
5. **None found, or the approver cannot open it now:** write `{design}` with
   `{"name": "", "fallback": true}`, add a `{gap}` line ("sin sistema de diseño de la
   organización: el tablero usa el tema neutro"), and say that the board will use a neutral theme
   until it is registered.

## Phase 3: the method inside the folder

A routine in the cloud cannot load a plugin: it follows only what it can read through the
connectors. So the method lives inside the folder, in `{method}`:

| Source | Copy in the folder |
|---|---|
| `certification-expiry-tracker/SKILL.md` | `{method}certification-expiry-tracker.md` |
| `directorio-freelancers-audit/SKILL.md` | `{method}directorio-freelancers-audit.md` |
| `production-daily-brief/SKILL.md` | `{method}production-daily-brief.md` |
| `templates/storage.md` | `{method-storage}` |

Each copy starts with one line, `Método: <skill> <versión>` (the version from the skill's
`## Version` heading; for `{method-storage}`, `Método: storage <versión>` with the version of the
plugin or package that shipped it), then a blank line, then the source file unchanged. The line
is an identifier the reports and the audit read, so it stays the same in both languages, like
the copied text itself.

**Copy, never retype.** With the drive mounted locally, copy each file byte for byte and add the
first line; then compare the copy with the source (same length plus the first line). Without a
local drive, create it through the Drive connector, read it back as `storage.md` says ("Reading a
file": the Drive download tool, then the local file it leaves; `read_file_content` returns the
Markdown escaped, or empty right after creation, so with only that tool unescape it and retry an
empty read once) and compare its length, its first heading and its last line with the source. An
empty or escaped read is not a mismatch to fix by writing again: read it the right way first. A copy that does not match is not left in
place: say which one, and write a `{gap}` line instead of scheduling a routine that would follow
a broken method. Write the versions in `{sources}` ("Método de las rutinas").

**Refreshing the method ("actualiza el método").** Run it after the plugin or package is
updated, when the audit report says a copy is behind the installed skill, or when the person
asks. It runs in the approver's session (only the approver edits `{method}`). For each of the
four files, compare the copy (without its first line) with the source. When they differ, rename
the old copy to `<skill>-<old version>.md` (it is never deleted), create the new one as above,
and add a dated line in the `{history}` of `{sources}` with both versions. Then bring the directory
up to the current contract, each step only when it is missing: the last three headers of
`{tab-state}` (`Quién`, `Superficie`, `Cambio`, or their English names) with one `update_values` on
that header row; the vocabulary block replaced by the one of the current root template of its
language, as in "Moving a 1.x directory", step 4; the Windows name of the zone in `{company}`; and
`{design}`, offered once ("registra el sistema de diseño"). Say in one sentence
which routines now follow which version. Then append the `{tab-usage}` row (see "The usage
row").

## Phase 4: the two routines

Create two scheduled routines in the cloud, with the literal prompts of `{sources}` after
filling the path (never paraphrase them: a routine follows only what its prompt names, and
skips any step the prompt leaves out). Routines are created from the Claude desktop app or at
claude.ai/code/routines, in the account that will run them, never from the phone.

| Routine | Account | When | Connectors it gets |
|---|---|---|---|
| The weekly review | the one chosen in the interview | weekly, the day and hour of `{sources}` | Google Drive, Google Sheets, Google Docs |
| The morning list | the production coordinator's | every working day, the hour of `{sources}` | Google Drive, Google Sheets, Google Docs, and Notion when `{sources}` names a proposals database |

1. **In the right account.** A routine belongs to the account that creates it and is never
   shared. When the session runs in another account, the person who owns the routine's account
   opens claude.ai/code/routines in theirs and pastes the prompt; guide each click. The person
   only confirms the slot.
2. **Only the connectors it uses.** When the platform attaches every connector of the account,
   remove the rest (mail, calendars, anything else): the routines write only inside the folder,
   so they have no reason to hold a tool that can write elsewhere.
3. **Its own cloud environment**, one per routine, named after the directory and the routine
   (for example "Directorio <organización>, lista de la mañana"), network access Limited, no
   extra domain, never shared with another routine, so changing another routine's rules never
   touches this one.
4. **Attach the connectors by hand, then confirm.** A routine created from a session can come
   out with no connector at all: the organization may not let a session assign them. Without
   them the routine cannot read or write the folder, not even its `{usage-failure}` row. Right
   after creating each routine, tell the person, in the directory's language, to open it in
   claude.ai/code/routines, click Edit, open Advanced settings, then Connectors, add the
   connectors of the table above with "Add connector" and save. Then ask them to read back what
   the routine page shows under "Runs with". Do not go on to Phase 5 until both routines list
   exactly their connectors.
5. **Write both routines in `{sources}`**: account, slot, environment and the date.

Explain in one sentence: the weekly review reads the sheet, writes the expiry report and the
audit report and its rows, and sends nothing to anyone; the morning list reads the sheet and
the Notion proposals, writes the day's list and its row, and never writes in Notion.

If the team has no certifications at all (a pool of editors, say), schedule the weekly review
anyway: a sweep that finds nothing leaves a one-line report, the audit still runs, and the first
certification someone adds is covered the next week without anyone remembering to set it up.

## Phase 5: the heartbeat

The first run is not left to the calendar, and "it works in the chat" does not prove a routine.
For each routine:

1. **Run it once by hand from the routine's own account** ("Run now" in claude.ai/code/routines),
   so it runs exactly as it will run alone: from the cloud, through the connectors, with the
   method in `{method}`.
   If the run says it could not reach Drive or Sheets, the connectors are missing: go back to
   step 4 of Phase 4 before anything else.
2. **Check the outputs together with the person**, read from the folder and the sheet, not from
   the routine's chat:
   - the weekly review: `{expiry-report}` for today, opening with `{for-each-role}`, every
     certification row in exactly one tier, and naming the method version; the `{audit-report}`
     for today; one `{tab-state}` row; its `{tab-usage}` rows with `{result-good}` and the
     method version;
   - the morning list: `{daily-brief}` for today, opening with `{for-each-role}`, saying in its first
     line, in the directory's language, that Notion was not read today if Notion did not answer
     (and then its `{usage-failure}` row); its `{tab-usage}` row.
3. **Run it a second time, the same day**, and show that it wrote nothing but `{tab-usage}` rows
   with `{result-no-change}` (two for the weekly review, the sweep's and the audit's; one for the
   morning list): no second report, no new `{tab-state}` row. If
   those two runs behave, each routine will do the same thing alone.

A run that leaves a `{usage-failure}` row is read with the person: the row says which step and
why. Fix the cause (a connector missing in the routine, a wrong path in the prompt, a method
copy that does not match) and run again; never edit the row.

If a certification lands in a tier the person did not expect, do not fix the row from here:
note what the sheet says, and let the coordinator correct it through `production-pool-roster`
("<persona> renovó su curso, vence el ...") so the change carries its trail.

## Phase 6: what the directory knows, and who can open it

### The inventory

The risk of a new directory is not being empty; it is being half full while someone trusts it as
complete, and staffing a shoot from it. Say it out loud, in the directory's language, without
technical words. Build it from the sheet and the folder, not from memory: count the rows of
`{tab-freelancers}`; the certification rows with a date and a document, with a date and no
document, and undated; the job types with principals and without; the people with a channel and
without; whether Notion was read; then list what is missing. Its shape:

> Tu directorio ya tiene: ocho fichas, cinco con sus certificaciones al día y con documento,
> una con un curso sin fecha y una con un curso sin documento; cuatro tipos de trabajo con sus
> principales; la revisión semanal y la lista de la mañana ya corrieron dos veces cada una.
> Todavía no tiene: el curso de seguridad de <persona> con fecha (sin fecha no cuenta), el
> documento del curso de <persona>, y nadie como principal para producción con dron fuera de una
> sola persona.
> Mientras eso siga así, cuando pidas un fotógrafo con curso de seguridad para mañana, <persona>
> no va a aparecer en la lista aunque diga que lo tiene. Eso es a propósito.

Write the same inventory in `{memory}`: one dated line per gap, each starting with `{gap}`,
appended to the `{memory}` Doc one by one as `storage.md` says ("Appending a line to a Doc":
`insertText` at the end of the body, then that paragraph set to normal text), so
`directorio-freelancers-audit` chases them from the first week.

### The permissions

**This step is mandatory and it is done in the browser.** The installation is not finished
until every person of the roles table has exactly the access of their role, applied by you and
read back. Say why in one sentence: the directory cannot tell who is writing to it, so the
Drive permissions decide who can change it, and a permission set by hand is a permission nobody
checked.

1. **Sign-in.** "Ahora pongo los permisos de cada persona. Abre Google Drive en el navegador con
   la cuenta de quien aprueba altas y bajas y dime cuando esté." The approver signs in; you
   never type a password or a code.
2. **The plan, before touching anything.** Build it from the roles table of `{company}` and the
   permissions table of `{sources}`, person by person and folder by folder, with each person's
   account, and show it as a short table: who, which role, what access in the directory folder,
   what access in `_config/` and `{method}`, plus the routines' accounts. Apply it only after
   one explicit yes from the approver. A no is not a skip: ask what is wrong, fix the roles
   table with the approver, and show it again.
3. **Apply it** in Drive's Share dialog, exactly as the plan says. Untick the notification
   email; never change General access to "anyone with the link"; never add anyone who is not in
   the roles table or a routine's account.
4. **`{method}`: only the approver edits. `_config/`: the approver and coordination edit**, as
   the permissions table of `{sources}` says. `{method}` holds the method the routines follow;
   `_config/` holds the roles, the rules and the message templates, which coordination corrects.
   Limiting a folder inside a shared drive depends on Google's limited-access folders: **check
   Google's official Drive Help documentation at install time** for whether this organization's
   edition offers it, and how. If it does: for each of the two folders, limit its access first,
   then right away add back everyone of the roles table and the routines' accounts with the access
   of that table (the approver as editor of both; in `{method}`, everyone else as viewer; in
   `_config/`, the coordinators as editors and everyone else as viewer). Limited access keeps only the people added
   directly, and a person who cannot read `_config/` gets answers without the rules. If it does
   not, write it in `{sources}` with its date and say the consequence: every editor of the folder
   (the routines' accounts included) can change the rules and the method by hand, and the rule
   that only the approver changes `{method}` rests on the trail (the agent asking who asks, the
   history, the audit).
5. **Read it back.** After each folder, open its Share list again and compare it with the plan,
   person by person. Report what was applied and **say every difference**, with Drive's own
   words for anything it refused.
6. **Only when Drive refuses a change** (a domain policy, an account outside the organization),
   and only for that change, give the person the exact click to do it, and write the refusal and
   its date in `{sources}`. Everything Drive accepted stays applied by you.

Say two limits plainly. `CLAUDE.md` sits at the root, so every editor of the folder can edit it;
the audit checks its marker and its vocabulary block every week. And **marking someone "do not
call" is a trail, not access control**: it keeps them off every shortlist with a dated reason,
and it does not stop anyone from calling them.

## Phase 7: the board, the phone and the close

1. **The board.** Run `directorio-freelancers-board` to publish the board (the shoots by stage,
   the candidates with the why, the proposals for the approver, the usage panel). The board
   belongs to the approver: it publishes only when the person in the session is the approver,
   because the page's owner is who decides the proposals. If the person installing is not the
   approver, do not publish it from here: name the step for the approver ("publica el tablero",
   in a session of theirs with this folder open) and write a `{gap}` line until it is done. The
   board writes its link in `{sources}`, its configuration in `{board}` and its own
   `{tab-usage}` row. The approver shares it with the coordinators; acting on it needs the
   Google Sheets connector and edit access to `{data-sheet}`.
2. **The claude.ai project, for the phone.** One project named after the directory whose
   instructions say where the folder is (the full Drive path) and to read its `CLAUDE.md` first,
   from the package's `claude-ai/PROYECTO.md` when it has one. On a Team or Enterprise plan the
   approver creates it once and shares it; on a Pro or Max plan each person creates their own
   with the same instructions. Say which applies. It reads; it writes only its usage row.
3. **The usage row of the installation** (below), appended last.
4. **What they can ask from now on**, in their language: "necesito un fotógrafo mañana a las 7
   en <lugar>, exige <certificación>", "<persona> dijo que sí", "agrega a <persona>",
   "<persona> renovó su curso", "¿quién sabe hacer X?", "¿qué certificaciones vencen?", "¿qué
   hay para hoy?", "muéstrame el tablero", "repara la ficha de <persona>", "a partir de hoy
   <persona> coordina producción", "organiza la carpeta". Then point to `{guide}`.

## Changing who holds a role

Trigger: "a partir de hoy <persona> coordina producción", "<persona> ya no aprueba altas", "agrega a
<persona> como consulta", "<person> coordinates production from today". A person new to the roles
table is a role change too.

**Only the approver applies it.** First know who is asking: if you do not already know in this
conversation, ask the name and look it up in the roles table of `{company}`.

- **Asked by anyone else:** apply nothing. Append a row to `{tab-proposals}`: `Fecha` today,
  `Tipo` `{proposal-role-change}`, `Persona` whose role changes, `Propuesto por` who asked,
  `Razón` the change in one line (from which role to which, and the reason they gave), `Estado`
  `{proposal-pending}`, the last two cells empty. Say in one sentence that the approver decides
  it on the board or in the chat, and that nothing changes until then.
- **Discarded by the approver** (in the chat, or found on the board): the row gets `Estado`
  `{proposal-discarded}`, `Decidido por` `<nombre> · AAAA-MM-DD` and the reason in `Decisión`.
  Nothing else changes.
- **Asked by the approver, or an approved `{proposal-role-change}` row whose `Decisión` is
  still empty** (look for them every time this skill runs in the approver's session):
  1. Show the change: the roles table before and after, and the permissions plan it implies
     (who gains or loses access in the folder, `_config/` and `{method}`). One yes covers both.
     If the change would leave no approver or no coordinator, say so and stop.
  2. In `{company}`: move the old roles table under `{history}` with the date, who asked and
     the proposal row if there is one, then write the new table under its `{current-since}`
     line. In `CLAUDE.md`: replace the table in "who works with me" with the same rows (its old
     version is the one just kept in `{company}`'s history). Never touch the vocabulary block.
  3. Apply the permissions plan in the browser and read it back, exactly as Phase 6.
  4. The routines: when the coordinator who owned the morning list changes, the new coordinator
     creates their own morning list in their account (Phase 4, in their session, then the
     heartbeat), and the previous one pauses theirs; nobody can do either for someone else's
     account. Update the routines table of `{sources}`.
  5. Write `Estado` `{proposal-approved}`, `Decidido por` `<nombre> · AAAA-MM-DD` (the
     approver and the day they approved; keep what the board wrote if it is already there) and
     `Decisión` (the date it was applied and what changed) in the proposal row; a change the
     approver asked directly gets a new row already decided, so every role change leaves its
     row.
  6. Append the usage row.

## The usage row

Every use of this skill appends exactly one row to `{tab-usage}` at the end, including when it
fails: `Fecha y hora` now with the directory's offset, `Qué` `{usage-setup}` (the installation, a
role change, a method refresh), `Quién` the person in the session, `Superficie` `{surface-code}`, `Resultado`
`{result-good}`, `Conteos` short `clave=valor` pairs in the directory's language saying what the
setup did (`instalacion=1 fichas=8 certificaciones=11 huecos=3`, `cambio-de-rol=1`,
`metodo=2.1.0`), `Versión del método` `directorio-freelancers-setup 2.1.1`. A step that failed
appends `{usage-failure}` with `{result-failed}` and the step in `Conteos` before stopping. The
row never carries a freelancer's data. Before `{data-sheet}` exists there is nowhere to write it:
an installation that fails before Phase 2b says so in the chat only.

## Demo mode: seed the fictional production company

Trigger: "puebla el directorio con la productora de ejemplo", "seed the demo production
company", or a person who wants to learn or demo before having a real pool. Everything in
`demo/` is invented and marked fictional, so it can be shown to anyone.

1. **Pick the language of the demo.** It is the language of the person's directory when they
   have one (the `lang:` line of its vocabulary block). Without a directory, ask the same
   explicit question as the installation, but say that this answer is only for the demo and
   does not fix the language of a future directory. Never copy one language and translate on
   the fly.

   | Language | Copy from | Into Drive as |
   |---|---|---|
   | Spanish | `demo/es/directorio/` | `Directorio (demo)/` |
   | English | `demo/en/directory/` | `Directory (demo)/` |

2. Copy it into the person's Drive, **next to** their real directory if they have one, never
   inside it. Copy, never retype.
3. Do not edit the copied files. The demo runs in `write-mode: markdown`: its tabs are CSV files
   under `{data-folder}`, its cards and requests Markdown, and its vocabulary block carries
   `demo-today`, the date every skill uses as today so the story reads the same any day. The
   demo has no data sheet to create, no routine to schedule and no permission to apply.
4. Say what to try, in order and in the demo's language, exactly as `demo/README.md` lists it,
   one step per thing the directory does (the bridge case, the answers, who knows what, the
   sweep twice, the morning list, the board, a card repair, a role change, a proposal for the
   approver).
5. **Do not save the demo folder to memory.** The `directorio-freelancers: <path>` entry is for
   the organization's real directory only; pointing it at the demo would make Phase 0 of the
   real install find "an existing directory" and refuse to create the company's own.
6. When they are done, offer to delete the copied demo folder, with their confirmation; nothing
   else references it, and the seed in `demo/` is never touched. Right after, offer the real
   installation in one sentence ("¿Ahora configuramos el directorio de tu empresa?").

## Moving a 1.x directory

Only on the person's yes, in the approver's session, nothing deleted:

1. Phase 1 steps 6 to 8 (connectors), and the move to a shared drive if the folder is in "My
   Drive" (the folder is moved, never copied, so its links keep working).
2. Create `{data-sheet}` (Phase 2b, step 3). For each card, append its row to
   `{tab-freelancers}` from its old data block and one row per line of its old certifications
   table to `{tab-certifications}`; read the rows back and compare them with the cards.
3. Create each card as a Doc next to the Markdown file, with `{card-data}` as the one line;
   rename the old file with the suffix `-1x` so nothing points to two cards. The same for the
   memory: create the `{memory}` Doc from the old `memoria.md` / `memory.md` content, every line
   kept, and rename the old file with `-1x`. Open requests: one
   row in `{tab-productions}` each, with the stage their old state implies.
4. Replace the vocabulary block of `CLAUDE.md` with the one of the current root template of its
   language (generated, copied as it is). The old index and state files stay where they are; the
   audit reports them as retired and never deletes them.
5. Phases 3 to 7 as in a new installation.

## Migrating a leftover 1.x file

Trigger: "migra los archivos 1.x", "migrate the 1.x files", or the line of the audit report that
points here. The directory is already 2.0.0 (its block has `write-mode` and `{data-sheet}` exists)
and the audit found a retired 1.x file in it. Only in the approver's session, on a yes, nothing
deleted:

1. Re-read the file and the tabs it touches.
2. By kind:
   - **The index** (`salidas/directorio.md` / `outputs/directory.md`): its values are a copy of the
     cards and the tabs, so nothing moves. Rename it with the suffix `-1x`.
   - **The JSON watermark** (`_estado/ultimo-barrido.json` / `_state/last-sweep.json`): nothing
     moves either; never write a `{tab-state}` row from it (the next sweep writes the first one and
     says so). Rename it with the suffix `-1x`.
   - **A card's certifications table or fenced data block**: hand the card to
     `production-pool-roster` ("Migrating a 1.x card"), which moves the values to
     `{tab-freelancers}` and `{tab-certifications}` with a history note and no duplicate rows.
   - **1.x keys in the vocabulary block**: replace the block as in "Moving a 1.x directory", step 4.
3. A rename is Drive's rename: the file keeps its content and its link. A rename the connector
   refuses is said, and the file stays as it is.
4. Say what was migrated and what the next audit will still report, then append the usage row
   (`{usage-setup}`, `migracion=<n>`). A file renamed with `-1x` is not a finding any more.

## Error handling

- **Drive not mounted locally:** nothing is missing; the connectors reach the folder, on the
  computer and in the cloud.
- **The agent's copy inside a synced folder:** Phase 0; move it before going on.
- **A required connector not authorized:** go back to Phase 1, step 6. Without Sheets or Docs
  the directory can read but not record; say so and ask for the missing click before going on.
- **Notion declined or not answering:** nothing breaks; the morning list says "Notion no se leyó
  hoy" in its first line and leaves its `{usage-failure}` row.
- **Calendar declined or absent:** the request drafter reads the date from the person and writes
  "no se leyó" in the calendar line of each request.
- **No shared drives in the plan:** Phase 1, step 3; the consequence is written in `{sources}`.
- **Limited access not available, or Drive refuses a permission:** Phase 6; written in
  `{sources}` with its date, never worked around.
- **Plugin missing its templates:** see "Where the pieces are".
- **The person gets lost on a web step:** ask for a screenshot and guide from what they see.

## The failure to watch for

Three shortcuts look like progress and leave a directory that does not run alone. Rewriting a
routine prompt "more clearly" drops a step the routine then skips: copy the literal prompt and
fill only the path. Handing the person a list of permissions to apply "later" leaves a folder
anyone or no one can open: apply them, read them back and say what differs. Declaring the
routines alive because the chat ran the skill proves nothing about the cloud: run each routine
from its own account, twice, and read what it left in the sheet.

## Done means

- The language was asked first and answered; one folder in a shared drive (or the reason it is
  not, in `{sources}`) with the marker on line 1 of its `CLAUDE.md` and the generated vocabulary
  block at its end, `write-mode: native`, every name in that language, nothing from the other
  set.
- `{company}` has a roles table with at least one production coordinator and exactly one
  approver, or the missing approver is the first gap; no rule in `CLAUDE.md` names a person
  where it should name a role.
- `{data-sheet}` with its seven tabs and the headers of `storage.md`, read back; one card Doc
  per freelancer the team named, with its row in `{tab-freelancers}` and its certifications in
  `{tab-certifications}`; every limit a constraint, every reliability line a dated fact, every
  certification dated or `{tier-undated}`.
- `{design}` holds the organization's default design system, read from its source and confirmed
  by the approver, or `"fallback": true` with its `{gap}` line; never another brand.
- `{rules}`, `{certifications}`, `{message-templates}` and `{sources}` filled from the
  interview (the full Drive path, the routines, Notion or "none", the calendar), every gap
  marked, not guessed.
- `{method}` holds the three skill copies and `{method-storage}`, each starting with its
  `Método:` line, compared with the source.
- The full Drive path saved to memory; the demo never saved.
- Both routines scheduled with the literal prompts, in their accounts, with only their
  connectors; each run by hand from its account, and its second run the same day leaving only a
  `{result-no-change}` row.
- The inventory said, one `{gap}` line per gap in `{memory}`; the Drive permissions shown as a
  plan, applied with one yes in the browser and read back, with every difference said,
  `{method}` limited to the approver and `_config/` to the approver and coordination, or the
  reason they are not written in `{sources}`.
- The board published from the approver's session and its link in `{sources}`, or its step
  named for the approver with a `{gap}` line; the claude.ai project explained.
- One `{tab-usage}` row for the installation.
- The person never typed a command, never created a folder, and never heard the name of a
  tool.
