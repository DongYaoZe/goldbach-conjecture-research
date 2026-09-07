# G915 RESULT — hostile audit and repair of the centered Stage-A A1 saving

Date: 2026-09-01  
Task: G915 — hostile audit of G865 centered Stage-A A1 saving

## Executive verdict

\[
\boxed{\textbf{REPAIR / THEOREM SURVIVES WITH THE SAME }H^{-1/20}\textbf{ SAVING.}}
\]

G915 hostile-audits frozen G865 against frozen G819/G820/G864 and the exact local-mean/Euler-tail ancestry G688/G703/G674. The principal analytic mechanism in G865 is sound:

- the actual Route125 material coefficient is a sampled smooth Fourier transform;
- its restriction to divisibility progressions has deterministic bounded-variation discrepancy;
- the primitive-gcd tail is power-small;
- the local-divisor tail is power-small with binding relative size `D^{-1/2}`;
- G819 restoration costs only fixed logarithmic/projective mass on a fixed strict U1 cell;
- the G674 high-Euler tail can be made arbitrarily fixed-log small;
- no target averaging or erased sign is reused.

However, one sentence at the core of G865 is literally false and must not be promoted unchanged. G865 restricts
\[
d_0,d_1,d_2\le D,
\qquad D=H^{1/10},
\]
in the primitive/divisor expansion and then says that the resulting finite small-state scalar factors prime by prime and is **exactly** the finite Euler constant projection `\mathfrak A_{E,z}(c)`.

An integer-size cutoff is not an Euler-product cutoff. Products of low primes can exceed `D`; consequently the truncated coefficient does not factor prime by prime. G915 gives an exact finite counterexample. With low primes `{3,5}` and `D=5`, the normalized truncated scalar is
\[
1.138334424\ldots,
\]
whereas the exact two-prime constant projection is
\[
\frac{9}{8}\frac{25}{24}=1.171875.
\]
Thus the literal G865 statement “the small-state scalar is exactly `\mathfrak A_{E,z}(c)`” is **REFUTED**.

This defect does **not** destroy the theorem. The correct comparison is between the truncated coefficient and the **full absolutely convergent divisor/Euler coefficient**. The omitted deterministic coefficient states satisfy
\[
\boxed{
C_D-\mathfrak A_{E,z}(c)B_D
\ll L^C D^{-1/2},
}
\tag{915.1}
\]
where `C_D` is the normalized `d_0,d_1,d_2<=D` local coefficient and `B_D` is the correspondingly truncated primitive baseline. The primitive coefficient tail contributes `O(L^C D^{-1})`; either material local-divisor coefficient tail contributes `O(L^C D^{-1/2})`. Therefore with
\[
D=H^{1/10}
\]
the repair costs exactly
\[
D^{-1/2}=H^{-1/20},
\]
the same exponent already binding G865's physical local-divisor tail.

After inserting (915.1), the repaired finite-Euler estimate is
\[
\boxed{
|\mathcal A_{1,z}|
\ll
Q_0P L^{-4+C}
\left(
H^{-1/20}+H^{-1/10}+H^{-1}+R^{-1}+P^{-1}
\right)
+Q_0P L^{-M}.
}
\tag{915.2}
\]
Here `R=H^2`; the `R^{-1}` and `P^{-1}` terms explicitly restore the residual-prime and hard-prime local factors `F(r_i),F(n)` that were suppressed in G865's displayed material calculation. They are much smaller than `H^{-1/20}` on the strict U1 cell.

The G674/G688 Euler-tail bound then gives, for `z=L^{1+eta}`,
\[
\frac{\mathfrak S_E}{\mathfrak S_{E,\le z}}=1+O\!\left(\frac{L^{-\eta}}{\log\log N}\right),
\]
uniformly on a fixed compact cell. Choosing `eta` and the smooth/projective truncation order larger than every fixed restoration power yields the repaired G865 conclusion
\[
\boxed{
|\mathcal A_1|
\ll
Q_0P L^{-4}\,H^{-1/20+o(1)}
+Q_0P L^{-4-A}
}
\tag{915.3}
\]
for every prescribed fixed `A>0` after the fixed decomposition parameters are chosen.

