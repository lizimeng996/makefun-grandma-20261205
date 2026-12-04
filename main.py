"""Writes the program's one-line explanation of make.fun to /output/entry.txt."""
from pathlib import Path


LINE = "Grandma, it's like a village baking contest, except the bakers are robots, the cakes are computer programs, and the prize is internet money that lands in your digital purse."

def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
