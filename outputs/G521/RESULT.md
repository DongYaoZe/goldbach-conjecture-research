# G521 RESULT — fixed-alpha attack beyond the I30 alpha=8/15 wall

Date: 2026-08-31  
Durable child: `goldbach-g521-260830`  
Logical session: `s_126d53096493ea977ad0e49a`

## Verdict

**NO UNCONDITIONAL FIXED-ALPHA EXTENSION BEYOND `alpha=8/15` WAS FOUND.**

The useful output is a sharper proof-level obstruction and a narrower new-theorem target.
Starting from the hostile-certified Route214/G501 mesoscopic I30 bridge,

\[
P=N^\alpha,\qquad S=N^{o(1)},
\]

the binding off-zero contribution is

\[
\boxed{P^{15/8+o(1)}}.
\tag{521.1}
\]

For a fixed `alpha>8/15`, a replacement

\[
P^{15/8+o(1)}\longrightarrow P^{15/8-\kappa+o(1)}
\]

would close that fixed-alpha mesoscopic sector exactly when

\[
\boxed{
\kappa>\kappa_{\rm req}(\alpha)
:=\frac{15}{8}-\frac1\alpha.
}
\tag{521.2}
\]

Equivalently, a theorem with one fixed aggregate gain `kappa>0` would extend the bridge to

\[
\boxed{
\frac8{15}<\alpha<\alpha_\kappa,
\qquad
\alpha_\kappa=\frac1{15/8-\kappa}=\frac8{15-8\kappa}.
}
\tag{521.3}
\]

The task's four requested mechanisms were tested as follows.

1. **Published higher Irving moments:** exact no-go. In the balanced transformed Type-II cell the unique optimal integer moment is `k=2`, and it gives exactly `P^(15/8)`; every other integer moment is worse.
2. **Modern Kloosterman-fraction input:** a stronger result than a mere interface no-go was obtained. Dong--Robles--Zeindler's 2026 bilinear Kloosterman-fraction theorem can be attached legally after an exact reciprocity/recompression, but its balanced `1/12` saving gives `P^(23/12+o(1))`, which is *worse* than Irving by exactly `P^(1/24)`.
3. **Modern fixed-modulus trace/complete-Kloosterman input:** current critical-length pointwise savings are too small after restoring the `~P` physical modulus family. A pointwise saving `P^{-delta}` over a trivial size `P` would need `delta>1/8` merely to beat the existing aggregate `P^(15/8)`.
4. **Vector-valued short-cofactor / second-high anatomy:** any gain which only sees the mesoscopic family `S=N^{o(1)}` is `P^{o(1)}`. Finite-depth second-high decomposition has no uniform positive second-high exponent. Neither mechanism alone supplies the fixed `P^{-kappa}` demanded by (521.2).

Thus the next theorem should not be phrased as “save something in the tiny cofactors.” It must be a **genuinely cross-modulus balanced reciprocal Type-II theorem** that improves the *aggregate* `15/8` exponent by a fixed `P` power.

Goldbach remains **OPEN**.

---

## 1. Certified starting geometry

G521 starts from Route214/G501, not from an unverified extrapolation. On the mesoscopic I29D/I30 giant-prime bridge, after the exact cofactor transform, multiplicative Fourier expansion, Vaughan decomposition, nonprimitive repairs, frequency restoration, and all short-family restoration, one has

\[
T_{\rm off}
\ll N^{o(1)}\left(P^{15/8}+P^{11/6}\right).
\tag{521.4}
\]

The `15/8` term is binding. Since

\[
N=P^{1/\alpha},
\]

(521.4) is power-saving for fixed `alpha<8/15` and loses a fixed power for fixed `alpha>8/15`.

All factors denoted by `S`, the low divisors, finite Fourier character families on the cofactor, and the mesoscopic squarefree repairs are `N^{o(1)}` in this bridge. Therefore they cannot alter a fixed `P` exponent unless a theorem couples them to a long `P`-scale family before absolute values/Cauchy.

This observation immediately rules out a large class of cosmetic improvements: `S^{-c}`, square-root cancellation in only an `S`-sized family, `tau(c)^{-1}`, a bounded number of extra divisor peels, or any other purely mesoscopic saving is swallowed by the `P^{o(1)}` factor.

---

