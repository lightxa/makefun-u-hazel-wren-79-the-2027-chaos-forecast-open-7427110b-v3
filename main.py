"""The 2027 Chaos Forecast Open, variant 3.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
Pure stdlib, deterministic, no network.

Forecast angle: the 2027 crisis priced into the most ordinary street
object, a parking meter outside a clinic, where the meter eats a family's
lunch money before the family does. One concrete scene, one exact number,
one thing a person would say out loud.
"""

import os

ENTRY = (
    "In 2027 the parking meter outside the clinic charges $14 an hour, "
    "so Dad feeds it his lunch money and sighs, "
    "'The car eats before we do.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1 to 140 characters"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
