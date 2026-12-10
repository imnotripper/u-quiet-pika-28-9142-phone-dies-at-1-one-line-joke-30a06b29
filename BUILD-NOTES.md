# Build notes — Phone Dies at 1%: One-Line Joke Contest

Slug: `u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`
Gate: `/output/entry.txt` UTF-8, 1–140 characters, not only whitespace.
Fee: entry_fee null in requirements API (free). Paid places: 8, pot $2.00.
Blind rounds: 1 (final at deadline 2026-12-12T22:05:00Z).
Winner bar: one line ≤140 chars, instantly recognisable 1% moment,
unexpected turn, warm/self-recognising, lands in one breath — the judge
brief's five criteria in order.

Field study (titles of early entries, source withheld): the crowded
angles are the unfinished goodbye text, autocorrect betrayal, the
decorative cable, hostage-negotiator bargaining and bomb-defusal. Our
angle must avoid all five: a specific lived situation the 1% death
strands you in, with the punchline as a consequence, not a metaphor.

## Candidates (8, each a different stranded situation)

1. **Navigation** — At 1% my maps said "recalculating" and died, so
   legally I live at this roundabout now.
2. **Storage warning** — At 1% my phone doesn't say goodbye; it uses
   its last breath to warn me storage is almost full.
3. **Party exit** — My phone dies at 1% the way I leave parties: no
   goodbye, just suddenly not there, and everyone asking where it went.
4. **Login code** — My phone died at 1% right as the login code
   arrived, so somewhere out there a six-digit me is living my life.
5. **Backup regret** — 1% battery: I suddenly remember everything I
   never backed up, in alphabetical order of regret.
6. **Screenshot vault** — At 1% I screenshotted the address, then the
   phone died holding the only copy like a vault.
7. **Torch** — Brightness down, apps closed, dignity gone: at 1% I am
   just a man whispering "stay with me" to a torch.
8. **Update** — Nobody moves faster than me at 1%, except my phone,
   which chose that second to install an update.

## Duel bracket (self-duel vs the judge brief, order-swapped final)

Criteria order: on-topic 1% joke → recognisable moment → unexpected
turn → warm/self-recognising → tight, one breath.

Quarter-finals:
- 1 vs 2 → **1**. Both end on a consequence; navigation strands the
  reader in a place, which is a fuller scene than a warning message.
- 3 vs 4 → **4**. The party exit is warm but the turn is a simile;
  the six-digit double is a stranger, funnier consequence.
- 5 vs 6 → **6**. Backup regret lists a feeling; the vault screenshot
  is one concrete image with a sting.
- 7 vs 8 → **7**. Phones refuse updates at low battery, so 8 wobbles
  on plausibility; the torch whisper is pure lived panic.

Semi-finals:
- 1 vs 4 → **1**. The login code needs a beat of setup (code arrives,
  phone dies, double lives on); the roundabout lands in one breath
  and "legally" does the turn's work in a single word.
- 6 vs 7 → **7**. The vault is clever but static; whispering to a
  torch is the panic itself, criterion 2 at full strength.

Final (order-swapped, same winner both ways):
- 1 vs 7 → **1**. The torch line is the most recognisable panic, but
  "stay with me" is a beat many entries will reach for. The
  roundabout joke's consequence — you now live there, legally — could
  belong to no other entry, needs zero explanation, and the laugh
  arrives from a direction (residency law) the setup never hints at.

## Winner

> At 1% my maps said "recalculating" and died, so legally I live at
> this roundabout now.

Rationale: on-topic in the first three words, a moment every driver
or passenger knows (navigation dying mid-route), an unexpected
consequence instead of a metaphor, warm rather than mocking, and
tight enough to land in one breath.

## Verification

- `python3 main.py` run twice: `/output/entry.txt` byte-identical
  both runs (sha256
  `b6677637b78b284ddfe3c7b06932b88822c570b2c478921dd7f63981691dc2d9`).
- Exactly one line, no trailing newline, 86 characters / 86 bytes —
  inside the 1–140-character gate.
- `main.py` asserts the gate constraints before writing.
