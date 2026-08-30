# G394 RESULT — nonprimitive direct-FS descent introduces no new exponent collar

Date: 2026-08-30
Status: **HOSTILE AUDIT POSITIVE for the exact Route153 primitive-squarefree direct-FS component. Goldbach OPEN.**

## Verdict

For the Route153 signed-residual component, exact phase descent

\[
d=(Nj,q),\qquad q'=q/d
\]

creates **no new fixed-power obstruction**. The full nonprimitive family can be split exactly into:

1. a source-valid family where Fouvry--Shparlinski Lemma 2.4 applies at the descended modulus `q'`; and
2. a source-overlength family which is already power-saving by absolute summation after the exact gcd sector is isolated.

Consequently the two hostile-certified primitive Route153 windows

\[
\boxed{3\beta-\frac32<\tau<2-3\beta}
\]

or

\[
\boxed{4\beta-2<\tau<\frac32-2\beta},
\qquad \frac12<\beta<\frac7{12},
\]

are **unchanged by arbitrary nonprimitive numerator descent**, with fixed margin from the original boundaries.

The nominal `R>q',P<q'` transition does **not** require periodized pointwise FS. Periodization is source-legal as a fallback, but it is analytically redundant.

This remains a tagged primitive-squarefree component theorem, not a whole-modulus-anatomy or Goldbach proof.

## 1. Exact descent identity

At the Route153 root,

\[
Q=N^{1/2},\qquad PR=M=N^\beta,\qquad P=N^\tau,
\qquad R=N^{\beta-\tau},
\]

and the Route125 nonzero phase is

\[
e_q(Nj\overline{pr}),\qquad (pr,q)=1.
\]

Set

\[
d=(Nj,q),\qquad q'=q/d,\qquad a'=Nj/d.
\]

Then `(a',q')=1`, and because an inverse modulo `q` reduces to an inverse modulo `q'`,

\[
\boxed{
e_q(Nj\overline{pr})
=e_{q'}(a'\overline{pr}).
}
\tag{1}
\]

The finite guardrail checked 429,242 exact instances of (1).

For fixed material frequency `j`, exact gcd sectors are indexed by divisors `d|Nj`. The number of such sectors is `N^{o(1)}` uniformly in the material frequency range. The target `N` remains fixed throughout; no target average is introduced.

## 2. No hidden frequency or divisor loss

The Route125 Poisson prefactor and material-frequency length at `Q=N^{1/2}` are

\[
\frac{N}{QM}=N^{1/2-\beta},
\qquad
H\asymp\frac{QM}{N}=N^{\beta-1/2}.
\]

Hence

\[
\boxed{(N/(QM))H\asymp1.}
\tag{2}
\]

Descent occurs only in the additive phase. It does **not** replace the original Poisson prefactor by one involving `q'`, nor does it change the original material frequency length.

For fixed `j,d`, the map `q=dq'` embeds the exact gcd sector into a dyadic family `q'~Q/d`. Enlarging to the complete `q'` family is legal after the source absolute value. There is no restoring factor `d`.

## 3. Good descent family

The primary source is Fouvry--Shparlinski, *A ternary quadratic form over primes* (2011), cached PDF SHA-256

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Lemma 2.4 allows an arbitrary bounded complex inner coefficient and requires the two physical lengths to satisfy

\[
P,R\le q'.
\]

Combining its third/second branches with Lemma 2.3 gives at modulus scale `X`

\[
B_3(X)=X^{5/4}P^{1/2}R^{3/4}+XPR^{3/4},
\tag{3}
\]

\[
B_2(X)=X^{5/4}P^{3/4}R^{1/2}+XP^{3/4}R.
\tag{4}
\]

At `X=Q/d`, the terms acquire only factors `d^{-5/4}` or `d^{-1}`. Therefore

\[
\frac1H\sum_{j\ll H(\log N)^C}
\sum_{d|Nj}B_i(Q/d)
\ll N^{o(1)}B_i(Q),
\tag{5}
\]

for `i=2,3`, as long as the source length conditions hold.

Equivalently, on a dyadic descent scale `d=N^\lambda`, the four powers are

\[
E_{3,1}=\frac58-\frac54\lambda+\frac34\beta-\frac14\tau,
\]

\[
E_{3,2}=\frac12-\lambda+\frac34\beta+\frac14\tau,
\]

\[
E_{2,1}=\frac58-\frac54\lambda+\frac12\beta+\frac14\tau,
\]

\[
E_{2,2}=\frac12-\lambda+\beta-\frac14\tau.
\tag{6}
\]

All four **improve** as `lambda` increases.

## 4. Source-overlength family is already trivial

Define

\[
D_*:=\frac{Q}{\max(P,R)}.
\tag{7}
\]

For `d\lesssim D_*`, both physical lengths remain below the descended modulus and (3)--(5) apply.

For `d>D_*`, isolate the exact gcd sector and sum it absolutely. For fixed `j,d`, there are `O(Q/d+1)` possible descended moduli and the `p,r` variables cost `PR=M` up to `N^{o(1)}`. Summing the divisor family and restoring frequencies via (2) gives

\[
\boxed{
T_{\rm bad}\ll M\max(P,R)N^{o(1)}.
}
\tag{8}
\]

