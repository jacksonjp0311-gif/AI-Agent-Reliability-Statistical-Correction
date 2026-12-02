#!/usr/bin/env python3
"""Exact verification of the Bernoulli counterexample and finite-sample size."""
from itertools import product
from fractions import Fraction
from scipy.stats import binom

def exact_match_variance():
    probs, Us = [], []
    for outs in product([0, 1], repeat=3):
        p = Fraction(1)
        for y in outs:
            p *= Fraction(3, 4) if y == 1 else Fraction(1, 4)
        pairs = [int(outs[i] == outs[j]) for i in range(3) for j in range(i + 1, 3)]
        U = Fraction(sum(pairs), 3)
        probs.append(p)
        Us.append(U)
    EU = sum(p * u for p, u in zip(probs, Us))
    EU2 = sum(p * u * u for p, u in zip(probs, Us))
    return EU, EU2 - EU**2

def finite_sample_size():
    p = float(binom.pmf(1, 20, 0.25) + binom.pmf(2, 20, 0.25))
    return p

if __name__ == "__main__":
    EU, VarU = exact_match_variance()
    print(f"E[U] = {EU}")
    print(f"Var(U) = {VarU}")
    print(f"claimed = 3/64")
    print(f"ratio = {VarU / Fraction(3, 64)}")
    print(f"finite-sample false-rejection lower bound = {finite_sample_size():.6f}")
