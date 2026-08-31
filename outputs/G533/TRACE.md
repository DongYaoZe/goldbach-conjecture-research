# G533 TRACE — signed fixed-determinant `ab-qr=N` attack

Date: 2026-08-31  
Durable child: `goldbach-g533-260831`  
Logical session: `s_2cec12dd3cc1e0b679fd3c6e`

Scope discipline: only `outputs/G533` was written. No Lean/lake. No push.

## T00 — task and source provenance

Read and used:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G533.md`
- `synthesis/PARENT_ROUTE_224_M1_mesoscopic_conductor_and_determinant_frontier.md`
- `outputs/G514/RESULT.md` and TRACE
- `outputs/G497/RESULT.md`
- Bettin–Chandee primary TeX, especially Corollary `c1`
- Guria, arXiv:2410.10856v2 primary TeX, fetched into the owned source directory
- Ganguly–Guria, arXiv:2508.14793v3 primary TeX, fetched into the owned source directory
- Dhanda–Haynes–Prasala 2026 primary PDF already preserved by G514
- Blomer–Risager–Shparlinski 2025 primary PDF already preserved by G514
- the current complete-Kloosterman interface audit in G497/G423.

SHA-256:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
59b9b326c2fa2cf06b6febc4a12e0e27744b81d0d3d5cbd0a8d0c7b083b3859b  tasks/G533.md
e76bdda1a7d11f1e2c110b8e6d8bf4fc802e8f94698d5e328159619ff57956aa  Route224
3aae7cb86f0c85bcd28249205529c1bdaa50a2babacdade41e0d89230d279bb6  G514 RESULT
e0a220ec043347e408935edefa55fd43631aaabe73078e933ccb3dfedabcc0d1  G497 RESULT
6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e  Bettin--Chandee primary TeX
54d59c81de1b4ae7f6bebf6706e99d61d45cde2b983793ff6cde1c41f42c54ea  Guria 2410.10856v2 primary TeX
f02f3f23a0c21c37866b2243673596ee816210522a7dad3ac816e1f34af08441  Ganguly--Guria 2508.14793v3 primary TeX
a03b8b050cfaadfd79640889a884405982407897a6c263e2ba88d09472cc1dad  Dhanda--Haynes--Prasala 2026 PDF
e128cf0174d2e4576f3d861fc3fb567df63f715dd903aa5bea731b18633fff09  Blomer--Risager--Shparlinski 2025 PDF
```

The downloaded source archives/TeX files are stored under `outputs/G533/sources/`.

## T01 — certified starting scale

G514 reduces the strict M1 nonresonant packet to

\[
\mathfrak D_K(N)
 = H\!\sum_{ab-qr=N}
   \alpha_a\beta_b\mu(q)W(a,b,q,r),
\tag{T01.1}
\]

with

\[
Q=N^{1/2},\qquad
H=Q^{\upsilon},\qquad \frac17<\upsilon<\frac16,
\tag{T01.2}
\]

and, on a fixed-power K-cell,

\[
K=Q^\kappa,\qquad 0<\kappa\le \upsilon.
\tag{T01.3}
\]

The determinant lengths are

\[
a\asymp A:=Q/K,\qquad
b\asymp B:=QK,\qquad
q\asymp Q,\qquad |r|\ll Q.
\tag{T01.4}
\]

The raw critical scale is

\[
Q^2H,
\tag{T01.5}
\]

and any bound

\[
\mathfrak D_K(N)\ll Q^2H K^{-\eta}N^{o(1)}
\tag{T01.6}
\]

with fixed `eta>0` is useful on fixed-power K cells.

All weights below are the exact Route125/G514 weights. `alpha_a` and `beta_b` are divisor-bounded prime-convolution coefficients, not arbitrary dense smooth functions. The sign `mu(q)` remains inside every estimate.

## T02 — first positive result: exact low-quotient count

Split `r=0` and dyadic nonzero blocks `|r|\asymp R`, `1<=R<<Q`.

### T02.1 `r=0`

Then `ab=N`. There are `tau(N)=N^{o(1)}` possible `(a,b)` pairs and `O(Q)` values of q, hence

