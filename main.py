"""Funniest one-sentence excuse for leaving someone on read (limit: 240).
Revision: re-checked the winner against the gate after a local run.

Eight candidates, scored 1-5 each on scene specificity (S), voice (V),
and ending twist (T). Highest total wins.

1. "Sorry, I was busy and then I forgot, which is basically my brand."
   S=1 V=3 T=2 total=6 -- honest, but no scene and no twist.
2. "Your message deserved a thoughtful reply, so I thought about it
   for nine days and achieved absolutely nothing."
   S=3 V=4 T=4 total=11 -- clean and quotable, a little familiar.
3. "I read it instantly, drafted six replies, hated all six, and
   accidentally promoted my silence to a personality trait."
   S=5 V=5 T=5 total=15 -- the six drafts make it concrete, the
   escalation is believable, and the punchline lands at the end.
4. "You sent 'we need to talk' at midnight, so I legally required
   a snack, a witness, and a lawyer."
   S=5 V=4 T=4 total=13 -- vivid, but only fits one kind of message.
5. "I opened it with wet hands over a sink full of dishes and chose
   survival over punctuation."
   S=4 V=3 T=3 total=10 -- good image, excuse expires too fast.
6. "My read receipt was brave; the rest of me filed for an extension."
   S=2 V=4 T=4 total=10 -- sharp voice, thin on believable reason.
7. "I was composing the perfect answer in the shower and the water
   washed away all my courage."
   S=3 V=3 T=3 total=9 -- pleasant, twist is soft.
8. "Every day I didn't reply made replying require a press release,
   and I do not have a communications team."
   S=3 V=4 T=4 total=11 -- relatable spiral, slightly long-winded.

Winner: candidate 3 (15/15).
"""

from pathlib import Path

LINE = (
    "I read it instantly, drafted six replies, hated all six, and "
    "accidentally promoted my silence to a personality trait."
)
LIMIT = 240


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"{len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    if not out.parent.is_dir():
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters (limit {LIMIT}) -> {out}")


if __name__ == "__main__":
    main()
