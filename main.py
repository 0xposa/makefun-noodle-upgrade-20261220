"""One Packet, One Genius Upgrade — sharpened entry for Mami (make.fun).

Writes one upgrade line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = 'Crack a jammy egg over it, swirl in chili crisp, sesame oil and a knob of butter, shower it with spring onion — one packet, suddenly a midnight Tokyo counter.'


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
