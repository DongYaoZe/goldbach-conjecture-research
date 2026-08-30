# G431 TRACE — blind hostile residual-n BV duplicate

Status during blind phase: **independent positive derivation obtained; PROVISIONAL.md frozen before reading G420 / Route178 / G422. Goldbach OPEN.**

## 0. Isolation and durable session

Durable child: `goldbach-g431-260830`.

New Goal-mode logical session:

- session `s_3924241c0fe8a16e3f2fc14c`
- active run `r_8e62f1cbe8b123d2cb71b4df`

Bound with

`PYTHONPATH=src python -m lws child-bind-session goldbach-g431-260830 --session-id s_3924241c0fe8a16e3f2fc14c`.

Before freezing the provisional result I did **not** read:

- `outputs/G420/*`;
- `PARENT_ROUTE_178_residual_n_BV_H4_candidate.md`;
- G422 output.

The independent starting input was hostile-certified Route171. For historical definitions/algebra only, I also checked earlier certified Routes118/123/127/144/159/163 and the pre-certification Route164 note; none contains the G420/Route178 result being duplicated.

No Lean/lake. No push. All writes are under `outputs/G431`.

## 1. Primary literature checked independently

### Murty–Vatwani

Downloaded directly from the first author's Queen's page:

`outputs/G431/sources/murty_vatwani_chowla.pdf`

SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

