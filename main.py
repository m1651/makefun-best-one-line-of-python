"""Best One Line of Python entry.

The one-liner below uses Machin's formula
    pi = 16 * arctan(1/5) - 4 * arctan(1/239)
with the Taylor series for arctan, evaluated in exact integer
arithmetic scaled by 10**1010; the extra ten guard digits absorb the
per-term integer-truncation error, so all 1000 printed decimal places
are correct. No imports, no floats: arbitrary precision, one expression.
"""

import os

LINE = (
    "print((lambda s:s[0]+'.'+s[1:1001])(str("
    "16*sum((-1)**k*10**1010//(2*k+1)//5**(2*k+1)for k in range(800))"
    "-4*sum((-1)**k*10**1010//(2*k+1)//239**(2*k+1)for k in range(300)))))"
)


def main():
    """Write the one-liner to /output/entry.txt with mode 0644."""
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
