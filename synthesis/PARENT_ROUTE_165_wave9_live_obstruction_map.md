# PARENT ROUTE 165 — Wave9 live obstruction map after selector/squarepart/H4 promotions

Date: 2026-08-30
Status: **live parent map. Goldbach OPEN.**

## A. Certified H5 infrastructure

### Route153 — direct FS signed-residual tagged component
\[
\tau\in(3\beta-3/2,2-3\beta)
\cup(4\beta-2,3/2-2\beta),
\qquad 1/2<\beta<7/12.
\]

### Route156 — exact nonprimitive numerator descent
Arbitrary `d=(Nj,q)` descent does not shrink Route153. Large source-overlength gcd sectors are already power-saving by
\[
T_{\rm bad}\ll M\max(P,R)N^{o(1)}.
\]
Nonprimitive phase descent is no longer a live Route153 obstruction.

### Route158 — theorem-good-prime selector promotion
For any deterministic coefficient-uniform good prime set `G`, the exact equal-weight selector
\[
\lambda_p(u)=1_G(p)/\Omega_G(u)
\]
deletes every whole primitive squarefree `u`-fiber with `Omega_G(u)>0`. For `u=pr`, the residual coefficient is
\[
\kappa(r)/(1+\Omega_G(r)),
\]
independent of outer `p`.

### Route160 — squarepart direct-FS extension
For `m=u v^2`, `V=N^nu`, the full v-family shifts the four direct-FS powers by
\[
(-\nu/2,-\nu/2,0,-\nu),
\]
never worsening the root ledger. The exact projected component region reaches `beta<3/4` on suitable positive-squarepart cells.

### Route161 — selector x squarepart x descent compatibility
Freeze the good set on the physical `(beta,nu)` block before descent. Then the selected-good squarefree-kernel anatomy is deleted after full squarepart and exact numerator-gcd restoration with no new power loss.

### Route162 — certified primitive-squarefree whole-u survivor anatomy
For fixed theorem margins, the no-good primitive squarefree H5 root is now a finite structural list, not a generic all-small/nonfactorable region.

Let
\[
a=3\beta-3/2,
\qquad b=3/2-2\beta.
\]

- `10/19<beta<15/28`: only the ultra-smooth core `P^+(u)<=N^{a+o(1)}`.
- `15/28<beta<13/24`: ultra-smooth core or one medium prime `b<=tau<=12beta-6` times residual `<=N^a`.
- `13/24<beta<11/20`: ultra-smooth core or one upper prime `b<=tau<=6beta-11/4` times residual `<=N^a`.
- `11/20<beta<4/7`: ultra-smooth core or one upper prime `b<=tau<=beta` times residual `<=N^a`.
- `4/7<beta<7/12`: exactly T0, U1, M1, or M2, where M2 has two middle primes and residual exponent `<=7beta-4<a`, while M1 has one middle prime and a tiny-supported but not short residual.

## B. New H5 candidates requiring hostile duplication

### G395 candidate — random-permutation first-crossing selector
For an ultra-smooth squarefree core, choose a uniformly random ordering of prime factors and stop when the running product first crosses `Y`. If `d` is the prefix, `e=u/d`, and `s=omega(d)`, then the exact deterministic selection weight is
\[
\boxed{
\lambda_Y(d,e)=
\frac{c_Y(d)}{s\binom{s+\omega(e)}s}
=
\underbrace{\frac{c_Y(d)}s}_{d\text{-only}}
\underbrace{\binom{s+\omega(e)}s^{-1}}_{e\text{-only}}.
}
\]
This exactly removes the coupled balanced-selector obstruction after fixing `s`.

G395 proves this and a primary-source-compatible composite-outer FS attachment on `10/19<beta<15/28`, with frozen RESULT SHA-256
`b51a3733cf3378deb25146d4c83c887c5a719a577f6caeecb18919fe4ebfb719`.
It remains a **candidate breakthrough** pending an independent blind hostile pass.

#### Immediate optimization target
The G395 threshold is not obviously maximal. For the continuous Route153 good union
\[
(a,b),
\]
a first-crossing block has exponent interval `(T,T+a]`. Choosing the symmetric G386 threshold
\[
\boxed{T=3/4-\beta=b/2}
\]
fits the whole interval strictly inside `(a,b)` precisely when
\[
\boxed{\beta<9/16.}
\]
Indeed both boundary margins equal
\[
9/4-4\beta>0.
\]
This suggests that the exact G395 selector may potentially delete the T0 ultra-smooth core all the way through `beta<9/16`, not merely `beta<15/28`. This extension is **not yet proved** and is a top Wave9 audit target.

