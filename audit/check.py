"""Replay finite identities underlying the two analytic examples."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

for line in (ROOT / "audit" / "SOURCE-SHA256.txt").read_text().splitlines():
    digest, name = line.split("  ")
    assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name

products = 0
for first in range(1, 41):
    probability = Fraction(1)
    for last in range(first, 100):
        probability *= Fraction(last, last + 1)
        assert probability == Fraction(first, last + 1)
        products += 1

prefix_checks = 0
for mask in range(1, 1 << 10):
    for j in range(10):
        if mask & (1 << j):
            selected_before_boundary = sum(
                2**i for i in range(j + 1) if mask & (1 << i)
            )
            assert Fraction(selected_before_boundary, 2 ** (j + 1)) >= Fraction(1, 2)
            prefix_checks += 1

print(f"Original proof hashes verified. {products} product and {prefix_checks} block-prefix identities passed.")
