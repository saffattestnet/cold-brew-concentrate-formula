"""Cold brew concentrate entry: writes one recipe of at most 180 characters.

Every character is spent on numbers or steps: an 80g to 640g (1:8)
concentrate, a sea-salt grind cue, a 16-hour room-temperature steep, a
double filter, a 1:1 dilution over ice, and the anti-bitterness secret
(a pinch of salt, and never squeezing the grounds, which forces out the
harsh, bitter fines).
"""

import os

LINE = (
    "80g coarse sea-salt-grind coffee (1:8) + 640g cold water; stir in "
    "jar, lid, steep 16h room-temp; filter twice; dilute 1:1 over ice. "
    "Secret: pinch of salt, never squeeze grounds."
)


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, so write the line
    # exactly as it should be judged.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
