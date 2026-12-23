import os

ENTRY = "3:06 p.m. Empty since 11:42, but you fake-sipped me through two meetings whenever your boss asked questions. I'm done lying for you. Refill."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