## 2. Exact higher-moment no-go after the cofactor transform

The primary source is A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372.

Irving Lemma 3.1 states, for arbitrary bounded Type-II arrays, integer `k>=1`, and `1<=L,M<=Q`,

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_{\varepsilon,k}
Q\left(
Q^{1/(2k)}L^{(2k-1)/(2k)}M^{1/2}
+L^{(2k-1)/(2k)}M
\right)Q^\varepsilon.
\tag{521.5}
\]

The transformed I30 wall is the balanced critical cell

\[
Q=P^{1+o(1)},\qquad L=M=P^{1/2+o(1)}.
\]

Ignoring only subpower factors, the two exponents in (521.5) are

\[
\boxed{A_k=\frac74+\frac1{4k}},
\qquad
\boxed{B_k=2-\frac1{4k}}.
\tag{521.6}
\]

`A_k` decreases with `k`, while `B_k` increases. Their real crossing is

\[
\frac74+\frac1{4k}=2-\frac1{4k}
\iff k=2.
\]

Hence among all positive integers

\[
\boxed{
\min_{k\ge1}\max(A_k,B_k)
=\max(A_2,B_2)
=\frac{15}{8}.
}
\tag{521.7}
\]

Examples:

\[
k=1:\quad \max(A_1,B_1)=2,
\]

\[
k=2:\quad \max(A_2,B_2)=15/8,
\]

\[
k=3:\quad \max(A_3,B_3)=23/12>15/8.
\]

Thus **reopening Irving's published higher-moment hierarchy cannot move the wall at all**.

The fixed-numerator Lemma 3.2 used by the G501 joint-Fourier transform reaches the same balanced exponent through its second term

\[
Q^{1/2}L^{5/4}M^{3/2}\asymp P^{15/8}.
\]

A hypothetical higher-moment theorem that *simultaneously* retained the fixed numerator and introduced new cross-modulus cancellation would be new input; it is not contained in Irving's published hierarchy.

---

## 3. A legal Dong--Robles--Zeindler attachment, but it is weaker by exactly `P^(1/24)`

A local cached primary source for

Dong--Robles--Zeindler, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292v1,

was unpacked in memory and its main theorem read directly.

They define

\[
\mathcal B_{a,b}(M,N)
=
\sum_{m\sim M}\sum_{n\sim N\atop(m,n)=1}
\alpha_m\beta_n
 e\!\left(\frac{a\bar m}{bn}\right),
\tag{521.8}
\]

with arbitrary complex coefficient sequences and prove the combined estimate

\[
\boxed{
\mathcal B_{a,b}(M,N)
\ll
\|\alpha\|_2\|\beta\|_2
(a+bMN)^{1/4}(M+N)^{1/6}
\min(M,N)^{1/3}\max(M,N)^{-1/12}
(MN)^\varepsilon.
}
\tag{521.9}
\]

In the balanced case their source explicitly records a `1/12` saving over the trivial bilinear scale.

### 3.1 Exact map from the G521 reciprocal cell

For one transformed Type-II packet G501 has

\[
\sum_{C\asymp P^{1+o(1)}} a_C
\sum_{lm\asymp P}b_l c_m
 e_C(A\overline{lm}),
\tag{521.10}
\]

where the physical `C` family has only `P^{1+o(1)}` members, `L,M=P^{1/2+o(1)}`, and `|A|\ll P^{2+o(1)}`. Put

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}b_l c_m.
\]

Divisor-bounded Vaughan coefficients give

\[
|\gamma_n|\le P^{o(1)},
\qquad
\|\gamma\|_2\le P^{1/2+o(1)}.
\tag{521.11}
\]

Exact additive reciprocity gives

\[
\boxed{
 e_C(A\bar n)
 =e\!\left(\frac{A}{Cn}\right)e_n(-A\bar C).
}
\tag{521.12}
\]

The Archimedean factor has bounded normalized derivatives because `A/(Cn)=P^{o(1)}` on the material packets; it can be tensor-separated at `P^{o(1)}` cost. The remaining phase is exactly the DRZ phase (521.8) with

\[
m_{\rm DRZ}=C,\qquad n_{\rm DRZ}=n,\qquad b=1,\qquad a=-A.
\]

The source's coprimality `(m,n)=1` is exactly the inverse condition already present in the physical reciprocal sum. Sparse support of `C` is allowed because the coefficient sequence is arbitrary.