Since on a compact strict U1 equality cell
\[
H=N^{\beta-1/2},
\qquad \frac9{16}<\beta<\frac7{12}
\]
with fixed positive distance from the endpoints, `H` is a fixed positive power of `N`. Hence (915.3) implies a fixed negative logarithm, indeed arbitrary fixed logarithmic accuracy after taking `N` sufficiently large on that fixed cell. The exponent must be viewed as depending on the fixed cell, not on the individual target `N`; G865's notation `delta_N` should be replaced by a cell/decomposition-dependent fixed `delta>0`.

Therefore G915's promotion verdict is:

\[
\boxed{
\textbf{G865 proof text: REPAIR.}\qquad
\textbf{A1 fixed-power theorem: PASS AFTER REPAIR.}
}
\]

The repaired theorem closes only the centered Stage-A `A1` covariance. The constant Stage-A `A0/X_0` mode remains open. Whole Stage A, whole U1 equality, and binary Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate

G915 rehashed the required frozen inputs and checked their sidecars/read-only status before positive use:

```text
G819  4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9
G820  09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc
G864  41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028
G865  c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8
```

G688/G703/G674/G706 were read as frozen ancestry where needed for the exact constant projection, local factors, sign chronology, and Euler-tail statement.

No unfinished sibling result is used positively. At the time of final mathematical analysis, `outputs/G916` did not exist.

No external analytic theorem is newly imported by G915. The Poisson formula, Abel summation, Euler/divisor algebra, and tail estimates are rederived directly; primary-source checking is therefore not needed for a new positive literature attachment.

---

## 2. Actual Poisson coefficient — PASS

On one Route125 smooth progression packet,
\[
f\equiv r\pmod q,
\qquad f\asymp F,
\]
with normalized smooth compact profile `W(f/F)`, ordinary progression Poisson gives exactly
\[
\sum_{f\equiv r\;(q)}W(f/F)
=
\frac Fq\sum_{h\in\mathbb Z}
\widehat W(hF/q)e(hr/q).
\]
Writing
\[
H_q=q/F
\]
gives the physical material coefficient
\[
\boxed{c_h=\widehat W(h/H_q).}
\tag{915.4}
\]

On a fixed smooth strict U1 packet, `H_q/H` remains in a fixed compact interval and bounded gcd factor `e` is fixed. Thus for each fixed residual/projective/local state the actual one-side material sequence is more precisely
\[
f(a)=\widehat W(\sigma ea/H_q)U(a/H,\ldots),
\tag{915.5}
\]
not merely a generic bounded coefficient. G819's normalized smooth derivatives and the smooth Fourier transform give uniformly
\[
\boxed{
\|f\|_\infty+
\sum_a|f(a+1)-f(a)|
\ll L^C.
}
\tag{915.6}
\]
Any standard finite smooth/Stieltjes superposition only changes the fixed exponent `C`.

This validates the coefficient-specific premise of G865. The fact that the unrestricted one-sided sum can be of natural size, emphasized by G864, is harmless for `A1`: the proof compares each divisor restriction to its own unrestricted sum rather than setting that sum to zero.

**Verdict:** PASS.

---

## 3. Abel divisibility sampling — PASS

For a finitely supported sequence `f`, set
\[
b_a=1_{m\mid a}-\frac1m.
\]
Every partial sum of `b_a` is bounded by `1`. Discrete Abel summation gives
\[
\boxed{
\sum_{m\mid a}f(a)
=
\frac1m\sum_a f(a)
+O(\|f\|_{BV}).
}
\tag{915.7}
\]

If one first fixes a residue class modulo a bounded conditioned modulus `q_0`, the same statement holds for `(m,q_0)=1` with an `O_{q_0}(1)` discrepancy because CRT makes the combined pattern periodic with bounded discrepancy. Primes in `q_0` are handled as fixed local states instead of being sampled by (915.7).

With (915.6), the error in (915.7) is `L^{O(1)}` uniformly in every divisor modulus `m`; no requirement `m<<H` is needed for the identity itself.

**Verdict:** PASS.

---

## 4. Exact local factor and constant projection — PASS before size truncation

For an unconditioned odd prime `p` not dividing bounded `c`, the local singular factor on the primitive material residue space takes the generic value
\[
g_p=\frac{p(p-2)}{(p-1)^2}
\]
when neither material slope is divisible by `p`, and the exceptional value
\[
v_p=\frac p{p-1}
\]
when exactly one is divisible by `p`.

