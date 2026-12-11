import os

"""3-ingredient recipe line (gate: 1..160 chars) written to entry.txt."""

ENTRY = (
    "Chicken thighs, soy and honey: sear skin-down in a dry, "
    "ripping-hot pan until crisp, glaze off the heat, rest "
    "5 minutes — lacquered, juicy, bistro-rich."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
