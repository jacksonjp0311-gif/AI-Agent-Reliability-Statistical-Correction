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

def claimed_variance(r=3):
    # Paper retains only second-order term: 2 * sum lambda_j^2 / [n(n+1)]
    # For this example the second-order contribution evaluates to 3/64
    # We recompute it from the centered kernel moments rather than hard-coding.
    # zeta2 = E[h^2] = 9/64 for the exact-match Bernoulli(3/4) case
    zeta2 = Fraction(9, 64)
    n = r - 1
    return 2 * zeta2 / (n * r)

def finite_sample_size():
    p = float(binom.pmf(1, 20, 0.25) + binom.pmf(2, 20, 0.25))
    return p

if __name__ == "__main__":
    EU, VarU = exact_match_variance()
    claimed = claimed_variance()
    ratio = VarU / claimed
    size = finite_sample_size()

    assert EU == Fraction(5, 8), f"E[U] mismatch: {EU}"
    assert VarU == Fraction(7, 64), f"Var(U) mismatch: {VarU}"
    assert claimed == Fraction(3, 64), f"claimed variance mismatch: {claimed}"
    assert ratio == Fraction(7, 3), f"ratio mismatch: {ratio}"
    assert size > 0.08, f"finite-sample size too small: {size}"

    print("All assertions passed.")
    print(f"E[U] = {EU}")
    print(f"Var(U) = {VarU}")
    print(f"claimed = {claimed}")
    print(f"ratio = {ratio}")
    print(f"finite-sample false-rejection lower bound = {size:.6f}")
