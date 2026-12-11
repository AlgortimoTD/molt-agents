# Team onboarding session: install the freelancer directory, seed it, demo it

A two-hour hands-on session for a team that will install the **directorio-freelancers** agent on their own computers, populate it with the fictional demo production company, run the use cases, and leave able to demo it to a prospect. Facilitator: whoever built the agent. Attendees: 3 to 8 people, each with their own laptop.

## Before the session (the day before)

Each item is the attendee's own click; Claude cannot do it for them:

1. A Claude account with **Claude Code** access, signed in on the **Claude desktop app** (the Code tab visible next to Chat). Nobody opens a terminal at any point.
2. **A Google account** with the Google Drive, Sheets and Docs connectors in Claude. Google Drive for Desktop is optional: the agent reaches the directory through the connectors, and its own copy never goes inside a synced folder. Ideally a Google plan with **shared drives**: the directory lives in one so `_metodo/` can be limited to the approver and `_config/` to the approver and coordination. Without shared drives the setup still installs, in "My Drive", and writes the consequence down.
3. **A browser Claude can drive**: Claude in Chrome, or the Claude app's own browser. The setup applies every role's Drive permissions with it and stops without one.
4. Optional: a **Notion** account with a proposals database, only for whoever wants to see the Notion cross-check of the morning list on a real installation (the demo uses a fictional export instead).
5. Nothing else. The directory has no local dependencies. The repository `AlgortimoTD/molt-agents` is public, so no GitHub account either.

## Agenda (120 minutes)

| Block | Minutes | Outcome |
|---|---|---|
| 1. What it is | 10 | Facilitator demo on the demo company: one shoot staffed from the request to the invite text, the morning list, the board with its usage panel. The three layers and the two routines explained. |
| 2. Install | 25 | Every laptop has the plugin, a directory folder in a shared drive with its data sheet, and has run "quiero instalarlo" up to the heartbeat of both routines. |
| 3. Seed the demo company | 5 | "puebla el directorio con la productora de ejemplo": eight cards whose certifications cross every tier, five shoots in five stages, a proposal waiting for the approver, three weeks of usage rows, and the bridge shoot waiting to be staffed. |
| 4. Use cases | 50 | Each attendee runs at least seven of the eleven use cases below on their own machine, including the morning list and the board. |
| 5. Surfaces, routines and the board | 15 | Facilitator shows the claude.ai project from the phone, the two routines in claude.ai/code/routines with their usage and state rows, and the board's usage panel. |
| 6. Sales script | 15 | The five-minute pitch, the objections, and who will run the first prospect demo. |

## Block 2: install (zero commands, everything from the Code tab)