### G396 candidate — FS Lemma 2.7 on one-medium/upper residual
Primary Fouvry–Shparlinski Lemma 2.7 gives, with outer medium prime `P=N^tau` and whole signed residual `R=N^{beta-tau}`,
\[
T\ll N^{o(1)}(QPR^{1/2}+Q^{5/4}P^{1/2}R),
\qquad Q=N^{1/2},
\]
so
\[
\boxed{2\beta-3/4<\tau<1-\beta.}
\]

In the one-medium regime `15/28<beta<13/24`:
- for `beta<7/13`, this candidate deletes the entire one-medium collar;
- for `7/13<beta<13/24`, it deletes `b<=tau<1-beta` and leaves only
  \[
  \boxed{1-\beta\le\tau\le12\beta-6.}
  \]
The remaining width is `13beta-7`, at most the limiting `1/24`.

G396 frozen RESULT SHA-256:
`06db11e147fcc3e209399543280a0e1e680f93b0dac29d09723da25abffcd8e8`.
Hostile duplication is required before promotion.

A clean sufficient new target for the remaining collar is a Baker-compatible improvement of only
\[
\boxed{R^{-1/24-\epsilon}}
\]
on Baker's second term; no square-root residual cancellation is required.

### Strategic observation
For the one-medium shape, `r<=N^a` already implies `P^+(r)<=N^a`; the residual may itself be prime. Do not assume forced multifactorability there.

## C. Certified H4 progress

### Route159 — higher pivotal prime powers deleted
Inside the Route127 Type-II short collar,
\[
e\ge2,\quad v\le R^{1-\delta}
\]
is arbitrary-log negligible for every fixed `delta>0`. In particular all `e>=2, v<sqrt R` disappears. Literal short-collar survivors may be restricted to
\[
\boxed{e=1,\quad R/p<v<\sqrt R,\quad p>\sqrt R.}
\]

### Route163 — coprime complementary-modulus collar
In `(d,q)=1`, writing the complementary modulus as `D`, every dyadic block with
\[
V\ge\exp(C_{A,K}(\log\log N)^2),
\qquad D\le(\log V)^K
\]
is arbitrary-log negligible. Thus `sqrt R` is not the analytic boundary; all fixed-power `V>=R^delta` collars are eventually covered.

## D. New H4 candidate

### Route164 / G398 — reduced complementary modulus outside the coprime sector
For general gcd layers the raw `D` is not the theorem modulus. G398 derives
\[
\boxed{
E=
\frac{D/(D,A)}
{\gcd(D/(D,A),N/(g(D,A)))}
}
\]
and after further normalization
\[
\boxed{d/(d,q)=GE.}
\]
It internally proves the same arbitrary-log collar deletion under `E<=(log V)^K`, but this scope is strictly stronger than duplicated Route163 and needs an independent hostile pass.

## E. Live obstruction list

### H5, first post-BC strip
Certified residual: T0 ultra-smooth core. G395 may delete it completely; hostile duplicate/maximal-range audit is now the highest-value H5 task.

### H5, one-medium/upper families
Certified residuals are Route162 U1/M1/M2 shapes. G396 may remove the one-medium family through `beta<7/13` and sharply trim it above. Need a blind duplicate plus an attack on the residual `R^{-1/24}` target.

### H5, high-beta middle shapes
For `4/7<beta<7/12`, M2 (two middle primes + very short residual) is the most rigid untreated shape; M1 is the harder one-middle + long tiny-supported residual. These deserve separate theorem searches.

### H4
After Routes159/163, the short collar is concentrated on `e=1` plus genuinely large reduced complementary modulus / very compressed `V` sectors. Route164 may remove much of the noncoprime small-E part if duplicated.

## F. Wave9 task priorities

1. Blind duplicate + maximal-range optimization of G395 first-crossing selector.
2. Blind duplicate of G396 Lemma-2.7 attachment.
3. Attack the `R^{-1/24}` one-medium residual target.
4. Extend Lemma 2.7 to later U1 shapes and exact breakpoints.
5. Attack M2 and M1 separately.
6. Blind duplicate Route164 reduced-E H4 strengthening.
7. Integrate exact H4 residual after Routes159/163/(conditional 164).
8. Integrate G395 with Route160/161 squarepart no-good kernels if the duplicate succeeds.

**Goldbach remains OPEN.**
