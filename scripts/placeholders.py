"""Create only missing translation stubs. Existing translations are never overwritten."""
from library import DOCS


def main():
    en, zh = DOCS["en-US"], DOCS["zh-Hans"]
    added = 0
    for page in sorted(en.rglob("*.md")):
        target = zh / page.relative_to(en)
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("x", encoding="utf-8", newline="\n") as stub:
            stub.write("<!-- use-English -->\n")
        added += 1
    print(f"Added {added} Simplified Chinese placeholders.")


if __name__ == "__main__":
    main()