Write
\[
\lambda_p=\frac1{p-2}.
\]
Then the local multiplier is
\[
g_p(1+\lambda_p1_{p\mid a_1})(1+\lambda_p1_{p\mid a_2}),
\]
because the primitive domain forbids simultaneous divisibility. On the `p^2-1` primitive pairs,
\[
\mathbb P(p\mid a_1)=\mathbb P(p\mid a_2)=\frac1{p+1}.
\]
Hence
\[
\mathbb E_{\rm prim}
[(1+\lambda_p1_{p\mid a_1})(1+\lambda_p1_{p\mid a_2})]
=1+\frac{2\lambda_p}{p+1},
\]
and
\[
\boxed{
g_p\left(1+\frac{2\lambda_p}{p+1}\right)
=\frac{p^2}{p^2-1}.}
\tag{915.8}
\]

For `p|c`, physical support forces the material slopes to units and the local factor is already constant. Parity is likewise a fixed populated local branch. Thus the exact finite Euler constant projection from G688/G703/G820 is correct.

For the finite low-prime product, put
\[
F_z(a)=
\sum_{\substack{d\mid a\\d\text{ odd squarefree}\\p|d\Rightarrow p\le z}}
\lambda(d),
\qquad
\lambda(d)=\prod_{p\mid d}\frac1{p-2}.
\tag{915.9}
\]
Opening the primitive projector gives the exact weighted material expression
\[
\boxed{
S_z=
G_z\sum_{d_0,d_1,d_2}
\mu(d_0)\lambda(d_1)\lambda(d_2)
F_f([d_0,d_1])F_g([d_0,d_2]),
}
\tag{915.10}
\]
where `d_1,d_2` use only the low unconditioned primes, `G_z` is the fixed generic/conditioned scalar, and
\[
F_f(m)=\sum_{m\mid a}f(a).
\]
The matching primitive baseline is
\[
T=
\sum_{d_0}\mu(d_0)F_f(d_0)F_g(d_0).
\tag{915.11}
\]

If one replaces every `F_f(m),F_g(m)` by its uniform main `F_f(1)/m,F_g(1)/m` **without the artificial integer-size truncation**, the coefficient in (915.10) factors prime by prime and (915.8) gives exactly
\[
\boxed{S_z^{\rm main}=\mathfrak A_{E,z}(c)T^{\rm main}.}
\tag{915.12}
\]

This is the correct resonant recombination statement.

---

## 5. Hostile finding: G865's size-truncated exactness is false

G865 chooses
\[
D=H^{1/10}
\]
and first restricts
\[
d_0,d_1,d_2\le D.
\]
It then asserts that the resulting scalar “factors prime by prime” and is exactly `\mathfrak A_{E,z}(c)`.

That implication is invalid: the set of squarefree products `d<=D` is not a product set in the prime coordinates.

The task-owned exact diagnostic gives a two-prime counterexample. For primes `3,5`, generic scalar
\[
G=\frac{3(1)}{2^2}\frac{5(3)}{4^2},
\]
and `D=5`, define
\[
C_D=
\sum_{d_0,d_1,d_2\in\{1,3,5\}}
\frac{\mu(d_0)\lambda(d_1)\lambda(d_2)}
{[d_0,d_1][d_0,d_2]},
\]
\[
B_D=
\sum_{d_0\in\{1,3,5\}}\frac{\mu(d_0)}{d_0^2}.
\]
Then
\[
\frac{GC_D}{B_D}=1.138334424\ldots
\]
while
\[
\mathfrak A_{\{3,5\}}=rac98\frac{25}{24}=1.171875.
\]
The missing divisor `15` is precisely a cross-prime state destroyed by the integer cutoff.

**Verdict on the literal G865 claim:** FAIL.

The theorem is not yet decided by this failure because the missing cross-prime states have small total coefficient.

---

## 6. Repair lemma: the cutoff mismatch is `D^{-1/2}`

