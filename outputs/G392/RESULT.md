# G392 RESULT — direct FS squarepart extension survives full v-family restoration

Date: 2026-08-30
Durable child: `goldbach-g392-260830`
Status: **POSITIVE blind hostile duplicate; literature-dependent component theorem. Goldbach OPEN.**

## Verdict

Yes. The certified Route153 direct Fouvry–Shparlinski Lemma-2.4 signed-residual mechanism survives the exact cube-free decomposition

\[
m=u v^2,
\qquad u,v\text{ squarefree},\qquad (u,v)=1,
\]

including restoration of the **entire** squarepart family `v`.

Since

\[
\kappa=\mu*\mu,
\qquad
\kappa(p)=-2,
\qquad
\kappa(p^2)=1,
\]

one has exactly

\[
\boxed{\kappa(m)=\kappa(u).}
\]

On a prime-peel cell `u=pr`, write

\[
Q=A=N^{1/2},\qquad
V=N^\nu,
\qquad P=N^\tau,
\qquad R=N^{\rho},
\qquad
\rho=\beta-2\nu-\tau.
\]

After applying Fouvry–Shparlinski Lemma 2.4 for each fixed `v` and then restoring all `v\asymp V`, the four physical `N`-exponents are

\[
\boxed{E_{3,1}=\frac58+\frac34\beta-\frac12\nu-\frac14\tau,}
\]

\[
\boxed{E_{3,2}=\frac12+\frac34\beta-\frac12\nu+\frac14\tau,}
\]

\[
\boxed{E_{2,1}=\frac58+\frac12\beta+\frac14\tau,}
\]

\[
\boxed{E_{2,2}=\frac12+\beta-\nu-\frac14\tau.}
\]

Relative to the squarefree Route153 face `nu=0`, the changes are

\[
\boxed{(-\nu/2,-\nu/2,0,-\nu).}
\]

Thus **squareparts never worsen the direct-FS root ledger** after paying the full `v` family: three terms improve and one is exactly neutral.

The exact primitive two-variable squarepart component is power-saving whenever either

\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,3\beta-2\nu-\frac32\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,2-3\beta+2\nu\right)
}
\tag{1}
\]

or

\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,4\beta-4\nu-2\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,\frac32-2\beta\right).
}
\tag{2}
\]

All boundaries are strict fixed-margin boundaries.

Projecting over `tau`, the exact direct-FS squarepart region is

\[
\boxed{
\frac12<\beta<\frac34,
\qquad
0\le\nu<\frac\beta2,
\qquad
\nu>\frac32\beta-\frac78.
}
\tag{3}
\]

For `beta<7/12`, `nu=0` is allowed and (3) recovers Route153. At `beta=7/12`, any fixed positive squarepart satisfying (3) reopens a direct-FS cell. For `7/12<beta<3/4`, squareparts genuinely extend the theorem beyond the squarefree ceiling.

For larger squareparts, direct FS is unnecessary: the tagged family is trivially power-saving when

\[
\boxed{\nu>\beta-\frac12,}
\tag{4}
\]

because its total q×v×u size is

\[
N^{1/2+\beta-\nu+o(1)}.
\]

At the exact endpoint `u=1`, so `nu=beta/2` and `m=v^2`, there is no prime peel; direct counting gives

\[
\boxed{N^{1/2+\beta/2+o(1)},}
\tag{5}
\]

which is power-saving for every fixed `beta<1`.

Finally, combining the fixed-v extension with the G383 numerator-descent mechanism shows that **nonprimitive phase descent does not shrink (1)–(3)**. This statement remains restricted to the Route153-style `(q,m)=1` modulus layer; original modulus overlap `(q,m)>1`, selector/recombination, and whole-anatomy promotion remain separate.

---

## 1. Primary Fouvry–Shparlinski interface

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

G392 independently inspected printed pp.294–296 before reading G384.

Lemma 2.3 gives

\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
\tag{6}
\]

Lemma 2.4 treats

\[
\mathfrak S(a,q,\gamma,L,M,(M_\ell))
=
\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{m\le M_\ell\\(m,q)=1}}
\gamma_m e_q(a\overline{\ell m})
\right|,
\]

with `(a,q)=1`, arbitrary complex inner coefficients, arbitrary `1<=M_ell<=M`, and literal source conditions

\[
L,M\le q.
\]

The third Lemma-2.4 branch plus Lemma 2.3/Hölder gives the printed Corollary 2.6 orientation

\[
\boxed{Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4},}
\tag{7}
\]

while the second branch gives by the identical Hölder step

\[
\boxed{Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.}
\tag{8}
\]

The authors explicitly note after Corollary 2.6 that the full Lemma 2.4 produces further estimates.

---

