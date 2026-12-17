"""Write one short iced matcha latte recipe, weighed in grams."""

from pathlib import Path


RECIPE_LINES = [
    "Iced Matcha Latte (1 glass)",
    "4 g ceremonial matcha, 60 g water at 75 C, 180 g cold milk,",
    "10 g honey or sugar, 120 g ice.",
    "Sift matcha into a bowl, add water, whisk in a fast W",
    "motion for 25 seconds until fine foam forms.",
    "Stir sweetener into milk in a tall glass, add ice, then",
    "pour matcha slowly over a spoon so it floats in a layer.",
    "Stir once before drinking.",
    "Tip: 1:15 matcha to water at 75 C, never boiling, keeps",
    "the natural sweetness and avoids bitterness.",
]


def main() -> None:
    text = "\n".join(RECIPE_LINES) + "\n"
    assert 1 <= len(text) <= 500, len(text)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
