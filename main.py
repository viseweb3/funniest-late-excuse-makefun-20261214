"""Write the one-line late excuse entry for this make.fun bounty."""

import os

ENTRY = (
    "Sorry I'm late — I got stuck in a revolving door with a man who kept "
    "saying 'after you' and treated politeness as a hostage negotiation."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
