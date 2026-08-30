# Parent Route 101 — absolute negative-parity mass is N-scale: no wholesale same-parity deletion

Date: 2026-08-30
Status: **proved elementary no-go conditional only on Route100's raw high-high coordinate existing; the lower-bound construction itself is unconditional.** This refutes Route100 equation (100.44) as a possible sufficient theorem and corrects the strategic interpretation of the one-sided sign decomposition. No Goldbach closure.

Let
\[
R=\exp((\log\log(3N))^3)
\]
and, in the Route086 physical coordinate, let \(\mathcal H_R^-\) denote the absolute mass of tuples with \(a,c>R\), \(\mu(a)\mu(c)=-1\):
\[
\mathcal H_R^-
:=\sum_{\substack{ab+cd=N\\a,c>R\\\mu(a)\mu(c)=-1}}
\log b\,G_N(d).
\]
The tempting Route100 one-sided strategy was to drop every same-parity positive cell and try to prove \(\mathcal H_R^-=O(N/\log N)\). That is false by a fixed elementary subfamily.

## 1. A concrete negative-parity family

Let
\[
M=N/2,\qquad P=N^{1/4}
\]
(up to integer rounding). Take distinct odd primes
\[
a,q\in[P,2P],
\]
excluding the \(O(\log N)\) prime divisors of \(N\), and put
\[
c=2q.
\]
For large \(N\), \(a,c>R\). Moreover
\[
\mu(a)=-1,\qquad \mu(2q)=+1,
\]
so every tuple in this family has negative physical sign.

The equation
\[
ab+2qd=N
\]
forces \(b\) even because \(N\) and \(2qd\) are even while \(a\) is odd. Write \(b=2e\). Then exactly
\[
\boxed{ae+qd=M.}
\tag{101.1}
\]

## 2. Many central lattice solutions for every prime pair

For fixed distinct \(a,q\), choose
\[
I_q:=\left[\frac{M}{4q},\frac{M}{2q}\right].
\]
Since \((a,q)=1\), the congruence
\[
qd\equiv M\pmod a
\]
is one residue class modulo \(a\). Hence the number of integers \(d\in I_q\) satisfying it is
\[
\frac{|I_q|}{a}+O(1)
=\frac{M}{4aq}+O(1).
\tag{101.2}
\]
Because \(a,q\le2P\),
\[
\frac{M}{4aq}\ge \frac{N}{32P^2}=\frac1{32}N^{1/2},
\]
so for all sufficiently large \(N\) the error in (101.2) is negligible and there are at least \(cN/(aq)\) such \(d\), with an absolute \(c>0\).

For every one of them,
\[
e=\frac{M-qd}{a}
\]
satisfies
\[
\frac{M}{2a}\le e\le\frac{3M}{4a}.
\]
Thus
\[
e,d\asymp N^{3/4},
\qquad b=2e\asymp N^{3/4},
\]
uniformly over the family. In particular, for some absolute \(c_1>0\),
\[
\log b\,G_N(d)=\log b\log d\ge c_1(\log N)^2.
\tag{101.3}
\]
No \(d=1\) atom is involved.

## 3. Sum over the two prime families

The prime number theorem gives
\[
\#\{p\in[P,2P]\}=\left(1+o(1)\right)\frac{P}{\log P}.
\]
Removing the diagonal \(a=q\) and primes dividing \(N\) changes this by a negligible amount. Summing (101.2)--(101.3) over ordered distinct pairs gives
\[
\begin{aligned}
\mathcal H_R^-
&\ge c_2(\log N)^2
\sum_{a,q\in[P,2P]\atop a\ne q\ \mathrm{prime}}
\frac{N}{aq}\\
&\gg N(\log N)^2
\left(\sum_{p\in[P,2P]}\frac1p\right)^2.
\end{aligned}
\]
By PNT/Mertens on one dyadic prime interval,
\[
\sum_{p\in[P,2P]}\frac1p\asymp\frac1{\log P}.
\]
Since \(\log P=(1/4+o(1))\log N\),
\[
\boxed{\mathcal H_R^-(N)\gg N.}
\tag{101.4}
\]
This lower bound is pointwise for every sufficiently large even \(N\); no average over the Goldbach target is used.

## 4. Consequence for Route100

Route100's exact sign identity, if hostilely certified, remains true:
\[
\mathcal H_R=\mathcal H_R^+-\mathcal H_R^-.
\]
But (101.4) shows that both signs must undergo macroscopic cancellation before the final Route085 residual can be only \(N/\log N\)-scale. In particular the proposed sufficient condition
\[
\mathcal H_R^-\le(e^\gamma-\delta)\frac N{\log N}
\]
is impossible.

Therefore:

1. **same-parity cells are favorable termwise, but may not be wholesale discarded** if one hopes for a sharp enough lower bound;
2. prime--prime / semiprime--semiprime may still be analytically useful as positive compensators rather than blockers;
3. the correct new target is a **signed cross-parity recombination theorem** for the raw strict-high-high physical sum, not an absolute estimate of its negative parity part;
4. the giant-prime/cofactor Möbius recombination program G214/G215 remains central: the large positive and negative masses must be cancelled before taking absolute values.

The no-go family also explains why fixed-\(\Omega\) balanced-box heuristics can be misleading. Here \(c=2q\) has one fixed tiny prime factor and one power-sized prime; the missing prime-density logarithm is supplied by the fixed factor, producing an \(N\)-scale negative family after the two dense logarithmic weights.

## 5. Classification

- Route100 low-boundary-union identity: **not audited here; remains parent candidate**.
- Elementary negative family \(a\) prime, \(c=2q\): **proved**.
- Absolute opposite-parity mass \(\mathcal H_R^-\gg N\): **proved**.
- Wholesale same-parity deletion as a viable one-sided closure strategy: **refuted**.
- Need for signed cross-parity/cross-anatomy recombination: **restored as the correct theorem-design principle**.
- Goldbach conjecture: **open**.
