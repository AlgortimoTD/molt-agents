# Vocabulary of a directory

A directory works in one language, chosen by the organization in the first question of the
installation and fixed from then on. **Everything the agent writes into the folder is in that
language**: folder and file names, headings, data fields, request states, expiry tiers, role
names and prose. The skills are written in English and never carry a literal name of the
folder; they refer to each thing by its **key**, and the directory's own `CLAUDE.md` says what
that key is called in this directory.

The one thing written in a second language is a message to a freelancer: it goes out in the
language recorded in that person's row (the `Idioma` / `Language` column of `{tab-freelancers}`), because the message is for them and
not for the folder.

## How a skill resolves a name

The root `CLAUDE.md` of every directory ends with a machine block, an HTML comment that does not
render, with one `key: name` line per row of the table below, in the directory's language:

```
<!-- directorio-freelancers:vocabulary
lang: es
freelancers: freelancers/
data-sheet: directorio-datos
history: ## Historial
...
-->
```

Every skill reads that block before touching the folder and uses the names it gives. The block
travels with the directory, so a cloud session that cannot reach the plugin files still resolves
every name. `directorio-freelancers-setup` writes it from the column of the chosen language;
nobody edits it by hand, and `directorio-freelancers-audit` checks that it is present and
complete.

Only a few things are identical in every language, because they are identifiers and not text a
person reads: the marker `<!-- directorio-freelancers -->` on line 1 (a session has to find the
directory before it knows its language), the `write-mode` value and the `demo-today` date. The
columns of each tab are written once per language in [storage.md](storage.md).

## The dictionary

This table is the single source. The `CLAUDE.root.template.md` of `es/` and of `en/` carry
their column as the block above, and every template uses the names of its own column.

