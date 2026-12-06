"""Write the one-line cat-name entry to entry.txt in the output directory."""

import os

ENTRY = "My cat is Noodle because the second I pick him up he goes completely limp and dangles from my arms like wet spaghetti."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
