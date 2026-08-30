# G152 RESULT — subpower rough Möbius has Davenport cancellation, but the fixed-target minor remains binary

Date: 2026-08-29  
Durable child: `goldbach-g152-260829`  
Logical session: `s_59df09e995a4a10d46331604`

## Executive verdict

Let
\[
L=\log N,
\qquad
\ell=\log\log(3N),
\qquad
\alpha_0=\exp(\ell^3),
\]
with `N` a fixed sufficiently large even target.

G152 finds one new positive lemma and one decisive negative conclusion.

### Positive lemma: the long rough selector really does preserve Davenport

For
\[
\rho_y(n):=\mu(n)\mathbf 1_{P^-(n)>y},
\qquad 2\le y\le\alpha_0,
\]
and every `X` with `log X asymp L`, one has, for every fixed `A>0`,
\[
\boxed{
\sup_{\theta\in\mathbb R/\mathbb Z}
\left|
\sum_{n\le X}
\mu(n)\mathbf 1_{P^-(n)>y}e(n\theta)
\right|
\ll_A \frac{X}{L^A}.
}
\tag{G152.1}
\]

This is an unconditional corollary of classical Davenport. The exact identity
\[
\boxed{
\mu(n)\mathbf 1_{P^-(n)>y}
=(\mu*h_y)(n),
\qquad
h_y(d)=\mathbf 1_{P^+(d)\le y},
}
\tag{G152.2}
\]
turns the rough selector into convolution with the `y`-smooth indicator. For smooth divisor `d\le X^{1/2}`, Davenport applies to the inner complete Möbius sum; for `d>X^{1/2}`, a Rankin bound makes the smooth tail
\[
\ll X(\log 2y)^C
\exp\!\left(-\frac{\log X}{4\log(2y)}\right),
\]
which is arbitrary-logarithmically small when `log y<=ell^3` and `log X asymp L`.

Hence:

- the squarefree restriction costs nothing, since `mu` already vanishes off squarefree support;
- the clean `alpha0`-rough selector is compatible with arbitrary-log uniform Fourier cancellation;
- the moving canonical condition `P^-(r)>p`, uniformly for every `p<=alpha0`, is also compatible at the natural long reflected length `r~N/p`;
- dyadic/long interval endpoints follow by differences of prefixes.

This conclusion must **not** be transferred to shallow peeled `q=pc` blocks. If `X<=y`, the rough prefix can equal `1`, and G131 gives an explicit dyadic large mean for
\[
\lambda_0(q)=-\mu(q)\mathbf 1_{P^-(q)\le\alpha_0}
\]
when `alpha0<Q` and `2Q<alpha0^2`:
\[
\sum_{Q<q\le2Q}\lambda_0(q)
=-(1+o(1))\frac{Q}{\log Q}.
\tag{G152.3}
\]
So the long-endpoint quantifier in (G152.1) is essential.

### Negative conclusion: Davenport still does not close the fixed target

Even granting (G152.1) with every remaining harmless selector preserved, all natural **separated** norm placements fail at the binary fixed target:

1. **sup rough-Möbius x L1 prime:**
   \[
   \|R_p\|_\infty
   \ll_A \frac{N}{pL^A},
   \qquad
   \|S_\Lambda\|_1\le\|S_\Lambda\|_2\asymp(NL)^{1/2},
   \]
   so
   \[
   |T_p|\ll_A
   \frac{N^{3/2}}{pL^{A-1/2}}.
   \tag{G152.4}
   \]
   Since `p<=alpha0=N^{o(1)}`, the first loss is a genuine `N^{1/2-o(1)}` power. No fixed choice of Davenport exponent `A` absorbs it.

2. **L2 rough x prime minor supremum:** on the true polylogarithmic minor boundary, Vaughan's pointwise estimate still has a near-major term `N/L^{K/2-O(1)}`, so the same square-root-type power barrier remains. Even on an optimistically restricted deep-minor region where the prime sum is allowed the smaller floor `N^{4/5}L^4`, one gets for one clean p
   \[
   \ll
   N^{13/10}p^{-1/2}L^4\ell^{-3/2},
   \tag{G152.5}
   \]
   still losing `N^{3/10-o(1)}` relative to the required `N/L` scale.

