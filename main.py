import os

ENTRY = "Mum's sambal eggs: never wash the wok — crack eggs into its leftover red oil, let chilli lace the whites until crisp and sizzling, then eat on rice before Dad claims the pan."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
