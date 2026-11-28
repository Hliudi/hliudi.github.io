"""Build static GitHub Pages links for both spellings of REACHABLE."""

from itertools import product
from pathlib import Path


destination = Path("_site")
redirect = Path("redirect.html").read_bytes()
destination.mkdir(exist_ok=True)
(destination / "index.html").write_bytes(redirect)

for name in ("reachable", "reacheable"):
    for letters in product(*[(char, char.upper()) for char in name]):
        alias = "".join(letters)
        if alias == "REACHEABLE":
            continue  # The project repository serves this URL directly.
        directory = destination / alias
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "index.html").write_bytes(redirect)