## 2. Exact cube-free and v-coprimality interface

On `kappa` support, the decomposition `m=u v^2` is unique. Put `u=pr`, with `p` the peeled prime and `r` the signed residual. Then

\[
(pr,v)=1,
\qquad
(p,r)=1.
\]

In the primitive Route153 modulus layer `(q,m)=1`, fixed `v` is a unit modulo q and

\[
e_q(K\overline{prv^2})
=e_q(K\overline{v^2}\,\overline p\,\overline r).
\]

Multiplication of the phase numerator by `\overline{v^2}` preserves primitivity.

For each fixed `v`, the legal inner sequence is

\[
\boxed{
\gamma_r
=\mu^2(r)\kappa(r)
1_{(r,v)=1}1_{r\sim R}
\times(\text{Route153 bounded-variation smooth mode}).
}
\tag{9}
\]

The restriction `(r,v)=1` is independent of the outer variable and modulus and is therefore legal inside the arbitrary FS inner coefficient. The outer condition `(p,v)=1` is only a restriction of the nonnegative outer sum after the inner absolute value and can be dropped by enlargement.

The exact Route153 bounded-variation/Abel reduction remains uniform in fixed `v`: on a dyadic cell `m=prv^2`, the normalized derivative satisfies

\[
R\partial_r\asymp m\partial_m,
\]

so no positive power of V enters the variation norm.

---

## 3. Full v-family exponent ledger

For fixed `v`, set `L=P`, `M_FS=R` in (7)–(8). This gives

\[
Q^{5/4}P^{1/2}R^{3/4}+QPR^{3/4}
\]

and

\[
Q^{5/4}P^{3/4}R^{1/2}+QP^{3/4}R.
\]

Restoring all squarefree `v\asymp V` costs `V=N^{\nu+o(1)}`. Since

\[
R=N^{\beta-2\nu-\tau},
\]

substitution yields the four exponents displayed in the Verdict.

The corresponding raw FS windows are

\[
\boxed{
3\beta-2\nu-\frac32<\tau<2-3\beta+2\nu
}
\tag{10}
\]

and

\[
\boxed{
4\beta-4\nu-2<\tau<\frac32-2\beta.
}
\tag{11}
\]

The source lengths and positive prime/residual lengths are

\[
\tau<\frac12,
\qquad
\beta-2\nu-\tau<\frac12,
\qquad
0<\tau<\beta-2\nu,
\]

which give exactly (1)–(2).

---

## 4. Projection over tau

Put

\[
x=\beta-2\nu>0.
\]

The common physical/source interval is

\[
\max(0,x-1/2)<\tau<\min(x,1/2).
\tag{12}
\]

The first FS branch becomes

\[
2\beta+x-3/2<\tau<2-2\beta-x.
\tag{13}
\]

For any two-variable cell, its lower endpoint must be below the physical upper `tau<x`, forcing

\[
\beta<3/4.
\]

The raw FS window has positive width precisely when

\[
x<7/4-2\beta.
\]

For `1/2<beta<3/4`, these conditions are also sufficient for an intersection with (12). Translating `x=beta-2nu` gives (3):

\[
0\le\nu<\beta/2,
\qquad
\nu>3\beta/2-7/8.
\]

Thus the squarefree `7/12` ceiling is not a squarepart ceiling. The direct two-variable mechanism survives up to, but not including, `beta=3/4`.

---

## 5. The p|r correction

The inner coefficient cannot depend on the outer prime, so `(p,r)=1` is temporarily removed and its artificial diagonal is estimated separately.

For fixed v,

\[
\sum_{p\sim P}\#\{r\sim R:p\mid r\}
\ll R N^{o(1)}.
\]

After restoring q and v, and after the Poisson frequency/prefactor cancellation, the diagonal is

\[
\boxed{N^{1/2+\beta-\nu-\tau+o(1)}.}
\tag{14}
\]

This is automatically power-saving on either legal FS branch. If

\[
D=\beta-\nu-1/2\le0,
\]

physical `tau>0` suffices. If `D>0`, the branch-3 lower endpoint exceeds D, while the branch-2 lower endpoint equals `4D>D`.

Hence `p|r` imposes no additional projected restriction.

---

## 6. Poisson normalization

At `A=N^{1/2}` Route125 Poisson contributes

\[
N/(AM)=N^{1/2-\beta}
\]

and the material nonzero-frequency family has length

\[
H\asymp AM/N=N^{\beta-1/2}.
\]

These cancel at power scale. Here `M=N^beta` is the **total** `prv^2` scale, so factorizing off `v^2` does not alter H. Therefore the only new power from squarepart restoration is the explicit single factor `V=N^nu` already included in the four exponents. There is no hidden second V from frequencies.

---

