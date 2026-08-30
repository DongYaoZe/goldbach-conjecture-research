# G420 — H4 populated large-E Möbius progression theorem search

Date: 2026-08-30
Status: **candidate_breakthrough / internally proved from hostile-certified Route171 plus a published Möbius-BV input; independent hostile duplication required before parent promotion. Goldbach OPEN.**

## Verdict

G420 finds a legal extension that deletes the **entire populated reduced-modulus sector**

\[
\boxed{1\le E\le X=\frac{V}{HJ}},
\]

and therefore in particular deletes the assigned previously-live large-`E` region

\[
\boxed{(\log V)^K<E\le X.}
\]

The mechanism is not a stronger short-progression theorem. It is a change of which Möbius sign is left for the theorem.

Route171/G398 normalizes every H4 pivotal block to

\[
\boxed{E k+A_0 n s u=N_2},
\tag{420.1}
\]

with short free variable

\[
X\asymp \frac{V}{rs}
\]

(the G420 packet writes the product `rs` as `HJ`). Previous collar work froze `n` and used cancellation in `u`, whose length is at most

\[
V\le R=\exp((\log\log(3N))^3).
\]
That makes an averaged error of size `(log X)^(-A)` useless for obtaining arbitrary powers of `(log N)^(-1)`.

G420 instead freezes `u` and retains the outer sign `mu(n)`. Equation (420.1) gives the **symmetric reduced progression**

\[
\boxed{
n\equiv N_2(A_0su)^{-1}\pmod E.
}
\tag{420.2}
\]

A common ambient endpoint for its allowed interval can be taken at scale

\[
\boxed{Y\asymp\frac{N}{gAV}},
\tag{420.3}
\]

where `A=p^e h` and `q=Av`. The actual interval may be shorter, but maximal-in-endpoint Möbius-BV controls it as a difference of prefixes. After a power-negligible large target-gcd tail is removed, this ambient `Y=N^{1-o(1)}`. Since populated states satisfy

\[
E\le X\le V\le R=N^{o(1)},
\]

the **whole E-family** lies far inside the square-root modulus range for the long `n` variable. The all-residue maximal Möbius Bombieri--Vinogradov theorem can therefore be summed directly over `E`, with error measured in `log Y~log N`, not `log X`.

After the exact finite-prime coprimality expansion, Abel summation, and the hostile-certified pivotal/gcd ledgers are restored, the populated contribution satisfies, for every fixed `S>0`,

\[
\boxed{
\mathcal T_{\partial}^{\rm pop}(N)
\ll_S N(\log N)^{-S}.
}
\tag{420.4}
\]

This is pointwise for every sufficiently large fixed adversarial even `N`; no target average is introduced.

The result does **not** solve the sparse/compressed `E>X` sector or the exact signed `e=1` complete packet. Goldbach remains open.

---

## 1. Certified starting point and exact normalization

G420 uses hostile-certified Route171. In the pivotal representation write

\[
q=p^e v h,
\qquad A=p^e h,
\qquad g=(d,m),
\qquad d=gD,
\qquad m=gn.
\tag{420.5}
\]

Nonzero Möbius coefficients imply that `g,D,n` are squarefree and pairwise coprime and

\[
\mu(d)\mu(m)=\mu(D)\mu(n).
\tag{420.6}
\]

The additive equation is

\[
Dk+Anv=N/g.
\tag{420.7}
\]

Put

\[
c=(D,A),\qquad D=cD_0,\qquad A=cA_0,
\]

then

\[
r=(D_0,N/(gc)),\qquad D_0=rE,\qquad N_2=N/(gcr),\qquad v=rw.
\]

Finally let

\[
a=(g,A_0),\qquad g=aG_0,\qquad s=(G_0,w),\qquad w=su,\qquad G=G_0/s.
\]

Route171 certifies the exact identities

\[
\boxed{Ek+A_0nsu=N_2}
\tag{420.8}
\]

and

\[
\boxed{\frac d{(d,q)}=GE.}
\tag{420.9}
\]

On a dyadic pivotal block `v~V`,

\[
\boxed{X\asymp V/(rs).}
\tag{420.10}
\]

All Route127 gates become interval cuts after the other normalized variables are frozen; in particular the actual-modulus Type-II gate depends on `E,G,u` but not on the long variable `n`.

The assigned sector is

\[
(\log V)^K<E\le X.
\tag{420.11}
\]

Since the pivotal variable has `v<=R`, every populated state obeys

\[
\boxed{E\le X\le V\le R=N^{o(1)}.}
\tag{420.12}
\]

---

## 2. New exact observation: retain the outer Möbius sign

