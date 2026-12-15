#!/usr/bin/env python3
"""Entry for make.fun bounty "Save the Oversalted Soup" ($2, https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e), by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path

TEXT = '1. Reserve 500 ml of the salty broth.\n2. Add 750 ml hot water, 200 g diced potato and 150 g rinsed canned beans; simmer 12 minutes until the potato is tender.\n3. Stir in 100 g frozen peas and 1 tablespoon lemon juice; simmer 2 minutes.\n4. Taste: add reserved broth 100 ml at a time for body, or hot water if still too salty.\n5. Finish with 1 tablespoon olive oil and black pepper; serve with unsalted bread.\nWhy it works: dilution lowers the salt in every spoonful, while potato, beans and peas add unsalted bulk so nothing is wasted.'

def main():
    assert len(TEXT.split()) <= 120
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