Let `C_\infty` denote the full coefficient in the uniform-main version of (915.10), and `B_\infty` the full primitive coefficient. Exact Euler factorization gives
\[
G_zC_\infty=\mathfrak A_{E,z}(c)B_\infty.
\tag{915.13}
\]
Let `C_D,B_D` restrict the corresponding divisor states by size `<=D` as in G865. Then
\[
G_zC_D-\mathfrak A_{E,z}(c)B_D
=
-G_z(C_\infty-C_D)
+\mathfrak A_{E,z}(c)(B_\infty-B_D).
\tag{915.14}
\]

The primitive tail is immediate:
\[
|B_\infty-B_D|
\le\sum_{d_0>D}\frac1{d_0^2}
\ll D^{-1}.
\tag{915.15}
\]

For local divisors use the elementary frozen/G865 bound
\[
\lambda(d)\le\frac{\tau_3(d)}d.
\tag{915.16}
\]
Also
\[
[d_0,d_1]\ge(d_0d_1)^{1/2},
\qquad
[d_0,d_2]\ge d_0.
\]
Therefore the part with `d_1>D` is bounded by
\[
\begin{aligned}
&\sum_{d_0}\frac1{d_0^{3/2}}
\sum_{d_1>D}\frac{\lambda(d_1)}{d_1^{1/2}}
\sum_{d_2\mid P(z)}\lambda(d_2)\\
&\qquad\ll
D^{-1/2}L^C.
\end{aligned}
\tag{915.17}
\]
Indeed
\[
\sum_{d>D}\frac{\lambda(d)}{d^{1/2}}
\le
\sum_{d>D}\frac{\tau_3(d)}{d^{3/2}}
\ll D^{-1/2}(1+\log D)^2,
\]
and, without needing a prime-Mertens theorem,
\[
\sum_{d\mid P(z)}\lambda(d)
=
\prod_{p\le z}\left(1+\frac1{p-2}\right)
\ll z^3
\ll L^C
\tag{915.18}
\]
by `1/(p-2)<=3/p` and the crude harmonic bound `sum_{p<=z}1/p<=sum_{n<=z}1/n`.

The `d_2>D` tail is symmetric. For `d_0>D`, both lcms are at least `d_0`, so
\[
\sum_{d_0>D}\frac1{d_0^2}
\left(\sum_{d_1\mid P(z)}\lambda(d_1)\right)
\left(\sum_{d_2\mid P(z)}\lambda(d_2)\right)
\ll D^{-1}L^C.
\tag{915.19}
\]

Combining (915.14)--(915.19),
\[
\boxed{
|G_zC_D-\mathfrak A_{E,z}(c)B_D|
\ll D^{-1/2}L^C.
}
\tag{915.20}
\]
This is the missing deterministic coefficient lemma.

With `D=H^{1/10}` it costs
\[
H^{-1/20}L^C.
\]
Thus the false exact equality is replaced by an error of exactly the size already allowed in G865.

**Classification:** new proved repair lemma.

---

## 7. Abel errors and physical tails — PASS

On `d_0,d_1,d_2<=D`, insert (915.7). Write
\[
F=F_f(1),\qquad G=F_g(1),\qquad B=L^C.
\]
Since `|F|,|G|<<HB`, the one-Abel-error sums have the form
\[
HB^2
\sum_{d_0,d_2}\frac{\lambda(d_2)}{[d_0,d_2]}
\sum_{d_1}\lambda(d_1)
\ll HB^2L^C,
\]
using
\[
\sum_{d_0\le D}\frac1{[d_0,d]}
\ll\frac{\tau(d)\log D}{d}
\]
and (915.16). Relative to the natural `H^2` material mass this is `H^{-1}L^C`.

The double-Abel-error term loses the free `d_0` sum and is
\[
\ll B^2D L^C,
\]
hence relatively
\[
D/H^2\,L^C=H^{-19/10}L^C.
\]
These reproduce the safe parts of G865's (865.16)--(865.17).

For the actual primitive tail `d_0>D`, positivity is used only after the centered small/main piece has been isolated:
\[
\sum_{d_0>D}(H/d_0+1)^2
\ll H^2D^{-1}+H\log H,
\]
so its relative cost is
\[
D^{-1}L^C+H^{-1}L^C.
\tag{915.21}
\]

For one physical local-divisor tail,
\[
\sum_a|f(a)|
\sum_{\substack{d>D\\d\mid a}}\lambda(d)
\ll
HL^CD^{-1/2}+L^C(1+\log H)^3,
\]
so after restoring the other material side the relative cost is
\[
\boxed{D^{-1/2}L^C+H^{-1}L^C.}
\tag{915.22}
\]

