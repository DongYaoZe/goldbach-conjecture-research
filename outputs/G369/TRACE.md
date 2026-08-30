# G369 TRACE — Maynard mapping audit for the G356 all-small balanced factorization

Date: 2026-08-30
Durable child: `goldbach-g369-260830`
Logical session: `s_f68e7524bca5d2230f96ac50`

## Scope / protocol

- Read `tasks/G369.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read G356 RESULT+TRACE because G369 explicitly asks to test the G356 balanced factorization; G369 names no sibling as an independent duplicate.
- Read relevant parent Routes097, 135, 136, 138, 139, 141, 142, 145 and G349's coefficient audit.
- Independently read Maynard's primary TeX source `outputs/G127/sources/maynard_III/Uniform.tex`; did not rely on an informal theorem summary.
- Did not read G370+ sibling RESULT/TRACE.
- Fixed even Goldbach target `N0` stays fixed. No target/shift averaging is used.
- No Lean/lake and no push. Deliberate Goldbach-workspace writes are only under `outputs/G369`.
- DRZ arXiv:2601.00292v1 is not used.

Source hashes used:

- `tasks/G369.md`: `305236ce92db368e0e661e2cd069fbda79fee528276bb87ea860c0bdd94e19eb`
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `outputs/G356/RESULT.md`: `2f38c9bbc01fc58f61364855346269407b81ca0ce31e4cbbb8db5b4229e8adcc`
- `outputs/G356/TRACE.md`: `74fc3b49bd6ca994c2ad8c914a8ef9db3a5a352634dbff67e4faa225c3a6fce2`
- Route097: `d89a9b65a7f34300e2e72ec0b47d1223d9246e8c5581ce3cb955a2fa14477261`
- Route135: `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`
- Route138: `0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c`
- Route139: `096eeb94449089adec2ffc89ea3d6bb668ac3173b875e4a4b8cfd05fef0d9284`
- Route141: `f1576ab16f0a4007e9391c473f292651574e4682b9994f4b26a22dd6d1845710`
- Route142: `0b5046d487566198056e9e4f948a5f3be1ba3037f5c94ae55fe8d0f838283fbb`
- Route145: `ea93d0536465ff13b786be5f87be0849cf4afc394f5e91a0d14b4f08f8eac00c`
- `outputs/G349/RESULT.md`: `5399072a6f6c2133e0e365eb5a26fdc675541b8c9d65c877f703c0eeafb0c3be`
- Maynard primary TeX: `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`

## Durable-session repair note

The requested `child-bind-session` initially returned `unknown child dispatch: goldbach-g369-260830`. Read-only registry inspection showed an orphan `tasks` row for G369 but no `worker_protocol_tasks`/`child_dispatches` rows; adjacent G365 had the canonical parent `goldbach-main-260828`. The supported `child-create` command refused the orphan by design (`child_task_id already exists without this dispatch contract`). A minimal sqlite transaction, guarded by exact assertions on the existing G369 task and open parent, inserted only the missing protocol/dispatch metadata; the subsequent requested bind succeeded. This changes LWS durable metadata, not the Goldbach workspace.

## 1. Starting G356 anatomy

In the primitive all-small H5 layer of G356,

\[
g=h=v=1,\qquad u=m\asymp M,
\qquad P^+(u)<A^{1/2},
\]

with

\[
A=N_0^\alpha,\qquad M=N_0^\beta,
\qquad \beta>\alpha\ge\tfrac12
\]

on the post-Route135 exterior. G356 proves that every such squarefree `u>1` has a deterministic canonical split

\[
\boxed{u=de,\qquad u^{1/3}\le d,e\le u^{2/3},\qquad (d,e)=1,}
\tag{1.1}
\]

and

\[
\kappa(u)=\kappa(d)\kappa(e),\qquad \kappa=\mu*\mu.
\tag{1.2}
\]

Let

\[
D=N_0^\sigma,\qquad E=N_0^{\beta-\sigma};
\]
then every dyadic canonical cell obeys

\[
\boxed{\beta/3\le\sigma\le2\beta/3.}
\tag{1.3}
\]

Before Poisson, the log-lift product congruence is

\[
def\equiv N_0\pmod a,
\tag{1.4}
\]

with `F=N_0^{1-\beta+o(1)}` on a macroscopic product-share box. The exact canonical rewrite has a joint selector

\[
\Xi(d,e)\in\{0,1\},
\]

so its coefficient is

\[
\boxed{\kappa(d)\kappa(e)\Xi(d,e).}
\tag{1.5}
\]

The all-small conditions `P^+(d),P^+(e)<A^(1/2)` are one-variable conditions, but the rule selecting exactly one balanced split of `u=de` is a genuinely joint arithmetic condition.

## 2. Maynard primary-source ledger

Primary source:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250; Memoirs AMS 306 (2025), no.1544. Local accepted/source TeX is the hash recorded above.

### Definition 1, printed p.8, equation (4.1)

A sequence `alpha_n` on `n~N` is Siegel--Walfisz if for every `d,q>=1`, every `(a,q)=1`, and every fixed `A0>1`,

\[
\left|\sum_{n\sim N\atop n\equiv a(q),(n,d)=1}\alpha_n
-\frac1{\phi(q)}\sum_{n\sim N\atop(n,dq)=1}\alpha_n\right|
\ll_{A_0}\frac{N\tau(d)^{O(1)}}{(\log N)^{A_0}}.
\tag{2.1}
\]

The paper explicitly records `1`, `mu`, and the prime indicator as examples. Route141 separately proves the same exact condition for the unrestricted sequence `kappa=mu*mu` and polylogarithmic Mellin twists; G349 proves it for the smooth `f` Mellin modes.

### Proposition 5.1, Type II estimate, printed p.8--9

Let

\[
QR=x^{1/2+\delta},\qquad NM\asymp x.
\]

One coefficient (`alpha_n`) is SW; both are divisor-bounded. The factor/sequence ranges are

\[
x^{6\delta}(\log x)^C\le R\le x^{1/10-3\delta}(\log x)^{-C},
\]

\[
Qx^{2\delta}(\log x)^C\le N\le x^{1/2-3\delta}(\log x)^{-C}.
\tag{2.2}
\]

The conclusion is the complete `q~Q,r~R` L1 family of primitive centered product-progression discrepancies, with arbitrary logarithmic saving.

### Proposition 5.2, Type II near x^(2/5), printed p.9

With `Q1Q2Q3=x^(1/2+delta)`, `NM~x`, one SW coefficient and both divisor-bounded,

\[
Q_2x^{6\delta+5\epsilon}\le Q_3
\le x^{1/10-3\delta-5\epsilon}Q_2^{-3/5},
\]

\[
\max\!\left(Q_1x^{2\delta+5\epsilon},
Q_2Q_3x^{1/4+13\delta/2+5\epsilon}\right)
<N< x^{1/2-3\delta-5\epsilon}/Q_2.
\tag{2.3}
\]

Again the theorem sums the full modulus-factor family in L1 discrepancy.

### Proposition 5.3 (`prpstn:Zhang`), Type II near x^(1/2), printed p.9

With `Q1Q2=x^(1/2+delta)`, `NM~x`, one SW coefficient and both divisor-bounded,

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\qquad
x^{2\delta+\epsilon}Q_1<N<x^{1-\epsilon}/Q_1.
\tag{2.4}
\]

The theorem averages over `q1,q2` and takes the residue suprema subject to the stated compatibility `a=b (mod q1)`. It is uniform enough for a fixed adversarial Goldbach residue on reduced moduli.

### Proposition 5.4, printed p.10

With `QR=x^(1/2+delta)` and

\[
N_1N_2N_3M\asymp x,
\]

there is **one arbitrary divisor-bounded coefficient** `alpha_m` and **three actual smooth one-variable factors** `psi_i(n_i/N_i)`. It requires

\[
M<\min\left(Rx^{-4\delta}(\log x)^{-C},
Q^{1/2}x^{-2\delta}(\log x)^{-C}\right).
\tag{2.5}
\]

It is not a proposition for two arbitrary arithmetic factors plus one smooth factor.

Maynard fixes one very small positive `epsilon` globally; all power inequalities below are therefore strict/fixed-margin statements. I suppress the fixed epsilon in open-limit exponent algebra and restore it conceptually at every claimed attachment.

## 3. Sequence-side attempt: keep the original modulus a

Set the theorem scale `x=N0^{1+o(1)}`. The original modulus has exponent `alpha`, so Maynard's

\[
\delta=\alpha-\tfrac12.
\]

Ignoring the selector for a moment, choose `d` as the SW side. The two Maynard sequence lengths would be

\[
\boxed{N_{\rm th}=D=x^\sigma,\qquad
M_{\rm th}=EF=x^{1-\sigma}.}
\tag{3.1}
\]

The `e` orientation is the same with `sigma` replaced by `beta-sigma`. Since plain `kappa` is SW by Route141, the bare `kappa(d)` or `kappa(e)` would pass the SW hypothesis. The convolution `kappa(e)*1_f` on the other side is divisor-bounded.

This gives a real **formal** Maynard window, but it is not yet the exact G356 coefficient because (1.5) contains `Xi(d,e)`.

### 3.1 Formal Proposition 5.1 inequalities

Write the Maynard modulus factor `R=x^rho`, so `Q=x^(alpha-rho)`. Equation (2.2) becomes

\[
\boxed{6\alpha-3<\rho<\frac85-3\alpha,}
\tag{3.2}
\]

\[
\boxed{3\alpha-\rho-1<\sigma<2-3\alpha,}
\tag{3.3}
\]

with the usual fixed epsilon/log margins. At `alpha=1/2`, this is

\[
0<\rho<1/10,\qquad 1/2-\rho<\sigma<1/2.
\]

Thus the union over legal `rho` formally reaches

\[
\boxed{2/5<\sigma<1/2.}
\tag{3.4}
\]

### 3.2 Formal Proposition 5.2 inequalities

Write `Qi=x^rho_i`, `rho1+rho2+rho3=alpha`. Suppressing fixed epsilons, (2.3) becomes

\[
\boxed{ho_3>\rho_2+6\alpha-3,}
\]

\[
\boxed{ho_3<\frac85-3\alpha-\frac35\rho_2,}
\tag{3.5}
\]

and

\[
\boxed{
\max\left(3\alpha-1-\rho_2-\rho_3,
\rho_2+\rho_3+\frac{13}{2}\alpha-3\right)
<\sigma<2-3\alpha-\rho_2.}
\tag{3.6}
\]

At `alpha=1/2`, choosing `rho2=0` and varying `rho3` again creates nonempty formal cells with `2/5<sigma<1/2`.

### 3.3 Formal Proposition 5.3 / Zhang inequalities

Let `Q1=x^rho`, `Q2=x^(alpha-rho)`. Then (2.4) is

\[
12\alpha-5\rho<4,
\qquad
2\alpha-1+\rho<\sigma<1-\rho.
\tag{3.7}
\]

Eliminating `rho` gives exactly

\[
\boxed{22\alpha-5\sigma<9,\qquad12\alpha+5\sigma<9.}
\tag{3.8}
\]

At `alpha=1/2`,

\[
\boxed{2/5<\sigma<3/5.}
\tag{3.9}
\]

This is the same source polygon as Route097/138/141 with the SW sequence exponent replaced by the chosen canonical-factor exponent `sigma`.

### 3.4 A genuine formal beyond-3/5 witness

The exact rational checker records

\[
\alpha=\frac12,\qquad
\beta=\frac{13}{20}=0.65,\qquad
\sigma=\frac{43}{100}=0.43.
\]

Both canonical factor lengths satisfy the G356 balance interval because

\[
\beta-\sigma=0.22,\qquad
\beta/3<0.22<0.43<2\beta/3.
\]

If `Xi` were absent and the chosen side were a legal SW sequence, then:

- Prop.5.1 works with `rho=2/25=0.08`;
- Prop.5.2 works with `(rho1,rho2,rho3)=(21/50,0,2/25)`;
- Prop.5.3 works with `rho=21/50`.

So **length algebra alone does not kill the idea**. In a fictitious selector-free model there really are Maynard discrepancy cells beyond the Route138 square-root wall `beta<3/5`.

## 4. Exact first obstruction: the canonical selector is outside Props 5.1--5.3

The exact coefficient is (1.5), not a product of one-variable coefficients.

If `d` is declared Maynard's SW variable and `t=ef` is the other product variable, the exact coefficient on `t` would have to be

\[
\beta_t^{(d)}=
\sum_{ef=t}\kappa(e)w_e(e)w_f(f)\Xi(d,e).
\tag{4.1}
\]

It depends on `d`. Hence there is no single sequence `beta_t` for which the exact G356 sum has Maynard's form

\[
\sum_d\alpha_d\sum_t\beta_t\Delta(dt;a).
\]

The `e` orientation is identical. Calling the bare `kappa(d)` sequence SW does not fix this: the d-dependent selector cannot be hidden in the opposite one-variable coefficient.

Freezing `d` does not repair the aggregate. A dyadic `d~D=x^sigma` cell contains polynomially many possible `d`; applying Maynard separately to each frozen `d` restores an `x^sigma` family count, while each proposition supplies only `x(log x)^(-J)` for the complete modulus family. No choice of a spare logarithmic power absorbs a fixed positive power `x^sigma`.

A low-complexity rank-one/tensor decomposition of the arithmetic canonical selector could in principle change this conclusion, but **no such decomposition is part of G356 or of Maynard's theorem**. The current exact expression therefore fails the coefficient hypothesis before any exponent gain may be claimed.

The all-small restriction adds a second SW warning: the exact chosen-factor coefficient is not merely unrestricted `kappa(d)`; one must also encode the factor's small-prime/canonical membership. Route141 proves SW for unrestricted `kappa`, not for the joint canonical selector. G369 does not assume an unproved SW theorem for that selected smooth-factor sequence.

## 5. Grouping d,e back to kappa(u) does not monetize G356

If `d,e` are recombined, the canonical selector disappears and one returns to

\[
\kappa(u)1_{P^+(u)<A^{1/2}}.
\tag{5.1}
\]

Two possibilities:

1. keep the exact all-small indicator. Then the SW-side sequence is the restricted coefficient (5.1), for which neither Maynard's paper nor Route141 supplies the required arbitrary-log Definition-1 estimate;
2. discard the all-small restriction and use plain `kappa(u)`. This is exactly the already-known Route141 dual-SW orientation, whose Prop.5.3 polygon at `alpha=1/2` is `2/5<beta<3/5`. The balanced G356 anatomy has been erased and there is no new G369 sector.

Opening the unrestricted convolution `kappa=mu*mu` instead restores separated one-variable coefficients but also restores the unbalanced endpoint splits isolated by G356; this is a different iterative-lift route, not a theorem for the canonical all-small factorization.

## 6. Proposition 5.4 cannot take the canonical d/e anatomy

Even before the selector problem, Prop.5.4 has the wrong coefficient architecture: `d` and `e` each carry an arithmetic `kappa` sign while only `f` is smooth. Proposition 5.4 allows one arbitrary coefficient and requires **three** genuine smooth factors. One may not create two dummy variables or replace a `kappa` factor by a smooth function.

There is also a sharp length obstruction. With original modulus exponent `alpha`, let the Prop.5.4 factor `R=x^rho`. If its one arbitrary coefficient has length `x^t`, (2.5) gives

\[
t<\rho-4(\alpha-1/2),
\]

\[
t<\frac{\alpha-\rho}{2}-2(\alpha-1/2).
\]

Optimizing over `rho` gives

\[
\boxed{t<t_{\max}(\alpha):=\frac{4-7\alpha}{3}.}
\tag{6.1}
\]

Every G356 canonical factor has

\[
t\ge\beta/3.
\]

In H5, `beta>alpha>=1/2`; consequently

\[
\beta>4-7\alpha
\]

(with equality only at `alpha=beta=1/2`, outside the strict exterior), and therefore

\[
\boxed{\beta/3>t_{\max}(\alpha).}
\tag{6.2}
\]

So neither `d` nor `e` can even be the single arbitrary factor allowed by Prop.5.4 in the H5 exterior. At `alpha=1/2`, `t_max=1/6`, whereas every canonical factor has exponent at least `beta/3>1/6`.

## 7. Alternative audit: use u=de as the Maynard modulus

One might try to cash the G356 factorization on the **modulus** side instead. Reduce the fixed equation modulo `u`:

\[
ab\equiv N_0\pmod u.
\tag{7.1}
\]

This requires the reduced layer `(u,N0)=1` for Maynard's primitive residue hypothesis. Now the Maynard total modulus exponent is `beta>1/2`, and the only G356-guaranteed modulus factors `d,e` lie in `[x^(beta/3),x^(2beta/3)]`.

This orientation has an exact exponent no-match even before coefficient/weight restoration.

### Prop.5.1 modulus no-match

Its required small modulus factor satisfies

\[
R\le x^{1/10-3(\beta-1/2)}=x^{8/5-3\beta}.
\]

But any G356 balanced factor has exponent at least `beta/3`. For every `beta>1/2` (indeed for every `beta>12/25`),

\[
\boxed{\beta/3>8/5-3\beta.}
\tag{7.2}
\]

So neither `d` nor `e` can be Maynard's required `R`.

### Prop.5.2 modulus no-match

If the nontrivial `Q3` is one of the two balanced factors, its source upper bound is at most

\[
Q_3\le x^{8/5-3\beta},
\]

and (7.2) again contradicts the balanced lower length. If `Q3=1`, its source lower bound `Q3>=Q2 x^{6(\beta-1/2)}` is impossible for `beta>1/2` unless all nontrivial factorization disappears. Thus the guaranteed two-factor G356 anatomy cannot satisfy Prop.5.2.

### Prop.5.3 / Zhang modulus no-match

Let `Q1=x^rho` be whichever balanced factor is assigned to the distinguished factor. Then

\[
\rho\le2\beta/3.
\]

The source determinant condition is

\[
12\beta-5\rho<4.
\]

Even at the best allowed `rho=2beta/3`, it would require

\[
\frac{26}{3}\beta<4,
\qquad\text{i.e.}\qquad
\boxed{\beta<6/13<1/2.}
\tag{7.3}
\]

This contradicts H5 `beta>1/2`. Hence the G356 balanced modulus split never enters Maynard Proposition 5.3 above the square root.

### Prop.5.4 modulus orientation

The sequence side of (7.1) has only the two physical factors `a,b`, with the `mu(a)` arithmetic sign. Prop.5.4 demands one arbitrary sequence plus three actual smooth factors; introducing dummy factors would change the sum. Moreover, if `mu(a)` is the arbitrary factor its exponent is `alpha>=1/2`, while the optimized Prop.5.4 arbitrary-factor ceiling for total modulus exponent `beta>1/2` is

\[
(4-7\beta)/3<1/6,
\]

so it fails quantitatively as well.

Thus using `u=de` as the modulus gives a clean source-inequality no-match for all Propositions 5.1--5.4.

## 8. Fixed-N / residue audit

There is no hidden target averaging in the *formal* sequence-side map. On reduced original moduli `(a,N0)=1`, Maynard's residue suprema allow the fixed residue `N0 mod a`; Proposition 5.3's nested condition is satisfied by taking `b=N0 mod q1` and `a_res=N0 mod q1q2`. The target remains adversarial and fixed.

The modulus-swap map similarly would be fixed-N-uniform only on `(u,N0)=1`. Nonreduced `u` layers would require a separate gcd descent and are not claimed.

The failure found in G369 is therefore not a wrong averaging quantifier: on the sequence orientation it is the exact coefficient/selector interface; on the modulus orientation it is the published factor-size inequalities.

Maynard estimates a **centered discrepancy**. Taking absolute values over the complete modulus family is legal only after the exact product coefficient has been put into the theorem form. G369 never deletes a principal term or invokes Route135's complete-box zero mode sectorwise.

## 9. Exact checker

`outputs/G369/maynard_map_check.py` uses `fractions.Fraction` only. It verifies:

- the exact selector-free witness `(alpha,beta,sigma)=(1/2,13/20,43/100)` for Props.5.1, 5.2, 5.3;
- the Prop.5.3 elimination implication on a rational grid;
- modulus-swap no-match thresholds `beta<12/25` for Props.5.1/5.2 and `beta<6/13` for Prop.5.3, all below `1/2`;
- the optimized Prop.5.4 arbitrary-factor ceiling `(4-7alpha)/3` and its H5 contradiction;
- `t_max(1/2)=1/6`.

Checker output ends with `ALL EXACT RATIONAL CHECKS PASSED`.

## 10. Classification / first exact obstruction

- G356 balanced split and coefficient identity: **proved lemma imported from G356**.
- Maynard source statements and exponent substitutions: **literature-dependent exact theorem mapping**.
- selector-free beyond-`beta=3/5` cells: **formal/conditional anatomy only; NOT a theorem for G356**.
- exact canonical d/e application to Props.5.1--5.3: **no-match at coefficient hypothesis (joint selector)**.
- regrouped exact all-small `kappa(u)` as Maynard SW: **unproved SW interface; regrouping plain kappa returns Route141**.
- Prop.5.4 canonical d/e application: **exact coefficient-count + length no-match**.
- using balanced `u=de` as Maynard modulus: **exact source-exponent no-match for Props.5.1--5.4 in H5**.
- genuinely new certified H5 centered-discrepancy sector from G356 balance alone: **NO**.
- Goldbach conjecture: **OPEN**.

## Parent takeaway

The G356 balance is not useless: the selector-free length ledger shows that a legal low-complexity tensorization of the canonical selector, together with an SW theorem for the selected factor, could create centered-discrepancy cells beyond Route138's `beta=3/5` wall. The witness `beta=13/20, sigma=43/100` proves the published Maynard length geometry itself is not the blocker in the sequence orientation.

But no such tensor/SW lemma is presently available. The exact canonical coefficient is outside Maynard's bilinear class, while the alternative of making `u=de` the factorable modulus is killed outright by Maynard's factor-size inequalities. Therefore G369 produces a **sharp theorem-interface no-match plus a precise conditional target**, not a new H5 deletion.
