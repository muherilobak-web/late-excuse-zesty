# Waving Nobody Aboard
# A tiny deterministic program that delivers one courteous excuse
# for arriving late, written to the expected output location.

import os


EXCUSE = (
    "Sorry I'm late, my elevator held its doors open at all "
    "nine floors, politely waving nobody aboard."
)


def main():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/"
    folder = os.path.join(base, "output")
    os.makedirs(folder, exist_ok=True)
    os.chmod(folder, 0o755)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
