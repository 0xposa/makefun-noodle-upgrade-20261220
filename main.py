"""One humble noodle pack, dressed up for a midnight feast."""

import os

LINE = "Toss the noodles in sambal bawang and sweet soy, crown them with a jammy egg, a double shower of crispy fried shallots and fresh sliced bawang, and shattered kerupuk on top — one packet, suddenly the midnight Jakarta warung everyone queues for."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
