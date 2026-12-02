# Corrected Variance for the Output-Consistency U-Statistic

**Version:** 1.0.1  
**Author:** James Paul Jackson  
**Date:** 2026-12-02  

## Abstract

Raj et al. (NeurIPS 2026) propose a U-statistic for output-level consistency of AI agents and state an asymptotic normal limit whose variance contains only the second-order kernel term. Under the paper’s own Assumptions 1 and 2 the first-order term is generally nonzero. An elementary Bernoulli example produces a variance ratio of \(7/3\). The perfect-consistency null renders the proposed test statistic undefined, and a simple finite-sample construction exceeds the claimed size even at 99% expected consistency. The classical Hoeffding variance formula supplies the correction.

## 1. Corrected Variance Formula

Let \(Y_1,\dots,Y_r\) be i.i.d. with \(r=n+1\ge 2\) and let \(k\) be a bounded kernel. The U-statistic
\[
U=\binom{r}{2}^{-1}\sum_{1\le i<j\le r}k(Y_i,Y_j)
\]
has variance
\[
\operatorname{Var}(U)=\frac{4\zeta_1}{r}+\frac{2\zeta_2}{r(r-1)},
\]
where \(\zeta_1=\mathbb{E}[g(Y)^2]\), \(g(y)=\mathbb{E}[k(y,Y)]-\theta\), and \(\zeta_2=\mathbb{E}[h(Y,Y')^2]\) for the usual centered second-order kernel \(h\).

Theorem 1 of the paper retains only the second-order contribution. Distributional invariance and homogeneous consistency do not imply that \(\zeta_1=0\).

## 2. Exact Counterexample

Let \(Y\sim\operatorname{Bernoulli}(3/4)\) and \(k(y,z)=\mathbf{1}[y=z]\), \(r=3\). Exact enumeration yields
\[
\mathbb{E}[U]=\frac{5}{8},\qquad\operatorname{Var}(U)=\frac{7}{64}.
\]
The paper’s formula gives \(3/64\). The ratio is exactly \(7/3\).

## 3. Perfect-Consistency Boundary

If \(k\le 1\) and \(\theta=1\), then \(k(Y,Y')=1\) almost surely, every \(U_m=1\), and the sample variance in Equation 5 is zero. The statistic is \(0/0\). The normal limit stated for \(H_0:\theta=1\) does not hold at this boundary. Tolerance-based alternatives that keep positive variance remain well-defined.

## 4. Finite-Sample Size, Including High Consistency

For fair binary outputs, exact-match kernel, \(r=3\) and \(M=20\) independent tasks, the number of perfect-agreement tasks is \(K\sim\operatorname{Binomial}(20,1/4)\). Then
\[
P(K\in\{1,2\})\approx 0.0881>0.05,
\]
and both values produce a test statistic below the one-sided 5% critical value (including the \(t_{19}\) quantile). The finite-sample conservativeness claim does not hold for this construction.

The same counterexample applies at 99% expected consistency. Define the normalized positive-semidefinite kernel
\[
k_\varepsilon(y,z)=1-2\varepsilon+2\varepsilon\cdot\mathbf{1}[y=z].
\]
At \(\varepsilon=0.01\), identical answers receive score 1 and disagreements receive 0.98, so \(\theta=0.99\). The studentized test statistic is invariant under positive affine transformations of the kernel, and the false-rejection probability remains at least 0.0881. In addition, \(\mathbb{E}[k_\varepsilon(y,Y)]\) is constant in \(y\), so the first-order Hoeffding variance term vanishes at this high-consistency tolerance boundary. This contradicts the general nondegeneracy assertion in Remark 2 and shows that the size problem is practically relevant even when expected consistency is very high.

## 5. Limitations

The correction concerns the variance formula and the associated hypothesis test for output consistency. It does not address the paper’s trajectory-level metrics, empirical experiments, or practical recommendations. Prior art on U-statistics (Hoeffding, 1948) is the source of the variance formula; the present note applies it to the specific claims of Raj et al.

## Bibliography

- Raj, Orkat, Mukherjee, Guha, Flynn Brooks & Majumdar (2026). Consistency as a Testable Property. NeurIPS 2026 / arXiv:2605.10516.
- Hoeffding, W. (1948). A class of statistics with asymptotically normal distribution. *Annals of Mathematical Statistics*.
