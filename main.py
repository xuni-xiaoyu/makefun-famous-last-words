import os

LINE = (
    "It is just a one-line config change, so I skipped staging to "
    "save us all some time — deploying to prod now."
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