3. **p averaging:** the Fourier sup can be summed over `p<=alpha0` at only iterated-log cost,
   \[
   \sum_{p\le\alpha_0}\frac1p
   =3\log\ell+O(1),
   \qquad
   \sum_{p\le\alpha_0}\frac{\log p}{p}
   \ll\ell^3,
   \]
   but this does not change the missing power of N.

4. **full same-frequency c,d recombination:** the prime-divisor peel is exactly norm-preserving,
   \[
   \sum_{cd=r}\frac{\mu(c)\Lambda(d)}{\log r}
   =-\mu(r),
   \tag{G152.6}
   \]
   on squarefree support. Recombining the minor packet simply returns the original Möbius coefficient. Keeping `c,d` split is useful only if a new dispersion theorem preserves the `mu(c)` sign before Cauchy; one may not multiply a “c cancellation” by an independent “d cancellation”.

Thus the subpower promotion converts the rough **major** and rough **Fourier selector** into controlled objects, but does not convert the remaining fixed-N simultaneous-prime geometry into an existing theorem.

**Goldbach remains open.**

---

## 1. Strongest audited unconditional Möbius exponential-sum input

The classical uniform theorem used by G152 is Davenport's estimate: for every fixed `A>0`,
\[
\boxed{
\sup_{\theta\in\mathbb R/\mathbb Z}
\left|\sum_{n\le X}\mu(n)e(n\theta)\right|
\ll_A X(\log X)^{-A}.
}
\tag{1.1}
\]

Modern sources checked during the audit continue to describe this as the best general **unconditional** uniform-in-phase result. Baker--Harman's `X^{3/4+epsilon}`-type bound is conditional on GRH/zero-free hypotheses; Wei Zhang's 2024 refinements improve conditional exponents, not (1.1) unconditionally.

The original Davenport 1937 OUP article is subscription-blocked in this environment; this limitation was not hidden. The exact theorem was cross-checked in modern mathematical sources, including the cached Matomäki--Radziwiłł--Tao source and current literature. The Vaughan 1977 author-hosted primary scan was fetched in memory but is image-only; its prime exponential estimate was cross-checked against the cached current Goldbach source rather than OCRed.

The audited Vaughan form is: if `(a,q)=1` and `|theta-a/q|<q^{-2}`,
\[
\boxed{
S_\Lambda(\theta)
\ll
\left(Nq^{-1/2}+N^{4/5}+(Nq)^{1/2}\right)L^4.
}
\tag{1.2}
\]

---

## 2. Proof of the rough-selector Davenport lemma

Let
\[
h_y(d)=\mathbf 1_{P^+(d)\le y}.
\]
The Euler products are
\[
\sum_n\frac{\mu(n)}{n^s}=\prod_p(1-p^{-s}),
\qquad
\sum_d\frac{h_y(d)}{d^s}
=\prod_{p\le y}(1-p^{-s})^{-1}.
\]
Multiplying cancels every local factor at `p<=y` and leaves `1-p^{-s}` at `p>y`; hence (G152.2) is exact.

Therefore
\[
S_y(X,\theta)
:=\sum_{n\le X}\rho_y(n)e(n\theta)
=
\sum_{\substack{d\le X\\P^+(d)\le y}}
\sum_{m\le X/d}\mu(m)e(dm\theta).
\tag{2.1}
\]

### Small smooth divisor: `d<=sqrt X`

Here `M=X/d>=sqrt X`, so for every fixed `B`, Davenport gives uniformly in `d theta`
\[
\sum_{m\le M}\mu(m)e(dm\theta)
\ll_B \frac{M}{(\log X)^B}.
\]
Also
\[
\sum_{P^+(d)\le y}\frac1d
=\prod_{p\le y}(1-p^{-1})^{-1}
\ll\log(2y).
\]
Thus this part is
\[
\ll_B\frac{X\log(2y)}{(\log X)^B}.
\tag{2.2}
\]

### Large smooth divisor: `d>sqrt X`

Use the trivial inner bound `X/d`. Set
\[
\delta=\frac1{2\log(2y)}.
\]
Rankin gives
\[
\sum_{\substack{d>\sqrt X\\P^+(d)\le y}}\frac1d
\le
X^{-\delta/2}
\prod_{p\le y}(1-p^{-1+\delta})^{-1}.
\tag{2.3}
\]
Because `delta log y<=1/2`, the Euler product in (2.3) is at most `(log(2y))^C`, so the contribution is
\[
\ll
X(\log(2y))^C
\exp\!\left(-\frac{\log X}{4\log(2y)}\right).
\tag{2.4}
\]