Thus G865's claimed binding exponent is correct **after** adding the deterministic mismatch (915.20): all three relevant local errors are at most `D^{-1/2}L^C`.

---

## 8. Residual/hard-prime local factors — minor repair

G820's full factorization contains
\[
F(c)F(n)F(r_1)F(r_2)F(a_1)F(a_2).
\]
G865's detailed divisor calculation suppresses the macroscopic prime factors. On the prime-residual packet,
\[
F(n)=1+O(P^{-1}),
\qquad
F(r_i)=1+O(R^{-1}),
\tag{915.23}
\]
unless the corresponding prime is already in the conditioned set `E`, in which case its factor is omitted exactly.

Hence restoring them changes the centered finite-Euler calculation by at most
\[
O(P^{-1}+R^{-1})
\tag{915.24}
\]
relative to the raw Stage-A mass. Since `R=H^2`, this is much smaller than `H^{-1/20}`. The bounded `c`, parity, and already-conditioned primes are fixed local scalars/states and do not alter the power ledger.

This omission is a presentation gap, not a threat to the theorem.

---

## 9. Family restoration and one-count chronology — PASS

G819 supplies, on every fixed compact strict cell, a smooth projective decomposition with fixed-polylogarithmic total seminorm mass. The repaired local estimate above is uniform for every fixed residual/projective/local state because:

1. `H_q/H` and all normalized smooth coordinates stay in fixed compact sets;
2. the material BV norm is `L^{O(1)}` uniformly;
3. the exact primitive material projector is handled by `d_0` rather than dropped;
4. the residual diagonal is already fixed-power exceptional in G819;
5. cross-divisibility between material slopes and macroscopic residual/hard primes is impossible on the strict support, except fixed local conditions already isolated;
6. Route291/G819 one-count membership is retained on the residual/semiprime family and is not turned into a fictitious extra material average.

After the centered main is canceled up to (915.20), all remaining errors already carry a fixed power of `H`; therefore the residual/projective/dyadic states may be restored absolutely at fixed-polylogarithmic cost.

The sign chronology also passes:

- the actual complex material coefficients remain intact through Abel sampling;
- the primitive Möbius sign is used algebraically in the main coefficient and is discarded only when its tail is bounded positively;
- no residual-prime Möbius cancellation is credited (`mu(r_1)mu(r_2)=+1` on the prime-residual Gram);
- root-number/kappa phases already reassembled in frozen ancestry are not reused;
- fixed target `N` is never averaged.

**Verdict:** PASS.

---

## 10. High Euler tail and fixed-N uniformity — PASS with notation repair

G674 proves uniformly on a fixed normalized cell with `|ABC|<=N^K` that
\[
\left|\log\frac{\mathfrak S_E}{\mathfrak S_{E,\le z}}\right|
\le
\frac{2K\log N}{z\log z}+\frac8{z-1}.
\]
Taking
\[
z=L^{1+\eta}
\]
gives relative error
\[
O\!\left(\frac{L^{-\eta}}{\log\log N}\right).
\tag{915.25}
\]
The estimate is arithmetic and uniform in the physical cell; it does not require constructing the enormous primorial as one analytic modulus.

Combine (915.20)--(915.25) with G819's fixed-polylog restoration:
\[
|\mathcal A_1|
\ll
Q_0P L^{-4+C}
\left(
D^{-1/2}+D^{-1}+H^{-1}+R^{-1}+P^{-1}
\right)
+Q_0P L^{-4}\frac{L^{-\eta}}{\log\log N}
+Q_0P L^{-M}.
\tag{915.26}
\]
With `D=H^{1/10}`, the binding term is
\[
H^{-1/20}L^C.
\]

On a compact strict cell there is a fixed `kappa>0` such that, for example,
\[
\beta\ge\frac9{16}+\kappa.
\]
Hence
\[
H=N^{\beta-1/2}
\ge N^{1/16+\kappa},
\]
and
\[
H^{-1/20+o(1)}
\le N^{-1/320-\kappa/20+o(1)}.
\tag{915.27}
\]
This beats every fixed negative power of `log N` as `N` tends to infinity **within the same fixed cell**. Choose `eta,M` after the fixed restoration exponent and desired final logarithmic margin. This proves the repaired (915.3).

