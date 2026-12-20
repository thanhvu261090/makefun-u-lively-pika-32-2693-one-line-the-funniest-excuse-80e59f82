"""One-line funniest excuse for calling in sick.

Entry for the make.fun bounty
u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.
Writes the single entry line (136 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output) and prints it to stdout.
Standard library only.
"""

import os

ENTRY = "Sorry boss, my immune system just unionized, went on strike, and is demanding sick pay, soup, and a full day of horizontal negotiations."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
