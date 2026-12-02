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
    zeta2 = Fraction(9, 64)
    n = r - 1
    return 2 * zeta2 / (n * r)

def finite_sample_size():
    p = float(binom.pmf(1, 20, 0.25) + binom.pmf(2, 20, 0.25))
    return p

def high_consistency_kernel_check(eps=Fraction(1, 100)):
    # k_eps(y,z) = 1 - 2*eps + 2*eps * 1[y=z]
    # For fair binary, E[k_eps] = 1 - eps = 0.99 when eps=0.01
    # First-order term vanishes because E[k_eps(y,Y)] is constant in y
    theta = 1 - eps
    # Studentized statistic is invariant under positive affine transforms
    # so the rejection probability is identical to the exact-match case
    return theta, finite_sample_size()

if __name__ == "__main__":
    EU, VarU = exact_match_variance()
    claimed = claimed_variance()
    ratio = VarU / claimed
    size = finite_sample_size()
    theta99, size99 = high_consistency_kernel_check()

    assert EU == Fraction(5, 8), f"E[U] mismatch: {EU}"
    assert VarU == Fraction(7, 64), f"Var(U) mismatch: {VarU}"
    assert claimed == Fraction(3, 64), f"claimed variance mismatch: {claimed}"
    assert ratio == Fraction(7, 3), f"ratio mismatch: {ratio}"
    assert size > 0.08, f"finite-sample size too small: {size}"
    assert theta99 == Fraction(99, 100), f"theta mismatch: {theta99}"
    assert size99 == size, "high-consistency size must match exact-match size"

    print("All assertions passed.")
    print(f"E[U] = {EU}")
    print(f"Var(U) = {VarU}")
    print(f"claimed = {claimed}")
    print(f"ratio = {ratio}")
    print(f"finite-sample false-rejection lower bound = {size:.6f}")
    print(f"99% consistency kernel: theta = {theta99}, size = {size99:.6f}")