The final `delta` is fixed by the chosen compact cell/decomposition and is independent of the individual adversarial target once `N` is sufficiently large. It should not be denoted `delta_N`.

No average over targets is used.

---

## 11. Claim ledger

| Claim | G915 verdict |
|---|---|
| G864 actual coefficient `c_h=hat W(h/H_q)` | **PASS / independently rederived** |
| uniform BV control for one-side physical material sequence | **PASS on fixed smooth/projective packets** |
| Abel divisibility sampling | **PASS** |
| one-prime primitive local mean `p^2/(p^2-1)` | **PASS** |
| full finite Euler/divisor main reconstructs `A_{E,z}(c)` | **PASS** |
| size-truncated `d0,d1,d2<=D` main reconstructs `A_{E,z}(c)` exactly | **FAIL / explicit counterexample** |
| truncation mismatch is power-small | **PASS after repair: `O(D^-1/2 L^C)`** |
| primitive-gcd physical tail | **PASS: `D^-1 L^C`** |
| material local-divisor physical tails | **PASS: `D^-1/2 L^C`** |
| binding choice `D=H^(1/10)` gives `H^-1/20` | **PASS** |
| omitted residual/hard local factors are harmless | **PASS after explicit `R^-1+P^-1` repair** |
| G819 projective/family restoration preserves the fixed power | **PASS** |
| one-count/sign chronology | **PASS** |
| G674 high Euler tail gives arbitrary fixed-log margin | **PASS** |
| fixed adversarial `N` uniformity on a compact strict cell | **PASS; use cell-fixed delta, not `delta_N`** |
| G865 proof exactly as written | **REPAIR** |
| centered Stage-A A1 fixed-power theorem | **PASS AFTER REPAIR** |
| Stage-A A0 constant mode | **OPEN** |
| whole Stage A / U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Diagnostic checker

`outputs/G915/checker.py` is diagnostic only. It verifies:

```text
PASS one-prime primitive centered mean
PASS full finite divisor coefficient = Euler constant x primitive baseline
PASS hostile counterexample: integer-size truncation is not exact Euler factorization
  truncated normalized= 1.1383344240837696  exact= 1.171875
PASS exactness returns after all finite product divisors are restored
PASS Abel progression discrepancy diagnostics
PASS repaired tail hierarchy D^-1 <= D^-1/2
checks=PASS (diagnostic only)
```

The counterexample is an exact rational computation; the infinite/family theorem is proved by the symbolic estimates in Sections 2--10, not by finite testing.

---

## 13. Parent-facing promotion statement

The promotion-grade version of G865 should be stated as follows.

> **Repaired centered Stage-A A1 theorem.** Fix one adversarial sufficiently large even target `N` and one compact strict prime-residual U1 equality cell. Let
> \[
> H=N^{\beta-1/2},\qquad 9/16<\beta<7/12,
> \]
> with fixed distance from the endpoints. For the exact physical centered Stage-A covariance
> \[
> \mathcal A_1
> =\sum_c\sum_{\omega:c}W_\omega
> (\mathfrak S_{E,\omega}-\mathfrak A_E(c))
> \mathcal V_{E,\omega},
> \]
> retaining the actual Poisson coefficient, primitive one-count/gcd structure, conditioned local factors and legal sign chronology, one has
> \[
> |\mathcal A_1|
> \ll
> Q_0P L^{-4}H^{-1/20+o(1)}
> +Q_0P L^{-4-A}
> \]
> for every prescribed fixed `A>0` after choosing the fixed smooth/Euler truncation margins. The proof uses Abel equidistribution of the actual slow material coefficient and a divisor cutoff `D=H^{1/10}`. The size-truncated divisor main is **not** exactly the Euler constant projection; its deterministic mismatch is `O(D^{-1/2}L^{O(1)})` and must be included explicitly. This preserves the same `H^{-1/20}` exponent.

Accordingly, the parent may promote **A1 closed** only with this repair attached. A0 remains the Stage-A obstruction.

\[
\boxed{\textbf{A1: CLOSED AFTER REPAIR. A0: OPEN. Goldbach: OPEN.}}
\]