Printed p.115, Proposition 3, states: for every `A>0` there is `B=B(A)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\,(q)}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{T1}
\]

This is the all-residue, maximal-in-endpoint Möbius Bombieri–Vinogradov theorem required here.

### Siebert–Wolke original

EuDML record `171609` resolves to the Göttingen digitization of H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341.

I independently used the Göttingen IIIF manifest and inspected the original printed p.328 scan:

`outputs/G431/sources/siebert_wolke_p328.jpg`

SHA-256:

`3793809511f1217265092416e054b0d57fca4cb88b0738a6f25d2a0e87886106`.

Corollary 1 on that page is the original form of (T1), with maximum over residue classes and `y<=x`.

## 2. Exact H4 normalization reconstructed independently

Inside one pivotal representation write

\[
q=Av,\qquad A=p^e h,
\]

and start from a nonzero Möbius tuple satisfying

\[
dk+Avm=N.
\]

Put

\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]

Because both Möbius factors are nonzero, `g,D,n` are squarefree with

\[
(g,Dn)=(D,n)=1.
\]

Since `g|N`, after division by `g`:

\[
Dk+Avn=N/g.
\tag{T2}
\]

Define

\[
F=(D,A),\qquad D=F D_1,\qquad A=F A_1.
\]

Solvability forces `F|N/g`; set

\[
M_1=N/(gF).
\]

Then

\[
D_1k+A_1vn=M_1,\qquad (D_1,A_1)=1.
\]

Let

\[
H=(D_1,M_1),\qquad D_1=HE,\qquad M_1=HM_2.
\]

Because `(H,A_1n)=1`, the equation forces `H|v`. Write

\[
v=Hw.
\]

Then

\[
\boxed{Ek+A_1wn=M_2,}
\tag{T3}
\]

with

\[
(E,M_2)=(E,A_1)=(E,n)=(E,w)=1.
\tag{T4}
\]

This reproduces Route171's reduced complementary modulus

\[
E=\frac{D/(D,A)}{\gcd(D/(D,A),N/(g(D,A)))}.
\]

### Second normalization and the `J` factor

To expose the exact Route127 actual modulus, set

\[
C=(g,A_1),\qquad g=CL,\qquad (L,A_1)=1.
\]

Let

\[
J=(L,w),\qquad L=JG,\qquad w=Ju.
\]

Then

\[
\boxed{Ek+A_1Jun=M_2}
\tag{T5}
\]

and a direct gcd calculation gives

\[
\boxed{\frac d{(d,q)}=GE.}
\tag{T6}
\]

Indeed `d=gFHE` and `q=FHA_1w`, so

\[
(d,q)=FH\,(g,A_1w)=FH\,CJ,
\]

hence `d/(d,q)=GE`.

The physical slope and free-variable scales are

\[
q=AHJu,
\tag{T7}
\]

and on a dyadic pivotal block `v~V`,

\[
\boxed{X:=V/(HJ),\qquad u\asymp X.}
\tag{T8}
\]

## 3. The residual Möbius variable is one reduced class modulo E

Fix every outer variable including `u`. From (T5), modulo `E`,

\[
A_1Ju\,n\equiv M_2\pmod E.
\]

By (T4) and `(E,J)=1`, both the coefficient and right side are units modulo `E`. Therefore

\[
\boxed{
n\equiv a_{E,u}:=M_2\overline{A_1Ju}\pmod E,
\qquad (a_{E,u},E)=1.
}
\tag{T9}
\]

Crucially, the selected modulus `E` does **not** depend on `n`.

After the normalizations, all conditions selecting an `E` state are functions of fixed outer data and `u`:

- `E` squarefree and the forced gcd relations;
- `(E,M_2A_1Ju)=1`;
- physical support;
- the Route127 Type-II gate, which by (T6) is
  \[
  GE>\sqrt{N/q}\,(\log(N/q))^{-B_0};
  \]
- `E<=X` for the G431 sector.

None depends on the running `n`.

## 4. Actual n interval versus ambient length

From (T5), positive `k` gives

\[
1\le n\le Z_{E,u}:=\frac{M_2-E}{A_1Ju},
\]

when the state is populated. This may be shorter than the natural scale, and it depends on `E`. That causes no problem because (T1) is maximal in the endpoint.

Define the ambient length

\[
\boxed{
Y_u:=\frac{M_2}{A_1Ju}
=\frac{N}{gAHJu}
=\frac{N}{gq}.
}
\tag{T10}
\]

On `v~V`,

\[
\boxed{Y\asymp N/(gAV).}
\tag{T11}
\]

The weight

\[
\log k=\log\frac{M_2-A_1Jun}{E}
\]

is monotone on the admissible progression and has sup norm plus total variation `O(log N)`. Abel summation therefore reduces the weighted `n` sum to `O(log N)` times a maximal partial sum of the form in (T1).

The Route127 gate is independent of `n` after `u` is fixed, so it does not fragment the `n` interval.

## 5. Möbius signs and finite-prime exclusions

Because `D=FHE`, `v=HJu`, and `g,D,n` are on nonzero Möbius support,

\[
\mu(d)\mu(m)\mu(v)
=\boxed{\mu(F)\mu(E)\mu(J)\mu(u)\mu(n)}.
\tag{T12}
\]

The condition `(Dg,n)=1` becomes

\[
(n,gFHE)=1.
\]

Since the residue (T9) is reduced modulo `E`, the `E` part is automatic. The exact extra finite-prime exclusion is therefore

\[
\boxed{(n,S_0)=1,\qquad S_0:=gFH.}
\tag{T13}
\]

Also `(S_0,E)=1`.

Use the exact convolution

\[
\boxed{
\mu(n)1_{(n,S_0)=1}=(\mu*\rho_{S_0})(n),
}
\tag{T14}
\]

where `rho_{S_0}(r)=1` iff every prime factor of `r` divides `S_0` (arbitrary nonnegative prime powers allowed).

For every such `r`, `(r,E)=1`; replacing `n=rt` changes (T9) to one residue class

\[
t\equiv a_{E,u}\bar r\pmod E
\]

and shortens the ambient length to `Y_u/r`.

## 6. BV deletion for all selected E<=X

First use the inherited Route127 physical-slope truncation: for an arbitrarily large requested saving, the contribution of `q>Q_*` is already `O(N log^{-S}N)`, with

\[
Q_*=\exp(O_S((\log\log N)^4))=N^{o(1)}.
\]

Hence in the remaining block `q<=Q_*`.

Split the target gcd at

\[
g\le N^{1/8}
\quad\text{and}\quad
g>N^{1/8}.
\]

### 6.1 Moderate g

Assume `g<=N^{1/8}`. Since every pivotal `V<=R` and

\[
R=\exp((\log\log(3N))^3)=N^{o(1)},
\]

the G431 hypothesis gives

\[
E\le X\le V\le R=N^{o(1)}.
\tag{T15}
\]

Also

\[
Y_u=N/(gq)\ge N^{7/8-o(1)}.
\]

In (T14), split the semigroup variable at

\[
r\le N^{1/16}.
\]

Then

\[
x_r:=Y_u/r\ge N^{13/16-o(1)}.
\]

Therefore, for any fixed BV exponent `B`, and all sufficiently large `N`,

\[
E\le X\le R
<\frac{x_r^{1/2}}{(\log x_r)^B}.
\tag{T16}
\]

For fixed outer data, fixed `u`, and fixed `r<=N^{1/16}`, the exact selected `E` family is merely a subset of all moduli satisfying (T16). Thus (T1) gives, for any chosen `T`,

\[
\sum_{E\in\mathcal E(u),\ E\le X}
\max_{z\le Y_u/r}
\left|\sum_{t\le z\atop t\equiv b_{E,u,r}(E)}\mu(t)\right|
\ll_T \frac{Y_u/r}{(\log N)^T}.
\tag{T17}
\]

No cardinality factor `#E` occurs: the theorem has already summed the moduli.

