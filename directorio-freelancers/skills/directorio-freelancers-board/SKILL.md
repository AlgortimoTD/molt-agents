---
name: directorio-freelancers-board
description: >-
  v1.1.0 · Publish the productions board of a freelancer directory (directorio-freelancers): a
  Claude artifact, like a Trello board, that reads the directory's data sheet live with the
  viewer's Google Sheets connector. One column per stage of a shoot; each card shows date,
  project, role, the Notion proposal link and the candidates with the why and a certification
  alert, with approve and discard buttons for the coordinator; the approver decides the pending
  proposals on the same page. On top, the morning list of the day and the usage panel: runs per
  week, who uses the directory and from where, failures, shoots created and closed, what waits for
  a person, days since the last good run. The page writes only the decision cells; the next run
  applies them. In the demo it shows the fictional demo company's data and decisions change only the
  page. It wears the organization's own design system (colours, fonts, logo) from the directory's
  design file, never the brand of whoever built the agent, with a neutral theme when there is none.
  Triggers: "muéstrame el tablero", "publica el tablero", "dónde apruebo a los candidatos",
  "cómo va el directorio", "show me the board", "publish the board", "where do I approve the
  candidates", "how is the directory doing". [v1.1.0]
---

# directorio-freelancers-board

## Version 1.1.0

A directory that works quietly is a directory nobody can point to. The coordinator sees a list
in the morning and a request now and then, but not that the sweep ran eight Mondays in a row, that
four shoots were staffed this month, or that two candidates have been waiting for a decision since
Thursday. The board makes that visible without anyone counting, and it is where the coordinator
approves whom to ask and the approver decides what waits for them. It reads the same sheet the
skills write, so it never tells a different story, and it only marks cells: the next run applies
what was decided.

## What it reads, what it writes and what it needs

The page is the plugin's `tablero/tablero.html` (two levels up from this file, next to
`skills/`), with its demo data `tablero/tablero-demo.es.json` and `tablero/tablero-demo.en.json`.
It never changes per organization. What changes is a small configuration file, `{board}`, published
next to it as `tablero-config.json`. The page reads seven tabs of `{data-sheet}` with the viewer's
Google Sheets connector (`get_values`), on opening and every five minutes while open:

| Tab (key) | What the page shows |
|---|---|
| `{tab-productions}` | the cards: one per shoot, in the column of its stage (`Etapa` / `Stage`) |
| `{tab-candidates}` | the candidates of each card, in `Orden`, with `Por qué`, `Alerta`, `Decisión`, `Respuesta` |
| `{tab-certifications}` | only to recompute the candidate's alert live, with the request drafter's rule and no other: a required `{cert-current}` certification that expires within 7 days after the shoot's date, or has no document (`{tier-unsupported}`). An expired or undated one never reaches the shortlist, so it is not an alert. The `Alerta` cell, as the drafter wrote it, is always shown |
| `{tab-freelancers}` | each candidate's card link and status (a paused or do-not-call person is marked) |
| `{tab-proposals}` | the proposals: `{proposal-pending}` first, then the decided ones |
| `{tab-usage}` | the usage panel |
| `{tab-state}` | days since the last good weekly run (only `{run-weekly}` rows; the change log and session rows are left out of the panel) |

It writes, with `update_values`, **only these cells**, the ones the storage contract gives the board:

- `Decisión` / `Decision` and `Decidido por` / `Decided by` of a `{tab-candidates}` row
  (`{decision-approved}` or `{decision-discarded}`). The decision on a candidate belongs to
  coordination only, as the storage contract says: the page writes the cells for any viewer whose
  Google account can edit the sheet, and a run applies them only when the name in `Decidido por`
  holds `{role-coordinator}` in `{company}` (a decision by anyone else, the approver included,
  stays listed as waiting for the coordinator). A viewer with read access on Drive gets the
  connector's permission error and the page shows it.
- `Estado` / `State`, `Decidido por` / `Decided by` and `Decisión` / `Decision` of a
  `{tab-proposals}` row (`{proposal-approved}` or `{proposal-discarded}`, with the reason in
  `Decisión`, required to discard), **only when the viewer is the approver**. The page knows it the
  way the operating brain's owner pages do: the approver publishes the board, so the approver owns
  the artifact, and the page asks the `user` capability whether the viewer owns it
  (`isOwner`). Anyone else sees the proposals and no buttons.