## 7. Large-squarepart trivial collar and u=1

Let `U=PR=N^{beta-2nu}`. Ignoring all oscillation, the complete tagged primitive family has

\[
\#q\cdot\#v\cdot\#u
\ll N^{1/2+\nu+\beta-2\nu+o(1)}
=N^{1/2+\beta-\nu+o(1)}.
\]

This proves the trivial collar (4).

At `u=1`, `m=v^2` and `kappa(m)=1`; there is no peeled prime or signed residual. The family is only q×v, giving (5). Lemma 2.4 should not be forced onto this degenerate endpoint.

---

## 8. Interaction with Route153

Route153 is exactly the `nu=0` face of the squarepart theorem. For fixed v, the arithmetic residual sequence remains one legal inner sequence; the v-family is outside the q-average. Therefore the squarepart extension uses the already-certified Route153 theorem-facing weight mechanism without weakening it.

The correct parent interpretation is:

> **Route153 is the worst squarepart power face, not a special lucky layer.**

At fixed `(beta,tau)`, introducing a squarepart is neutral-or-favorable in every one of the four direct-FS powers.

This statement is still about tagged peeled-prime components. It does not itself provide a selector that turns tagwise coverage into whole squarefree/cube-free anatomy deletion.

---

## 9. Interaction with nonprimitive numerator descent

G383 proves that for the direct FS class one may split

\[
d=(Nj,q),\qquad q'=q/d
\]

into good descent divisors, where `P,R<=q'` and FS applies, and bad divisors, which are bounded trivially.

The same mechanism survives fixed v. Since `(v,q)=1`, also `(v,dq')=1`; multiplying by `\overline{v^2}` does not change the phase gcd. For fixed `(v,d)` the inner coefficient becomes

\[
\kappa(r)1_{(r,v)=1}1_{(r,d)=1},
\]

and remains legal. Good divisor sums retain the G383 `d^{-5/4}` or `d^{-1}` decay; V is restored outside afterward.

For the bad descent sector, G383's fixed-v trivial bound becomes

\[
U\max(P,R)N^{o(1)}.
\]

Restoring V gives

\[
\boxed{
T_{\rm bad,sq}
\ll VU\max(P,R)N^{o(1)}
=N^{\beta-\nu+\max(\tau,\rho)+o(1)}.
}
\tag{15}
\]

It is power-saving exactly when

\[
2\beta-3\nu-1<\tau<1-\beta+\nu.
\tag{16}
\]

Every legal cell in (1) or (2) lies strictly inside (16). Hence arbitrary **numerator** descent does not shrink the squarepart direct-FS region.

This combined statement does not cover original modulus overlap `(q,m)>1`; that remains the separate Route139 gcd anatomy.

---

## 10. Blind duplicate comparison

G392 wrote its full provisional derivation and verdict to `TRACE.md` before reading G384, as required.

Frozen G384 RESULT SHA-256:

`e780165e144816487b3c1d0fe9e62a16823f74ae57de2093f0a533b368026e3a`.

Post-blind comparison found exact agreement on:

- `kappa(m)=kappa(u)`;
- all four v-restored exponents;
- neutral/favorable squarepart shifts;
- the two exact FS windows and source-length intersections;
- the projected region (3);
- the trivial large-squarepart collar;
- the `u=1` endpoint.

No blind formula changed after comparison. G392 additionally records explicitly that the `p|r` correction is automatic and that the G383 good/bad numerator-descent mechanism remains power-saving after full V restoration.

---

## 11. Reproducibility and classification

`outputs/G392/checker.py` verifies with exact rational arithmetic and finite arithmetic guardrails:

- the cube-free `u v^2` decomposition and `kappa(m)=kappa(u)`;
- primitivity invariance under multiplication by `overline(v^2)`;
- all four direct-FS exponents and window equivalences;
- the exact `(beta,nu)` projection on a rational grid;
- automatic power saving of the `p|r` diagonal;
- the large-squarepart and `u=1` trivial bounds;
- the squarepart G383 bad-descent bound.

Final pre-freeze checker SHA-256:

`ab5fe2ca025837c8047411d7fe25cc67fe426c8b79b1c3d2fde9c36756dbb31c`.

Classification:

- FS Lemmas 2.3–2.4: **literature, primary checked**;
- four v-restored exponent formulas and projection (1)–(3): **proved from the cited FS inequalities plus Route153 theorem-facing reduction**;
- `p|r`, trivial squarepart collar, and `u=1`: **proved component estimates**;
- squarepart + G383 numerator descent no-shrink statement: **proved descent attachment within the Route153 `(q,m)=1` class**;
- whole cube-free anatomy / selector recombination / full H5 / Goldbach: **OPEN**.

**Goldbach remains OPEN.**
