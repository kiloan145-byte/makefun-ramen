"""One-line recipe for the perfect bowl of ramen.

Writes the recipe as a single UTF-8 line (199 characters, within
the 200-character gate) to entry.txt in $MAKEFUN_OUTPUT_DIR.
"""
import os

# Title: Converted

RECIPE = (
    "Crisp 4 garlic in 45ml oil at 160°C, simmer 600ml stock + "
    "15ml soy + 5g miso 5 minutes, noodles 120g 90 seconds, top "
    "6-minute egg; Rudi, who swore instant was enough, signs the "
    "empty bowl: converted."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