Summing the short semigroup variables costs only

\[
\sum_{r\in\langle S_0\rangle}\frac1r
=\prod_{\ell|S_0}(1-1/\ell)^{-1}
=\frac{\operatorname{rad}(S_0)}{\phi(\operatorname{rad}(S_0))}
\ll\log\log N.
\tag{T18}
\]

After Abel summation, the fixed-`u` selected-E aggregate is therefore

\[
\ll_T Y_u(\log N)^{1-T}\frac{S_0}{\phi(S_0)}.
\tag{T19}
\]

### 6.2 Why summing u does not lose X twice

From (T10),

\[
Y_u=\frac{N}{gAHJ}\frac1u.
\]

Hence, even after discarding the `mu(u)` sign,

\[
\sum_{u\asymp X}Y_u
\ll\frac{N}{gAHJ}
\sum_{u\asymp X}\frac1u
\ll\boxed{\frac{N}{gAHJ}}.
\tag{T20}
\]

Thus the absolute `u` restoration costs exactly the physical `X*Y` product

\[
XY=\frac{N}{gAHJ},
\]

not an additional `X`. The common error would be to multiply by both `#E~X` and `#u~X`; (T17) has already absorbed the entire `E` family.

### 6.3 Long semigroup tail

For `r>N^{1/16}`, Rankin with exponent `1/2` gives

\[
\sum_{r>N^{1/16}\atop r\in\langle S_0\rangle}\frac1r
\le N^{-1/32}
\prod_{\ell|S_0}(1-\ell^{-1/2})^{-1}.
\]

Because `S_0|d<N`, the Euler product is `N^{o(1)}` (split primes at `(log N)^2`, or use the standard maximal-order bound). Hence

\[
\boxed{
\sum_{r>N^{1/16}\atop r\in\langle S_0\rangle}\frac1r
\le N^{-1/32+o(1)}.
}
\tag{T21}
\]

This branch may be summed trivially over at most `X<=R=N^{o(1)}` moduli; after the `u` and outer restorations it remains a fixed-power error.

## 7. Large-g tail

Before opening the pivotal representation, regroup by physical `q` in the Route127 derivative coefficient.

For fixed `q` and `g=(d,m)|N`, writing `d=gD`, `m=gn` gives

\[
Dk+qn=N/g.
\]

For each `n<=N/(gq)`, the absolute `D,k` divisor sum is at most `N^{o(1)}log N`. Therefore the fixed `(q,g)` contribution is

\[
\ll \frac{N}{gq}N^{o(1)}\log N.
\]

The hostile-certified selector ledger gives

\[
\sum_{q\le Q_*}\frac{|c_R(q)|\log q}{q}
\le (\log Q_*)\sum_q\frac{|c_R(q)|}{q}
=(\log\log N)^{O_S(1)}.
\]

Since `g|N`,

\[
\sum_{g|N\atop g>N^{1/8}}\frac1g
\le N^{-1/8}\tau(N)=N^{-1/8+o(1)}.
\]

Thus

\[
\boxed{T_{g>N^{1/8}}\ll N^{7/8+o(1)},}
\tag{T22}
\]

a fixed-power error.

## 8. Exact outer family / representation ledger

The main estimate (T19)–(T20) leaves the factor

\[
N(\log N)^{1-T}
\frac1{gAHJ}
\frac{gFH}{\phi(gFH)}
\]

for a raw pivotal block, times `log p`.

Every remaining multiplicity is harmonic/Euler rather than polynomial.

### Target gcds H and J

`H|N/(gF)` and `J|g` (after enlarging the exact selection), so

\[
\sum_{H|N}\frac1H\frac{H}{\phi(H)}
=\prod_{\ell|N}\left(1+\frac1{\ell-1}\right)
\ll\log\log N,
\]

