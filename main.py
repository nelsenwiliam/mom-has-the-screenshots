"""Write the one reply that ends any group-chat argument.

Pure standard library. Writes a single message (15 words, 87 characters)
to /output/entry.txt, creating the output directory if needed.
"""

import os

MESSAGE = (
    "I'm adding Mom. She has the screenshots, she's typing, "
    "and nobody here is her favorite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
