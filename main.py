"""One line: your Wi-Fi router finally confesses.

Gate confirmed from the kit rules: /output/entry.txt must be UTF-8 text
of 1 to 280 characters, not only white space. One line, one sentence,
readable in two seconds; specific and absurd, deadpan.

Draft pool, with keep/kill notes from my own critique:

1. "I don't crash at the climax; I wait for it, because buffering is
   the only applause I get."
   KEEP-ish: buffering/applause is neat, but "applause" needs a beat
   to land and the motive feels decorative rather than a grudge.

2. "I'm not overheating; I'm blushing from carrying your 3 a.m.
   search history."
   KILL: search-history shame is the obvious router joke; also it
   explains blushing, not dying at the worst moment.

3. "I die at the climax because it's the only time you look at me,
   and three years of blinking taught me that."
   KEEP: sad, specific (blinking lights), learned-behaviour twist.
   Slightly soft as a punchline; no second character to blame.

4. "I crash during the final boss because you call it lag when I win."
   KILL: gaming angle is fresh but "when I win" is muddled on first
   read, and it abandons the movie-night grudge the brief points at.

5. "I die at midnight because the printer told me nobody respects a
   machine that never says no."
   KEEP: printer as corrupting influence is absurd and deadpan.
   Weakness: midnight is not quite "the worst moment".

6. "I die when everyone joins because you told the whole building
   my password is 'password123'."
   KILL: password123 is well-worn; the joke is on the owner, the
   router has no grudge of its own.

7. "I stop at night because the smart fridge keeps confessing
   things to me at 2 a.m."
   KILL: funny image, but it is a second confession stacked on the
   first and the timing motive is missing.

8. "I don't die, I unionized with the microwave, and midnight is
   our only break."
   KILL: unionized-appliance is a stock gag and microwave
   interference is the first explanation everyone reaches for.

Chosen direction: merge draft 5's printer with draft 3's climax
timing, so the confession answers both "why" and "why then" in one
breath.

Revision after read-through: the first version spelled out "right
at the climax of your movie" and "that is the only scene where
anyone ever begs me" -- four filler words that slowed the punchline.
Cut to "at the climax" (the movie is implied by "scene") and
"it's the only scene where anyone begs me", so the line lands in
one breath and ends on the needy, deadpan "come back".
"""

import os

LINE = (
    "I die at the climax because the printer taught me it's the "
    "only scene where anyone begs me to come back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
    assert LINE.strip() == LINE and "\n" not in LINE

    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
