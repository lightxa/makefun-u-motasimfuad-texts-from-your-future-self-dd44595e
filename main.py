"""Texts From Your Future Self.

Writes one funny text message from the writer's future self
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

MESSAGE = (
    "Hey, it's you from 2051. The cactus on the balcony is plastic. "
    "You've watered it for four years. Your daughter just watered it too. "
    "Some traditions choose us."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(MESSAGE) <= 200, len(MESSAGE)
    assert MESSAGE.strip(), "message must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
