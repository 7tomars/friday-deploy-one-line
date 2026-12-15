# Friday deploys and the 2am page they schedule for you.
import os

LINE = (
    "Friday deploys never break prod. They just book you a 2am reunion "
    "with it, in your pajamas."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
