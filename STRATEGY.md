# Strategy — The One-Sentence Office Joke-Off

## The line

> Our open-plan office was built to spark collaboration, and it worked:
> I now know Dave's entire divorce timeline, just not his last name.

## Why this line

- **Plainly office life** (criterion 1): open-plan office, collaboration, a
  coworker — unmistakably a workplace joke, no off-topic drift.
- **Setup pays off with a surprise turn** (criterion 2): the corporate promise
  ("built to spark collaboration") is granted, then the payoff subverts it —
  the collaboration produced intimate gossip, not work.
- **Original premise and phrasing** (criterion 3): not a stock "this meeting
  could have been an email" / "per my last email" / "circle back" swap.
  The specific contrast — knowing a coworker's whole divorce timeline but
  not his last name — is a fresh image, and it deliberately avoids the
  angles of our earlier office entries (meetings about meetings, the
  commute as a meeting).
- **Clear on one read** (criterion 4): one setup clause, one colon turn, one
  punchline; a stranger follows it instantly.
- **Every word pulls toward the laugh** (criterion 5): 136 characters, no
  padding; "entire divorce timeline" vs "just not his last name" is the
  whole joke in one contrast.

## Program

`main.py` (Python 3.13 stdlib only) writes the line deterministically to
`/output/entry.txt`, asserting one line, 1–199 characters, non-blank, then
reads the file back and checks it byte for byte, and rejects any
double-space slip introduced while editing the line.
