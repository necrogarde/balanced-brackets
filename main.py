#!/usr/bin/env python3
"""Balanced brackets checker for make.fun program/v1 bounty."""
import os


# Every byte except the six ASCII brackets is removed in C before scanning.
DELETE_NON_BRACKETS = bytes(
    b for b in range(256) if b not in b"()[]{}"
)

OPEN = (40, 91, 123)
CLOSE_PAIR = {40: 41, 91: 93, 123: 125}


def is_balanced(line: bytes) -> bool:
    stack = bytearray()
    for c in line.translate(None, DELETE_NON_BRACKETS):
        if c in OPEN:
            stack.append(CLOSE_PAIR[c])
        elif not stack or stack.pop() != c:
            return False
    return not stack


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(input_dir))
    in_name = next(n for n in names if n.endswith(".in"))
    case_id = in_name[:-3]
    with open(os.path.join(input_dir, in_name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = bytearray()
    for line in lines:
        out += b"true\n" if is_balanced(line) else b"false\n"
    with open(os.path.join(output_dir, case_id + ".out"), "wb") as f:
        f.write(bytes(out))


if __name__ == "__main__":
    main()
