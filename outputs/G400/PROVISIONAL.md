# G400 PROVISIONAL — blind hostile audit of random-permutation first crossing

Date: 2026-08-30
Durable child: `goldbach-g400-260830`
Blind phase: **completed before reading G395 or Route165/derivatives**.

## Provisional verdict

**POSITIVE.** The random-permutation first-crossing construction gives an exact partition of unity whose selector weight becomes genuinely separated after fixing `s=omega(d)`. On the primitive squarefree Route162 T0 ultra-smooth core this removes the selector obstruction identified in G386/G387 and makes the existing Fouvry–Shparlinski Lemma-2.4 machinery directly applicable.

In fact the blind calculation gives a stronger T0-only range than the task explicitly asks to test:

\[
\boxed{\frac{10}{19}<\beta<\frac{9}{16}}
\]

with fixed positive margin. In particular the whole primitive-squarefree T0 ultra-smooth core is deleted throughout

\[
\boxed{\frac{10}{19}<\beta<\frac{15}{28}}.
\]

This does **not** delete the entire H5 strip above `15/28`, because Route162 has additional non-T0 survivor shapes there. It only removes the pure ultra-smooth T0 shape. Goldbach remains **OPEN**.

---

## 1. Starting T0 geometry

From Route162, on the primitive squarefree H5 root put

\[
A=Q=N^{1/2},\qquad u\asymp M=N^\beta,
\]
and

\[
\sigma:=3\beta-\frac32.
\]

A T0 survivor has

\[
P^+(u)\le N^{\sigma+o(1)}.
\]

For the first-crossing construction put

\[
\theta:=\frac34-\beta,
\qquad Y:=N^\theta.
\]

The identities

\[
\theta+\sigma=2\beta-\frac34,
\qquad
\beta-(\theta+\sigma)=\theta
\]
show that a first crossing of `Y` by products of tiny prime factors gives two balanced factors in the symmetric envelope

\[
N^{\theta-o(1)}<d,e\le N^{\theta+\sigma+o(1)}.
\]

For `1/2<beta<9/16`, both endpoints lie strictly inside `(1,A)` and, more importantly, the FS q-average estimate below has a fixed power margin.

---

## 2. Exact random-permutation probability formula

Let `u` be squarefree with prime set `P(u)` of cardinality

\[
k=\omega(u).
\]

Choose a uniformly random permutation

\[
(p_1,\ldots,p_k)
\]
of those prime factors and define the stopping time

\[
T=\min\left\{r:\prod_{i\le r}p_i>Y\right\}.
\]

Since `u>Y` in the H5 range, `T` exists. Put

\[
d=\prod_{i\le T}p_i,\qquad e=u/d.
\]

Fix a divisor `d|u` with

\[
s=\omega(d),\qquad e=u/d.
\]
Define

\[
c_Y(d):=\#\{p\mid d:d/p\le Y<d\}.
\]

The event that the first-crossing factor is exactly this `d` occurs iff:

1. the first `s` positions contain exactly the prime factors of `d`;
2. the last one among those `s` positions is a prime `p|d` with `d/p<=Y`.

For each eligible last prime there are

\[
(s-1)!(k-s)!
\]
permutations. Therefore

\[
\boxed{
\Pr_Y(d\mid u)
=\frac{c_Y(d)(s-1)!(k-s)!}{k!}
=\frac{c_Y(d)}{s\binom{k}{s}}.
}
\]

Because the stopping rule produces exactly one `d` for every permutation,

\[
\boxed{\sum_{d\mid u}\Pr_Y(d\mid u)=1.}
\]

This is an exact deterministic partition of unity after averaging over the finite permutation set; no probabilistic error remains.

A dependency-free exhaustive checker compared this formula with literal permutation counts for 3697 small squarefree threshold cases and passed every case.

---

## 3. The key separation after fixing `s=omega(d)`

Write

\[
r=\omega(e),\qquad k=s+r.
\]
Then

\[
\Pr_Y(d\mid u)
=
\underbrace{\frac{c_Y(d)}{s}}_{\text{depends only on }d}
\underbrace{\frac{1}{\binom{s+\omega(e)}s}}_{\text{depends only on }e\text{ once }s\text{ is fixed}}.
\]

Since `u` is squarefree, `(d,e)=1` and

\[
\kappa(u)=\kappa(d)\kappa(e).
\]

Hence the exact coefficient identity is

\[
\boxed{
\kappa(u)=
\sum_{s\ge1}
\sum_{de=u\atop(d,e)=1}
\alpha_s(d)\,\beta_s(e),
}
\]
with

\[
\boxed{
\alpha_s(d)=
\mu^2(d)\kappa(d)
1_{\omega(d)=s}
\frac{c_Y(d)}s,
}
\]

