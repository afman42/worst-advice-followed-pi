import os

ENTRY_TEXT = '"Just wing the presentation, confidence is 90% of it," my boss said — I winged it, and the other 10% turned out to be the entire presentation.'


def write_entry(out_dir=None):
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