1. In Google Drive, open the shared drive the team uses for production (or create one, with the approver as manager), create the directory folder inside it (for example `Directorio de producción <empresa>\`) and mark it available offline. The setup can also create the folder itself and read its full path back.
2. Open the Claude desktop app, **Code** tab, *Open project*, pick that folder.
3. Paste this message in the chat and approve the permission prompt(s):

   > Instala el directorio de freelancers de producción de mi empresa. Viene del marketplace AlgortimoTD/molt-agents, plugin directorio-freelancers. Deja listo todo lo que necesite para funcionar y avísame cuando esté, sin explicarme los detalles técnicos.

   Click alternative: `/plugin`, Marketplaces, Add, `AlgortimoTD/molt-agents`, Discover, directorio-freelancers, Install.
4. In the same chat say **"quiero instalarlo"**. `directorio-freelancers-setup` takes over, in seven steps the person hears in one sentence:
   - the language first (final, and every folder, file, tab and state ends up named in it);
   - the shared drive, the root folder with its full Drive path read back, and the Google Drive, Google Sheets and Google Docs connectors (required), plus Notion and Google Calendar when the team uses them (read only);
   - the interview: who coordinates production, who approves additions and removals (exactly one), who only views; the pool person by person; the job types with their principals and preferred person, mode and wait window; the certification each job type requires and the notice tiers; the tone per channel; the day and hour of the weekly review and of the morning list; the Notion proposals database or "none";
   - the data sheet `directorio-datos` with its seven tabs (`freelancers`, `certificaciones`, `producciones`, `candidatos`, `propuestas`, `uso`, `estado`), one Google Doc per card, and the operating guide copied into `salidas/`;
   - the method copied into `_metodo/` (the three SKILL.md files the routines follow plus the storage contract, each with its `Método:` version line), because a cloud routine cannot load a plugin;
   - the two routines scheduled with their literal prompts (the weekly review in the chosen account, the morning list in the coordinator's), each with only its connectors and its own environment, then **run twice by hand from their own account**: the first run leaves its reports and rows, the second leaves only a `sin cambios` usage row;
   - the inventory of what the directory knows and does not, one `Hueco:` line per gap in `memoria.md`; then the Drive permissions shown as a plan per person, applied in the browser with one yes from the approver and read back, every difference said; then the board published from the approver's session.

   It closes with the claude.ai project for the phone (on Team or Enterprise the approver creates it once and shares it; on Pro or Max each person creates their own with the same instructions) and the list of phrases to try.

After a release, ask in the chat: *actualiza el plugin directorio-freelancers*, then the approver says **"actualiza el método"** so the routines follow the new version (the old copies are renamed with their version, never deleted).

## Block 3: the demo company

"puebla el directorio con la productora de ejemplo" copies Faro Norte Producciones (fully fictional, every Markdown file marked DOCUMENTO FICTICIO) next to the real folder, never inside it, and never saves it to memory. The demo runs in markdown mode: each tab of the data sheet is a CSV file with the same name and columns under `datos/`, cards and requests are `.md` files, and its `CLAUDE.md` fixes `demo-today: 2026-10-06`, so the story reads the same any day it is shown. The last weekly review ran on 2026-09-29, neither routine has run today, Inés Robledo's addition has waited for the approver since 2026-09-24, and the Notion export holds a proposal approved with no shoot and a rejected one whose shoot is still to staff. The eight cards are built so that the bridge case exercises every rule: a preferred person with two valid certifications, a second principal who writes in English and whose course expires within the week, a third principal whose course expired, a non-principal who does the job with no document on file, one undated course, one paused person. The demo has no sheet to create, no routine to schedule and no permission to apply. Details in `demo/README.md`.

## Block 4: the eleven use cases (phrase, then what appears)

| # | Say | What appears |
|---|---|---|
| 1 | "necesito un fotógrafo mañana a las 7:00 para las vigas del puente nuevo en la vía norte, exige curso de seguridad en obra" | a new file in `solicitudes/` with the shortlist Ariel (1), Bel (2), Greta (3) and the reason for each position plus their dated facts; Dani excluded (course expired 2026-09-28) and Fausto excluded (undated course); three drafts, two in Spanish for Messenger and WhatsApp and one in English; an empty answers section; a row in `producciones.csv` at `candidatos propuestos`, three rows in `candidatos.csv` (Greta with the no-document alert) and a usage row |
| 2 | "aprueba a Ariel y a Bel", then "Ariel no puede; Bel dijo que sí a las 3:40" | the stage moves to `aprobado`; both answers logged with the time, Bel under "Quién quedó", the invite text drafted for a person to send, one dated fact on each of the two cards, the stage moved to `confirmado`. Skip the approval and the directory asks whether to approve Bel before giving her the job |
| 3 | "¿quién edita con detalle?" then "¿quién hace gráficas con texto?" | Emma Loiza with her card and the date as source; then Ariel excluded by his constraint, cited without repeating how it was first said |
| 4 | "corre el barrido" | `salidas/vencimientos-2026-10-06.md` opening with "Lo que le toca a cada rol" (the renewals and documents to ask for, Inés's addition for the approver): Dani expired, Bel within 7 days, Ariel's safety course and Fausto's heights course within 60 days, Fausto's safety course undated, Greta's safety course with no document; a new row in `estado.csv` (the watermark moves to 2026-10-06) and a usage row. Run it again: nothing changes but one usage row with `sin cambios` |
| 5 | "Dani renovó su curso de seguridad en obra, vence el 2027-09-28" | a new row in `certificaciones.csv` (`sin soporte` until the file arrives), the old row marked `reemplazada` and never deleted, a dated line in the card's history, the certificate asked for; a new bridge request now shortlists Dani again |
| 6 | "organiza la carpeta" | the audit report in `salidas/auditorias/` opening with each role's part: Inés's addition chased with its age, the two open gaps of `memoria.md`, the closed and unfilled shoots checked, nothing deleted. In a real installation the weekly routine runs it right after the sweep |
| 7 | "¿qué hay para hoy?" | `salidas/lista-2026-10-06.md` opening with three lines at most for the coordinator (the cooperative video approved in Notion with no shoot, the pier 3 shoot still to staff although Notion rejected it) and Inés's addition for the approver; then today and tomorrow per project, the supplier forum confirmed with Dani, the Bahía tower candidates undecided with Greta's alert, Bel's course expiring before the shoots of 2026-10-14 and 2026-10-20. The header says the Notion export stands in for Notion in the demo. Ask again: one usage row and nothing else |
| 8 | "muéstrame el tablero", then approve a candidate on the page | a page labeled DEMO with the shoots in their seven stage columns, the candidates with their why and Greta's alert, the proposals for the approver, and the usage panel on top: runs per week, who uses it and from where, one failure (the morning list of 2026-10-02, Notion not read), shoots created and closed, what waits for a person, days since the last good weekly run. Approving on the demo page changes only the page |
| 9 | break `freelancers/greta-molano.md` by hand (delete `## Límites de asignación` and the pointer line under `## Datos`), then "repara la ficha de Greta" | the repair proposed as one numbered list; after "sí", the card rebuilt with its seven sections in order, no text lost, the replaced text under `## Historial` with the date and who confirmed, her row in `freelancers.csv` untouched, and a usage row |
| 10 | as Mateo Salcedo (the approver): "a partir de hoy Nora coordina producción" | the roles table before and after and the permissions plan it implies, one yes, then `_config/empresa.md` updated with the previous table in its history and an already decided `cambio de rol` row; in the demo no permission is applied. Said by anyone else, it becomes a `cambio de rol` row `por aprobar` in `propuestas.csv` |
| 11 | as Lucía Arredondo (the coordinator): "Hugo no vuelve" | a `no volver a llamar` row `por aprobar` in `propuestas.csv` with her reason, Hugo's card and row untouched until the approver decides; the proposal shows on the board and in the next morning list |

Optional: edit a card by hand in Drive without breaking it, and watch the audit ask the coordinator to confirm the change instead of reverting it.

## Block 5: surfaces, routines and the board

Two surfaces and two routines, nothing else. **Claude Code** in the desktop app (Code tab) with the folder open is where the team works: requests, cards, renewals, repairs, the board, the audit on demand. The **claude.ai project** (web and phone) is where people look things up; it reads the folder and the sheet through the connectors and writes only its own usage row, when it can write to Sheets. The **two routines** run in the cloud with every computer off and follow the method copied in `_metodo/`: the weekly review (the sweep, then the audit, each creating its dated report once, plus one `estado` row and the usage rows) and the morning list (every working day in the coordinator's account, reading Notion when a proposals database is named and never writing there; when Notion does not answer, the list says so on its first line and leaves a `falla` row). Show how to tell a routine ran: the dated report, the `estado` and `uso` rows naming the method version, and the board's days since the last good run. The **board** reads the sheet live, writes only the decision cells (candidates for the coordinator, proposals for the approver who published it), and the next run applies what was decided. Google Calendar enters read-only: the shoot's date and clashes; the invite is sent by a person. Contract: people edit the cards and the agent re-reads before it writes; nothing is deleted; reliability is dated facts, never a score; limits are assignment constraints, never diagnoses; nothing leaves the agent toward the freelancers, the calendar or Notion.

## Block 6: the five-minute pitch

1. The problem: whom to call for which job, who holds a valid safety course and who delivers on time lives in two heads; staffing a shoot is messaging everyone and waiting; when one of those two people is out, the pool is out with them.
2. Demo 1 (1 min): "a photographer tomorrow at 7, safety course required" becomes a shortlist in the team's order with the reasons, the exclusions with theirs, and one message per person in their channel and language; the coordinator approves whom to ask on the board.
3. Demo 2 (1 min): "Bel said yes at 3:40" becomes the log, who got it, the invite text and a dated fact on her card.
4. Demo 3 (1 min): the morning list that is waiting before anyone asks (what happens today and tomorrow, who has not answered, whose course runs out before the shoot, the Notion proposals that do not match), and the weekly report of certifications about to expire, both opening with what each role has to do.
5. Demo 4 (1 min): the board's usage panel: the routines ran every week, who uses the directory and from where, what waits for a person.
6. The three layers: the engine is shared and agnostic; the organization's rules, cards and requests never leave its own Drive.

Objections that come up, with the one-line answer grounded in the agent's rules:

- **"It does not send the messages, so what is the value?"** The value is the list: who can, in your order, filtered by the certification the job requires on that date, with the message already written in each person's language. Sending is one paste; deciding whom to ask was the hour.
- **"Our people are on WhatsApp groups."** Exactly where the drafts go: each card records the group or profile the coordinator uses, and the message comes out ready for that channel. The agent reads no group; the team pastes.
- **"We do not have certificates on file."** Then the first sweep shows it: every course without a date is "sin fecha" and never counts as valid, every course without a document is "sin soporte". The directory is how the file gets built, one card at a time.
- **"How do we know it keeps running?"** Every run leaves a row with its method version, a failure leaves a row saying which step and why, and the board shows the days since the last good run and marks it when a week is missed.
- **"Our proposals live in Notion."** The morning list reads them, read only, and flags an approved proposal with no shoot or a shoot whose proposal was rejected; if Notion does not answer, the list says so on its first line instead of staying quiet.
- **"What if the coordinator leaves?"** The criteria that lived in their head are in the cards and the rules, with dates and authors; the approver hands the role over with one phrase, the permissions follow, and the new coordinator schedules their own morning list.
- **Privacy.** Nothing of the organization in the engine; the cards describe third parties, so limits are written as assignment constraints and reliability as facts, never diagnoses or scores; the folder's Drive permissions, applied and read back at install, decide who can read and edit.
