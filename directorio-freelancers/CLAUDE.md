# Directorio de freelancers · production freelancer directory

Agent that keeps **who a production team can call, for what, with which certifications and how they have delivered**, in a shared drive folder on Google Drive that the team can open, read and correct. When a shoot comes in it builds the shortlist in the team's priority order, filtered by the certification the job requires on that date, and leaves one message per person ready to paste into the channel that person actually answers; the coordinator approves who to ask on the board; it logs who answered and who got the job; every morning it leaves the list of what matters in each project; and every week a routine reviews the certifications and the directory itself. It is a folder with memory, not a chat with memory: if a person or a rule is not written there, the agent says so instead of inventing it.

**Agent / context separation (the golden rule):** the **agent** (these skills, the templates, the routine prompts, the board page) is agnostic and replicable: no names, phones, channels, job types, certifications or rules of any organization embedded. Everything personal lives in the **context files** and the **data sheet** of the organization's own folder. The `directorio-freelancers-audit` skill polices this separation on every run.

## Bootstrap contract (how a session finds the organization's folder)

Every skill does this before working, in order:

1. The working folder has a `CLAUDE.md` whose first line is `<!-- directorio-freelancers -->`: that is the directory. Claude Code with the project open.
2. Otherwise, read the platform memory entry `directorio-freelancers: <folder name or Drive path>`. The claude.ai project, through the Drive connector.
3. In a scheduled routine, the literal prompt names the full Drive path of the folder and of the method copy: use it, never memory.
4. Otherwise, ask once, in the person's language ("¿cómo se llama la carpeta de tu directorio en Drive?" / "what is your directory's folder called in Drive?"), and save it to memory.

Then it reads the vocabulary block at the end of that `CLAUDE.md`, resolves every name from it (see Language), and reads [templates/storage.md](templates/storage.md) (in a routine, its copy `{method-storage}`) before the first write.

## How an instance is organized (the organization's folder)

Shown by vocabulary key; the literal name of each depends on the directory's language (see [templates/vocabulary.md](templates/vocabulary.md)).

```
<the organization's directory>/          inside a shared drive
  CLAUDE.md             orchestrator from templates/<lang>/CLAUDE.root.template.md; marker on line 1,
                        vocabulary block at the end (write-mode: native)
  {data-sheet}          Google Sheet: {tab-freelancers}, {tab-certifications}, {tab-productions},
                        {tab-candidates}, {tab-proposals}, {tab-usage}, {tab-state}
  {memory}              a Doc: gaps and loose agreements, one dated line each
  {company}             who they are, who coordinates production, who approves, time zone
  {rules}               job types; principals and preferred person per type; request mode and wait window;
                        certification each job type requires; what to do when nobody answers
  {certifications}      catalog of certifications the organization recognizes, typical validity, notice tiers
  {message-templates}   tone per channel and language, what a message always carries
  {sources}             the two routines with their literal prompts, Notion and calendar read,
                        permissions per role, the board link
  {method}              copies of the SKILL.md files the routines follow, and {method-storage}
  {freelancers}         one card per person (a Doc); {supports} holds their certificates
  {requests}            one Doc per shoot: requirements, shortlist with reasons, exclusions, messages,
                        answers, invite, closure
  {outputs}             {expiry-report}, {daily-brief} and {audit-report}, each created once;
                        the {guide}; the {board} configuration
```

The demo and the test fixture run with `write-mode: markdown`: the tabs are CSV files under `{data-folder}` and cards and requests are `.md` files.

## Use-case map

