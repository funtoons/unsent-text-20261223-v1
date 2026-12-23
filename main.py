import os

TEXT = "mom, sorry I let it ring that Sunday because I figured you'd just call again, I'd pick up on the first ring now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