Thus this is a **legal literature attachment**, not a shape analogy.

### 3.2 Power ledger

In the mesoscopic bridge,

\[
M_{\rm DRZ}=P^{1+o(1)},
\qquad
N_{\rm DRZ}=P,
\qquad
|a|+MN=P^{2+o(1)},
\]

and the sparse physical modulus coefficient and the compressed product coefficient satisfy

\[
\|a_C\|_2=P^{1/2+o(1)},
\qquad
\|\gamma\|_2=P^{1/2+o(1)}.
\]

Substitution into (521.9) yields

\[
P^{1}
\cdot P^{1/2}
\cdot P^{1/6}
\cdot P^{1/3}
\cdot P^{-1/12}
=
\boxed{P^{23/12+o(1)}}.
\tag{521.13}
\]

Compare

\[
\frac{23}{12}-\frac{15}{8}
=\frac1{24}.
\tag{521.14}
\]

Therefore the modern DRZ theorem, although it attaches exactly, is **weaker than the existing G501/Irving aggregate by `P^(1/24)`**.

This is a useful negative certificate: the obstruction is no longer “we do not know how to put the theorem on the sum.” We can put it on the sum, but its balanced saving is quantitatively insufficient.

---

## 4. Fixed-modulus trace / complete-Kloosterman route: exact `1/8` threshold

There is another natural route: reduce the transformed near-prime modulus by CRT to its giant prime factor and apply a fixed-modulus trace/Kloosterman bilinear theorem to the balanced `sqrt(P) x sqrt(P)` cell.

Suppose optimistically that for each physical giant modulus one had

\[
|W_p|\ll P^{1-\delta+o(1)}
\tag{521.15}
\]

instead of the trivial `P^{1+o(1)}`. There are `P^{1+o(1)}` physical giant moduli. If no further cross-modulus cancellation is retained, restoration gives

\[
\sum_p |W_p|
\ll P^{2-\delta+o(1)}.
\tag{521.16}
\]

To improve even the existing `P^(15/8)` theorem requires

\[
2-\delta<\frac{15}{8},
\]

hence

\[
\boxed{\delta>\frac18.}
\tag{521.17}
\]

The recent critical-length fixed-modulus estimates surveyed in this task are below this threshold (generic quoted savings are on the order of `1/64` or `1/32`; even the strongest `1/12` balanced Kloosterman-fraction scale is below `1/8`). Hence **a fixed-modulus theorem followed by trivial modulus restoration cannot beat G501**.

This does not rule out modern trace technology altogether. It says the missing feature is cross-modulus averaging: a successful theorem would have to retain both the fixed-modulus trace cancellation and a nontrivial average over the physical giant-modulus family.

---

## 5. Why vector-valued short-cofactor averaging cannot work by itself

The task asks whether one can retain the short/cofactor variables vectorially instead of paying their family count.

On the mesoscopic bridge

\[
S=N^{o(1)}=P^{o(1)}.
\]

Even ideal square-root cancellation in an `S^A` family gives only

\[
S^{-A/2}=P^{o(1)}.
\]

But for every fixed `alpha>8/15`, (521.2) demands one fixed

\[
P^{-\kappa_{\rm req}(\alpha)}.
\]

Therefore a theorem whose only new cancellation is in the short variables cannot cross the wall.

A “vector-valued cofactor theorem” remains potentially useful only if vectorization changes the **long-variable modulus average itself**, e.g. by producing a new spectral/large-sieve norm in which the `P`-scale family gains a fixed power. Such a result is correctly classified as a new cross-modulus theorem, not as a free short-family saving.

---

## 6. Second-high anatomy cannot supply a uniform fixed exponent

A finite-depth second-high decomposition also fails to produce the required fixed `P` power uniformly.

After peeling the giant prime, the next high divisor is only known to lie above the roughness threshold

\[
R=\exp((\log\log N)^3)=N^{o(1)}.
\]

It may occur arbitrarily close to this threshold. Thus there is no fixed exponent `nu_2>0` available uniformly over the remaining two-high fibers.

The branch with no second-high factor can indeed be very smooth and may be Rankin-small; however, the complementary branch still contains mesoscopic second-high factors. A finite number of further peels merely repeats the same problem. Therefore second-high anatomy by itself gives no uniform fixed `P^{-kappa}`.