\[
\mathfrak D_{r=0}(N)\ll HQN^{o(1)}.
\tag{T02.1}
\]

This is power-smaller than `Q^2H/K` since `K<=Q^{1/6+o(1)}`.

### T02.2 nonzero `R` block

Ignore the `b` support for an upper bound. Fix `(a,r)` and put

\[
e=(a,r).
\]

From

\[
ab-qr=N
\]

we necessarily have `e|N`. Write

\[
a=e a_0,\qquad r=e r_0,\qquad (a_0,r_0)=1.
\]

The determinant congruence becomes

\[
q r_0\equiv -N/e\pmod{a_0}.
\tag{T02.2}
\]

Thus q lies in one residue class modulo `a_0`. Since `a\asymp A=Q/K`,

\[
\#\{q\asymp Q:\eqref{T02.2}\}
\ll \frac{Q}{a_0}+1
\ll K e.
\tag{T02.3}
\]

For a fixed divisor `e|N`, the number of possible a's is `O(A/e)` and the number of r's in a dyadic signed block is `O(R/e)`. Therefore

\[
\#\{(a,b,q,r):ab-qr=N,\ |r|\asymp R\}
\ll
\sum_{e|N}\frac A e\frac R e Ke
\ll QR\sum_{e|N}\frac1e
\ll QRN^{o(1)}.
\tag{T02.4}
\]

The value of b is then determined, and imposing its dyadic support only reduces the count. Restoring the divisor-bounded exact coefficients and the physical H prefactor gives

\[
\boxed{
\mathfrak D_R(N)\ll HQRN^{o(1)}.
}
\tag{T02.5}
\]

This is a genuine subcritical estimate whenever `R<Q` with a fixed-power margin.

In particular,

\[
\boxed{
|r|\le Q/K
\quad\Longrightarrow\quad
\mathfrak D_{\le Q/K}(N)
\ll Q^2H K^{-1}N^{o(1)}.
}
\tag{T02.6}
\]

More generally, for every fixed `rho>0`,

\[
|r|\le QK^{-\rho}
\quad\Longrightarrow\quad
\mathfrak D\ll Q^2H K^{-\rho}N^{o(1)}.
\tag{T02.7}
\]

The dyadic summation costs only `N^{o(1)}`.

This is the main unconditional positive result of G533. It uses no conjectural Möbius cancellation and does not destroy any sign.

At the hostile `K=Q^{1/6}` edge, the clean `rho=1` deletion leaves only

\[
|r|>Q^{5/6}.
\tag{T02.8}
\]

## T03 — exact affine form of the surviving high-quotient packet

Consider first the primitive gcd block `(a,r)=1`. For each `(a,r)`, (T02.2) gives a unique class `q_0 mod a`. Hence

\[
q=q_0+ja,
\qquad
b=\frac{N+qr}{a}=b_0+jr.
\tag{T03.1}
\]

Because `q\asymp Q` and `a\asymp Q/K`, the admissible j-interval has length

\[
J\asymp Q/a\asymp K.
\tag{T03.2}
\]

Thus the unsolved `R\asymp Q` block contains literal length-K affine correlations

\[
\sum_{j\in J(a,r)}
\mu(q_0+ja)\,\beta_{b_0+jr}.
\tag{T03.3}
\]

For `(a,r)=e>1`, with `e|N`, the same formula holds with step sizes `a/e` and `r/e`, and length `O(Ke)`. The `e=1` family is already a complete hard witness, so no saving is credited merely from the larger-gcd descendants.

A random-scale mean-square estimate

\[
\sum_{a\asymp A}\sum_{r\asymp R}
\left|
\sum_{j\in J(a,r)}
\mu(q_0+ja)\beta_{b_0+jr}
\right|^2
\ll ARK\,N^{o(1)}
\tag{T03.4}
\]

would, after one legal Cauchy in the outer `(a,r)` family and the L2 bound on `alpha_a`, imply

\[
\mathfrak D_R(N)\ll HQRK^{-1/2}N^{o(1)},
\tag{T03.5}
\]

