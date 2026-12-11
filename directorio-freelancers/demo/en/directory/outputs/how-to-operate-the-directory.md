# How to operate the directory

<!-- FICTIONAL DOCUMENT: invented production company for the demo of the directorio-freelancers plugin. -->

This guide is for the people who use the directory: the **production coordinator**, the
**approver** (who approves additions and removals) and whoever only **views**. Who holds each
role is in the roles table of `_config/company.md` in this folder. You need no technical
knowledge: everything is asked in the chat, with phrases like the ones in this guide, and at
the end there is a table with all of them.

## Where it is used

- **Claude Code**, in the Claude desktop app (Code tab), with the directory folder open. This
  is where the work happens: requests, cards, renewals, the board, the review when you ask
  for it.
- **The directory's project on claude.ai**, on the web or in the phone app. This is where you
  look things up: "who holds a valid heights course on Friday?", "what's on today?". Nothing is
  changed from there. The only thing it writes is the row that records the question, and only
  if that project can write to the data sheet; if it cannot, the question is still answered but
  not recorded.
- **Two routines in the cloud**, which run on their own with every computer off: the weekly
  review (section 8) and the morning list (section 6).

## The rule behind everything

**Nothing is deleted.** When the directory changes the text of a card or a request, the
previous text goes to its `## History` section with the date and who asked. No row of the data
sheet is deleted: a correction is a new row or a change in the few cells that may change, and
the previous value is kept in the card's History.

**The cards are yours.** You can correct them in the chat or open them in Drive and type. The
directory re-reads the card right before it writes, so it does not overwrite what you changed
by hand. The weekly review notices a section that changed with no trail and asks you to confirm
it in one line; it does not revert it. If an edit loses a heading, ask **"repair <person>'s
card"** (section 4).

**The data sheet is not edited by hand.** Changes are asked for in the chat or marked on the
board, so each one keeps who made it and when.

---

## 1. Where everything lives

| What | Where | What it holds |
|---|---|---|
| The data sheet | `directory-data`, a Google spreadsheet at the root of the folder | everything that changes, in seven tabs (below) |
| The cards | `freelancers/`, one Google Doc per person, named after them | what needs sentences: specialties with their level, assignment limits, dated facts, shoots, notes and History |
| The documents | `freelancers/documents/` | the photos or PDFs of the certificates |
| The requests | `requests/`, one Google Doc per shoot, with the shoot's date in the name | requirements, shortlist, excluded and why, messages, answers, who got it, invite text and closure |
| The reports | `outputs/` | `expiries-YYYY-MM-DD.md` (weekly review), `audits/YYYY-MM-DD-audit.md` (audit), `brief-YYYY-MM-DD.md` (morning list) and this guide |
| The configuration | `_config/` | who you are and your roles, the assignment rules, the certifications, the tone of the messages and, in `sources.md`, the routines, Notion, the calendar, the permissions and the board link |
| The method | `_method/` | the copy of the instructions the routines follow; only the approver changes it, with "update the method" |
| The memory | `memory.md` | loose agreements and gaps, one dated line each |

The seven tabs of the sheet:

| Tab | One row per | What it is for |
|---|---|---|
| `freelancers` | person | status, specialties, channel, contact, language and the link to the card |
| `certifications` | person and certification | who issues it, when it expires, the document, and whether it is `current` or `replaced` |
| `productions` | shoot | date, project, role, requirements, mode, stage, owner, Notion proposal and the link to the request |
| `candidates` | person on a shoot's shortlist | the order, the why, the alert, the coordinator's decision and the answer |
| `proposals` | item waiting for the approver | additions, "do not call" and role changes, with their state: `to approve`, `approved` or `discarded` |
| `usage` | each use of the directory | what was done, by whom, from where, how it ended and with which method version; failures too |
| `state` | each weekly review that ended well | the date and the expiry report; the last good row says how far the review got |

**Reports are created once.** Each report carries its date in its name and is never rewritten.
If a routine runs twice the same day, the second run writes nothing but one `usage` row with the
result `no change`.

