# AI Agent Reliability: Statistical Correction

**Corrected variance and finite-sample analysis for the output-consistency U-statistic**  
James Paul Jackson · v1.0.0 · 2026-12-02

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![arXiv](https://img.shields.io/badge/arXiv-2605.10516-b31b1b.svg)](https://arxiv.org/abs/2605.10516)

> The variance formula in Theorem 1 of Raj et al. (NeurIPS 2026) retains only the second-order term of a U-statistic. Under the paper’s own assumptions the first-order term is generally present. The perfect-consistency null produces a 0/0 test statistic, and a simple finite-sample construction exceeds the claimed size.

## Concise Correction

For \(r = n+1\) independent outputs and kernel \(k\), the exact Hoeffding variance of the one-sample U-statistic is
\[
\operatorname{Var}(U) = \frac{4\zeta_1}{r} + \frac{2\zeta_2}{r(r-1)},
\]
where
\[
g(y)=\mathbb{E}[k(y,Y)]-\theta,\qquad
\zeta_1=\mathbb{E}[g(Y)^2],\qquad
\zeta_2=\mathbb{E}[h(Y,Y')^2].
\]
Theorem 1 retains only the second-order contribution.

## Exact Counterexample (Bernoulli 3/4, exact match, \(r=3\))

\[
\mathbb{E}[U]=\frac{5}{8},\qquad
\operatorname{Var}(U)=\frac{7}{64}.
\]
The paper’s formula yields \(3/64\). Ratio = \(7/3\).

## Perfect-Consistency Boundary

When \(k\le 1\) and \(\theta=1\), every \(U_m=1\). The sample variance in Equation 5 is zero and the statistic is undefined. The normal limit does not apply at this boundary.

## Finite-Sample Size (tolerance null)

The finite-sample example tests the tolerance null \(\theta \ge 1/2\) (not the perfect-consistency null \(\theta=1\)). For fair binary outputs, exact-match kernel, \(r=3\), \(M=20\):
\[
P(K\in\{1,2\})\approx 0.0881 > 0.05.
\]
Both cases reject a nominal 5% one-sided test (even under \(t_{19}\)).

## Scope

This corrects the variance formula, the degeneracy claim, and the finite-sample conservativeness assertion for the output-consistency test. It does not claim that the paper’s empirical experiments, trajectory-level metrics, or practical conclusions are false. Classical Hoeffding theory is the source of the variance formula; the contribution is its application to this specific paper.

## Reproduction

```bash
pip install -r code/requirements.txt
python code/verify.py
```

## Citation

```bibtex
@misc{jackson2026agentreliability,
  title={AI Agent Reliability: Statistical Correction of the Output-Consistency U-Statistic},
  author={Jackson, James Paul},
  year={2026},
  url={https://github.com/jacksonjp0311-gif/AI-Agent-Reliability-Statistical-Correction}
}
```
