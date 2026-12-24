import os

ENTRY = "Soft bread + crispy-edged fried egg + sweet lettuce + smoky bacon + crispy-edged fried egg + soft bread = one egg luxury breakfast"


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) < 180
    assert "http" not in ENTRY and "#" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
