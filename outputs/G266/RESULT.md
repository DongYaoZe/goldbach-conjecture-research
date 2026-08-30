# G266 RESULT — dual large sieve / BDH attack B

## Verdict

**Verdict: negative certificate, with one positive nonprimitive-modulus lemma.**

For the Route118 selector expansion
\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
I do not find a legal classical dual-large-sieve, character-large-sieve, sparse-large-sieve, or BDH second-moment organization that reaches the required
\[
o(N/\log N)
\]
for every fixed even target \(N\).

There are two distinct conclusions.

1. **Positive lemma.** The selector moduli with \((q,N)>1\) are arbitrary-log negligible already before expanding \(\Lambda\). Thus a q-level character treatment may discard non-coprime selector moduli at negligible cost.
2. **No-go for ordinary positive second moments.** After this simplification, the Route121 support gap still allows an ordinary smooth q-localizer to isolate the singleton \(q=1\). Classical/sparse large-sieve and BDH-type arguments become positive quadratic forms after Cauchy/duality and are stable under deleting moduli. Consequently, any such localization-stable estimate contains the naked \(q=1\) Route111/121 two-Möbius core. A direct Montgomery--Vaughan dual-large-sieve estimate on its full-conductor primitive-frequency block gives only \(O(N\log N)\), missing \(o(N/\log N)\) by two logarithmic powers after Cauchy.

This is a **method certificate**, not a lower bound for the actual correlation. It does not rule out cancellation in the one fixed signed \(c_R\)-aggregate if that cancellation is exploited *before* squaring and is not stable under ordinary q-localization.

I did **not** read G265.

---

## Averaging source

The target \(N\) is fixed throughout. The averaging families tested are:

- selector moduli \(q\) in the Route118 support;
- additive reduced frequencies \(h/d\) for dyadic actual moduli \(d\asymp D\);
- equivalently, conductor/modulus families in a character organization;
- BDH-style positive second moments over moduli/residue classes.

None of these averages the Goldbach target \(N\).

The decisive issue is that the actual selector support is
\[
\{1\}\cup\{q:R<q\le Q_A,\ P^+(q)\le R,\operatorname{rad}(q)>R\},
\]
with no support in \(2\le q\le R\). Hence an ordinary smooth multiplicative q-cutoff can equal 1 at \(q=1\) and vanish for \(q\ge R\), isolating \(q=1\) exactly. A positive-square large-sieve/BDH family cannot force cross-q cancellation after that localization.

---

## Fixed-N audit

### 1. Non-coprime selector q is harmless, but only at the unexpanded level

Let
\[
g=(q,N)>1.
\]
Every term of \(S_q(N)\) has
\[
n=N-qm\equiv0\pmod g.
\]
If \(\Lambda(n)\ne0\), then \(n=p^j\) for one prime \(p\). Therefore \(g\) must itself be a power of that same prime. If \(g\) has at least two prime factors, \(S_q(N)=0\). If \(g=p^a\), there are only \(O(\log N)\) possible powers \(p^j<N\), and each contributes at most \(\log N\). Thus
\[
\boxed{|S_q(N)|\ll (\log N)^2\qquad ((q,N)>1).}
\tag{G266.1}
\]
This is pointwise in the fixed target \(N\); no target average is used.

Using \(|c_R(q)|\le\tau(q)\) and the elementary bound
\[
\sum_{q\le Q}\tau(q)\le Q(1+\log Q),
\]
we get
\[
\boxed{
\sum_{\substack{q\le Q_A\\(q,N)>1}}|c_R(q)S_q(N)|
\ll (\log N)^2Q_A(1+\log Q_A).
}
\tag{G266.2}
\]
Route118 has \(\log Q_A=O_A((\log\log N)^4)\), so the right side is \(N^{o(1)}\), hence is \(O_{A_0}(N(\log N)^{-A_0})\) for every fixed \(A_0\) and sufficiently large \(N\).

This removes the first, superficial nonprimitive-residue concern for a q-level character attack.

### 2. After \(\Lambda=\mu*\log\), a different nonprimitive actual modulus reappears

