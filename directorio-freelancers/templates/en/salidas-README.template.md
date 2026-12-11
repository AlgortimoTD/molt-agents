# outputs/

What the directory leaves written. Each file is created once, with its date in the name, and
is never rewritten: if a run finds today's already created, it writes nothing but its
`no change` row in the `usage` tab. A correction is a new file, not a change to the old one.

- `expiries-YYYY-MM-DD.md`: the report of each weekly review, by tier and by person. It opens
  with "What each role has to do".
- `audits/YYYY-MM-DD-audit.md`: the report of each audit, which runs in the same weekly review.
- `brief-YYYY-MM-DD.md`: the morning list of each working day: per project, what happens today
  and tomorrow, who is confirmed, who has not answered, which certification expires before the
  shoot, and which Notion proposals do not match the sheet. It opens with "What each role has
  to do".
- `board.json`: the configuration of the published board (its ids and the vocabulary names, no
  data about any person). Written when the board is published.
- `how-to-operate-the-directory.md`: the operating guide.

The whole pool is not in this folder: it is seen in the `directory-data` sheet or on the
board, also from the phone.