and hence a `K^{-1/2}` gain at `R\asymp Q`.

Expanding the square in (T03.4), the off-diagonal j-difference `h=j_1-j_2` satisfies

\[
q_1-q_2=ha,
\qquad b_1-b_2=hr,
\]

and therefore

\[
\boxed{
q_1b_2-q_2b_1=Nh.
}
\tag{T03.6}
\]

So q/r dispersion does not remove determinant geometry: it produces a family of nearby fixed determinants `Nh`, `|h|<=K`, with both Möbius signs retained. Standard positive large-sieve bounds return the critical scale; a true saving requires cancellation in this signed off-diagonal family.

## T04 — a new exact pre-compression coordinate

G514 compressed

\[
a=\ell t_2,\qquad b=pt_1.
\]

For theorem matching it is better to reverse that compression and regroup instead as

\[
u:=t_2pt_1.
\]

The M1 identities give

\[
\ell\asymp L:=Q/H,
\qquad
t_2\asymp H/K,
\qquad
pt_1\asymp QK,
\]

hence

\[
\boxed{u\asymp U:=QH.}
\tag{T04.1}
\]

The determinant becomes exactly

\[
\boxed{
\ell u-qr=N.
}
\tag{T04.2}
\]

After the standard smooth tensor/Mellin separation already certified in Route125/G454/G514:

- the `ell` coefficient is smooth with scale `L=Q/H`;
- the `r` localizer is smooth on the dyadic R-block;
- q carries the exact `mu(q)` coefficient;
- u carries the exact three-prime convolution

  \[
  \gamma_u
  =\sum_{t_2pt_1=u}
     (\text{exact M1 prime/convolution weights}),
  \tag{T04.3}
  \]

  with

  \[
  |\gamma_u|\ll \tau_3(u)\log^{O(1)}N,
  \qquad
  \|\gamma\|_2\ll (QH)^{1/2}N^{o(1)}.
  \tag{T04.4}
  \]

The decisive structural observation is:

> **K has disappeared from all four macroscopic determinant lengths.** It survives only in the internal factorization of `gamma_u`, because `t_2~H/K` while `pt_1~QK`.

Therefore any theorem which treats `gamma_u` as a completely arbitrary L2 sequence is structurally incapable of seeing the desired K-gain except through an accidental stronger Q/H power saving.

## T05 — Bettin–Chandee Corollary `c1`: literal legal map and exact failure

Bettin–Chandee Corollary `c1` treats

\[
m_1n_2-m_2n_1=\Delta
\]

with smooth `f(m_1),g(m_2)` and arbitrary coefficient sequences on `n_1,n_2`, and gives error

\[
(\eta\mathcal R)^{3/2}
\|\alpha\|\|\beta\|
(N_1N_2)^{7/20}(N_1+N_2)^{1/4+\varepsilon}
(M_1M_2)^\varepsilon,
\tag{T05.1}
\]

where

\[
\mathcal R=
\frac{M_1N_2}{M_2N_1}
+
\frac{M_2N_1}{M_1N_2}.
\tag{T05.2}
\]

Unlike the compressed `(a,b,q,r)` form, (T04.2) gives a **literal source-legal map**:

\[
M_1=L=Q/H,\qquad M_2=R,\qquad
N_1=Q,\qquad N_2=U=QH,
\tag{T05.3}
\]

with

\[
\alpha_{n_1}=\mu(q),\qquad
\beta_{n_2}=\gamma_u,\qquad
\Delta=N.
\tag{T05.4}
\]

Smooth tensor separation only costs `N^{o(1)}`. If the inherited reciprocal packet carries `(q,u)=1`, insert its exact Möbius gcd projector. Any common divisor `e|(q,u)` also divides `N` by (T04.2); after `q=e q'`, `u=e u'`, the BC error gains `e^{-39/20+o(1)}`. Thus fixed-target gcd descendants are summable and do not change the power calculation.

Now

\[
\|\mu\|_2\ll Q^{1/2},
\qquad
\|\gamma\|_2\ll (QH)^{1/2}N^{o(1)},
\]

and