`Decidido por` is written as `<viewer's name> · <YYYY-MM-DD>` (the name from the `user` capability,
the date in the directory's time zone). A run that applies a decision reads the name before ` · `
and checks it against the roles of `{company}` before applying it: the page checks once, the run
checks again.

The page never writes a stage, a card, a certification or a usage row; it never reads Notion (the
card shows the link in `Propuesta (Notion)`; the Notion state is in the morning list); it never
sends anything.

It needs:

- `write-mode: native` (a markdown directory has no sheet: offer the demo instead);
- Claude Code with the Artifact tool (without it, say that the board runs only as a Claude artifact
  and stop: a downloaded file cannot read the sheet);
- the approver as the person publishing (next section);
- for every viewer, the Google Sheets connector in Claude and access to `{data-sheet}` through the
  Drive permissions of `{sources}`: readers read, editors decide.

## Who publishes

**The approver**, from their own Claude account. The proposals column trusts the artifact's owner,
so whoever publishes can decide proposals. Before publishing live, know who is asking (from the
conversation, or ask the name once) and find them in the roles table of `{company}`. If they are not
the approver, publish nothing. "Muéstrame el tablero" from them is answered with the existing link
in the Tablero / Board section of `{sources}` when there is one; when there is none, say in two lines
that the approver publishes it and why, and offer the demo. When one person holds both roles, that
person publishes.

## The configuration

`{board}` holds identifiers and vocabulary names only: no person, no freelancer, no client, no
content. Its shape, exactly (the page reads these keys and no others):

```json
{"lang": "es",
 "directory": "<directory name>",
 "mode": "live",
 "today": "<demo only>",
 "timezone": "<IANA zone of {company}>",
 "spreadsheetId": "<id of {data-sheet}>",
 "tabs": {"freelancers": "", "certifications": "", "productions": "", "candidates": "",
          "proposals": "", "usage": "", "state": ""},
 "states": {"stageToStaff": "", "stageProposed": "", "stageApproved": "", "stageConfirmed": "",
            "stageInProduction": "", "stageClosed": "", "stageUnfilled": "",
            "decisionProposed": "", "decisionApproved": "", "decisionDiscarded": "",
            "proposalPending": "", "proposalApproved": "", "proposalDiscarded": "",
            "resultGood": "", "resultNoChange": "", "resultFailed": "",
            "usageQuestion": "", "usageSweep": "", "usageAudit": "", "usageBrief": "",
            "usageRequestOpen": "", "usageRequestUpdate": "", "usageRequestClose": "",
            "usageCard": "", "usageSetup": "", "usageBoard": "", "usageFailure": "",
            "runWeekly": "", "runLog": "", "runSession": ""},
 "links": {"brief": "<optional>", "board": "<optional>"},
 "design": {"name": "", "source": "", "fallback": false,
            "colors": {"page": "", "raised": "", "ink": "", "ink2": "", "ink3": "", "line": "",
                       "accent": "", "accentInk": ""},
            "fonts": {"heading": "", "body": "", "mono": "", "css": ""},
            "radius": "", "logo": ""}}
```

How each value is filled:

- `lang`: the block's `lang`. `directory`: the title of the directory's `CLAUDE.md` (its first
  heading). `timezone`: the zone of `{company}`. `today`: only in the demo, the block's
  `demo-today`; leave the key out in live mode.
- `tabs`: for each key, the part after `#` of the matching `tab-*` line of the block
  (`freelancers` from `{tab-freelancers}`, `certifications` from `{tab-certifications}`,
  `productions` from `{tab-productions}`, `candidates` from `{tab-candidates}`, `proposals` from
  `{tab-proposals}`, `usage` from `{tab-usage}`, `state` from `{tab-state}`).
- `states`: the block's value of the key with the same words in kebab case (`stageToStaff` is
  `{stage-to-staff}`, `stageInProduction` is `{stage-in-production}`, `decisionDiscarded` is
  `{decision-discarded}`, `proposalPending` is `{proposal-pending}`, `resultNoChange` is
  `{result-no-change}`, `usageRequestOpen` is `{usage-request-open}`, `usageRequestUpdate` is
  `{usage-request-update}`, `usageSetup` is `{usage-setup}`, `usageBoard` is `{usage-board}`, and so
  on for all thirty, `runWeekly` being `{run-weekly}`, `runLog` `{run-log}` and `runSession`
  `{run-session}`).
- `links.brief`: the Drive link of the `{outputs}` folder, where each morning list is a file named
  by its date. The page shows it as the morning list of the day and says, from `{tab-usage}`,
  whether today's `{usage-brief}` row exists and at what time. Leave it empty in the demo.
