# Directorio de freelancers

The **production freelancer directory** of a small production company or agency, run by Claude on top of a Google Drive shared drive: one card per freelancer (what they are good at, what not to ask of them, which certifications they hold and when they expire, how they have delivered, which channel and language to write them in), the shortlist and the messages for every shoot, a board where the coordinator approves who to ask, a morning list of what matters in each project, and a weekly review of certifications and of the directory itself that runs alone. Usable from Claude Code (desktop app, Code tab) to work and from the claude.ai project to consult on the phone, against the same folder.

## What it does

- **Keeps one card per freelancer** (`production-pool-roster`): creates or updates a card from a sentence ("agrega a Ariel, director de fotografía, Messenger, inglés, curso de alturas vence el 2027-03-15") or a pasted list, answers "who can edit with care" with the card and its source, and repairs a card that broke ("repara la ficha de Greta"). Reliability is written as dated facts the team stated, never a score; a limit dictated as a personal condition is rephrased as the assignment constraint it implies. Additions and do-not-call requests wait for the approver.
- **Tracks certifications about to expire** (`certification-expiry-tracker`): the weekly routine writes the report by tier (expired, 7, 30, 60 days, undated, no supporting document), opening with what each role has to do, and answers "who holds a valid heights course on that date". Valid means it expires after the shoot's date; undated never counts.
- **Drafts the availability request** (`availability-request-drafter`): from "tomorrow 7:00, the beams of a bridge, safety course required" it writes the shortlist in the team's priority order with a reason per name (certification on the date, dated track record) and per exclusion, one message per person in their channel and language, and, as the team reports back, who answered when, who got it, and the invite text for a person to send.
- **Leaves the morning list** (`production-daily-brief`): every working day, in the coordinator's account, what matters in each project today and tomorrow, who has not answered, certifications that expire before the shoot, and the proposals in Notion that do not match the shoots in the sheet (Notion is read only and optional).
- **Shows the board** (`directorio-freelancers-board`): a page with one column per stage of a shoot, the candidates with the why, approve or discard buttons, the proposals waiting for the approver, and the usage panel (runs per week, who uses it and from where, failures, days since the last good run).
- **Keeps itself in order** (`directorio-freelancers-audit`): runs inside the weekly routine after the sweep; chases pending proposals, shoots stuck past their date, failed runs, a stale method copy, broken cards, and polices the agent / context separation.
- **Installs itself** (`directorio-freelancers-setup`): "quiero instalarlo" creates the shared drive folder, the data sheet and the cards, interviews the organization, copies the method the routines follow, schedules the two routines and runs each twice, applies the Drive permissions with one yes and re-reads them, and publishes the board. The user never runs a command or creates a folder.

## How the directory gets populated

Four ways, each with the name and date of who gave the information: the setup interview (the pool as the team knows it today, specialty by specialty); an existing list pasted in the chat (the agent turns it into cards; it never reads WhatsApp or Messenger groups); every request and every shoot (who answered, how fast, who got it, how they delivered); and the production coordinator correcting a card in the chat, with the agent re-reading before it writes.

## Where the data lives

What changes lives in one Google Sheet, `directorio-datos`, with seven tabs (freelancers, certifications, productions, candidates, proposals, usage, state), and in one Google Doc per card and per request. Reports are Markdown files created once with their date in the name. Nothing is rewritten in place, because a cloud routine writes only through connectors and the Drive connector cannot change an existing file. The details are in [templates/storage.md](templates/storage.md).

## The three layers

| Layer | Where it lives | Shared |
|---|---|---|
| The engine (skills, templates, routine prompts, board page, demo) | this plugin | yes, 100 percent agnostic |
| The organization's context (`CLAUDE.md`, `_config/`, the memory file, the method copy) | the organization's own shared drive folder | no |
| The organization's records (the data sheet, cards, requests, reports) | the same folder | no |

## Installation

In Claude Code (desktop app, Code tab), with an empty normal folder of the computer open as the project (never inside Google Drive or OneDrive: the directory lives in the organization's shared drive and the agent reaches it through the connectors), paste this and approve the permission prompts:

> "Instala el directorio de freelancers de producción de mi empresa. Viene del marketplace AlgortimoTD/molt-agents, plugin directorio-freelancers. Deja listo todo lo que necesite para funcionar y avísame cuando esté, sin explicarme los detalles técnicos."

When it answers "listo", say **"quiero instalarlo"**. `directorio-freelancers-setup` takes over.

To consult from the phone, the setup creates a claude.ai project that reads the same folder; it only consults and never changes the directory.

## User guide

For the people who use the directory: [docs/user-guide.html](docs/user-guide.html), in Spanish and English. Its source is [docs/user-guide.json](docs/user-guide.json), built with the `orb-agent-user-guide` skill; regenerate it with that skill, never by hand.

## Try it with the demo production company

Say **"puebla el directorio con la productora de ejemplo"** or **"seed the demo production company"**: a fully fictional production company ([demo/](demo/README.md)), in Spanish or in English, with eight freelancer cards whose certifications cross every expiry tier, five shoots in different stages, a proposal waiting for the approver, six weeks of usage, and a fictional Notion export. The demo has a fixed "today" (2026-10-06) so it tells the same story any day. Delete the folder when done.

## Languages

Spanish and English. The setup asks the language first and creates the directory in it. Each freelancer's card also records that person's language, and the messages come out in it.

## Requirements

None on the computer. Connectors: Google Drive, Google Sheets and Google Docs (required, in every account that works with the directory and in the routines' accounts), Notion (optional, read only: the proposals), Google Calendar (optional, read only: the shoot's date and clashes). Two scheduled routines.

## What it does NOT do

It does not write to the freelancers: there is no WhatsApp or Messenger connector, and the messages are drafts a person pastes and sends. It does not book, hire or pay crews; the calendar invite is sent by a person with the text the agent leaves. It does not write in Notion. It does not rate a person without the team's criteria: it writes the dated facts the team states, and the judgment stays with the team.