In
\[
dk+qm=N,
\]
put
\[
g=(d,q),\quad d=ga,\quad q=gb.
\]
There are no solutions unless \(g\mid N\). If \(N=gC\), then \((a,b)=1\) and
\[
bm\equiv C\pmod a.
\]
Let
\[
h=(a,C),\qquad a=ha_0,\qquad C=hC_0.
\]
Because \((b,h)=1\), every solution has \(h\mid m\); writing \(m=hm_0\) gives the exact reduced equation
\[
\boxed{a_0k+bm_0=C_0,\qquad (a_0,b)=(a_0,C_0)=1.}
\tag{G266.3}
\]
If \(h\) is not squarefree, then \(\mu(m)=0\). If \(h\) is squarefree,
\[
\boxed{
\mu(m)=\mu(h)\mu(m_0)1_{(m_0,h)=1}.
}
\tag{G266.4}
\]
Thus multiplicative-character orthogonality is legal only after this gcd/conductor normalization and with an additional coprimality weight. The conductor can shrink from \(a=d/(d,q)\) to \(a_0=a/(a,N/g)\), but the extra weight varies with \((q,d)\), and the primitive sector \((a,C)=1\) has \(a_0=a\) unchanged. There is therefore no fixed-N escape from the q=1 primitive sector.

### 3. q=1 remains the exact fixed-target obstruction

By Route121, on selector-retained shares the correction band \(q>R\) is absent termwise. The q=1 post-BV survivor is, up to the already-negligible endpoint/collar changes,
\[
T_1(N)=
\sum_{dk+y=N\atop d>N^{1/2}L^{-B}}
\mu(d)\mu(y)\log k,
\qquad L=\log N.
\tag{G266.5}
\]
No average over \(N\) has appeared. An ordinary q-localizer that isolates q=1 therefore asks for an every-target bound on (G266.5).

If one additionally demanded stability under ordinary k-localization, Route121's fixed \(k=2\) diagnostic would again give a parity-restricted fixed-target additive two-Möbius correlation. G266 does not use that stronger localization in its quantitative bound; it is only a diagnostic that the target remains pointwise.

---

## Quantitative ledger

Set
\[
L=\log N,
\qquad R=\exp((\log\log(3N))^3),
\qquad Q_A=\exp(O_A((\log\log N)^4)).
\]
The required scale is
\[
\boxed{o(N/L).}
\]

### A. q-level nonprimitive band

From (G266.2),
\[
\sum_{q\le Q_A,(q,N)>1}|c_R(q)S_q(N)|
\ll L^2Q_A(1+\log Q_A)=N^{o(1)}.
\]
This is far below \(N/L\).

### B. Common-sequence obstruction at q level

For \((q,N)=1\),
\[
S_q(N)=
\sum_{\substack{n<N\\ n\equiv N\ (q)}}
\Lambda(n)\mu\!\left(\frac{N-n}{q}\right).
\tag{G266.6}
\]
The prime residue is now reduced, but the coefficient attached to \(n\) depends essentially on \(q\) through \(\mu((N-n)/q)\). Classical additive or character large sieve requires one common coefficient sequence across the sampled fractions/moduli. Replacing this q-dependent Möbius factor by its absolute value erases precisely the cancellation sought. Expanding \(\Lambda\) creates a common Möbius progression sequence, but that is exactly the Route118 actual-modulus formulation whose Type-I range has already been deleted by Möbius BV.

### C. Direct dual large sieve on the isolated q=1 atom

For fixed \(d\), rewrite the q=1 inner sum as
\[
\sum_k(\log k)\mu(N-dk)=P_d-(\log d)M_d,
\tag{G266.7}
\]
where on the common interval \(R<n<N\),
\[
P_d=\sum_{n\equiv N\ (d)}\mu(n)\log(N-n),
\qquad
M_d=\sum_{n\equiv N\ (d)}\mu(n).
\]
The \(k=1\) endpoint cancels exactly because its weight is \(\log1=0\).