\[
\mathcal R
=rac{(Q/H)(QH)}{RQ}
 +\frac{RQ}{(Q/H)(QH)}
=rac QR+\frac RQ.
\tag{T05.5}
\]

Therefore the BC error for the determinant sum before the outer physical H factor is

\[
\boxed{
E_{BC}(R)
\ll
\left(\frac QR+\frac RQ\right)^{3/2}
Q^{39/20}H^{11/10}N^{o(1)}.
}
\tag{T05.6}
\]

After restoring H and dividing by the critical target `Q^2H`, the ratio is

\[
\boxed{
\frac{H E_{BC}(R)}{Q^2H}
\ll
\left(\frac QR+\frac RQ\right)^{3/2}
Q^{-1/20}H^{11/10}N^{o(1)}.
}
\tag{T05.7}
\]

The ratio factor in R is minimized at `R\asymp Q`. Put `H=Q^\upsilon`. Then the **best possible BC exponent excess** is

\[
\Delta_{BC}(\upsilon)
=-\frac1{20}+\frac{11}{10}\upsilon
=\frac{22\upsilon-1}{20}.
\tag{T05.8}
\]

On the strict M1 interval,

\[
\boxed{
\frac3{28}<\Delta_{BC}(\upsilon)<\frac2{15}.
}
\tag{T05.9}
\]

The endpoint values are exact:

\[
\Delta_{BC}(1/7)=3/28,
\qquad
\Delta_{BC}(1/6)=2/15.
\tag{T05.10}
\]

Thus the published BC determinant corollary misses the raw critical scale by a **fixed positive power everywhere in strict M1**, even on the most favorable `R\asymp Q` block. For smaller R, the aspect factor `(Q/R)^{3/2}` makes it worse.

This conclusion does not require estimating BC's principal term: even if the principal/zero term were cancelled perfectly by the retained Möbius structure, the stated error alone is too large. Accordingly no principal term is discarded in G533.

A useful diagnostic is that K does not occur in (T05.7): BC has treated the factorized `gamma_u` as an arbitrary sequence and has therefore lost the only remaining K-geometry.

For scale only (not as a legal theorem transplant), even granting an additional hypothetical `Q^{-1/12}` factor to (T05.7) would leave excess `1/42` at `upsilon=1/7`. Hence modest improvements of the current complete-Kloosterman exponent cannot repair this literal BC architecture.

## T06 — Guria determinant-prime theorem: right surface, insufficient coefficient slots

Guria, arXiv:2410.10856v2, Theorem `mainthm` studies

\[
ad-pb=r
\]

in an isotropic box, with one arbitrary sequence `alpha(a)=O(a^eps)`, one prime entry p, and the other two entries unweighted/smooth. The printed error is

\[
O\left(X^{7/4+\varepsilon}
 + |r|^{1/5}X^{31/20+\varepsilon}\right).
\tag{T06.1}
\]

The proof uses Poisson in a dense variable and an averaged prime Kloosterman-fraction theorem.

This is structurally close but not a legal G533 input. In (T04.2) there are simultaneously:

1. `mu(q)`;
2. the exact three-prime coefficient `gamma_u`;
3. smooth `ell,r`.

One may place `mu(q)` in Guria's arbitrary slot and one physical prime in the prime slot, but then the remaining two-prime/dual product becomes a restricted coefficient in a variable which Guria requires to be dense. Alternatively one may use the arbitrary slot for a prime-convolution coefficient, but then the squarefree Möbius q-family is not allowed. Fixing the leftover prime factors and restoring them outside the theorem loses a polynomial family and is not credited.

The two-prime specialization of Guria's theorem likewise does not accept the additional independent Möbius/prime-convolution coefficient. Hence **no source-legal K-range follows**.

## T07 — Ganguly–Guria smooth determinant theorem

The current smooth determinant theorem in arXiv:2508.14793v3 gives, for four smooth isotropic entry weights,

\[
S_V(X,r)=\mathcal M_V(X,r)+O_\varepsilon(|r|^\theta X^{1+\varepsilon}),
\tag{T07.1}
\]