The old collar proof uses (420.8) as a congruence in `u`. But the same equation is symmetric enough to expose a second theorem-facing progression.

The Route171 normalization gives

\[
(E,A_0suN_2)=1.
\tag{420.13}
\]

Therefore for fixed `u` one has exactly

\[
\boxed{
n\equiv b_E(u):=N_2(A_0su)^{-1}\pmod E,}
\tag{420.14}
\]

and this is a reduced residue class.

This is the key structural gain. The coefficient is the surviving Möbius sign `mu(n)` from (420.6), so no Cauchy inequality or positive BDH energy is needed.

### Finite exact audit

`outputs/G420/CHECKER.py` enumerates exact original tuples and verifies simultaneously:

1. the Route171/G398 normalization;
2. the normalized equation (420.8);
3. the actual-modulus identity (420.9);
4. the old `u mod E` reduced class;
5. the new `n mod E` reduced class (420.14).

Final output:

```text
PASS normalized tuples 59643
```

This is a finite algebra checker only; the infinite cancellation is supplied by the external theorem below.

---

## 3. The decisive scale switch

For fixed normalized outer data and `u\asymp X`, positivity places the permitted `n`-interval inside an initial segment of size

\[
\asymp \frac{N}{gAV}.
\]
Define the **ambient BV scale**

\[
\boxed{Y:=C\frac{N}{gAV}}
\tag{420.15}
\]

with one fixed dyadic constant `C` large enough for every inherited interval endpoint. The actual `n`-interval may be shorter; this causes no loss because the cited theorem is maximal in the endpoint and an interval is the difference of two prefixes. Since `v\asymp V` and the physical derivative slope is

\[
q=Av\asymp AV\le Q_\partial=N^{o(1)},
\tag{420.16}
\]

the ambient scale `Y` is genuinely `N`-scale unless the target gcd `g` is large.

Split

\[
g\le N^{1/10}
\qquad\text{and}\qquad
g>N^{1/10}.
\tag{420.17}
\]

On the first part,

\[
\boxed{Y\ge N^{9/10-o(1)}.}
\tag{420.18}
\]

Hence for every fixed `B`,

\[
R\ll \frac{Y^{1/2}}{(\log Y)^B}.
\tag{420.19}
\]

Combining (420.12) and (420.19), the **entire populated E-family** lies within the classical Möbius-BV range when the theorem is applied to `n`.

This resolves the `log V` versus `log N` issue in the task packet:

- BV on the short `u` variable gives only `X(log X)^(-A)`;
- BV on the retained long `n` variable gives `Y(log Y)^(-A)` with
  \[
  \log Y\asymp\log N.
  \]

That is the required `N`-strength saving.

---

## 4. Primary theorem and exact quantifiers

The analytic input is Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3, printed p.115, which explicitly records the Siebert--Wolke Möbius Bombieri--Vinogradov theorem.

Local primary publication PDF SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

For every fixed `A>0` there is `B=B(A)>0` such that

\[
\boxed{
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\pmod q}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
}
\tag{420.20}
\]

Exact theorem-facing features:

- **coefficients:** Möbius exactly;
- **residues:** maximum over all residue classes, primitive or nonprimitive;
- **endpoint:** maximum over all `y<=x`;
- **averaging variable:** modulus `q` (which is the normalized `E` in G420);
- **target uniformity:** fixed `N` merely selects the residue `b_E(u)` after the other variables are frozen; there is no average over `N`;
- **modulus level:** square-root with a fixed logarithmic loss.

Original source credited by the proposition: H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327--341, Corollary 1, DOI 10.1007/BF01110168.

---

## 5. Finite-prime coprimality ledger

Pairwise squarefreeness leaves a finite-prime restriction of the shape

\[
(n,H_0)=1,
\tag{420.21}
\]

where the prime support of `H_0` comes from forced target-gcd layers (and at worst finitely many already-frozen pivotal factors). Importantly

\[
(E,H_0)=1.
\tag{420.22}
\]

Use the exact convolution already certified in the Route171 provenance:

\[
\boxed{
\mu(n)1_{(n,H_0)=1}=(\mu*\rho_{H_0})(n),
\qquad
\rho_{H_0}(t)=1_{P^+(t)\mid\operatorname{rad}(H_0)}.
}
\tag{420.23}
\]

Its reciprocal mass satisfies

\[
\sum_t\frac{\rho_{H_0}(t)}t
=\prod_{\ell\mid H_0}(1-1/\ell)^{-1}
\ll (\log\log N)^{O(1)}.
\tag{420.24}
\]

Split at `t=Y^(1/4)`.

### Small semigroup factor