Take a dyadic block \(D<d\le2D\) and the full-conductor primitive additive-frequency part
\[
P_d^*=\frac1d
\sum_{\substack{h\bmod d\\(h,d)=1}}
 e(-hN/d)S_a(h/d),
\quad
S_a(x)=\sum_n a_ne(nx),
\quad
a_n=\mu(n)\log(N-n).
\tag{G266.8}
\]
Reduced fractions \(h/d\) with \(d\asymp D\) have spacing at least \((4D^2)^{-1}\). Montgomery--Vaughan Theorem 1, by Hilbert-space duality, therefore yields
\[
\sum_n\left|
\sum_{d\asymp D}\sum_{h\bmod d}^{*}
 b_{d,h}e(nh/d)
\right|^2
\le (N+4D^2)\sum_{d,h}^{*}|b_{d,h}|^2.
\tag{G266.9}
\]
Choose
\[
b_{d,h}=\frac{\mu(d)}d e(-hN/d).
\]
Then
\[
\sum_{d,h}^{*}|b_{d,h}|^2
=\sum_{d\asymp D}\frac{\phi(d)}{d^2}
\le\sum_{d\asymp D}\frac1d
\ll1.
\]
Also \(\|a\|_2\le N^{1/2}L\). Hence
\[
\boxed{
\left|\sum_{d\asymp D}\mu(d)P_d^*\right|
\ll N^{1/2}L\,(N+D^2)^{1/2}.
}
\tag{G266.10}
\]
Thus
\[
\left|\sum_{d\asymp D}\mu(d)P_d^*\right|
\ll
\begin{cases}
NL,&D\le N^{1/2},\\
DN^{1/2}L,&D>N^{1/2}.
\end{cases}
\]
The \((\log d)M_d\) piece gives the same \(O(NL)\) scale for \(D\le\sqrt N\): the sequence norm is at most \(N^{1/2}\), while the outer logarithm contributes \(O(L)\).

Therefore the coefficient-blind dual large sieve misses \(o(N/L)\) by a factor \(L^2\) already in the square-root range. This is before any summation over lower conductors; treating those pieces by positive norms cannot repair the full-conductor estimate.

### D. Equivalent BDH/variance requirement

Let
\[
A_d=\sum_k(\log k)\mu(N-dk),
\qquad
E_D=\sum_{d\asymp D}|A_d|^2.
\]
The outer Cauchy step gives
\[
\left|\sum_{d\asymp D}\mu(d)A_d\right|
\le D^{1/2}E_D^{1/2}.
\]
To reach \(o(N/L)\), one must have
\[
\boxed{E_D=o\!\left(\frac{N^2}{DL^2}\right).}
\tag{G266.11}
\]
At the Route111 collar \(D=N^{1/2}L^{-B}\), this requires
\[
E_D=o(N^{3/2}L^{B-2}).
\]
For the full-conductor part this scale follows directly from Cauchy in the additive frequencies and Montgomery--Vaughan:
\[
E_D^{*}
\ll rac1D (N+4D^2)\|a\|_2^2
\ll rac1D (N+4D^2)N L^2.
\]
At \(D=N^{1/2}L^{-B}\), this is at the scale
\[
N^{3/2}L^{B+2},
\]
four powers of \(L\) too large in the second moment, exactly the \(L^2\) loss after outer Cauchy. By contrast, the literal diagonal \(k_1=k_2\) in the dispersion expansion is only \(O(NL^2)\) by counting; the unsolved issue is the off-diagonal without destroying the two Möbius signs.

### E. Signed q recombination before squaring

The most direct harmonic attempt merely reconstructs the selector:
\[
\sum_q c_R(q)\sum_m\mu(m)e(qm\alpha)
=\sum_y(c_R*\mu)(y)e(y\alpha)
=\sum_y\nu_R(y)e(y\alpha).
\tag{G266.12}
\]
Pairing with \(\Lambda\) returns \((\Lambda\oplus\nu_R)(N)\). Even the trivial coefficient norms \(\|\Lambda\|_2\le N^{1/2}L\), \(\|\nu_R\|_2\le N^{1/2}\) give only \(O(NL)\) by Parseval/Cauchy. Thus generic Hilbert-space recombination gives no new cancellation; the needed input must be arithmetic and remain sensitive to the fixed signed aggregate.

---

## Primary-source ledger

### External theorem actually used

**H. L. Montgomery and R. C. Vaughan, “The large sieve,” Mathematika 20 (1973), 119--134, Theorem 1, p. 119, equation (1.4).**

Primary statement audited: for
\[
S(x)=\sum_{n=M+1}^{M+N}a_ne(nx)
\]
with arbitrary complex coefficients and sampling points distinct mod 1 with spacing \(\delta\),
\[
\sum_r|S(x_r)|^2\le (N+\delta^{-1})\sum_n|a_n|^2.
\]
Uniformity relevant here: arbitrary interval translate \(M\); arbitrary complex coefficients; no residue-class primitivity hypothesis because this is an additive-frequency theorem. G266 applies it only to reduced fractions \(h/d\), \(d\asymp D\), whose spacing is elementary. Hilbert-space duality is an algebraic reformulation, not an additional number-theoretic theorem.