\[
\boxed{
\beta_s(e)=
\mu^2(e)\kappa(e)
\frac{1}{\binom{s+\omega(e)}s}.
}
\]

The T0 tiny-prime restrictions are one-variable restrictions and may be inserted independently into `alpha_s` and `beta_s`.

Coefficient norms are harmless:

\[
\left|\frac{c_Y(d)}s\right|\le1,
\qquad
\binom{s+\omega(e)}s^{-1}\le1,
\]
so

\[
|\alpha_s(d)|\le |\kappa(d)|\le\tau(d)=N^{o(1)},
\qquad
|\beta_s(e)|\le |\kappa(e)|\le\tau(e)=N^{o(1)}.
\]

The number of possible `s` is at most `O(log N)` and therefore costs only `N^{o(1)}`.

This is the decisive point: unlike a deterministic ordered first-crossing selector, the permutation average does **not** leave a joint prime-anatomy predicate in `(d,e)`.

---

## 4. Restoring `(d,e)=1`

Fouvry–Shparlinski needs one fixed inner coefficient sequence. The coprimality constraint can be removed by exact Möbius inversion:

\[
1_{(d,e)=1}=\sum_{c\mid d,e}\mu(c).
\]

On a fixed `c` layer write `d=cd_1`, `e=ce_1`. Since the reciprocal variables are required to be invertible modulo the theorem modulus, `(c,q)=1`, and

\[
e_q(K\overline d\,\overline e)
=e_q(K\overline{c}^{\,2}\overline{d_1}\,\overline{e_1}).
\]

The new numerator remains primitive whenever the old one is primitive. For fixed `s,c`, the outer coefficient is still a one-variable function of `d_1` and the inner coefficient is still a one-variable function of `e_1`.

The asymmetric Corollary-2.6 terms gain respectively powers at least

\[
c^{-5/4},\qquad c^{-7/4},
\]
when both lengths are divided by `c`, so the full `c`-sum is absolutely summable. No polynomial family loss occurs.

---

## 5. Primary Fouvry–Shparlinski theorem interface

Primary source independently read before this provisional freeze:

Étienne Fouvry and Igor E. Shparlinski,
*On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Printed p.294, Lemma 2.3:

\[
\sum_{q\sim Q}J_K(q)\ll(K^2Q+K^4)K^\varepsilon.
\]

Printed p.295, Lemma 2.4 studies

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|,
\]
where:

- `(a,q)=1`;
- `L,M<=q`;
- `1<=M_ell<=M` may depend on the outer row `ell`;
- `beta_m` is one fixed finite complex sequence depending on the inner variable only.

Its three branches are

\[
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
\]

\[
q^{1/4}L^{3/4}J_M(q)^{1/4},
\]

\[
q^{1/4}M^{3/4}J_L(q)^{1/4},
\]
all multiplied by `||beta||_infty q^epsilon`.

Printed pp.295–296, Corollary 2.6, from the third branch plus Lemma 2.3:

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}S
\ll
\|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
}
\]

The identical Hölder step applied to the second branch gives

\[
\boxed{
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
}
\]

### Composite outer variable is legal

The source outer variable `ell` ranges over **all integers** `1<=ell<=L` with `(ell,q)=1`; it is not required to be prime. Therefore the first-crossing factor `d`, although composite and in fact highly composite in the T0 core, is a literal legal outer FS variable.

Our bounded outer coefficient `alpha_s(d)` is removed only after taking the inner absolute value:

\[
\left|\sum_d\alpha_s(d)I_d\right|
\le \|\alpha_s\|_\infty\sum_d|I_d|.
\]

Thus no theorem requiring arbitrary outer coefficients is being silently assumed.

---

## 6. Exact Route125 weight / Abel interface

G381's independently certified bounded-variation lemma applies verbatim here. On a fixed dyadic `(D,E)` cell and for fixed `(q,d,j)`, keep the exact Route125 post-Poisson analytic weight as a bounded-variation function of the inner variable `e`. Abel summation converts it into a maximal partial inner sum.

The maximizing endpoint becomes precisely the source-permitted variable cutoff `M_d`. The arithmetic inner coefficient remains

\[
\beta_s(e)=
\mu^2(e)\kappa(e)
\binom{s+\omega(e)}s^{-1}
\times 1_{\text{T0 tiny support}}
\times1_{e\sim E},
\]
which is independent of `d,q,j,N` except for the fixed deterministic global parameters defining the cell/T0 set.

Therefore the exact smooth/log Route125 amplitude does not reintroduce a coupled selector.

---

## 7. Full FS exponent ledger

Put

\[
D=N^\delta,\qquad E=N^{\beta-\delta},\qquad Q=N^{1/2}.
\]
The first-crossing geometry gives

\[
\theta\le\delta,\beta-\delta\le\theta+\sigma
\]
(up to the fixed dyadic/T0 margin), equivalently