A line of `memory.md` that starts with `Gap:` is something the directory knows it is missing
(an expiry date, a language, a document). A gap is never deleted: it is closed by a new line
when the information arrives, and the weekly review chases it until then.

---

## 2. What each role does

**Production coordinator**

- Opens the requests, decides whom to ask (on the board or in the chat), pastes the messages
  from their phone, reports who answered and closes each shoot with how each person delivered.
- Creates and corrects cards, pauses someone, records renewals and documents, and asks for a
  card repair.
- Gets the morning list every working day, which runs in their account, and every week their
  part of the expiry report and of the audit ("What each role has to do").

**Approver** (always exactly one person)

- Decides the rows of `proposals`: new cards, "do not call" requests and role changes, on the
  board or in the chat.
- Publishes the board and shares it with the team.
- Is the only person who changes `_method/`, and the one who asks "update the method" when
  the audit says so. The coordinator also edits `_config/`: they correct the rules and the
  message templates.
- Changes who holds each role.

**Viewer**

- Asks questions, from Claude Code or from the claude.ai project.
- If they ask to change a card, the directory does not write it and says it is the
  coordinator's call. If they ask for a "do not call" or a role change, it becomes a proposal
  for the approver. If they ask for a card repair, they see the list of what to fix and the
  coordinator or the approver confirms it.
- Sees the board if the approver shares it; with read-only access to the sheet they cannot
  decide anything on it.

Before writing anything, the directory asks your name if it does not know it and looks it up in
the roles table. That leaves the trail of who asked for what, but it is not security: who can
change the folder is decided by the Drive permissions.

---

## 3. Staffing a shoot

From the moment the request arrives until the shoot is closed.

### Opening the request

Tell the directory, in Claude Code, what you would tell a colleague:

> "I need a photographer tomorrow at 7:00 for the beams of the new bridge on the north road, a
> site safety course is required."

If something is missing (the end time, the place, how many people), it asks in a single
question before building anything. Then it creates:

- **The request**, in `requests/`, with:
  - **Requirements**: the job type of your rules that applies, the certification required and
    the date it must be valid on, the mode (sequential or simultaneous) with its wait window
    and, if the directory can read the shoots calendar, whether that slot is free or clashes
    with something.
  - **Shortlist**: the people who can, in the order of your rules, each with the reason for
    their position ("preferred for the type", "second principal", "their card says they do this
    work; not a principal") and up to three dated facts from their card. The order is your
    rules', not a ranking: the facts are there so you decide with them in view.
  - **Excluded and why**: who does that work but is left out, with the written reason (course
    expired on such a day, undated course, paused, an assignment limit). Nobody leaves the list
    without a reason.
  - **Messages**: one draft per person on the list, in the channel and language of their card.
  - **Answers**, empty.
- **A row in `productions`** in the stage `candidates proposed`, and **a row in `candidates`**
  per person on the shortlist, with their why and their alert.
- **A line on the card** of each person on the shortlist.

The certification is checked **against the date of the shoot, not against today**: someone
whose course expires on the 10th is in for a shoot on the 7th and out for one on the 15th. An
**undated course never counts as valid**. A dated course with no document does count, with an
alert. The alert also warns when the course expires within the seven days after the shoot: it
does not exclude, it tells you what to check before approving.

If no job type of your rules matches, it says so and asks which one applies; it does not invent
whom to call. If you only want to record a shoot without a list yet, say **"note that there is
a shoot on the 20th"**: it stays in the stage `to staff`.

### Deciding whom to ask

Only approved candidates are written to. You decide on the board (section 7) or in the chat:

> "Approve <person 1> and <person 2>; discard <person 3>."

When every slot of the shoot has an approved candidate, the shoot moves to `approved` and the
directory tells you which message goes out first. Under the message of a discarded person, a
line says it does not go out, who discarded it and when; the draft is not deleted. If everyone
is decided and the approved ones are not enough, it proposes the next people according to your
rules.

What you decide on the board is applied afterwards: the next morning list moves the shoot to
`approved`, and the directory also applies it the next time you talk to it about that shoot. A
decision on candidates counts when it is made by someone with the production coordinator role;
if someone else marks it, it waits for the coordinator.

### Sending the messages

The directory sends nothing. Each message starts with the line "DRAFT: paste and send from your
phone. This agent sends nothing." You copy it and paste it in WhatsApp or Messenger, to the
person or group their card names.

- **Sequential**: you send the first approved person's message and wait for the window. Tell it
  when you sent it, **"I messaged <person> at 9:00"**, and the window counts from that time. If you
  approve in the chat and give no time, it counts from the approval and the directory tells you
  so you can correct it.
- **Simultaneous**: you send every approved message at once; the first yes gets it.

### Recording who answered

Tell it however it comes:

> "<person 1> can't. <person 2> said yes at 3:40."

The directory logs time, person and answer under **Answers** and on each candidate's row, and
adds a dated fact to each person's card (answered, did not answer, how long it took). With a
yes from an approved person it writes their name under **Who got it** and drafts the **Invite
text**; when every slot is filled, the shoot moves to `confirmed`. You send the calendar invite
from your own account.

- A yes from someone you have not approved yet is logged, and the directory asks whether you
  approve them before giving them the job.
- A no, or **"nobody answered within the window"**, in sequential mode: it tells you which
  approved message goes out now and until when its window runs. When the approved ones run out,
  it applies what your rules say for when nobody answers. The shoot moves to `unfilled` only
  when you confirm nobody could.
- A second yes when no slot is left is logged, and the directory reminds you who got the shoot;
  the assignment changes only if you say so.

To see where it stands: **"how is the bridge request going?"** or **"who got Friday's
shoot?"**.

### Closing the shoot

On the day of the shoot, the morning list moves it from `confirmed` to `in production`. When
the work is done:

> "Close the bridge shoot; <person> delivered the photos on 2026-10-07 in the afternoon, on time."

The directory writes the **Closure** with how each person delivered, moves the shoot to
`closed` and carries that fact, dated and with your name, to the **Reliability (facts)**
section of the card. That is what you will see in the next shortlist.

If it did not happen, say **"that shoot did not happen"** (or **"nobody could"**): it stays
`unfilled` with the reason, and no fact is written against anyone who was not at fault.

---

## 4. The cards

### A new person

> "Add <name and surname>, event camera operator, WhatsApp in the production group, writes in
> Spanish, site safety course expires 2027-03-15."

The directory creates her card in `freelancers/`, her row in `freelancers`, one row per
certification in `certifications` and an `addition` row in `proposals` for the approver. The
card is **active at once**. What you did not say (channel, contact, language, a course's date)
stays blank and becomes a `Gap:` line in `memory.md`, never invented. If you say "expires in
March" without the day, the course stays `undated` until you give it, and what you said is
kept as a note.

If you have a list (a spreadsheet, a note, a pinned chat), paste it whole: the directory creates
one card per person and tells you what each one is missing. If a name already exists, it
updates that card; if two names look alike, it asks instead of merging them. A certification
that is not in your catalog is written as you said it and reported, so you decide whether it
enters the catalog.

The approver reviews each addition on the board or in the chat (**"approve <person>'s
addition"**). If they discard it, they say why (**"discard <person>'s addition, already in
the pool under another name"**) and the directory asks them whether the card goes `paused` or
`do not call`. When the approver is the one adding someone, that addition is born approved.

### Correcting something

> "<person> writes on WhatsApp now." "Do not assign <person> shifts longer than eight hours."

The previous text or value goes to the card's `## History` with the date and who asked.
Renewals and certificate documents go through section 5.

### Limits are written as constraints

An assignment limit says what not to ask of a person: "do not assign graphics with text", "do
not assign shifts longer than eight hours in a row". If you dictate it as a personal or health
condition, the directory writes only the constraint it implies, marks it "Rephrased as an
assignment constraint" with the date and tells you. The condition is stored nowhere. It is not
distrust: the cards describe people who are not in the conversation, and what production needs
to know is which work not to assign them, not why.

### Facts, not opinions

The directory rates nobody. If you tell it "<person> is unreliable", it asks for the fact: **"<person>
delivered the video two days late on 2026-10-03, <who> said so"**. That is what it writes, with
the date and who said it. If there is no fact behind it, it writes nothing and tells you.

### The three statuses

- **active**: goes on shortlists.
- **paused**: not for now. The coordinator sets it with the reason and, when known, until when:
  **"<person> is paused until November 15, they are out of the country"**. When the pause ends, you
  say so and it goes back to `active` the same way.
- **do not call**: no longer. Only the approver decides it.

### When someone is not coming back

> "<person> is not coming back, let's not call them again."

Said by the coordinator or a viewer, it becomes a `do not call` row in `proposals`, `to
approve`, with the reason written as a fact or a constraint, and **nothing else changes**:
That person's card and row stay as they are until the approver decides.

The approver decides on the board or in the chat: **"approve the do not call for <person>"** or
**"discard the do not call for <person>: <reason>"**. If they approve it on the board, the change is
applied the next time the coordinator works on the cards in Claude Code: the directory applies
what was approved first and says so. If it is the approver who says "<person> is not coming back",
it is applied at once.

Marking someone "do not call" keeps them off every shortlist with a reason and a date. It is a
trail, not access control: it does not stop anyone from calling them.

### Repairing a card

This happens when a card is edited by hand and a heading or a line is lost, or when the card and
its row in the sheet say different things. Say:

> "Repair <person>'s card."

The directory re-reads the card and its rows and proposes the repair as **one numbered list**:
what is wrong, where, and what it would write (a section missing or out of order, card and row
disagreeing, a fact with no date or author, an adjective instead of a fact, a limit written as a
condition, text it cannot place). If two sources disagree, it does not choose: it asks. If a
value is missing, it does not invent it: it becomes a gap unless you give it.

It applies only what you confirm ("yes to all", or by number). The replaced text goes to History
and what it could not place goes under **Team notes** as it was: nothing is lost. The repair is
confirmed by the coordinator or the approver.

### Asking who can do something

> "Who edits with care?"

It answers with the people who match, each with the line of their card and the date; then, who
does that work but is not available and why (paused, a limit), with no more detail than the
constraint. If nobody matches, it says "nobody is documented for that" and offers to create the
card. This question also works from the claude.ai project.

---

## 5. The certifications

Each certification is a row of the `certifications` tab. In each weekly review it lands in
exactly one of six tiers, counted from the day of the review:

| Tier | What it means | What you do |
|---|---|---|
| expired | the date has passed | that person is out of shoots requiring that course until they renew |
| expires within 7 days | it expires this week | ask for the renewal; they are still in for shoots before the date |
| expires within 30 days | it expires this month | a good moment to ask for the renewal |
| expires within 60 days | it expires in two months | just to keep it on the radar |
| undated | it is known to exist but not when it expires | never counts as valid; ask for the card and tell the directory the date |
| no supporting document | it expires in more than 60 days and there is no document in `freelancers/documents/` | ask for the document; meanwhile the date does count for shortlists |

A certification that expires soon and also has no document appears in its date tier with the
document marked as missing. What expires after 60 days and has its document appears in no tier:
it is under "no news".

### A renewal

> "<person> renewed their site safety course, it expires 2027-09-28."

The directory appends a new `current` row with the new date and `no supporting document` until
the document arrives, marks the previous row `replaced` (never deletes it), adds a dated line to
the card's History, asks you for the document and records the gap. From that moment that person is back
on shortlists. If someone says a course was renewed but gives no date, nothing changes in the
sheet: a gap stays open until the date arrives.

The same when the date of an undated course arrives: **"<person> brought their safety card, it
expires 2027-02-15"**.

### Filing a certificate

Drop the photo or PDF in `freelancers/documents/` and say whose it is:

> "I left <person>'s heights certificate in documents."

The directory checks that the file is there, writes its name on that certification's row and
closes the gap with a new line. If the file is not there, nothing changes and it asks you for
it.

Renewals and documents are recorded from Claude Code. From the claude.ai project, the directory
tells you what would be recorded and asks you to do it from Claude Code.

### Asking without waiting for the review

> "Who holds a valid heights course on November 15?"

It answers with who qualifies (name, certification, expiry and whether the document is
missing), who is out and why (expired on such a day, undated, paused) and who does not have
that certification at all, so you know the search was complete. **"Which certifications are
expiring?"** is answered from today's report when it exists.

If you want the full sweep now, say **"run the certification sweep"** in Claude Code: it
creates today's expiry report and its `state` row, and it counts as that week's sweep. Running
it twice the same day changes nothing. The audit does not run with this phrase: for it, say
**"tidy up the directory"** (section 8).

---

## 6. The morning list

Every working day, at the hour in `_config/sources.md`, a routine in the coordinator's account
creates `outputs/brief-YYYY-MM-DD.md`. Nobody has to ask for it.

**What it brings.** It opens with **"What each role has to do"**:

- for the coordinator, **three lines at most**, each with its link, most urgent first: a shoot
  today or tomorrow with nobody confirmed, an expired sequential window, candidates waiting on
  the board, a certification that expires before the shoot, a shoot past its date without
  closure, a mismatch with Notion. When there are more, the third line says how many more are
  below;
- for the approver, how many proposals are waiting, all of them, with the date of the oldest.

Then one section per active project: today's and tomorrow's shoots in detail (stage, owner, who
confirmed, who has not answered and whether their window expired, certifications that do not
cover the shoot's date, candidates waiting for your decision, someone paused on the list) and
the others in one line each. On the last working day before a non-working day, "tomorrow" runs
through the next working day: on Friday you see Monday's shoots.

**The only things it moves.** It moves a shoot from `candidates proposed` to `approved` when the
board approved every slot, and from `confirmed` to `in production` on the day of the shoot. Each
move is listed under "Changes applied". A shoot that reaches its date with nobody confirmed is
not moved: it comes first in your list.

**In the chat.** **"What's on today?"**: if today's list already exists, it summarizes it and
adds in the chat what changed since (a new answer, a decision on the board); if it does not
exist, it creates it. **"What's on tomorrow?"** reads you tomorrow's part. From the claude.ai
project it answers in the chat with what the sheet says, without creating the list or moving
anything.

### Notion (optional, read only)

If your client proposals live in a Notion database and the Notion section of
`_config/sources.md` names it, the morning list reads the state of each proposal and matches it
with the `Proposal (Notion)` column of `productions`. It warns you about three things:

- a proposal approved or in progress in Notion that has no shoot in the sheet;
- an open shoot whose proposal was rejected or closed in Notion;
- a `Proposal (Notion)` link that the database does not have.

A Notion state it does not understand is copied as it is instead of guessed. Of each proposal it
shows only the title and the link. **It never writes to Notion.** To link a shoot with its
proposal, say **"the Notion proposal is <link>"**. If the Notion section says "none", the list
looks for nothing in Notion and says nothing about it.

**When Notion does not answer**, the first line of the list says **"Notion was not read today"**
and why, the rest of the list is written as usual, and a `failure` row is left in `usage`. What
you miss that day is only the match with the proposals (section 11).

---

## 7. The board

The board is a Claude page, like a Trello board, that reads the data sheet live: when opened
and every five minutes while it stays open.

**The columns** are the seven stages of a shoot: `to staff`, `candidates proposed`, `approved`,
`confirmed`, `in production`, `closed`, `unfilled`. Each card shows the date, the project, the
role, the link to the Notion proposal and the candidates in their order, each with their why,
their certificate alert and their answer. A person who is paused or "do not call" is marked.

**Approving or discarding candidates.** Each candidate has approve and discard buttons. The
coordinator uses them; deciding needs edit access to the data sheet, and someone who can only
read it gets the permission notice on the page.

**The proposals for the approver.** Proposals `to approve` come first, then the decided ones.
Only the approver sees the buttons: approve, or discard with the reason (required to discard).
Everyone else sees them without buttons.

**At the top**, the link to the morning lists (with whether today's has run and at what time)
and the **usage panel**, counted row by row from `usage` and `state`, never estimated:

- runs per week over the last eight weeks (review, audit, morning list), by how they ended;
- who uses the directory and from where, over the last 30 days (Claude Code, routine,
  claude.ai);
- the failures, latest first, with the step and the reason;
- shoots opened and closed per week, and how many are in each stage;
- what waits for a person: candidates to decide, proposals to approve, shoots today or tomorrow
  not confirmed and shoots past their date not closed;
- **days since the last good run** of the weekly review and of the morning list, marked when the
  review is more than seven days old or the list did not run on the last working day.

**The board only marks.** It writes only the decision and who made it (on candidates) and the
state, who decided and the decision (on proposals). The rest is applied by the next run: the
morning list moves the stage, and approved proposals are applied in the next Claude Code
session. The board never changes a stage, a card or a certification, never reads Notion and
never sends anything.

**Who publishes it and how it is shared.** The approver publishes it, from their own account,
in Claude Code: **"publish the board"** or **"show me the board"**. It has to be that person
because the page gives the proposal buttons to whoever published it. If someone else asks, the
directory gives them the link already in `_config/sources.md`; when there is none yet, it
explains why the approver publishes it and offers the demo. The link is kept in `_config/sources.md`,
section Board, and publishing again keeps the same link; the data updates by itself, with no
republish. The approver shares it from the page's Share menu with the coordinator and the
viewers. Each person needs the Google Sheets connection in Claude and access to the data sheet:
those who can read it see; those who can edit it decide.

---

## 8. The weekly review: it runs on its own

Once a week, on the day and at the hour in `_config/sources.md`, a routine runs in the cloud, in
the account that same file names, with every computer off. It follows the method copied in
`_method/` and does two things in a row:

1. **The certification sweep.** It creates `outputs/expiries-YYYY-MM-DD.md`. It opens with
   **"What each role has to do"**: for the coordinator, the renewals to ask for (expired, within
   7 days, within 30 days) and the missing dates or documents (undated, no supporting document),
   each with the link to the card and to the row; for the approver, how many proposals are
   waiting and since when, with the link to the board. Then it restates the validity rule,
   summarizes the tiers and lists each certification of each tier. It appends its row to
   `state` and to `usage`.
2. **The audit.** It creates `outputs/audits/YYYY-MM-DD-audit.md`. It also opens with what each
   role has to do:
   - the coordinator: missed runs and the week's failures, shoots past their date without
     closure, approved candidates whose shoot did not move, cards and rows to repair or confirm
     (hand edits included) and gaps with the question that closes them;
   - the approver: **every proposal waiting, with how many days it has waited**, until it is
     decided; approved ones not applied yet; the roles table; a stale method; files from the
     previous version of the directory to bring to the current format.

   It appends its row to `usage`.

Neither changes a card, a row, a stage or a proposal, and neither sends anything: they say what
they found and whose turn it is. If a gap can be closed because the information arrived, the
routine's audit writes the line in its report for the next session to add.

### How to tell it ran

- In `outputs/` there are the two reports with this week's date.
- In `state` there is a new row with the result `ok`; in `usage`, a `sweep` row and an `audit`
  row from `routine`, each with the method version.
- On the board, the **days since the last good run** of the review are seven or fewer. When
  there are more, they are marked.
- If a week did not run, the next report says so in the coordinator's part: "the routine did not
  run between <date> and today".

### The audit when you ask for it

In Claude Code, **"tidy up the directory"** runs the same audit right away. It may also make
three mechanical fixes, and cites them in the report: closing with a new line a gap whose
information has arrived, moving into `freelancers/documents/` a certificate left loose at the
root when its name says whose it is, and renaming a duplicate "(1)" copy identical to the
original. Everything else stays as a proposal. If there was already an audit today, it answers
from that report. It does not run from the claude.ai project: it needs to read the whole folder.

---

## 9. Changing who holds a role

> "<person> coordinates production from today."

"<person> no longer approves additions" or "add <person> as a viewer" work too. **Only the approver
applies a role change.**

- **If the approver asks**, in Claude Code, the directory shows the roles table before and
  after and the permissions plan it implies (who gains or loses access to the folder, to
  `_config/` and to `_method/`). One yes covers both. Then it updates the roles table of
  `_config/company.md` (the previous one stays in its History with the date) and the one in
  `CLAUDE.md`, applies the permissions in Drive from the browser, with the approver's Drive
  session open, reads the access list back and tells you any difference. If the change would
  leave the directory with no approver or no coordinator, it says so and does nothing.
- **If someone else asks**, nothing changes: a `role change` row `to approve` goes to
  `proposals`, and the approver decides it on the board or in the chat. If they approve it on the
  board, the change is applied when the approver repeats the phrase in Claude Code: that is when
  the before and after are shown and the permissions are adjusted.

**The morning list runs in the coordinator's account.** If the coordinator changes, the new one
creates their own morning list in their account (the directory guides them in a session of
theirs) and the previous one pauses theirs. Nobody can create or pause the routine of someone
else's account.

---

## 10. What the directory never does, and why

- **It does not message the freelancers.** It writes the messages and you send them. You are
  the one who signs the message, and the freelancers answer in the channel where they already
  know you.
- **It does not book, hire, pay or send calendar invites.** It drafts the invite text and you
  send it. A recorded yes is information for the team, not a contract.
- **It rates nobody.** It writes the dated facts, with their author, that you tell it; the order
  of the shortlist is your rules'.
- **It does not write to Notion or outside this folder.** Notion is only read.
- **It does not invent.** If a person, a rule, a date or a contact is not written down, it says
  so and offers to record it.
- **It does not delete.** No rows, no cards, no reports, no gaps.

---

## 11. When something looks wrong

### A routine did not run

**How you notice.** For the weekly review: there is no `expiries-YYYY-MM-DD.md` with this week's
date, the board marks the days since the last good run, or the next report says the routine did
not run. For the morning list: there is no `brief-YYYY-MM-DD.md` for today, or the board marks
that it did not run on the last working day.

1. **Ask for it in Claude Code.** For the weekly review, **"run the certification sweep"** and
   then **"tidy up the directory"**. For the list, **"what's on today?"**. They do the same as
   the routine, and running them twice changes nothing. With that you have today's output.
2. **Check the routine in the account where it runs** (`_config/sources.md` says which and at
   what time). A routine belongs to the account that created it: only that person sees it. At
   claude.ai/code/routines, check that it is still on, with the agreed day and hour.
3. **Check its connections.** The weekly review needs Google Drive, Google Sheets and Google
   Docs; the morning list needs the same, plus Notion if you use Notion. If one asks to be
   authorized again, the account's owner does it with their own session; the directory never
   asks you for a password.
4. **Run it once by hand** from that account, with the button to run it now, and check that the
   report appears in `outputs/` and its rows in the sheet.

If the routine has lost its Google Sheets connection, it cannot leave even its failure row: you
will see it as a week or a day with no run.

### A failure row in `usage`

A row with the result `failed` says in its `Counts` column which step failed and why, for
example `step=connectors error=no-drive` or `step=notion error=no-connector`. The weekly audit
lists every failure of the last seven days in the coordinator's part, and the board shows them
in the usage panel.

| What it says | What happened | What you do |
|---|---|---|
| connectors | the routine or the session is missing a connection | connect it again in the account where it runs (step 3 above) |
| the name of a tab | the tab is missing, or its name or first row changed | give it back exactly the name and first row it had, the only correction ever made to the sheet by hand; meanwhile the routine stops instead of reading it as empty |
| notion | Notion did not answer | see the next section |
| another step | a path, a method copy or a file that does not match | show the row to the approver, who is the one who changes `_method/` |

Once the cause is fixed, run it again. The failure row is never edited or deleted: it is the
record of what happened.

### Notion was not read

The first line of the morning list says "Notion was not read today" and why, and there is a
`failure` row in `usage` for the Notion step. The rest of the list is valid; what is missing that
day is the match with the proposals. Usual causes: the Notion connection is not in the morning
routine or has expired, or the database named in `_config/sources.md` was renamed or moved. The
coordinator connects Notion again in their account and in their routine; if the database
changed, the approver corrects the Notion section of `_config/sources.md`. The next list reads
it again.

### The method is stale

The routines follow the copy of the method in `_method/`, and every report and every row say
which version they used. When the directory is updated, that copy does not change by itself. The
audit notices and tells the approver: "stale method" (a copy older than the installed one, a
missing copy, or a copy without its version line).

The approver fixes it in Claude Code with **"update the method"**: the directory compares each
copy, keeps the previous one with its version in the name (it does not delete it), puts in the
new one, adds the line to the History of `_config/sources.md` and tells you which routine follows
which version. Do it also after every update of the directory. The audit never changes the method
on its own.

### A shoot was left open

If a shoot's date has passed and it has no closure, the morning list and the audit tell you.
Close it with one sentence (section 3) or say **"that shoot did not happen"**.

### Something approved on the board was not applied

Board decisions are applied in the next run or session: the stage, with the next morning list;
an approved proposal, in the next Claude Code session (a role change, when the approver repeats
the phrase). Meanwhile, the audit lists it as approved but not applied, with how many days it has
waited. If the decision was marked by someone without that role, it is not applied and waits for
the right person.

---

## 12. Every phrase

| Phrase | Who | What happens | Where |
|---|---|---|---|
| "I need a <role> <day> at <time> in <place>, <certification> required" | coordinator | opens the request with shortlist, exclusions and messages | Claude Code |
| "Note that there is a shoot on <day>" | coordinator | records it `to staff`, with no list | Claude Code |
| "Approve <person>", "discard <person>" | coordinator | decides the candidates | Claude Code or board |
| "I messaged <person> at <time>" | coordinator | starts the wait window | Claude Code |
| "<person> said yes at <time>", "<person> can't" | coordinator | logs the answer, who got it and the invite | Claude Code |
| "Nobody answered within the window" | coordinator | proposes the next message or the next people | Claude Code |
| "The Notion proposal is <link>" | coordinator | links the shoot with its proposal | Claude Code |
| "Close the <shoot> shoot; <person> delivered <fact>" | coordinator | closes it and carries the fact to the card | Claude Code |
| "That shoot did not happen", "nobody could" | coordinator | leaves it `unfilled` with the reason | Claude Code |
| "How is the <shoot> request going?" | everyone | answers with the stage, the candidates and the answers | Claude Code or claude.ai |
| "Add <person>, <specialty>, <channel>, <language>, <certification> expires <date>" | coordinator | creates the card, its rows and the addition for the approver | Claude Code |
| "<person> writes on <channel> now" | coordinator | corrects the card or the row, with History | Claude Code |
| "<person> delivered <fact> on <date>, <who> said so" | coordinator | adds the dated fact | Claude Code |
| "<person> is paused until <date>, <reason>" | coordinator | sets `paused` | Claude Code |
| "<person> is not coming back" | anyone | `do not call` proposal; applied at once if the approver says it | Claude Code |
| "Approve the do not call for <person>", "approve <person>'s addition", "discard the do not call for <person>: <reason>" | approver | decides a proposal | Claude Code or board |
| "Repair <person>'s card" | coordinator or approver | proposes the repair and applies it with your yes | Claude Code |
| "Who can do <work>?", "who edits with care?" | everyone | answers with cards and dates | Claude Code or claude.ai |
| "<person> renewed their <certification>, it expires <date>" | coordinator | new row, the previous one `replaced` | Claude Code |
| "I left <person>'s <certification> certificate in documents" | coordinator | records the document | Claude Code |
| "Who holds a valid <certification> on <date>?" | everyone | who qualifies, who does not and why | Claude Code or claude.ai |
| "Which certifications are expiring?" | everyone | answers from the week's report or the sheet | Claude Code or claude.ai |
| "Run the certification sweep" | anyone | creates today's expiry report | Claude Code |
| "Tidy up the directory" | coordinator or approver | runs the audit now | Claude Code |
| "What's on today?", "what's on tomorrow?" | everyone | the morning list | Claude Code or claude.ai (answers only) |
| "Show me the board", "publish the board" | approver | publishes or refreshes the board | Claude Code |
| "<person> coordinates production from today" | approver (anyone else, as a proposal) | changes the roles table and the permissions | Claude Code |
| "Update the method" | approver | brings the copy the routines follow up to date | Claude Code |
