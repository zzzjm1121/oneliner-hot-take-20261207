"""Write one hot take on AI coding agents to /output/entry.txt.

Standard library only; no network, no dependencies.
"""

import os

LINE = (
    "AI coding agents have not made junior developers senior; "
    "they have made senior developers the only people left who "
    "can tell the code is wrong."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
# not only white space, and a single unhedged sentence.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
assert LINE.strip(), "line must not be only white space"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Echo the entry so the run log shows exactly what was written.
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