At `y<=alpha0`, `log y<=ell^3`, while `log X asymp L`; hence
\[
\frac{L}{\ell^3}\gg_A \log L
\]
for every fixed `A`, and (2.4) beats every `XL^{-A}`. Taking `B` sufficiently large in (2.2) proves (G152.1).

This proof is robust enough for the exact task question: the **rough selector itself is not the obstruction at the promoted cutoff**.

---

## 3. Exact fixed-N insertion and the first norm loss

For a fixed least prime p, consider the clean model
\[
T_p(N)
=
\sum_r
\mu(r)\mathbf 1_{P^-(r)>y_p}
\Lambda(N-pr),
\tag{3.1}
\]
where either `y_p=alpha0` or `y_p=p`. Its exact circle representation is
\[
T_p(N)
=
\int_0^1
R_p(\theta)S_\Lambda(\theta)e(-N\theta)\,d\theta,
\tag{3.2}
\]
with
\[
R_p(\theta)
=
\sum_r\mu(r)\mathbf 1_{P^-(r)>y_p}e(pr\theta).
\]

For `r~N/p`, (G152.1) gives
\[
\|R_p\|_\infty
\ll_A\frac{N}{pL^A}.
\tag{3.3}
\]
Meanwhile
\[
\|S_\Lambda\|_2^2
=\sum_{n\le N}\Lambda(n)^2
\asymp NL.
\tag{3.4}
\]
Thus
\[
\|S_\Lambda\|_1\le (NL)^{1/2}
\]
and (G152.4) follows.

This failure is structural. Davenport allows arbitrarily many **fixed logarithms**, not a choice `A=A(N)`. Since `p=N^{o(1)}`, the factor `N^{1/2}/p` remains a power-scale obstruction.

The same argument applies if one first triangle-sums the p-family: the extra p-loss is only `3log ell` for unit weights or `ell^3` for a `log p` stress weight, so the power obstruction survives untouched.

---

## 4. L2 density: isolated large p is easy, every natural p-band is not

The standard rough upper-bound sieve gives
\[
\sum_{r\le X}
\mu(r)^2\mathbf 1_{P^-(r)>y}
\ll\frac{X}{\log y}
\tag{4.1}
\]
in the present subpower regime.

### One clean p

For `y=alpha0`,
\[
\|R_p\|_2
\ll
\left(\frac{N}{p\log\alpha_0}\right)^{1/2},
\]
so Parseval gives
\[
|T_p|
\ll
\frac{N}{\sqrt p}
\left(\frac{L}{\log\alpha_0}\right)^{1/2}
=
\frac{N\sqrt L}{\sqrt p\,\ell^{3/2}}.
\tag{4.2}
\]
This is genuinely `o(N/L)` whenever
\[
\boxed{p\log\alpha_0\gg L^3,}
\qquad\text{i.e.}\qquad
p\gg L^3/\ell^3.
\tag{4.3}
\]

For the moving threshold `y=p`, the analogous singleton condition is
\[
\boxed{p\log p\gg L^3.}
\tag{4.4}
\]

So subpower creates a real controlled region for **individual sufficiently large p**.

### A prime set E

For the clean selector, different p give disjoint physical coefficients `m=pr`, hence
\[
\left\|\sum_{p\in E}R_p\right\|_2^2
\ll
\frac{N}{\log\alpha_0}
\sum_{p\in E}\frac1p.
\tag{4.5}
\]
The L2 x L2 target `o(N/L)` requires
\[
\boxed{
\sum_{p\in E}\frac1p
=o\!\left(\frac{\log\alpha_0}{L^3}\right)
=o\!\left(\frac{\ell^3}{L^3}\right).
}
\tag{4.6}
\]

A dyadic shell `P<p<=2P` has reciprocal mass `asymp1/log P`. Since `log P<=ell^3`, no natural dyadic p-shell can satisfy (4.6). Its bound is
\[
N\sqrt{\frac{L}{\log\alpha_0\log P}},
\tag{4.7}
\]
which would need `log alpha0 log P>>L^3`; the left side is at most `ell^6`.

For the canonical moving threshold,
\[
\left\|\sum_{p\in E}R_p\right\|_2^2
\ll
N\sum_{p\in E}\frac1{p\log p}.
\tag{4.8}
\]
Over all p the sum is already of constant order because small p dominate, and the global L2 x L2 bound is `N sqrt L`, a factor `L^{3/2}` above the target.