For `t<=Y^(1/4)`, the ordinary Möbius variable in (420.23) has length at least `Y^(3/4)`. By (420.19), for every fixed requested exponent in (420.20), all admissible

\[
E\le X\le R
\]

lie inside the corresponding square-root BV range.

For each fixed `u,t`, restricting the modulus sum to the structural `E`-subfamily can only decrease the absolute outer sum. Thus

\[
\sum_{E\le X}
\max_b\max_z
\left|\sum_{j\le z\atop j\equiv b\pmod E}\mu(j)\right|
\ll_{A_*}
\frac{Y/t}{L^{A_*}},
\qquad L=\log N.
\tag{420.25}
\]

Summing `t` using (420.24) gives

\[
\ll Y L^{-A_*}(\log L)^{O(1)}.
\tag{420.26}
\]

### Large semigroup factor

With

\[
\eta=1/\log(2L),
\]

Rankin gives

\[
\sum_{t>Y^{1/4}}\frac{\rho_{H_0}(t)}t
\ll
Y^{-\eta/4}(\log L)^{O(1)}.
\tag{420.27}
\]

By (420.18), this has factor

\[
\exp(-cL/\log L).
\tag{420.28}
\]

Even paying the whole `u,E` ranges absolutely costs at most

\[
R^{O(1)}=\exp(O((\log L)^3)),
\]

which is dominated by (420.28). Hence the large semigroup tail is arbitrary-log negligible in `N`.

---

## 6. Logarithmic weight and endpoint restoration

On (420.8),

\[
\log k
=
\log\frac{N_2-A_0nsu}{E}.
\tag{420.29}
\]

For fixed `E,u` it is monotone on every physical interval. Its endpoint size plus total variation is `O(L)`. All inherited positivity, dyadic/smooth restrictions and the Route127 actual-modulus gate are interval cuts in `n` after the other variables are frozen.

Because (420.20) is maximal in the endpoint, Abel summation costs only one factor `L`. Therefore, for fixed `u` and fixed remaining normalized outer state,

\[
\boxed{
\sum_{E\le X}
\left|\text{weighted }n\text{-progression at modulus }E\right|
\ll
Y L^{1-A_*}(\log L)^{O(1)}.
}
\tag{420.30}
\]

No sign in `n` has been discarded before the theorem is applied.

---

## 7. Summing the short variable and all outer families

G420 does not need cancellation in `u`; it may now be counted absolutely. There are `O(X)` admissible values before restrictions. Hence (420.30) becomes

\[
XY L^{1-A_*}(\log L)^{O(1)}.
\tag{420.31}
\]

Using `X\asymp V/(rs)` and the ambient choice `Y\asymp N/(gAV)`, the physical collar length cancels up to one harmless absolute dyadic constant:

\[
\boxed{
XY\asymp\frac{N}{gA rs}.
}
\tag{420.32}
\]

This exposes precisely the reciprocal ledger already paid in Route171/G398.

### Pivotal / smooth representation

The nonunique pivotal representation, including the forced `c` divisor multiplicity, obeys the certified bound

\[
\boxed{
\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{P^+(h)\le R}
\frac{\tau(p^eh)}{p^eh}
\ll(\log R)^3.
}
\tag{420.33}
\]

### Target-gcd layers

The reciprocal `g,r,s` layers are supported on fixed-target divisor data and have the Route171 Euler/Rankin mass

\[
\sum\frac1{grs}\ll(\log L)^{O(1)}.
\tag{420.34}
\]

### Remaining families

- finite-prime semigroup: `(log L)^{O(1)}` by (420.24);
- dyadic `V`: `O(log R)`;
- an optional dyadic `E` separation: `O(log R)`, although (420.20) already absorbs the entire modulus family at once;
- all fixed smooth amplitudes: bounded total variation;
- the one `log k` factor: already paid in (420.30).

Since

\[
\log R=(\log L)^3,
\]

every restoration factor outside the explicit `L^{1-A_*}` is a fixed power of `log L`. Choosing `A_*` sufficiently larger than the requested final `S` yields

\[
\boxed{
\mathcal T_{\partial}^{\rm pop}(N;g\le N^{1/10})
\ll_S NL^{-S}.
}
\tag{420.35}
\]

---

## 8. Large target-gcd tail

For

\[
g>N^{1/10},
\]

the right side after dividing by `g` has size at most `N/g`. At this point a direct absolute count is legal because it already carries a fixed power saving.

All `q,p,e,h,v,E,u` ranges in the populated sector are subpower, and divisor multiplicities are `N^{o(1)}`. Therefore