- `design`: the tokens block of `{design}`, copied as it is (next section). Without `{design}`, or
  when it says `"fallback": true`, write `{"fallback": true}`.
- `links.board`: optional. The board's own url, written after the first publish so a later
  republish finds it with the configuration. The page does not need it, and a configuration
  without it is valid.

## The organization's design system

Everything this directory publishes wears the design system of the organization where it is
installed: its default design system, the one the organization marked as default in its Claude
account or described in its DESIGN.md, registered by `directorio-freelancers-setup` in `{design}`.
Never the brand of Molt, of Orbital or of whoever built or installed the agent, unless the
organization is that one. When the directory has no design system, the page uses its neutral
theme, and you say so in one line when you give the link ("el tablero salió con el tema neutro
porque el directorio no tiene registrado el sistema de diseño de la organización; se registra con
'registra el sistema de diseño'").

1. Read `{design}` (as the storage contract says for a Markdown file) and take the first fenced
   `json` block. Check it before copying it into `{board}`: colours are `#rrggbb`; `fonts.css` is
   empty or a `https://fonts.googleapis.com/` stylesheet; `logo` is empty, a
   `data:image/...;base64,` URI or an `https://` address. A value that fails is left out, and you
   say which.
2. Never fill a token yourself: not from memory, not from the organization's website, not from
   another directory or another client. A token the file does not give is left out, and the page
   keeps its neutral value for it.
3. The page applies the tokens itself and keeps WCAG AA: a text colour (`ink`, `ink2`, `ink3`)
   that does not reach 4.5:1 against `page`, or an `accent` under 3:1, keeps the neutral tone, and
   the footer says which one. The primary buttons take `accent` with `accentInk` only when that
   pair reaches 4.5:1. Status colours (approved, waiting, failed) stay the page's own, because they
   carry meaning, not brand.
4. When you check the published page (step 7 below), look at the header and the footer: the
   organization's logo or name, its fonts and its accent, and the footer line naming the design
   system (or the neutral theme).

## Publishing the live board

1. Bootstrap as every skill of this agent does (the `<!-- directorio-freelancers -->` marker, the
   platform memory entry, or ask once), read the vocabulary block, then the plugin's
   `templates/storage.md`. Check who is asking (previous section).
2. Find `{data-sheet}`: the link in `{sources}` ("Hoja de datos" / "Data sheet"), otherwise the
   Google Sheet of that name at the directory's root in Drive. Take its spreadsheet id.
3. **Open the sheet once before publishing.** `get_values` on each of the seven tabs, by the names
   the block gives. Compare each header row with the storage contract. A tab that is missing or
   whose header differs stops the publish: say which one and that `directorio-freelancers-setup`
   creates the sheet. One exception: a `{tab-state}` with only its first seven headers is a sheet
   created before 2.1.0; publish, and say that "actualiza el método" adds the last three columns. A tab with only its header is fine and is said ("no proposals yet"), so an
   empty column is never read as "the directory did nothing".
4. Write `{board}` with the shape above. It is written only from Claude Code with the folder open,
   never by a routine; a republish rewrites it, and when the spreadsheet id or the board's url
   changed, the old value goes to `{sources}` under `{history}` with the date first.
5. Read `tablero/tablero.html` once (it is the plugin's file, not one this session wrote), then
   publish with the Artifact tool: `file_path` that page, `files`
   `{"tablero-config.json": "<path of {board}>"}`, `capabilities`
   `{"mcp": {"servers": [{"server": "Google Sheets", "tools": ["get_values", "update_values"]}]},
   "user": {"scopes": ["profile"]}}`, `icon` `board`, title "Tablero de producciones" /
   "Productions board". When `{sources}` already holds a board link, publish to that `url` so the
   link the team has keeps working.
6. Write the url in the Tablero / Board section of `{sources}` (the previous link, if different,
   to `{history}` with the date) and in `links.board` of `{board}`, then publish once more to the
   same url so the configuration carries it.
7. Check it once: open it, accept the Google Sheets connector, and confirm that each column holds
   the shoots of its stage, the candidates show their why, and the usage panel shows rows. Never
   approve or discard a real row to test it. Say which section came back empty and why.
8. Say how it is shared, in two lines: the approver opens the page and shares it from its Share
   menu with the coordinator and the viewers; each needs the Google Sheets connector in Claude and
   access to `{data-sheet}`. The agent never changes sharing itself.
9. Append the usage row (below) and give the link as a literal url.

Refreshing is the same publish to the same url. The data needs no republish.

## The usage panel (non-negotiable)

The top of the page, next to the morning list link. Without it the directory is not an Orbital
agent. Read from `{tab-usage}` and `{tab-state}`; every number is a count of rows, never an
estimate:

| Panel | Rows it counts |
|---|---|
| Runs per week | usage rows with `Qué` `{usage-sweep}`, `{usage-audit}` or `{usage-brief}`, per week for the last eight weeks, split by `Resultado` |
| Who uses it and from where | usage rows of the last 30 days per `Quién` and `Superficie` (`{surface-code}`, `{surface-routine}`, `{surface-web}`) |
| Failures | rows whose `Resultado` is `{result-failed}`, latest first, with the step and reason of `Conteos` |
| Shoots created and closed | `{usage-request-open}` and `{usage-request-close}` rows per week, and the shoots now in each stage |
| What waits for a person | candidates `{decision-proposed}` (coordinator), proposals `{proposal-pending}` (approver), shoots today or tomorrow before `{stage-confirmed}`, shoots past their date not closed; each count links to its column |
| Days since the last good run | the weekly run: the last `{tab-state}` row whose `Resultado` is `{result-good}`; the morning list: the last `{usage-brief}` row that is `{result-good}` or `{result-no-change}`. Marked when the weekly one is older than seven days or the morning list did not run on the last working day |

## Publishing the demo board

In the demo or the test fixture (`write-mode: markdown`, or the block has `demo-today`), never
read a real sheet and never open a connector. First do step 3 on the files: each of the seven tabs
the block names must exist as `{data-folder}<tab>.csv` with the contract's header row; a missing
one stops the publish exactly as in live mode, because the same names go into `{board}`. Then
write `{board}` in the demo folder with `"mode":
"demo"`, `"today"` the block's `demo-today`, `"spreadsheetId": ""`, `links.brief` empty, the tabs
and states of the demo's block, the directory's name, and `design` from the demo's own `{design}`
(the fictional company's design system, so the demo shows how the page wears an organization's
brand). Publish the page with `files`
`{"tablero-config.json": "<path of {board}>", "tablero-demo.json":
"<plugin>/tablero/tablero-demo.<lang>.json"}` and `capabilities` `{}`, title "DEMO · Tablero de
producciones" / "DEMO · Productions board". The page labels itself DEMO, shows the fictional
data, and an approval or a discard changes only the page, never a file. Give the link in the chat;
do not write it in the demo's `{sources}`. The demo data is fixed and fictional: it is how a
directory looks after some weeks of use, not the result of this session.

## The usage row

One `{tab-usage}` row per publish (in the demo, in `{data-folder}`'s usage file), at the end:
`Fecha y hora`, `Qué` `{usage-board}`, `Quién` the person, `Superficie` `{surface-code}`, `Resultado` `{result-good}`,
`Conteos` such as `tablero=publicado modo=vivo producciones=6 candidatos=9 propuestas=1` or
`tablero=publicado modo=demo`, and `Versión del método` `directorio-freelancers-board 1.1.0`. Giving
someone who is not the approver the existing link of `{sources}` is a `{usage-question}` row with
`{result-good}` and empty `Conteos`. A publish that stopped (not the approver and no link yet, a markdown directory asked for live, a missing tab, no
Artifact tool) writes instead one `{usage-failure}` row with `{result-failed}` and
`paso=<step> error=<why>` (`paso=pestanas error=falta-candidatos`). When the missing tab is
`{tab-usage}` itself, no row can be written: say so in the chat and never create the tab to hold the
row. Nothing else is written to the sheet.

## Done means

- The live board is published from the approver's account to the url of `{sources}`, its link is
  written there and in `links.board`, and the person has it with how to share it; in the demo, the
  link is in the chat and the page says DEMO.
- `{board}` has exactly the shape above, with every tab and state taken from the vocabulary block
  and no person, client or content.
- The seven tabs were opened before publishing, and any empty one was named with its reason.
- One usage row for the publish, and nothing else written to the sheet.

## The failure to watch for

Publishing a board whose configuration names the wrong tab, or a state spelled differently from
the sheet. The page then shows an empty column or an empty usage panel, and the team reads it as
"the directory did nothing" or "nobody is waiting", which is worse than no board. Take every tab
and state from the vocabulary block, never from memory or from the other language; open each tab
before publishing; and say which section came back empty and why. The second temptation is to
publish from whoever asked: if the coordinator owns the artifact, the page lets the coordinator
decide the approver's proposals, and the roles table says otherwise.
