"""Write the one reply that ends any group-chat argument.

Pure standard library. Writes a single message (15 words, 87 characters)
to /output/entry.txt, creating the output directory if needed.
"""

import os

LINE = (
    "I'm adding Mom. She has the screenshots, she's typing, "
    "and nobody here is her favorite."
)


def _output_dir() -> str:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = [env_dir, "/output", "out"] if env_dir else ["/output", "out"]
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "out"


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be 1-280 characters")
    out_dir = _output_dir()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
