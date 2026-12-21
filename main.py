"""One humble noodle pack, dressed up for a midnight feast."""

import os

LINE = "Take that humble instant noodle pack, crown it with a jammy egg, chili crisp, sesame oil, a melting knob of butter, and fresh scallions, and suddenly you are slurping at a hushed Tokyo counter past midnight."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
