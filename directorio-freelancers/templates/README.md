# templates/

What `directorio-freelancers-setup` fills to create an organization's directory. Everything under `es/` and `en/` lands in the customer's folder, so it exists in the two languages the agent supports, with identical structure. The setup skill asks the language as its first, mandatory question, before creating anything, and picks one set; the choice is fixed from then on. No template carries data of any organization: every placeholder is `<like this>` and the interview fills it.

**One language, everywhere.** A directory born in English is English all the way down: folder, file and tab names, headings, column headers, stages, expiry tiers, role names and prose. The skills never carry a literal name; they resolve each one by key from the vocabulary block at the end of the directory's `CLAUDE.md`. The only language-neutral pieces are the marker `<!-- directorio-freelancers -->` on line 1, the `write-mode` value and the `demo-today` date.

## The two contracts next to the sets

| File | What it is | Who reads it |
|---|---|---|
| [vocabulary.md](vocabulary.md) | The dictionary: every key with its name in each language, plus the keys retired in 2.0.0. The single source of the vocabulary block. | every skill, through the block; the maintainers when a key or a language is added |
| [storage.md](storage.md) | How a directory stores what changes: the data sheet and its seven tabs with their headers per language, cards and requests as Google Docs, reports created once, the usage row, the order of a run, the two routines. | every skill before its first write; the setup copies it into the directory as `method-storage` so the routines read it too |

The vocabulary block at the end of each `CLAUDE.root.template.md` is generated from `vocabulary.md` by `scripts/gen-vocabulary-block.py` at the root of this repository (`python scripts/gen-vocabulary-block.py directorio-freelancers/templates/vocabulary.md es directorio-freelancers/templates/es/CLAUDE.root.template.md`, and `--demo` for a demo copy). It is never edited by hand: after changing `vocabulary.md`, regenerate the block of both root templates and of both demo copies. The tool is for maintainers only; an installation copies the block as it is.

## The templates

Template file names are the same under `es/` and `en/` (they are maintainer-side names); what each becomes in the directory is the vocabulary key, whose name depends on the language.

| Template (same name under `es/` and `en/`) | Becomes (vocabulary key) | Filled by |
|---|---|---|
| `CLAUDE.root.template.md` | `CLAUDE.md` of the directory (line 1 is the marker; the generated vocabulary block closes it) | interview: organization, people and roles |
| `config/empresa.template.md` | `company` (its roles table is the source of who holds each role) | interview: who they are, the roles, time zone; later, a role change applied by the approver |
| `config/reglas-de-asignacion.template.md` | `rules` | interview: job types, principals and preferred person per type, request mode and wait window, certification per job type, what to do when nobody answers |
| `config/certificaciones.template.md` | `certifications` | interview: the certifications the organization recognizes, typical validity, who requires each, notice tiers |
| `config/plantillas-de-mensaje.template.md` | `message-templates` | interview: tone per channel and language, what a message always carries |
| `config/fuentes.template.md` | `sources` | interview: the folder's full Drive path, the data sheet link, the method version, the time zone, the two routines (account and time; the literal prompts are already there, only the path is filled), the Notion proposals database or "none", the calendar, the permissions per role; the board writes its link |
| `config/diseno.template.md` | `design` | installation: the link of the organization's default design system in Claude (or its DESIGN.md) and the tokens read from it; `{"name": "", "fallback": true}` when it has none |
| `ficha.template.md` | one Google Doc per freelancer under `freelancers` (its `card-data` section is one line pointing to the rows) | the interview and a pasted list first, then every request and shoot, then the coordinator |
| `solicitud.template.md` | one Google Doc per shoot under `requests` (its stage lives in the `productions` row it names) | `availability-request-drafter` |
| `memoria.template.md` | `memory`, a Google Doc created from this Markdown (each later line appended as `storage.md` says) | as is, plus the gap inventory at the end of the installation |
| `soportes-README.template.md` | `README.md` inside `supports` | as is |
| `salidas-README.template.md` | `README.md` inside `outputs` | as is |

## What the setup creates without a template

| Thing | Built from |
|---|---|
| `data-sheet` (Google Sheet with the seven `tab-*` tabs) | the tab order and the header row per language in `storage.md`; the rows come from the interview (one per person, one per certification); `tab-state` also keeps the change log and the editing session |
| `method` (`_metodo/` or `_method/`) | byte copies of the SKILL.md of `certification-expiry-tracker`, `directorio-freelancers-audit` and `production-daily-brief`, plus `storage.md` as `method-storage`, each with a first line `Método: <skill> <versión>` |
| `guide` | the operating guide of the chosen language (`docs/es/como-operar-el-directorio.md` or `docs/en/how-to-operate-the-directory.md`) |

The reports (`expiry-report`, `audit-report`, `daily-brief`) and the board configuration (`board`) have no template: their skills create them, each once.

Markdown mode (`data-folder`, one CSV per tab) exists only in the demo and the test fixture, which ship their own data files; a real directory is always native, so there is no template for it here.
