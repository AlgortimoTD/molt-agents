# Sources and routines

<!-- Current since YYYY-MM-DD (origin: installation interview) -->

## Language

Folder language: **English** (fixed at installation; it does not change). Messages to each
freelancer go out in the language of their row in the `freelancers` tab.

## Where everything is

| What | Value |
|---|---|
| Directory folder in Drive | <full path in Drive, for example Shared drives/Production/Production directory> |
| Data sheet | `directory-data`, at the root of the folder: <link> |
| Routines' method | `_method/`, copied by the installation (version <version>) |
| Time zone | <IANA zone> |

## The weekly review

| What | Value |
|---|---|
| Account it runs in | <Claude account of the production coordinator or a team account> |
| Day and time | <day and time>, zone <IANA zone> |
| Where it runs | in the cloud, with no computer switched on |
| What it touches | reads the seven tabs of `directory-data`; creates `outputs/expiries-YYYY-MM-DD.md` and `outputs/audits/YYYY-MM-DD-audit.md`; appends rows to `state` and `usage` |
| What it does not touch | no card, no request, no existing row; it sends nothing |

Literal prompt of the routine (never paraphrased; it names every step because a routine skips
what its prompt does not name):

> Run the weekly review of the freelancer directory. The folder is in Google Drive at
> <full path>. Follow these steps in order and do not skip any:
> 1. Read the vocabulary block at the end of <full path>/CLAUDE.md and then
>    <full path>/_method/storage.md.
> 2. Follow <full path>/_method/certification-expiry-tracker.md. If
>    outputs/expiries-<today's date>.md already exists, do not create it again: append only one
>    row to the usage tab with result "no change" and go on to step 3. If it does not exist, read the freelancers, certifications,
>    state and proposals tabs of directory-data, create the report with the section "What each
>    role has to do" at the top, and append one row to the state tab and another to the usage
>    tab.
> 3. Follow <full path>/_method/directorio-freelancers-audit.md: read the seven tabs of
>    directory-data, create the day's audit report in outputs/audits/ and append its row to the
>    usage tab. If today's audit report already exists, append only one row to the usage tab with
>    result "no change".
> 4. Every report and every row names the skill and the method version you used.
> 5. If a step fails, append a row to the usage tab with result "failed" that says which step
>    failed and why, before finishing.
> Send nothing to anyone and do not change any card or any existing row.

## The morning list

| What | Value |
|---|---|
| Account it runs in | <Claude account of the production coordinator> |
| Days and time | <working days and time>, zone <IANA zone> |
| What it touches | reads the `productions`, `candidates`, `certifications`, `proposals` and `freelancers` tabs, and the Notion proposals database if one is named below; creates `outputs/brief-YYYY-MM-DD.md`; appends its row to `usage` |
| What it does not touch | Notion (it only reads it), no card; it sends nothing |

Literal prompt of the routine:

> Run the morning list of the freelancer directory. The folder is in Google Drive at
> <full path>. Follow these steps in order and do not skip any:
> 1. Read the vocabulary block at the end of <full path>/CLAUDE.md and then
>    <full path>/_method/storage.md.
> 2. Follow <full path>/_method/production-daily-brief.md. If outputs/brief-<today's date>.md
>    already exists, write nothing but one row in the usage tab with result "no change" and stop.
> 3. Read the productions, candidates, certifications, proposals and freelancers tabs of
>    directory-data.
> 4. If the Notion section of <full path>/_config/sources.md names a database, read it only to
>    see the state of each proposal. If Notion does not answer, write so in the first line of
>    the list and go on.
> 5. Create the list with the section "What each role has to do" at the top and append its row
>    to the usage tab with the method version.
> 6. If a step fails, append a row to the usage tab with result "failed" that says which step
>    failed and why, before finishing.
> Send nothing to anyone and do not write in Notion.

## Notion (optional, read only)

| What | Value |
|---|---|
| Proposals database | <name or link of the Notion database that holds the proposals, or "none"> |
| State property | <name of the property that says whether the proposal is in progress, approved, rejected or done> |
| How it is matched | the `Proposal (Notion)` column of the `productions` tab holds the proposal's link (matched by the page id) or its name (matched by the exact title) |
| Writing | none |

## The calendar

| What | Value |
|---|---|
| Calendar read | <name of the calendar where shoots are already scheduled, or "none"> |
| For what | date, time and duration of the shoot; clashes with what is already scheduled |
| Writing | none. A person sends the invite with the text the request leaves |

## Permissions per role

The folder lives in a shared drive. The installation shows this plan, applies it with a yes
from the approver and reads the access list back when it finishes.

| Role | Directory folder | `_config/` | `_method/` |
|---|---|---|---|
| approver | content manager | editor | editor |
| production coordinator | editor | editor | viewer |
| viewer | viewer | viewer | viewer |
| routines account | editor | viewer | viewer |

Who can change this folder is decided by these permissions, not by the agent. Marking someone
"do not call" is a trail with a date and a reason, not access control.

## Board

| Page | Link |
|---|---|
| Shoots board | <link; directorio-freelancers-board writes it when it publishes> |

## History

No entries. This file is born on YYYY-MM-DD with the installation.