The statement was checked from the primary 1973 paper and independently cross-checked against the exact quotation in the locally stored Baker--Munsch--Shparlinski source.

### Primary sources audited but not used as closure inputs

- **Stephan Baier, “The large sieve with sparse sets of moduli,” dated 22 Aug 2005** (local primary TeX, arXiv-era source). Its classical baseline (1) and Theorem 1 are still positive sums of \(|S(a/q)|^2\) over a chosen sparse modulus set. This can improve constants for genuinely sparse families, but it is deletion-stable and therefore cannot evade the Route121 q=1 atom. No specialized Baier theorem is invoked in (G266.1)--(G266.12).
- **Roger C. Baker, Marc Munsch, Igor E. Shparlinski, “Additive energy and a large sieve inequality for sparse sequences,” arXiv:2103.12659.** The local primary TeX was used to audit the character convention: their character reduction explicitly imposes coefficients zero on non-coprime arguments before passing to inducing primitive characters. This supports the need for the exact gcd normalization (G266.3)--(G266.4); no theorem from that paper is used to estimate the Goldbach core.

Parent Routes111/116/118/120/121 are treated as the certified project context allowed by the task packet; G266 does not re-import their literature theorems as new inputs.

---

## Reusable statement

### Lemma G266-A — nonprimitive selector-q removal

Let \(N\) be fixed and
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]
Then for every \(q\) with \((q,N)>1\),
\[
|S_q(N)|\ll(\log N)^2.
\]
Consequently, for the Route118 truncated selector family \(q\le Q_A=N^{o(1)}\),
\[
\sum_{q\le Q_A,(q,N)>1}c_R(q)S_q(N)=O_{A_0}(N(\log N)^{-A_0})
\]
for every fixed \(A_0\). Thus all q-level nonprimitive selector moduli may be deleted before a character/large-sieve attack.

### Lemma G266-B — exact normalization of a nonprimitive actual residue

For a solution of \(dk+qm=N\), set
\[
g=(d,q),\quad d=ga,\ q=gb,\ N=gC,\quad h=(a,C).
\]
If \(g\nmid N\), no solution exists. Otherwise every solution has \(m=hm_0\) and satisfies
\[
a_0k+bm_0=C_0,
\quad a_0=a/h,\ C_0=C/h,
\quad (a_0,b)=(a_0,C_0)=1.
\]
If \(h\) is nonsquarefree the Möbius term vanishes; if \(h\) is squarefree then
\[
\mu(m)=\mu(h)\mu(m_0)1_{(m_0,h)=1}.
\]
This is the legal character-conductor reduction for Route118 actual moduli. It does not remove the primitive sector \(h=1\).

### No-go G266-C — localization-stable positive large sieve cannot be the missing cross-q theorem

Let \(\mathcal S_R=\{1\}\cup\operatorname{supp}(c_R|_{q>R})\). Suppose a proposed estimate for
\[
\sum_{q\in\mathcal S_R}c_R(q)E_q(N)
\]
first uses Cauchy/duality to dominate it by a **positive** large-sieve/BDH quadratic form that is stable under deleting q-moduli, and suppose the claimed theorem is uniform under ordinary smooth q-localizers. Then the Route121 support gap permits a localizer \(w\) with
\[
w(1)=1,\qquad w(q)=0\quad(q\ge R),
\]
so the same theorem necessarily contains the singleton estimate for \(E_1(N)\). For Route118 after Type-I deletion, \(E_1(N)\) is the Route111/121 fixed-target affine two-Möbius core. Standard Montgomery--Vaughan dual large sieve on its full-conductor primitive-frequency block gives only \(O(N\log N)\), not \(o(N/\log N)\).

Therefore a genuinely new cross-q theorem, if it exists, must exploit the **one fixed signed \(c_R\)-aggregate before any deletion-monotone squaring step** and must not promise ordinary q-localization stability. This no-go does **not** exclude global cancellation between different additive shares in that one fixed aggregate.

---

## Goldbach

**OPEN.** G266 produces no proof of binary Goldbach. The first exact obstruction for ordinary dual-large-sieve/BDH organization is the q=1 selector atom / Route111 fixed-target two-Möbius core, together with the quantitative \(L^2\) loss of coefficient-blind positive second moments.
