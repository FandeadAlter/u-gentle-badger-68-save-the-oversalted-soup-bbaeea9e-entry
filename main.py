"""Save the Oversalted Soup: print one rescue plan and write it to a file."""

import os

ENTRY = """1. Put a kettle on. Ladle half the soup into a container; set it aside to cool, then freeze it as salty stock. Nothing is wasted.
2. Add 750 ml boiling water, 300 g frozen mixed vegetables, and 150 g red lentils to the pot. Add no salt or stock cubes. Simmer 12 minutes, stirring twice.
3. Taste. Stir in 1 tablespoon lemon juice or vinegar, 2 tablespoons olive oil or butter, and black pepper. Simmer 2 minutes.
4. If still salty, serve over plain couscous: 200 g couscous plus 300 ml boiling water, covered for 5 minutes.
Why it works: replacing half the salty soup with unsalted ingredients roughly halves the salt in every spoonful."""


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
