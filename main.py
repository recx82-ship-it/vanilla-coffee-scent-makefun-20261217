#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe (<=800 chars)."""
import os

TEXT = """Velvet Cafe Simmer Pot (room scent only)
Ingredients: 500g water, 18g whole coffee beans lightly cracked, 1 vanilla pod (3g) split and scraped, 6g cocoa nibs or 5g cocoa powder, 4g orange peel (no pith), 2g cinnamon stick, 1g cardamom pods cracked, 8g dark brown sugar, 1g fine salt.
1. Add everything to a small saucepan; bring just to a bare simmer (small bubbles, about 85C), never a rolling boil.
2. Turn to the lowest heat, lid ajar, and simmer 25 minutes. Top up with 100g hot water if it drops below halfway.
3. Strain into a heatproof bowl, or leave in the pan off the heat; set where air moves gently. Re-simmer once next day, then discard.
Scent: vanilla silk over fresh espresso, rounded by cocoa, a whisper of orange and spice, like a patisserie at opening. Never apply to skin."""


def main() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {out} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