\[
\theta\le\delta\le\beta-\theta.
\]

For the published third FS branch, after the q-average the two physical exponents are

\[
E_{3,1}=\frac58+\frac34\beta-\frac14\delta,
\qquad
E_{3,2}=\frac12+\frac34\beta+\frac14\delta.
\]

For the companion second branch:

\[
E_{2,1}=\frac58+\frac12\beta+\frac14\delta,
\qquad
E_{2,2}=\frac12+\beta-\frac14\delta.
\]

If `delta<=beta/2`, use the third branch. Since `delta>=theta=3/4-beta`,

\[
E_{3,1}\le\beta+\frac7{16}.
\]
Also

\[
E_{3,2}\le\frac12+\frac78\beta
<\beta+\frac7{16}
\]
for every `beta>1/2`.

If `delta>=beta/2`, use the second branch. By the symmetric endpoint bound `delta<=beta-theta`,

\[
E_{2,1}\le\beta+\frac7{16},
\]
and again

\[
E_{2,2}\le\frac12+\frac78\beta
<\beta+\frac7{16}.
\]

Therefore every first-crossing dyadic cell satisfies

\[
\boxed{
\mathcal T_{D,E,s}
\ll N^{\beta+7/16+o(1)}
}
\]
after the complete q-average and Route125 frequency normalization.

Thus there is a fixed power saving exactly when

\[
\boxed{\beta<\frac9{16}.}
\]

Benchmarks:

\[
\beta=\frac{10}{19}:\quad E_{\max}=\frac{293}{304},
\]

\[
\beta=\frac{15}{28}:\quad E_{\max}=\frac{109}{112},
\]

\[
\beta=\frac9{16}:\quad E_{\max}=1.
\]

So the requested first post-BC strip has a substantial fixed-power margin.

---

## 8. Frequency, q-family, and fixed-N primitivity

The exact Route125 Poisson frequency length is

\[
H\asymp N^{\beta-1/2}.
\]
As in G381, the Poisson prefactor is `H^{-1}` at power scale, so restoring all material frequencies costs no positive power. The smooth tail is arbitrary-power small by repeated integration by parts.

For a fixed material frequency let the phase numerator be `K_j` and put

\[
h=(K_j,q),\qquad q=hq',\qquad K_j=hK'_j.
\]
Then exactly

\[
(K'_j,q')=1,
\qquad
\boxed{e_q(K_j\overline{de})=e_{q'}(K'_j\overline{de}).}
\]

For each `j`, `h|K_j`, hence only `N^{o(1)}` exact gcd layers occur. On layers with `D,E<=q'`, Corollary 2.6 at scale `Q/h` gains negative powers `h^{-5/4}` and `h^{-1}`; the divisor-family sum is harmless.

The certified Route156 large-descent isolation bounds the complementary layers by

\[
M\max(D,E)N^{o(1)}.
\]
Here

\[
\max(D,E)\le N^{\theta+\sigma+o(1)}=N^{2\beta-3/4+o(1)},
\]
so the bad-descent exponent is

\[
\boxed{3\beta-\frac34<1}
\]
throughout `beta<7/12`, in particular throughout the provisional `beta<9/16` range.

Hence fixed adversarial `N`, nonprimitive phase numerators, the complete original q-family, and the material j-family do not consume the first-crossing saving.

No averaging over the target `N` is introduced.

---

## 9. Scope of the provisional result

The blind derivation proves, subject only to the already-certified Route153/156/162/G381 infrastructure allowed by the task, the following T0 theorem:

> For every fixed-margin primitive squarefree Route162 T0 cell with
> \[
> 10/19<\beta<9/16,
> \]
> the random-permutation first-crossing partition at `Y=N^{3/4-beta}` separates into legal Fouvry–Shparlinski coefficient rows after fixing `s=omega(d)`, and the complete nonzero Route125 contribution is `N^{1-delta}` for some fixed `delta>0`.

In particular the requested

\[
10/19<\beta<15/28
\]
T0 deletion is **provisionally certified independently**.

What is **not** claimed:

- whole H5 deletion above `15/28`;
- deletion of Route162 non-T0 one-/two-survivor-prime shapes;
- squarepart layers not already supplied by their separate routes;
- a proof of Goldbach.

Goldbach remains **OPEN**.

---

## 10. Blind-phase reproducibility

Before this file was frozen, an exhaustive dependency-free checker verified:

- the exact probability formula against literal permutation counts;
- partition-of-unity sum `=1`;
- exact `kappa(d)kappa(e)=kappa(u)` reconstruction;
- 3697 small threshold cases;
- the identities `beta-(theta+sigma)=theta` and `theta+sigma=beta-theta`;
- benchmark FS exponents `293/304`, `109/112`, and the `9/16` equality frontier.

No G395 file, Route165, or synthesis derived from G395 was read before this provisional verdict.