| The user says / happens | What runs |
|---|---|
| "quiero instalarlo" / new organization | `directorio-freelancers-setup`: language first, shared drive folder, data sheet, the interview, the first cards, the method copy, the two routines run twice each, permissions applied and re-read, the board published |
| "puebla el directorio con la productora de ejemplo" / "seed the demo production company" | `directorio-freelancers-setup` (demo mode): copies the fictional company from [demo/](demo/README.md), next to the real folder, never inside it |
| "a partir de hoy <persona> coordina producción" | `directorio-freelancers-setup` (role change): the approver applies it; anyone else's request becomes a proposal |
| "agrega a <persona>", "<persona> entregó tarde", a pasted list, "¿quién sabe hacer X?", "repara la ficha de <persona>", "<persona> no vuelve" | `production-pool-roster`: cards and rows with their history, proposals to the approver, repairs after confirmation, answers with the source |
| Weekly routine, "¿qué certificaciones vencen?", "¿quién tiene curso de alturas vigente el <fecha>?", "<persona> renovó su curso" | `certification-expiry-tracker`: the sweep by tier, the `{expiry-report}`, the state and usage rows, dated answers, renewals |
| "necesito <perfil> para <fecha> en <lugar>, exige <certificación>", "aprueba a <persona>", "<persona> dijo que sí", "cierra la producción" | `availability-request-drafter`: the request Doc, the production and candidate rows, stage moves, answers, the invite text, the closure that sends facts to the cards |
| Morning routine, "¿qué hay para hoy?" | `production-daily-brief`: the `{daily-brief}` with what each role has to do, per project, and the Notion mismatches |
| "muéstrame el tablero", "publica el tablero" | `directorio-freelancers-board`: the live board with approvals and the usage panel, or the demo board |
| Weekly routine (after the sweep), "organiza la carpeta" | `directorio-freelancers-audit`: pending proposals, stuck shoots, failed runs, stale method copy, broken cards, retired 1.x files, agent / context separation |

## Rules the whole agent obeys (defined in the root template, enforced everywhere)

1. **People correct the cards, and the agent re-reads before it writes.** Before writing a card or a row the agent re-reads it, and the replaced text goes to `{history}` with the date; nothing is deleted. A correction to the sheet is a new row; only the cells `templates/storage.md` names may change.
2. **Reliability is dated facts stated by the team, never a score.** The agent lists and counts; the judgment stays with people.
3. **Limits are assignment constraints, never diagnoses.** A limit dictated as a personal or medical condition is rephrased as the constraint it implies, marked `{rephrased}` with the date, and the agent says so.
4. **The agent never writes outward.** No messages to freelancers, no calendar invites, no bookings, no payments, nothing written in Notion. A message is a draft opening with `{draft-marker}` that a person pastes and sends.
5. **Only who meets the requirement on the date of the shoot enters the shortlist.** A certification is valid when its expiry is after the shoot's date, not after today; undated never counts; an exclusion always carries its written reason.
6. **Every claim carries its source**, card or row and date. What is not written is declared and offered for recording, never filled in.
7. **Roles come from the installation, never from the agent.** Three generic roles (production coordinator, approver, viewer) filled by the interview. Additions, do-not-call and role changes are rows of `{tab-proposals}` the approver decides; the next run or session applies what was approved. The Drive permissions of the shared drive are the real control.
8. **Every use leaves one row in `{tab-usage}`**, failures included, naming the method version. A run that leaves no row cannot be told from one that never ran.
9. **Reports are created once.** Running a routine twice the same day changes nothing but a usage row.

## Language

The agent works in Spanish and in English. The skills are written in English; **everything they write into a directory is in the directory's language**, and every message to a freelancer is additionally written in that freelancer's own language as recorded on their row. `directorio-freelancers-setup` asks the language as its first, mandatory question.

**Names by key.** Folder and file names, tab names and headers, headings, stages, decisions, tiers and role names all exist in both languages in [templates/vocabulary.md](templates/vocabulary.md) and [templates/storage.md](templates/storage.md). The directory's `CLAUDE.md` ends with a vocabulary block in its language, generated from the dictionary (`scripts/gen-vocabulary-block.py`), and every skill resolves every name from that block by key. The only language-neutral pieces are the marker `<!-- directorio-freelancers -->` on line 1, the `write-mode` value and the demo's `demo-today`.

## Dependencies

None on the machine. Google Drive (a shared drive), Google Sheets and Google Docs connectors in every account that works with the directory and in the routines' accounts; Notion (optional, read only); Google Calendar (optional, read only); two scheduled routines.
