import os

# One sentence from the bus itself: it saw the wave, checked the mirror,
# and still chose the timetable over stopping.
LINE = "I saw you wave, checked my mirror, and chose the timetable over our relationship."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