| Key | es | en | What it is |
|---|---|---|---|
| `write-mode` | `native` | `native` | how the files that change are stored: `native` (Google Sheets and Docs, the only mode of a real directory since 2.0.0) or `markdown` (the demo and the test fixture: the same tabs as CSV files under `{data-folder}`) |
| `demo-today` | `2026-10-06` | `2026-10-06` | only in the demo and the fixture: the date every skill uses as today, so the story reads the same any day it is shown |
| `memory` | `memoria` | `memory` | loose agreements and gaps, one dated line each: a Google Doc at the root in native mode, a line appended as `storage.md` says ("Appending a line to a Doc"); `memoria.md` / `memory.md` in markdown mode |
| `company` | `_config/empresa.md` | `_config/company.md` | who they are, team and roles, time zone |
| `rules` | `_config/reglas-de-asignacion.md` | `_config/assignment-rules.md` | job types, principals and preferred, mode and window, certification per job type |
| `certifications` | `_config/certificaciones.md` | `_config/certifications.md` | the certifications the organization recognizes and the notice tiers |
| `message-templates` | `_config/plantillas-de-mensaje.md` | `_config/message-templates.md` | tone per channel and language, what a message always carries |
| `sources` | `_config/fuentes.md` | `_config/sources.md` | the two routines (account, time, literal prompt), calendar and Notion read, Drive permissions per role, the board links |
| `design` | `_config/diseno.md` | `_config/design.md` | the organization's design system: where it came from and its tokens (colours, fonts, radius, logo), read by every artifact the directory publishes; a neutral theme when the organization has none |
| `method` | `_metodo/` | `_method/` | copies of the SKILL.md files the routines follow, written by the setup; a cloud routine cannot load plugins |
| `method-storage` | `_metodo/almacenamiento.md` | `_method/storage.md` | the copy of `templates/storage.md` the routines read; the skill copies are `{method}<skill>.md` |
| `data-sheet` | `directorio-datos` | `directory-data` | the Google Sheet at the root that holds every tab below |
| `data-folder` | `datos/` | `data/` | markdown mode only: one CSV file per tab, same name and columns |
| `notion-export` | `datos/notion-propuestas.csv` | `data/notion-proposals.csv` | markdown mode only: a fictional export that stands in for the Notion proposals database in the demo and the fixture |
| `tab-freelancers` | `directorio-datos#freelancers` | `directory-data#freelancers` | one row per person: the data fields of the card |
| `tab-certifications` | `directorio-datos#certificaciones` | `directory-data#certifications` | one row per person and certification, the only place an expiry lives |
| `tab-productions` | `directorio-datos#producciones` | `directory-data#productions` | one row per shoot, with its stage |
| `tab-candidates` | `directorio-datos#candidatos` | `directory-data#candidates` | one row per candidate per shoot, with the why and the decision |
| `tab-proposals` | `directorio-datos#propuestas` | `directory-data#proposals` | what waits for the approver: additions, do-not-call, role changes |
| `tab-usage` | `directorio-datos#uso` | `directory-data#usage` | one row per run, request, card change and question |
| `tab-state` | `directorio-datos#estado` | `directory-data#state` | one row per weekly run (the watermark is the last row whose result is good), per change of the change log and per take or release of the editing session |
| `freelancers` | `freelancers/` | `freelancers/` | one card per person (a Doc in native mode, a `.md` file in markdown mode) |
| `supports` | `freelancers/soportes/` | `freelancers/documents/` | photos or PDFs of certificates, when they exist |
| `requests` | `solicitudes/` | `requests/` | one file per shoot |
| `request-file` | `solicitudes/AAAA-MM-DD-<produccion>` | `requests/YYYY-MM-DD-<shoot>` | the name of a request (a Doc, or `.md` in markdown mode) |
| `outputs` | `salidas/` | `outputs/` | the reports, the morning lists, the audits, the guide, the board configuration |
| `expiry-report` | `salidas/vencimientos-AAAA-MM-DD.md` | `outputs/expiries-YYYY-MM-DD.md` | the report of one weekly run, created once |
| `daily-brief` | `salidas/lista-AAAA-MM-DD.md` | `outputs/brief-YYYY-MM-DD.md` | the morning list of one day, created once |
| `audit-report` | `salidas/auditorias/AAAA-MM-DD-auditoria.md` | `outputs/audits/YYYY-MM-DD-audit.md` | the report of one audit, created once |
| `guide` | `salidas/como-operar-el-directorio.md` | `outputs/how-to-operate-the-directory.md` | the operating guide |
| `board` | `salidas/tablero.json` | `outputs/board.json` | configuration of the published board: ids and vocabulary names only |
| `history` | `## Historial` | `## History` | heading that keeps replaced text in a card, a request or a config file |
| `current-since` | `Vigente desde AAAA-MM-DD (origen: ...)` | `Current since YYYY-MM-DD (origin: ...)` | marker above the current text of a section: an HTML comment in Markdown, an italic first line in a Doc |
| `card-data` | `## Datos` | `## Data` | first section of a card: one line pointing to the person's row in `{tab-freelancers}` and certifications in `{tab-certifications}` |
| `card-specialties` | `## Especialidades` | `## Specialties` | what the person does and at what level, one line each |
| `card-limits` | `## Límites de asignación` | `## Assignment limits` | what not to ask of the person, as constraints |
| `card-reliability` | `## Confiabilidad (hechos)` | `## Reliability (facts)` | dated facts the team stated, one line each |
| `card-shoots` | `## Producciones` | `## Shoots` | the requests this person was shortlisted for, answered or got |
| `card-notes` | `## Notas del equipo` | `## Team notes` | anything else the team wants to remember, dated |
| `status-active` | `activo` | `active` | status: can be shortlisted |
| `status-paused` | `en pausa` | `paused` | status: not shortlisted for now, with the dated reason in the card |
| `status-do-not-call` | `no volver a llamar` | `do not call` | status: decided by the approver, with the dated reason in the card |
| `cert-current` | `vigente` | `current` | `Vigencia` of a certification row: the row in force |
| `cert-replaced` | `reemplazada` | `replaced` | `Vigencia` of a certification row a renewal replaced; never deleted |
| `request-requirements` | `## Requisitos` | `## Requirements` | section of a request |
| `request-shortlist` | `## Lista corta` | `## Shortlist` | section of a request: ordered, with a reason per name |
| `request-excluded` | `## Excluidos y por qué` | `## Excluded and why` | section of a request |
| `request-messages` | `## Mensajes` | `## Messages` | section of a request: one draft per person |
| `request-answers` | `## Respuestas` | `## Answers` | section of a request: time, person, answer |
| `request-assigned` | `## Quién quedó` | `## Who got it` | section of a request |
| `request-invite` | `## Texto de la invitación` | `## Invite text` | section of a request: for a person to send |
| `request-closure` | `## Cierre` | `## Closure` | section of a request: how each person delivered, as facts |
| `mode-sequential` | `secuencial` | `sequential` | request mode: the preferred person first, then the next after the wait window |
| `mode-simultaneous` | `simultáneo` | `simultaneous` | request mode: all principals at once, the first to answer gets it |
| `stage-to-staff` | `por cubrir` | `to staff` | stage of a shoot: created, no shortlist yet |
| `stage-proposed` | `candidatos propuestos` | `candidates proposed` | stage: shortlist and drafts written, waiting for the coordinator on the board |
| `stage-approved` | `aprobado` | `approved` | stage: the coordinator approved whom to ask; the messages can go out |
| `stage-confirmed` | `confirmado` | `confirmed` | stage: someone said yes and got it |
| `stage-in-production` | `en producción` | `in production` | stage: the shoot date has arrived and it is not closed |
| `stage-closed` | `cerrada` | `closed` | stage: the shoot happened and the facts went to the cards |
| `stage-unfilled` | `sin cubrir` | `unfilled` | stage: nobody could, and the team was told |
| `decision-proposed` | `propuesto` | `proposed` | decision of a candidate row: written by the drafter |
| `decision-approved` | `aprobado` | `approved` | decision: the coordinator approved asking this person |
| `decision-discarded` | `descartado` | `discarded` | decision: the coordinator chose not to ask this person |
| `proposal-addition` | `alta` | `addition` | type of a proposal row: a card the coordinator created, for the approver to review |
| `proposal-do-not-call` | `no volver a llamar` | `do not call` | type: someone asked to mark a person do-not-call |
| `proposal-role-change` | `cambio de rol` | `role change` | type: someone asked to change who holds a role |
| `proposal-pending` | `por aprobar` | `to approve` | state of a proposal: waiting for the approver |
| `proposal-approved` | `aprobada` | `approved` | state: the approver said yes; the next run or session applies it |
| `proposal-discarded` | `descartada` | `discarded` | state: the approver said no, with the reason |
| `usage-question` | `consulta` | `question` | `Qué` of a usage row: a question answered in a session |
| `usage-sweep` | `barrido` | `sweep` | a certification sweep |
| `usage-audit` | `auditoría` | `audit` | an audit |
| `usage-brief` | `lista de la mañana` | `morning list` | a morning list |
| `usage-request-open` | `solicitud abierta` | `request opened` | a request created |
| `usage-request-update` | `solicitud actualizada` | `request updated` | a decision, an answer or a window recorded on a request that stays open |
| `usage-request-close` | `solicitud cerrada` | `request closed` | a request closed |
| `usage-card` | `ficha` | `card` | a card created, repaired or changed |
| `usage-setup` | `instalación` | `setup` | the installation, a role change or a method refresh |
| `usage-board` | `tablero` | `board` | a board published or republished |
| `usage-failure` | `falla` | `failure` | a run or a step that failed, with what failed |
| `run-weekly` | `revisión semanal` | `weekly run` | `Corrida` of a `{tab-state}` row the sweep writes; the only kind that carries a `Resultado` |
| `run-log` | `bitácora` | `change log` | `Corrida` of a `{tab-state}` row: one change a session made to the directory |
| `run-session` | `sesión` | `session` | `Corrida` of a `{tab-state}` row: a session takes or releases the editing session |
| `session-take` | `toma` | `takes` | start of `Cambio` in a `{run-session}` row that takes the editing session, followed by ` · <equipo>` |
| `session-release` | `libera` | `releases` | `Cambio` of a `{run-session}` row that releases the editing session |
| `result-good` | `bien` | `ok` | `Resultado` of a usage row or of a `{run-weekly}` state row |
| `result-no-change` | `sin cambios` | `no change` | `Resultado`: the run found its output already written today and wrote nothing else |
| `result-failed` | `falla` | `failed` | `Resultado`: the run did not finish; the row says what failed |
| `surface-code` | `Claude Code` | `Claude Code` | `Superficie` of a usage row |
| `surface-routine` | `rutina` | `routine` | `Superficie`: a scheduled routine in the cloud |
| `surface-web` | `claude.ai` | `claude.ai` | `Superficie`: the claude.ai project, on the web or the phone |
| `tier-expired` | `vencida` | `expired` | expiry tier |
| `tier-7` | `vence en 7 días` | `expires within 7 days` | expiry tier |
| `tier-30` | `vence en 30 días` | `expires within 30 days` | expiry tier |
| `tier-60` | `vence en 60 días` | `expires within 60 days` | expiry tier |
| `tier-undated` | `sin fecha` | `undated` | expiry tier: never counts as valid |
| `tier-unsupported` | `sin soporte` | `no supporting document` | expiry tier: has a date but no document in `{supports}` |
| `draft-marker` | `> BORRADOR: para pegar y enviar desde tu teléfono. Este agente no envía nada.` | `> DRAFT: paste and send from your phone. This agent sends nothing.` | first line of every message and of the invite text |
| `rephrased` | `Reformulado como restricción de asignación el AAAA-MM-DD` | `Rephrased as an assignment constraint on YYYY-MM-DD` | note next to a limit that arrived as a personal condition |
| `gap` | `Hueco:` | `Gap:` | prefix of a memory line the installation inventory or a skill writes |
| `for-each-role` | `## Lo que le toca a cada rol` | `## What each role has to do` | first section of every report and morning list |
| `role-coordinator` | `coordinación de producción` | `production coordinator` | role: operates daily, creates and edits cards, opens and closes requests, decides on the board |
| `role-approver` | `aprueba altas y bajas` | `approver` | role: decides the rows of `{tab-proposals}`: additions, do-not-call and role changes |
| `role-viewer` | `consulta` | `viewer` | role: asks; a change it requests is not written (it is the coordinator's call), except a do-not-call, which becomes a proposal for the approver |

Retired in 2.0.0 (an audit that finds them in a directory reports the migration and never deletes
them): `index` (`salidas/directorio.md`, replaced by `{tab-freelancers}` and the board), `state` as a
JSON file (`_estado/ultimo-barrido.json`, replaced by `{tab-state}`), `card-certifications` (the table
moved to `{tab-certifications}`), the `field-*` keys (the data fields are the columns of
`{tab-freelancers}`) and the `state-*` keys (the request states are the stages above).

## Adding a language or a key

A new key is a new row here, a new line in the block of both root templates, and the skills
that need it referring to it by key. A new language is a new column, a new template set under
`templates/<lang>/`, a new operating guide under `docs/<lang>/`, a new demo copy under
`demo/<lang>/`, and the language question of `directorio-freelancers-setup` gaining the option.
No skill text changes for a new language: that is the point of the keys.