Thus

\[
E_{\rm bad}
=\beta+\max(\tau,\beta-\tau).
\tag{9}
\]

The condition `E_bad<1` is exactly

\[
\boxed{2\beta-1<\tau<1-\beta.}
\tag{10}
\]

Both Route153 windows lie strictly inside (10):

- `3beta-3/2 > 2beta-1` and `2-3beta < 1-beta`;
- `4beta-2 > 2beta-1` and `3/2-2beta < 1-beta`;

for every `beta>1/2`.

Therefore every sector in which `P` or `R` becomes too long for Lemma 2.4 is already power-saving by (8). There is no extra descent collar.

## 5. The nominal long-residual transition needs no periodization

The first possible residual-length failure is

\[
R>q',\qquad P<q'.
\]

This lies inside the exact `d>D_*` family whenever `R=max(P,R)`, and is therefore already covered by (8).

So the answer to the task's periodization question is:

\[
\boxed{\text{periodized pointwise FS is not needed for Route153 descent.}}
\]

A primary-source check nevertheless confirms the fallback is legal. For fixed `q'` and one period `r=bq'+m`, the sequence

\[
\gamma_m^{(q',b)}
=\kappa(bq'+m)\times(\text{bounded separated weights})
\]

may be chosen separately for that **pointwise** Lemma-2.4 / Corollary-2.5 invocation, so it may depend on `q'` and the period `b`. It must remain independent of the outer variable `p`; outer-dependent truncations belong in the source's permitted `M_\ell` cutoffs.

One should not insert such a `q'`-dependent sequence into Corollary 2.6 verbatim as if one coefficient sequence were fixed across the full modulus average. If periodization were needed, the safe route would be pointwise Corollary 2.5 for each modulus/period followed by absolute restoration.

## 6. Exact benchmark `beta=10/19`, `tau=1/4`

Take

\[
\beta=\frac{10}{19},\qquad
\tau=\frac14,
\qquad
R=N^{21/76}.
\]

Then

\[
H=N^{1/38},\qquad N/(QM)=N^{-1/38}.
\]

The primitive direct-FS powers are

\[
E_{3,1}(0)=E_{3,2}(0)=\frac{291}{304},
\]

\[
E_{2,1}(0)=\frac{289}{304},
\qquad E_{2,2}(0)=\frac{293}{304}.
\tag{11}
\]

Since `R>P`,

\[
D_*=Q/R=N^{17/76}.
\]

The residual first exceeds the descended modulus at

\[
\lambda_R=\frac{17}{76},
\]

while the peeled prime reaches it at

\[
\lambda_P=\frac14=\frac{19}{76}.
\]

Hence the nominal `R>q',P<q'` strip is

\[
\frac{17}{76}<\lambda<\frac14,
\]

of exact width

\[
\frac1{38}.
\]

But (8) gives the entire bad gcd family

\[
\boxed{
T_{\rm bad}\ll N^{61/76+o(1)},
}
\tag{12}
\]

because

\[
\beta+(\beta-\tau)
=\frac{10}{19}+\frac{21}{76}
=\frac{61}{76}<1.
\]

Thus the whole nominal transition, and every still larger `d`, is already closed with a large fixed-power margin.

A finer dyadic observation is that `Q'M<N` already once

\[
\lambda>\beta-\frac12=\frac1{38},
\]

far before either physical length fails. At `lambda=1/38`,

\[
q'=N^{9/19}=N^{36/76},
\]

leaving margins `15/76` above `R` and `17/76` above `P`.

## 7. Blind hostile comparison

The provisional derivation was frozen before reading the named siblings:

`PROVISIONAL.md` SHA-256

`23688e5d85276e0c32b4183ff3222e86785cad02683026ed4f26e41db27bf81e`.

Only afterwards were available sibling outputs inspected:

- G383 RESULT SHA-256 `bd1c2e30a440971ff12af193320bda47aa9499823d7c7c9b25178bc31ad4d6a5`;
- G388 TRACE SHA-256 `1f9a648538a5f94fb5ba6b548f9ee6cf3c108bedb302c49258cbb6a43a1e2e34` (no RESULT existed at inspection time);
- G389 RESULT SHA-256 `09e392040c78c7256eff73d7968acb10401f92be0d1ed3968c1c730809e54b75`.

They independently agree with the descent normalization and no-extra-`d` ledger. G383 obtains the same exact `D_*` split and bound (8). G388 also notices the earlier dyadic trivial onset. G389 proves periodized pointwise FS as an optional stronger fallback, while also confirming that the coarser exact-gcd trivial estimate already closes the transition.

The hostile comparison therefore confirms rather than changes the blind verdict.

## 8. Scope

Certified here:

- exact nonprimitive inverse-phase descent;
- fixed-target divisor-family restoration;
- material-frequency/prefactor restoration;
- preservation of both Route153 direct-FS exponent windows;
- complete closure of every source-overlength descent sector by (8);
- source legality, but non-necessity, of periodized pointwise FS.

Not certified here:

- whole `kappa` anatomy after recombining all prime-divisor tags;
- squarepart, `u=1`, or other non-root layers not already separately attached;
- any complete H5 `M` strip;
- binary Goldbach.

**Goldbach remains OPEN.**