Therefore the subpower singleton gain is real but **does not aggregate into any natural p-range**.

---

## 5. Prime minor supremum does not repair the L2 loss

Vaughan gives (1.2). On the conventional G151 polylogarithmic split with major denominators `q<=R=L^K`, the minor boundary begins at `q>R`, so the first rational-denominator term is only reduced to
\[
N/L^{K/2-O(1)}.
\]
For every fixed K this remains much larger than `N^{4/5}` asymptotically. Multiplying by a rough-Möbius L2 norm therefore retains a square-root-type power loss.

Even if one grants the smaller **deep-minor** floor `N^{4/5}L^4`, the clean one-p estimate is only
\[
N^{13/10}p^{-1/2}L^4\ell^{-3/2},
\tag{5.1}
\]
and the full clean p-family gives
\[
N^{13/10}L^4
\sqrt{\frac{\log\log\alpha_0}{\log\alpha_0}}.
\tag{5.2}
\]
Both exceed `N/L` by a power of N. Thus `L2 rough x sup minor prime` fails even under an optimistic deep-minor assumption.

---

## 6. Vaughan/Heath--Brown before Cauchy: exactly what becomes easy

Route070's exact algebra is
\[
T
=-\sum_{p,c,d}
\omega_p
\frac{\mu(c)\Lambda(d)}{\log(cd)}
\Xi_{p,N}(cd)\Lambda(N-pcd),
\tag{6.1}
\]
and after Vaughan on the reflected prime the hard equation is
\[
\boxed{ab+pcd=N.}
\tag{6.2}
\]

At the promoted cutoff there is one useful classical removal:

> **Vaughan Type-I pieces whose induced AP modulus is at most a fixed power of `log N` are arbitrary-logarithmically controlled.**

Indeed, fixing such a divisor reduces the long rough Möbius variable to a logarithmic-modulus AP. G131 supplies uniform rough-Möbius Siegel--Walfisz, while (G152.1) at `theta=0` makes its total signed mean arbitrary-log small. All fixed logarithmic Type-I/p/shell losses can be prepaid.

This argument does **not** extend pointwise through power-size moduli or all the way to `alpha0`: additive-character completion only gives an error of order `X/L^A` per modulus, not `X/(qL^A)`, and `alpha0=e^{ell^3}` exceeds every fixed power of L.

Every balanced Type-II block still has (6.2). Since `p=N^{o(1)}`, the remaining product `cd` or the Vaughan product `ab` is still of scale `N^{1-o(1)}`. The subpower factor does not change the binary geometry.

The modern primary inputs checked in this audit do not match (6.2):

- Bettin--Chandee controls reciprocal/Kloosterman phases only after completion/dispersion;
- Assing--Blomer--Li controls divisor/automorphic shifted-convolution structures after Cauchy/Kuznetsov, not this least-prime signed prime quotient;
- Wright's fixed-factor product-AP results do not retain the reflected quotient prime `d` in the needed q-dependent form;
- Lichtman's shifted-prime Möbius theorem is average/almost-all in the shift, not uniform for the one prescribed growing Goldbach target N.

Thus no audited theorem becomes applicable merely because `p=N^{o(1)}`.

---

## 7. Hyperbolic c,d recombination: major cancellation is real, minor double-counting is forbidden

G150 completed during G152 and was read in full. It proves that at the full large hyperbolic endpoint
\[
H_p(X)
=\sum_{\substack{c\le X\\P^-(c)>p}}\frac{\mu(c)}c
=O_A(L^{-A})
\]
uniformly for `p<=alpha0`, and consequently the complete **peeled rough-Möbius major main** is arbitrary-logarithmically small. The endpoint must satisfy `log X asymp L`; the claim is false for arbitrary interior/fixed-depth c cutoffs.

G151 then completed and was also read in full. It proves a stronger whole-packet local-main statement:
\[
\boxed{
\mathcal E_\triangle(N;\alpha_0)
=
 r_{\mathfrak m}(N)
+\mathfrak S(N)C_{\mu,\mathfrak m}(N)
+O_A(N/L^A).
}
\tag{7.1}
\]
Therefore the **entire centered local major**, including physical `W_high/-log p`, multiple-small-prime boundaries, and the peeled rough core, is already gone after complete recombination.