with `theta<=7/64` currently admissible. Its proof uses Poisson and Kuznetsov; the source explicitly separates zero frequency/main from nonzero spectral states.

The exponent would be extremely strong if arbitrary arithmetic coefficients could be inserted. They cannot: the theorem has no slots for `mu(q)` and `gamma_u`, and no anisotropic weighted version with those coefficient sequences is stated. Cauchying those coefficients first is exactly the sign/energy loss G514/G497 forbids.

Thus this theorem is evidence that the **unweighted** determinant surface mixes spectrally, not a theorem for the signed M1 component.

## T08 — Dhanda–Haynes–Prasala and square-root determinant counting

Dhanda–Haynes–Prasala Theorem 1 is unweighted and isotropic:

\[
S_{2,\|\cdot\|_\infty}(n,X)
=
\frac{96\sigma_{-1}(n)}{\pi^2}X^2
+O_\varepsilon(\sigma_0(n)X\log X+nX^\varepsilon).
\]

It is significant only above the square-root threshold. Their Theorem 2 proves a different arithmetic main term at `X=n^{1/2}` for prime and prime-square determinants.

This is a hostile guardrail for G533: at the exact determinant-N square-root geometry, generic unweighted mixing is already arithmetically non-uniform. The theorem has neither the anisotropic `Q/K x QK` support nor the prime-convolution / Möbius weights, so it cannot produce a K gain.

## T09 — delta/Kuznetsov, complete Kloosterman and reciprocity audit

### Delta/Kuznetsov

Applying a delta symbol or Poisson/Kuznetsov to (T04.2) while keeping the two arithmetic slots intact naturally produces bilinear complete-Kloosterman states in q and u. This is precisely the regime in which one would hope to use modern bilinear Kloosterman theorems.

However, the published theorems audited in G497/G423 either:

- require fixed-modulus interval arrays after completion, while the exact determinant transform produces modulus-dependent/full-frequency arrays; or
- average complete Kloosterman sums with scalar smooth modulus weights, not the exact signed/factorized coefficient package.

Fourier completing `mu(q)` into a full array and then Cauchying/Parseval returns the critical energy, as already proved in G497. G533 therefore does **not** perform that completion and then call the loss a theorem.

### Blomer–Risager–Shparlinski

Their Theorem 1.1 controls

\[
\sum_{m\sim M}\sum_{n\sim N}
\left|\sum_{c\le X}S(m,n;c)\right|
\]

by

\[
\big(MNX+(MN)^{2/3}X^{7/6}\big)(MNX)^{o(1)}.
\]

It is a strong varying-modulus complete-Kloosterman estimate. The G533 physical q-variable, however, is an entry carrying `mu(q)`, not the scalar Kloosterman modulus of that theorem. Converting it into such a modulus introduces the full Möbius Fourier array. No literal substitution preserves both `mu(q)` and `gamma_u`.

### Reciprocity / direct Möbius

The prime-q subfamily has `mu(q)=-1`, so a mechanism based only on random variation of the outer Möbius sign cannot explain the whole determinant saving. In the affine coordinate (T03.1), the Möbius sequence is sampled on only `K<=Q^{1/6+o(1)}` consecutive points of a progression of modulus `a~Q/K`; no standard pointwise Möbius-in-short-AP theorem gives the required fixed-power cancellation in this range. Additive reciprocity returns the primitive Gauss/reciprocal architecture already shown by G514 to be an exact reassembly at critical scale.

## T10 — zero/principal components

G533 makes no illegal zero-main deletion.

- `r=0` is bounded separately by the exact divisor ledger (T02.1).
- In BC Corollary c1, the displayed principal integral term is retained. The negative BC conclusion uses only that its **error alone** is already too large.
- Guria and Ganguly–Guria explicitly obtain their main terms from zero Poisson frequency; those mains are not imported into the signed packet.
- The DHP square-root result is specifically a warning that determinant main terms at the critical scale can be arithmetic and non-generic.

Thus every positive result in G533 is either an absolute count with no missing main term or a theorem-interface no-go independent of the treatment of the principal component.

## T11 — exact surviving region and K-information

The clean unconditional deletion (rho=1) leaves

