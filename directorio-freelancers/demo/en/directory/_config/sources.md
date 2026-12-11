# Sources and routines

<!-- FICTIONAL DOCUMENT: invented production company for the directorio-freelancers plugin demo. No person, company or client is real. -->

<!-- Current since 2026-10-01 (origin: migration to version 2.0.0, asked by Lucía Arredondo) -->

## Language

Folder language: **English** (fixed at installation; it does not change). Messages to each
freelancer go out in the language on their card.

## Where everything is

| What | Value |
|---|---|
| Directory folder in Drive | Shared drives/North Beacon Production/Production directory |
| Data sheet | `directory-data`, at the root of the folder. In the demo, the CSV files under `data/` |
| Method of the routines | `_method/`, copied by the installation (version 2.0.0). The demo has none: it runs no routines |
| Time zone | America/Chicago |

## The weekly review

| What | Value |
|---|---|
| Account it runs in | Claude account of Lucía Arredondo (production coordinator) |
| Day and time | Tuesday 8:00, zone America/Chicago |
| Where it runs | in the cloud, with no computer switched on |
| What it touches | reads the seven tabs of `directory-data`; creates `outputs/expiries-YYYY-MM-DD.md` and `outputs/audits/YYYY-MM-DD-audit.md`; appends rows to `state` and `usage` |
| What it does not touch | no card, no request, no existing row; it sends nothing |

Literal prompt of the routine (never paraphrased; it names every step because a routine skips
what the prompt does not name):

> Run the weekly review of the freelancer directory. The folder is in Google Drive at
> Shared drives/North Beacon Production/Production directory. Follow these steps in order and
> skip none:
> 1. Read the vocabulary block at the end of Shared drives/North Beacon Production/Production directory/CLAUDE.md
>    and then Shared drives/North Beacon Production/Production directory/_method/storage.md.
> 2. Follow Shared drives/North Beacon Production/Production directory/_method/certification-expiry-tracker.md.
>    If outputs/expiries-<today's date>.md already exists, do not create it again: append only
>    one row to the usage tab with result "no change" and go on to step 3. If it does not exist,
>    read the freelancers, certifications, state and proposals tabs of directory-data, create the
>    report with the section "What each role has to do" at the top, and append one row to the
>    state tab and another to the usage tab.
> 3. Follow Shared drives/North Beacon Production/Production directory/_method/directorio-freelancers-audit.md:
>    read the seven tabs of directory-data, create the day's audit report in outputs/audits/ and
>    append its row to the usage tab. If today's audit report already exists, append only one row
>    to the usage tab with result "no change".
> 4. Every report and every row names the skill and the method version you used.
> 5. If a step fails, append to the usage tab a row with result "failed" that says which step
>    failed and why, before finishing.
> Send nothing to anyone and change no card and no existing row.

## The morning list

| What | Value |
|---|---|
| Account it runs in | Claude account of Lucía Arredondo (production coordinator) |
| Days and time | Monday to Friday 7:00, zone America/Chicago |
| What it touches | reads the `productions`, `candidates`, `certifications`, `proposals` and `freelancers` tabs, and the Notion proposals database below; creates `outputs/brief-YYYY-MM-DD.md`; appends its row to `usage` |
| What it does not touch | Notion (read only), no card; it sends nothing |

Literal prompt of the routine:

> Run the morning list of the freelancer directory. The folder is in Google Drive at
> Shared drives/North Beacon Production/Production directory. Follow these steps in order and
> skip none:
> 1. Read the vocabulary block at the end of Shared drives/North Beacon Production/Production directory/CLAUDE.md
>    and then Shared drives/North Beacon Production/Production directory/_method/storage.md.
> 2. Follow Shared drives/North Beacon Production/Production directory/_method/production-daily-brief.md.
>    If outputs/brief-<today's date>.md already exists, write nothing but one row in the usage
>    tab with result "no change" and stop.
> 3. Read the productions, candidates, certifications, proposals and freelancers tabs of
>    directory-data.
> 4. If the Notion section of Shared drives/North Beacon Production/Production directory/_config/sources.md
>    names a database, read it only to see the state of each proposal. If Notion does not
>    answer, write it on the first line of the list and carry on.
> 5. Create the list with the section "What each role has to do" first and append its row to
>    the usage tab with the method version.
> 6. If a step fails, append to the usage tab a row with result "failed" that says which step
>    failed and why, before finishing.
> Send nothing to anyone and do not write to Notion.

## Notion (optional, read only)

| What | Value |
|---|---|
| Proposals database | North Beacon Proposals (demo). In the demo `data/notion-proposals.csv` stands in for it |
| State property | `State`: in progress, approved, rejected or done |
| How it is matched | the `Proposal (Notion)` column of the `productions` tab holds the proposal's link (matched by the page id) or its name (matched by the exact title) |
| Writing | none |

## The calendar

| What | Value |
|---|---|
| Calendar read | "North Beacon Shoots" (shared calendar of Lucía's account) |
| For what | date, time and duration of the shoot; clashes with what is already scheduled |
| Writing | none. A person sends the invite with the text the request leaves |

## Permissions per role

The folder lives in a shared drive. The installation shows this plan, applies it with a yes
from the approver and re-reads the access list when it finishes.

| Role | Directory folder | `_config/` | `_method/` |
|---|---|---|---|
| approver | content manager | editor | editor |
| production coordinator | editor | editor | reader |
| viewer | reader | reader | reader |
| routines account | editor | reader | reader |

Who can change this folder is decided by these permissions, not by the agent. Marking someone
"do not call" is a dated trail with a reason, not an access control.

## Board

| Page | Link |
|---|---|
| Shoots board | not published yet; directorio-freelancers-board writes it when it publishes |

## History

### 2026-10-01 · The weekly sweep and Drive permissions per role

Migration to version 2.0.0 (asked by Lucía Arredondo): the sweep became the weekly review with
the audit, the morning list, Notion and the board were added, and the permissions moved to a
shared drive. Previous text of both sections:

> ## The weekly sweep
>
> | What | Value |
> |---|---|
> | Account it runs in | Claude account of Lucía Arredondo (production coordinator) |
> | Day and time | Tuesday 8:00, zone America/Chicago |
> | Where it runs | in the cloud, with no computer switched on |
> | What it touches | reads the cards and `_config/certifications.md`; writes `outputs/expiries-YYYY-MM-DD.md`, regenerates `outputs/directory.md` and advances `_state/last-sweep.json` |
> | What it does not touch | no card, no request; it sends nothing |
>
> Literal prompt of the scheduled task (never paraphrased):
>
> > Run the directory sweep: check the certifications on every card, write the expiry report
> > in outputs/, regenerate the index and advance the watermark.
>
> ## Drive permissions per role
>
> | Role | Permission on the folder |
> |---|---|
> | production coordinator | editor |
> | approver | editor |
> | viewer | reader |
> | routine account | editor |
>
> Who can change this folder is decided by these permissions, not by the agent.

This file is born on 2026-09-15 with the installation.