This does not create a second minor cancellation. At one fixed original `r`, the quotient-prime peel satisfies the exact reconstruction (G152.6). Hence:

- full c,d recombination before nonlinear operations returns the direct Möbius correlation and Sections 3--5;
- keeping c,d split is legal only if the future theorem preserves the signed c-sum through dispersion;
- Cauchy in `q=pc` before using that sign is still fatal;
- Route080/G148 permits only whole physical-packet transport between `alpha0` and `N^{1/3}`, never c-band/least-prime/Omega transport.

---

## 8. Genuinely controlled ranges and the smallest remaining support

The following pieces are now genuinely controlled at `o(N/L)` or better:

1. **Entire whole-packet local major:** `O_A(N/L^A)` by G151.
2. **Peeled rough-Möbius major at full hyperbolic endpoint:** `O_A(N/L^A)` independently by G150.
3. **Long rough-Möbius Fourier sums:** `O_A(X/L^A)` by (G152.1).
4. **Logarithmic Vaughan Type-I/AP pieces:** arbitrary-log small by G131 + (G152.1).
5. **Certain prime-only c boxes:** already `o(N/L)` by the G144/G145 dimension-two upper sieve.
6. **Isolated/sufficiently sparse large-p correlations:** L2 gives (4.3), more generally the reciprocal-mass criterion (4.6).

What is **not** controlled is any natural aggregate p-band of the remaining minor Type-II packet.

The smallest diagnostic support already occurs at the adverse endpoint `c=1`:
\[
-\sum_{p\le\alpha_0}\omega_p
\sum_d
\frac{\Lambda(d)}{\log d}
\Lambda(N-pd)\,\Xi.
\tag{8.1}
\]
For a fixed odd p, beginning with `p=3`, a macroscopic piece contains
\[
\boxed{
\sum_d\frac{\Lambda(d)\Lambda(N-pd)}{\log d},
}
\tag{8.2}
\]
a pointwise binary two-prime linear correlation at one prescribed N. (`p=2` is parity-degenerate apart from a tiny prime-power boundary.)

This establishes the exact exponent/support diagnosis:

\[
\boxed{
 p=N^0,\quad c=1,\quad d=N^{1+o(1)},\quad N-pd=N^{1+o(1)}
}
\tag{8.3}
\]
already contains the fixed-target simultaneous-prime barrier. Promoting the permitted p-range to `N^{o(1)}` cannot remove a difficulty that survives at fixed `p=3`.

Equation (8.2) is only a diagnostic slice. It may **not** be estimated and deleted independently: G150/G151 show that its major, and potentially the needed minor cancellation, must be allowed to recombine with other c/physical sectors before absolute values.

---

## 9. Weakest remaining theorem after G150/G151 and classical Davenport

G151 makes the logically minimal global target cleaner than the original Route070 formulation. Define
\[
C_{\mu,\mathfrak m}(N)
=
\int_{\mathfrak m}
S_\Lambda(\theta)S_\mu(\theta)e(-N\theta)\,d\theta.
\]
After every audited major contribution has been removed, the strong sufficient missing theorem is simply
\[
\boxed{
 r_{\mathfrak m}(N)
+\mathfrak S(N)C_{\mu,\mathfrak m}(N)
=o(N/L)
}
\tag{9.1}
\]
uniformly for every sufficiently large even N. G151 also records the weaker one-sided Route006 lower-bound version; that is logically sufficient for positivity and is weaker than (9.1).

The two pieces in (9.1) must stay **coupled**. Proving the Möbius minor alone small by absolute values is stronger than necessary and Section 3 shows why the obvious Davenport route fails. Proving `r_minor` alone small is essentially the ordinary binary Goldbach minor problem.

For a theorem-facing Route070 attack, a sufficient pre-Cauchy interface is still the special signed family
\[
\sum_{q\sim Q}\lambda_t(q)E_q^{II}(N;D,t),
\qquad
\lambda_t(q)
=-\omega_{P^-(q)}\mu(q)
\left(\frac q{P^-(q)}\right)^{-t}
\mathbf 1_{P^-(q)\le\alpha_0},
\tag{9.2}
\]
with the explicit major removed, logarithmic Type-I blocks removed, `t=0` retained, prime quotient d retained, and all rough/squarefree/gcd/moving-endpoint selectors retained. A convenient sufficient estimate is
\[
\sum_{q\sim Q}\lambda_t(q)E_q^{II}(N;D,t)
=o(N/L)
\tag{9.3}
\]
after the required blocks are summed.