\[
\mathcal T_{\partial}^{\rm pop}(N;g>N^{1/10})
\ll
NL\,N^{o(1)}
\sum_{g\mid N\atop g>N^{1/10}}\frac1g.
\tag{420.36}
\]

Using

\[
\sum_{g\mid N\atop g>N^{1/10}}\frac1g
\le \tau(N)N^{-1/10}
=N^{-1/10+o(1)},
\tag{420.37}
\]

we get

\[
\boxed{
\mathcal T_{\partial}^{\rm pop}(N;g>N^{1/10})
\ll N^{9/10+o(1)}.
}
\tag{420.38}
\]

This is smaller than `NL^{-S}` for every fixed `S`.

Combining (420.35) and (420.38) proves the candidate deletion (420.4).

---

## 9. Why the other literature routes do not provide this by themselves

### Short-variable Möbius BV / BDH

If (420.20) is applied at `x=X`, it yields only

\[
X(\log X)^{-A}.
\]

Here `X<=R`, so

\[
\log X\ll(\log\log N)^3.
\]

A fixed power of `log X` cannot beat a prescribed fixed power of `log N`. This is exactly the scale obstruction stated in the task packet.

### Granville--Shao Theorem 1.8

Their beyond-square-root theorem is for one **fixed integer residue** `a` with `1<=|a|<<Q`. The H4 residue varies with the modulus as

\[
N_2(A_0su)^{-1}\pmod E,
\]

while using the fixed integer target `N_2` violates the size condition. Moreover the general 1-Siegel-Walfisz bound gives only a fixed `log X` power if used on the short variable. It is therefore not the needed attachment.

### Klurman--Mangerel--Teräväinen

Their variance/hybrid results average residues and/or interval position and admit exceptional moduli in the relevant unconditional forms. A deterministic H4 `E`-selection for fixed `N` is not known to avoid those exceptions. Their classical BDH ledger likewise gives `log X` rather than `log N` when attached to `u`.

G420 avoids all three problems by using the already available **all-residue maximal** theorem on the genuinely long outer Möbius variable.

---

## 10. Reusable statement

### Lemma G420.A — outer-sign BV deletion of populated reduced-E H4 blocks

Assume the hostile-certified Route171 normalization and Route127 high-q truncation. Let `N` be a fixed sufficiently large even integer. On a normalized pivotal block write

\[
E k+A_0nsu=N_2,
\qquad
X\asymp V/(rs),
\qquad
q=Av\le Q_\partial=N^{o(1)}.
\]

Then for every fixed `S>0`, the aggregate contribution of all states with

\[
\boxed{E\le X}
\]

is

\[
\boxed{O_S(N(\log N)^{-S}).}
\]

The proof is by:

1. keeping the outer sign `mu(n)`;
2. using the exact reduced class `n=N_2(A_0su)^{-1} (mod E)`;
3. applying all-residue maximal Möbius BV in the long `n` length `Y~N/(gAV)` and summing `E` inside the theorem;
4. removing the finite-prime restriction by the exact semigroup convolution;
5. summing `u` absolutely, which produces `XY=N/(gArs)`;
6. restoring the certified reciprocal pivotal/target-gcd ledgers;
7. deleting `g>N^(1/10)` trivially with a fixed power saving.

**Internal status:** proved from the stated hostile-certified project inputs and the cited literature theorem, with the normalization finite-checked on 59,643 exact tuples. Because it is a new positive H4 deletion, it should be treated as `candidate_breakthrough` until an independent hostile duplicate returns.

### Corollary G420.B — assigned large-E region

For every fixed `K,S>0`, the G420 region

\[
\boxed{(\log V)^K<E\le X}
\]

is a subset of Lemma G420.A and is therefore arbitrary-log negligible, subject to the same hostile-duplication status.

---

## 11. Remaining H4 obstruction after G420

If G420.A survives independent hostile checking, the `populated large-E` item in Route172 can be removed entirely. The live H4 list becomes concentrated on:

1. **sparse/compressed reduced moduli `E>X`**, where `E` is no longer forced below `V<=R` and can escape the long-variable square-root BV range;
2. ultra-short / near-top packets only insofar as they belong to that sparse geometry or another normalization not covered by Lemma G420.A;
3. the exact signed `e=1` complete packet
   \[
   \sum_q\omega_U(q)\sum_{m<N/q}\mu(m)\Lambda(N-qm),
   \]
   as a global theorem target.

G420 does not claim any of these are solved.

---

## Goldbach

**OPEN.** G420 supplies a new candidate H4 populated-sector deletion, not a proof of Goldbach. Independent hostile duplication is required before this lemma is promoted into the parent synthesis.
