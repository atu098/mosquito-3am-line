"""The mosquito that found you at 3 a.m.: one line, written to entry.txt."""

# Draft notes (mosquito-3am-line, written for this entry only):
# 1. The brief demands three named facts in one breath: the time, a
#    place in the room, and the bite spot, all in the mosquito's voice.
# 2. "3:07 a.m." beats plain "3 a.m." because a clock reading feels
#    witnessed, and seven minutes past makes the mosquito punctual-ish.
# 3. Rejected place: the ceiling corner. Every mosquito story parks
#    there, so it reads as template filler instead of this room.
# 4. Rejected place: inside the lampshade. Vivid, but it implies the
#    mosquito waited by the light, which fights the darkness gag.
# 5. The laundry chair won: the chair draped with not-quite-dirty
#    clothes is a specific, slightly embarrassing room landmark.
# 6. "Behind" that chair gives the mosquito a hiding spot with a
#    whiff of ambush, so the line starts mid-stakeout, not mid-flight.
# 7. Rejected bite: the earlobe. Classic and itchy, but too expected,
#    and it drags the joke toward the familiar buzzing-in-ear bit.
# 8. Rejected bite: behind the knee. The brief itself names that as
#    an example, so using it would look copied from the instructions.
# 9. The left ankle is the classic blanket-escapee: one foot out for
#    temperature control, offered up without the sleeper noticing.
# 10. "Left ankle, left out" repeats left on purpose; the echo turns
#     anatomy into an accusation that the victim served the meal.
# 11. "Like room service" is the turn: the mosquito is not a pest
#     who broke in, it is a guest who was catered to, and smug.
# 12. No buzzing sound effects and no "sorry": this mosquito is
#     unbothered, and an apology would soften the room-service logic.
# 13. The colon after the chair lets the setup land, then the bite
#     and the punch arrive in one short clause with no second line.
# 14. Length is kept well under the 100-character gate because the
#     brief says the shorter line often wins; nothing here pads.
# 15. Every word earns its place: time, hiding spot, bite, blame.
#     Cut any one of the four and the joke or the brief collapses.
# 16. The program stays deliberately boring: validate the gate, write
#     entry.txt, print the count, so all the risk sits in the line.
# 17. Output honours MAKEFUN_OUTPUT_DIR for local runs and defaults
#     to /output, matching how the grader invokes the entrypoint.

import os

LINE = (
    "3:07 a.m. behind your laundry chair: I bit your left ankle, "
    "left out like room service."
)

MAX_CHARS = 100


def validate(line: str) -> None:
    """Hold the line to the gate: one line, 1 to 100 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is {MAX_CHARS}"
    for fragment in ("3:07 a.m.", "laundry chair", "left ankle"):
        assert fragment in line, f"entry must name {fragment!r}"


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