But after G151, (9.3) is **not the logically weakest global theorem**. It is only a possible proof interface and must be organized together with the physical minor so that the full remaining scalar is (9.1). In particular:

- no outer q-Cauchy may square away `mu(c)`;
- no well-factorability hypothesis may be imposed on `lambda_t` (G131 refutes it);
- shallow q-ranges with the large mean (G152.3) must be allowed; only the fixed-target **main-subtracted** correlation is required to cancel;
- no sectorwise Route080 transport is allowed.

---

## 10. Claim classification

| Claim | G152 verdict |
|---|---|
| Complete Möbius uniform exponential sum `<<_A X log^{-A}X` | **literature; strongest general unconditional form located/audited** |
| Squarefree restriction changes Möbius exponential sum | **false; redundant** |
| Long `alpha0`-rough selector preserves arbitrary-log uniform theta | **proved lemma (G152.1)** |
| Moving threshold `P^-(r)>p`, `p<=alpha0`, at `r~N/p` preserves it | **proved by same lemma** |
| Same bound for arbitrary shallow rough endpoint / every peeled q-block | **false** |
| Canonical `lambda_0` has small dyadic mean | **false; G131 gives `~ -Q/log Q` in a natural shallow range** |
| sup-Möbius x L1-prime closes fixed N | **refuted as a method; `N^{1/2-o(1)}` loss** |
| L2 x true polylog-minor prime supremum closes | **refuted; square-root-type power loss remains** |
| L2 x optimistic `N^{4/5}` deep-minor supremum closes | **refuted; `N^{3/10-o(1)}` loss** |
| One sufficiently large individual p is L2-controlled | **yes, if `p log alpha0 >> L^3` (clean) or `p log p >> L^3` (moving)** |
| A natural dyadic p-shell is L2-controlled | **no** |
| Logarithmic Vaughan Type-I pieces | **controlled** |
| Balanced Type-II `ab+pcd=N` before q-Cauchy | **open** |
| Full hyperbolic peeled rough major | **controlled by G150** |
| Entire centered whole-packet local major | **controlled by G151** |
| Full c,d recombination supplies an extra minor cancellation | **false; reconstructs original Möbius sign** |
| Existing BC/ABL/Wright/Lichtman theorem matches fixed-N Route070 packet | **no audited match** |
| Smallest diagnostic support | **`c=1`, fixed odd `p`, two long prime forms** |
| Logically weakest remaining global theorem | **coupled minor-only statement (9.1), or G151's weaker one-sided form** |
| Goldbach conjecture | **open** |

---

## 11. Provenance

Mandatory project sources read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G152.md`;
- Routes 064, 065, 070, 079, 080, 081;
- G126, G131, G132, G144, G145, G146, G148;
- G150 and G151, both of which completed during the G152 run and were read before finalization.

Primary / theorem sources checked:

- Davenport 1937 bibliographic source plus modern exact formulations of the uniform Möbius exponential estimate;
- R. C. Vaughan's 1977 author-hosted prime exponential-sum scan and current exact restatement;
- Bettin--Chandee primary TeX;
- Assing--Blomer--Li primary TeX;
- Wright 2026 primary TeX;
- Jared Duker Lichtman's primary shifted-primes Möbius TeX.

Selected SHA-256 provenance:

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- G152 task: `89DC5ED2DE5AF5542FD76088E507801BE914A97F995755444B205502A09A0259`;
- Route070: `76B254D71C7012782D40CC8ECB8E776BAE93CC77421C4C1999AEB94C40900968`;
- Route081: `ECCE2D970CFC6F5DB453CC717AD392F973CEA602DE624A64BFB5F6DE6CA7BA43`;
- G150 RESULT at read time: `912E975D116AA0BCAFD71A74C4695A21F9A141D9DBA7DA86F90357CC3165B003`;
- G151 RESULT: `3DAD7C354E4C93763E7A47A166184FB0490B2243A0F9EF0C41EE5267F3F680E9`;
- Bettin--Chandee primary: `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`;
- Assing--Blomer--Li primary: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`;
- Wright primary: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`;
- Lichtman primary: `034E3F3A69D4A0F9C15F8746C13992C9AA55AB5EA379680ED892573E778CB526`.

No Lean/lake command was used. No push was performed. All G152-owned writes are under `outputs/G152/`.
