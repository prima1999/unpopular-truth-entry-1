import os

TEXT = "Nobody is too busy; they just ranked you below scrolling and called the ranking a schedule."
TARGET = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(f"{TEXT}\n")


if __name__ == "__main__":
    main()
