"""One Packet, One Genius Upgrade (make.fun entry).

Writes one sentence to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = (
    "Crack a jammy egg into the broth, swirl in chili crisp and a knob "
    "of butter, and that packet suddenly tastes like a Tokyo counter at "
    "midnight."
)


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
