import os

LINE = (
    "Told Alexa to call you. She played polka for an hour instead. "
    "I danced, Grandma filmed it, and if that video surfaces, "
    "I was never here. -Grandpa"
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
