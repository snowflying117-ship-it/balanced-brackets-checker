"""For each input line, write true/false for balanced (), [], {} nesting.

Reads the single file in the input directory (MAKEFUN_INPUT_DIR or /input)
and writes the matching .out file in the output directory. Only the six
bracket bytes count; every other byte is ignored. Lines end at LF only.
"""

import os

OPENERS = {40: 41, 91: 93, 123: 125}  # ( [ { -> matching closer
CLOSERS = {41, 93, 125}


def line_is_balanced(line: bytes) -> bool:
    stack = []
    for byte in line:
        closer = OPENERS.get(byte)
        if closer is not None:
            stack.append(closer)
        elif byte in CLOSERS:
            if not stack or stack.pop() != byte:
                return False
    return not stack


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()  # the trailing LF ends the last line, no extra line
    answers = []
    for line in lines:
        answers.append(b"true" if line_is_balanced(line) else b"false")
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as fh:
        fh.write(b"\n".join(answers) + b"\n" if answers else b"")


if __name__ == "__main__":
    main()
