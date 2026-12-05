import os

# One line, written exactly as the chat name.
NAME = "me, the judge, and my 47 deleted drafts"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NAME)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
