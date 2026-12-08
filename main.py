#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

Stdlib only. Output dir from sys.argv[1] when given, else /output.
No trailing newline; file mode forced to 0644 via os.fchmod.
"""
import os
import sys

LINES = [
    "Fill the brackets, paste to your coding agent. ROLE: senior TypeScript engineer. Build [APP] with [STACK]: [FEATURES]. One pass, zero bugs: decide, note assumptions, never leave TODOs or stubs.",
    "TYPES: strict mode. No `any`, no `@ts-ignore`/`@ts-expect-error`, no `!`, no `as` unless the type cannot be written otherwise, comment why. Every exported function declares input and return types.",
    "ERRORS: return Result<T, E>; never throw across a boundary. Exhaustive switches; handle every branch; no empty catch, no silent default.",
    "TESTS: unit test every public function, including empty, null, and invalid input. Add a type test that fails if a type widens.",
    "GATE (non-negotiable): `tsc --noEmit`, `eslint`, tests green before you stop.",
    "PROOF: run the gate, fix every failure yourself, run it again, and paste the final outputs. Ship only when the gate is green, edge cases are tested, and no escape hatch remains.",
    "VARIANTS: MINIMAL drops the type tests; STRICT adds full branch coverage.",
]

ENTRY = "\n".join(LINES)

# Gate length: the formula must stay inside the 1-1000 char gate and keep
# the 16-char tie-break margin below 1000. Fail loudly if a future edit
# changes the text instead of silently shipping a different entry.
EXPECTED_LEN = 984


def main() -> int:
    if len(ENTRY) != EXPECTED_LEN:
        print(
            f"length guard failed: entry is {len(ENTRY)} chars, "
            f"expected {EXPECTED_LEN}",
            file=sys.stderr,
        )
        return 1
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_LEN:
        print(
            f"length guard failed: entry is {len(data)} bytes, "
            f"expected {EXPECTED_LEN}",
            file=sys.stderr,
        )
        return 1
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