and

\[
\sum_{g|N}\frac1g\frac{g}{\phi(g)}\sum_{J|g}\frac1J
\ll(\log\log N)^{O(1)}.
\tag{T23}
\]

### F and raw pivotal `(p,e,h)` multiplicity

For fixed physical `A`, `F` is a squarefree divisor of `rad(A)`. Including its finite-prime factor, set

\[
W(A)=\sum_{F|\operatorname{rad}(A)}\frac{F}{\phi(F)}.
\]

All `A` are `R`-smooth. For a fixed `A`, the total raw representation weight over `A=p^e h` is exactly

\[
\sum_{p|A}\sum_{1\le e\le v_p(A)}\log p=\log A.
\]

Therefore

\[
\sum_{p,e,h}\frac{\log p}{p^e h}W(p^eh)
=\sum_{P^+(A)\le R}\frac{W(A)\log A}{A}
\ll(\log R)^{O(1)}.
\tag{T24}
\]

This follows from the Euler product: locally `W(p^a)=1+p/(p-1)<=3`, so the reciprocal series is a fixed power of `log R`; one logarithmic derivative handles `log A`.

There are only `O(log R)` dyadic `V` cells. Thus all target-gcd, dyadic and nonunique pivotal representation multiplicities together cost

\[
(\log R)^{O(1)}(\log\log N)^{O(1)}.
\tag{T25}
\]

Since `log R=(loglog N)^3`, choosing `T=T(S)` sufficiently large in (T17) leaves

\[
\boxed{
T_{E\le X}^{\rm H4}(N)
\ll_S N(\log N)^{-S}
}
\tag{T26}
\]

for every fixed `S`, pointwise in the adversarial even target `N`.

## 9. Finite exact checker

`outputs/G431/check_residual_n_normalization.py`

SHA-256:

`32d2c6a57658c4bf77b300dedacd258e486358f365005d26aac65dfc502204ec`.

It checked 622,104 finite mixed-gcd tuples and verified:

- `H|v` is forced;
- the exact normalized equation (T5);
- `d/(d,q)=GE`;
- `q=AHJu`;
- reduced residue class (T9);
- the sign identity (T12).

Output: `all exact normalization/sign/residue checks passed`.

## 10. Blind-phase conclusion

The independent answer is **positive**:

> Every populated normalized H4 pivotal Type-II state satisfying `E<=X=V/(HJ)` is arbitrary-logarithmically negligible after summing the exact selected `E` family by the all-residue maximal Möbius BV theorem in the *other* Möbius variable `n`.

The key structural points are that the actual theorem modulus is `E`, the `n` residue is reduced, every `E` selection is independent of `n`, the actual `n` interval is handled by the maximal endpoint, and the absolute `u` restoration costs only `XY=N/(gAHJ)`.

This is a partial H4 deletion, not a Goldbach proof.

## 11. Post-freeze unblinding comparison

Only after `PROVISIONAL.md` had been frozen read-only with SHA-256

`3127fe622b235568497afd79916a0991c24ce2ff2121e2011a0a7f0e78473196`

did I read Route178, `outputs/G420/RESULT.md`, and `outputs/G422/RESULT.md`.

The blind G431 conclusion agrees with G420 on the assigned scope `E<=X`:

- both obtain the same residual orientation `n mod E` after fixing `u`;
- both obtain the same ambient scale `Y~N/(gAV)` and product ledger `XY~N/(gAHJ)`;
- both use the all-residue maximal Murty--Vatwani/Siebert--Wolke theorem to sum the exact selected `E` family before restoring `u`;
- both identify the finite-prime restriction as an exact semigroup convolution and treat the large target-gcd tail by a fixed power saving;
- both conclude `O_S(N(log N)^(-S))` pointwise for every populated `E<=X` state.

The numerical cutoffs are deliberately different and immaterial: G431 used `g=N^(1/8)` and semigroup cutoff `N^(1/16)`, while G420 used `g=N^(1/10)` and a different semigroup split. Both leave fixed-power margins because `q,E,X,V` are subpower in the populated sector.

G422 goes beyond the G431 assignment and treats part of `E>X`, pushing the same residual orientation to the residual square-root range. G431 does **not** claim to duplicate or certify that stronger extension.

No contradiction or missing hostile target was found in G420's `E<=X` result. The independent G431 derivation therefore serves as a blind hostile pass of the populated-sector lemma.