\[
\boxed{
Q/K<|r|\ll Q.
}
\tag{T11.1}
\]

The top dyadic block `R\asymp Q` is an explicit survivor for every fixed-power K cell.

There are two exactly equivalent useful views of this survivor:

1. **compressed affine view**
   \[
   q=q_0+ja,\qquad b=b_0+jr,\qquad |J|\asymp K;
   \]
   the desired saving is square-root-like mixing across a length-K affine packet;

2. **pre-compression BC view**
   \[
   \ell u-qr=N,
   \qquad \ell\sim Q/H,\quad u\sim QH;
   \]
   all macroscopic K-dependence has vanished, and K survives only in the internal factorization
   \[
   u=t_2(pt_1),\qquad t_2\sim H/K,\quad pt_1\sim QK.
   \]

This explains why arbitrary-coefficient determinant theorems miss the target even when their kernel is exact: **the theorem has to exploit the factorization of the u-coefficient, not merely its L2 norm.**

## T12 — weakest useful successor statements

Two equivalent sufficient theorem interfaces are now sharp.

### A. factorization-sensitive determinant theorem

For `R` in the surviving high-quotient range, prove

\[
H\sum_{\ell u-qr=N}
 f(\ell)g(r)\mu(q)\gamma_u^{(K)}
\ll
Q^2H K^{-\eta}N^{o(1)},
\tag{T12.1}
\]

where

\[
\ell\sim Q/H,\quad u\sim QH,\quad q\sim Q,\quad r\sim R,
\]

and `gamma_u^(K)` is the **actual** three-prime convolution with one factor of length `H/K` and complementary product length `QK`. Treating `gamma` as arbitrary is insufficient by T05.

### B. affine mean-square theorem

On the primitive gcd block, prove (T03.4):

\[
\sum_{a\sim Q/K}\sum_{r\sim R}
\left|\sum_{j\in J(a,r)}
\mu(q_0+ja)\beta(b_0+jr)\right|^2
\ll
\frac{Q}{K}R\,K\,N^{o(1)}.
\tag{T12.2}
\]

This directly gives a `K^{-1/2}` determinant gain. A weaker `K^{1-2\eta}` right-hand side would give `K^{-\eta}` and still suffice.

Any proof must control the off-diagonal fixed determinants `q_1b_2-q_2b_1=Nh` for `1<=|h|<=K`, not throw away the two Möbius signs by a preliminary positive moment.

## T13 — final verdict

**PARTIAL POSITIVE REDUCTION / NO M1 CLOSURE.**

G533 proves a new unconditional quotient deletion:

\[
\boxed{|r|\le Q/K\ \text{is }K^{-1}\text{-subcritical}.}
\]

It also finds the first literal source-legal use of Bettin–Chandee's fixed-determinant Corollary c1 on the G514 packet, by undoing the `a=ell t2` compression and regrouping the three physical primes into `u=t2 p t1`. That theorem, however, misses criticality by `Q^{3/28+o(1)}` even at the lower strict M1 boundary and by `Q^{2/15+o(1)}` at the upper boundary. No K-range is gained because BC sees `gamma_u` only as an arbitrary coefficient and K is hidden entirely inside its factorization.

The genuinely live M1 determinant core is therefore

\[
\boxed{
Q/K<|r|\ll Q,
}
\]

or equivalently the length-K affine signed correlation (T03.3). No audited current theorem closes this tail.

M1 remains open. Binary Goldbach remains OPEN.

## T14 — freeze, hash, and durable completion

`RESULT.md` was frozen read-only after the final text/integrity audit.

SHA-256:

`e6f8c0c2ac49a9360ae519d1eb8dca4a7ee4589abb7d59a432299657d832a1c3`

`RESULT.sha256` contains the same digest. The hash was recomputed after the read-only attribute was set and matched exactly.

LWS durable completion succeeded for `goldbach-g533-260831` with completion reference

`sha256:e6f8c0c2ac49a9360ae519d1eb8dca4a7ee4589abb7d59a432299657d832a1c3`.

Reported durable state: `completed`; legacy state: `COMPLETED`.