A successful anatomy argument would need a theorem saying that the entire repeated-mesoscopic branch has fixed-power small total mass, not merely that each additional cofactor is short. No such theorem is presently available in the audited chain.

---

## 7. Prime-specific average theorems do not improve the wall

The prime-specific reciprocal-sum inputs already audited around G501 include Irving Theorem 1.1, Baker, and Fouvry--Shparlinski. At the transformed mesoscopic scale their aggregate exponents are no better than the joint fixed-numerator `15/8` cell; Baker/Fouvry--Shparlinski retain `19/10`- or `23/12`-type powers in the relevant orientations.

The reason the G501 transform improved earlier frontiers was precisely that it converted the physical cofactor dependence into a fixed-numerator modulus-average problem and invoked Irving Lemma 3.2. Reverting to a prime-only theorem loses that advantage.

No currently audited prime-specific theorem supplies the extra fixed aggregate `P^{-kappa}` required by (521.2).

---

## 8. The sharp new theorem target

The clean target is now very narrow.

### G521 aggregate balanced reciprocal Type-II target

Uniformly for the exact fixed-target I30 transformed packets with

\[
Q=P^{1+o(1)},\qquad L=M=P^{1/2+o(1)},
\]

and the certified divisor-bounded Vaughan/twist coefficient arrays, prove

\[
\boxed{
\sum_{C\in\mathcal C(P)}
\left|
\sum_{l\sim L}\alpha_l
\sum_{m\sim M}\beta_m
 e_C(A\overline{lm})
\right|
\ll
P^{15/8-\kappa+o(1)}
}
\tag{521.18}
\]

for some fixed `kappa>0`, or prove an equivalent pre-absolute-value theorem whose restoration gives (521.18).

The theorem may exploit:

- signed/sparse physical modulus structure;
- factorization of the near-prime modulus;
- a joint trace/Kloosterman spectral average;
- higher moments that retain the fixed numerator;
- vector-valued cofactors **provided they generate a fixed `P` power**.

It need not improve Type I or the already-smaller `P^(11/6)` term.

The resulting fixed-alpha range is exactly (521.3).

For calibration, near the old wall set

\[
\alpha=\frac8{15}+\Delta.
\]

Then

\[
\boxed{
\kappa_{\rm req}(\alpha)
=\frac{225}{64}\Delta+O(\Delta^2).
}
\tag{521.19}
\]

So arbitrarily small fixed aggregate improvements would open corresponding arbitrarily thin fixed-alpha intervals. What current inputs fail to provide is not a huge exponent, but **any positive fixed aggregate exponent beyond the already-realized `1/8` saving from the trivial `P^2` balanced scale**.

---

## 9. Classification

| Statement | Status |
|---|---|
| Route214/G501 mesoscopic `P^(15/8)` wall | imported hostile-certified/project-certified starting point |
| `kappa_req(alpha)=15/8-1/alpha` | proved algebraic ledger |
| Irving higher moments optimized at `k=2`, exponent `15/8` | literature-dependent + proved exponent optimization |
| DRZ main theorem statement | literature, primary source read directly |
| Exact reciprocity/recompression mapping of G521 cell to DRZ | proved lemma |
| DRZ gives `P^(23/12)` on this cell | proved exponent ledger |
| DRZ is worse than Irving by `P^(1/24)` | proved exponent comparison |
| Pointwise fixed-modulus route needs `delta>1/8` | proved counting/exponent lemma |
| Pure mesoscopic cofactor cancellation cannot give fixed `P` power | proved scale observation |
| Finite-depth second-high anatomy gives no uniform positive exponent | structural no-go from certified roughness geometry |
| New fixed-alpha interval beyond `8/15` | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 10. Reproducibility

`outputs/G521/checker.py` verifies exactly, using rational arithmetic:

1. the required gain and inverse boundary formulas;
2. the Irving balanced higher-moment exponents and unique integer optimum `k=2`;
3. the DRZ balanced G521 exponent `23/12` and its exact `1/24` deficit versus `15/8`;
4. the fixed-modulus threshold `delta>1/8`;
5. the first-order slope `225/64` of the required gain at `alpha=8/15`.

No Lean/lake was used. No shared synthesis file was edited. No push was performed.
