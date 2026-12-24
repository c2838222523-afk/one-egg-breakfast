import os

ENTRY = "Fry one egg in chili crisp until the whites lace, then spoon the hot oil over a jammy yolk: crunch, heat and sauce from one spoon — luxury, no extra pan."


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
