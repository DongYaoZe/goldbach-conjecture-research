# G668 PROVISIONAL — blind hostile H4 small-determinant / same-side-gcd incidence deletions

**BLIND FREEZE:** this document was written before reading `outputs/G659`, Route321, Route325/328, or any derivative of those forbidden comparison objects. It is the provisional result required by `tasks/G668.md`.

## Provisional verdict

**PASS for two elementary incidence deletions; NO whole-H4 closure.** Starting only from hostile-certified Routes287,302 and the exact Route308/G647 linked four-Möbius tau-Plancherel packet, one can delete, without using any Möbius cancellation,

1. all sufficiently large same-side gcd layers, and
2. all sufficiently small **primitive** nonzero determinant layers after those gcds are peeled.

Both deletions are arbitrary-logarithmically strong after the final Fourier/localizer log budget is fixed. The surviving analytic problem is still an OPEN growing-coefficient two-Möbius affine-correlation aggregate with the two outer endpoint Möbius signs and every target-sieve/localizer selector retained. Goldbach remains OPEN.

---

## 1. Exact packet and notation

Fix one adversarial target and one unconditional hard Route287 state `(d,e)` with

\[
de<Y^\eta
\]

for arbitrarily small fixed `eta`; the conditional `d/e` Möbius-BV gate is not used. Fix descended `k\asymp K/e`. On one maintained smooth affine fibre,

\[
E_t=E_*+at,\qquad n_t=n_*-kt,\qquad kE_t+an_t=c_2,
\]

with fibre length

\[
T\asymp \frac{Y}{dK}.
\]

The exact off-diagonal tau-Plancherel sign is

\[
\mu(E_t)\mu(E_{t+r})\mu(n_t)\mu(n_{t+r}),
\]

and

\[
E_{t+r}=E_t+ar,\qquad n_{t+r}=n_t-kr,
\]

\[
E_tn_{t+r}-E_{t+r}n_t=-c_2r.
\]

All arguments below are restricted to the actual populated support, in particular the endpoint selectors inherited from Route287/G637/G647: squarefree support; `(a,k)=1`; `(a,E_t)=1`; `(k,n_t)=1`; target coprimality such as `(E_t,c_2)=1`, `(n_t,c)=1`, `(de,E_tn_t)=1`, and the corresponding selectors at `t+r`; plus the exact physical support/localizer and Fourier-overlap kernel. The identity `(k,n_t)=1` also follows directly from `(k,c_2)=1`, `(a,k)=1` and `kE_t+an_t=c_2`.

Let

\[
M\asymp K/e
\]

be the number of descended `k` values. The natural unsaved off-diagonal incidence volume is

\[
MT^2\asymp \frac{Y^2}{d^2eK}.
\]

After `J(A),D(A)` and the legal localizer class are fixed, all absolute smooth/log/Fourier bookkeeping can be bounded by a fixed factor `L^{C_*(A)}` per incidence, where `L=log N`. Thus an incidence subset of relative density `O(L^{-A-C_*-10})` is harmless without spending any sign.

---

## 2. Exact same-side gcd factorization

For one nonzero shift `r`, write

\[
E=E_t,\quad E'=E_{t+r},\quad n=n_t,\quad n'=n_{t+r},
\]

and define

\[
\boxed{g=(E,E'),\qquad h=(n,n').}
\]

Because `E'-E=ar` and `(a,E)=1`,

\[
\boxed{g=(E,r).}
\]

Because `n'-n=-kr` and `(k,n)=1`,

\[
\boxed{h=(n,r).}
\]

Any prime dividing both `g` and `h` divides `E` and `n`, hence divides `c_2=kE+an`, contradicting `(E,c_2)=1`. Therefore

\[
\boxed{(g,h)=1,\qquad gh\mid r.}
\]

Write uniquely

\[
\boxed{r=ghs,\qquad s\ne0.}
\]

On nonzero four-Möbius support the four entries are squarefree, so `g,h` are squarefree and we may write

\[
E=gX,\qquad E'=gX',\qquad n=hY,\qquad n'=hY'.
\]

Exact gcd extraction gives

\[
(X,X')=(Y,Y')=1,
\]

and the same-side common signs square out **algebraically**:

\[
\boxed{\mu(E)\mu(E')=\mu(X)\mu(X'),}
\]

\[
\boxed{\mu(n)\mu(n')=\mu(Y)\mu(Y').}
\]

No positive norm or cancellation estimate has been applied; no Möbius sign is spent.

The affine differences become

\[
\boxed{X'-X=ahs,\qquad Y'-Y=-kgs,}
\]

and dividing the determinant by `gh` gives the primitive determinant identity

\[
\boxed{XY'-X'Y=-c_2s.}
\]

Also `(gh,c_2)=1` on the exact selector domain.

---

## 3. Incidence count for an exact `(g,h)` layer

For fixed `k`, any tuple in the exact layer `(g,h)` satisfies

\[
g\mid E_*+at,
\qquad
h\mid n_*-kt,
\qquad
gh\mid r.
\]

Since `(a,g)=1`, the first congruence fixes at most one residue class of `t mod g`. Since `(k,h)=1`, the second fixes at most one residue class of `t mod h`. Since `(g,h)=1`, CRT fixes at most one residue class modulo `gh`.

The endpoint localizers restrict both `t` and `t+r` to intervals of length `O(T)`. Hence the exact layer has at most

\[
\boxed{
O\!\left(\left(\frac{T}{gh}+1\right)^2\right)
}
\]

incidences per `k`: one factor counts allowed `r` multiples of `gh`, the other counts `t` in the CRT class. Summing over `k` multiplies by `M`.

This is a genuine two-dimensional density `1/(g^2h^2)`, not a divisor-count loss.

---

## 4. Large same-side gcd layers are arbitrary-log negligible

Let `G>=2`. Summing the exact-layer upper bound over coprime `g,h` with `max(g,h)>=G` and `gh=O(T)` gives

\[
\#\{\max(g,h)\ge G\}
\ll
M\left(
T^2\!\sum_{\max(g,h)\ge G}\frac1{g^2h^2}
+T\!\sum_{gh\ll T}\frac1{gh}
+\#\{gh\ll T\}
\right).
\]

Using the elementary estimates

\[
\sum_{\max(g,h)\ge G}\frac1{g^2h^2}\ll \frac1G,
\]

\[
\sum_{gh\le T}\frac1{gh}\ll (\log(2T))^2,
\qquad
\#\{(g,h):gh\le T\}\ll T\log(2T),
\]

we obtain

\[
\boxed{
\#\{\max(g,h)\ge G\}
\ll
M\left(\frac{T^2}{G}+T(\log(2T))^2\right).
}
\]

Relative to `MT^2`, this is

\[
\boxed{O\!\left(G^{-1}+\frac{(\log(2T))^2}{T}\right).}
\]

The maintained hard fibre has `T` larger than every fixed polylogarithm needed by the Route302/G647 tau ledger. Therefore, after the final requested exponent `A` is fixed, choosing

\[
\boxed{G=L^{B_g(A)}}
\]

with `B_g(A)>A+C_*(A)+10` makes all layers

\[
\boxed{g\ge L^{B_g(A)}\quad\text{or}\quad h\ge L^{B_g(A)}}
\]

arbitrary-log negligible without any Möbius cancellation. In particular any fixed-power-large layer `max(g,h)>=T^delta` is even power-negligible.

**Hostile limitation:** incidence does **not** delete every nontrivial or every fixed small/polylogarithmic gcd layer. The surviving theorem must retain `g,h<L^{B_g(A)}` (preferably aggregated with their natural reciprocal-square density), rather than pretending `g=h=1`.

---

## 5. Small primitive nonzero determinant is arbitrary-log negligible

The determinant after exact same-side gcd peeling is `-c_2s`. We now count the range

\[
1\le |s|\le S.
\]

For fixed `k,g,h,s`, the shift is fixed as `r=ghs`; the two divisibility congruences above constrain `t` to at most one class modulo `gh`. Hence

\[
\#\{|s|\le S\}
\ll
M\sum_{1\le |s|\le S}
\sum_{gh\ll T/|s|}
\left(\frac{T}{gh}+1\right).
\]

The same elementary divisor-hyperbola estimates give

\[
\boxed{
\#\{1\le |s|\le S\}
\ll
M\left(TS(\log(2T))^2+T(\log(2T))^2\right).
}
\]

Thus the relative density is

\[
\boxed{
O\!\left(\frac{S}{T}(\log(2T))^2+rac{(\log(2T))^2}{T}\right).
}
\]

Choose, after the final Fourier/localizer budget is known,

\[
\boxed{S=T L^{-B_s(A)}}
\]

with `B_s(A)>A+C_*(A)+12`. Then the entire nonzero primitive-determinant range

\[
\boxed{
1\le |s|\le T L^{-B_s(A)}
}
\]

is arbitrary-log negligible. Equivalently,

\[
\boxed{
0<|XY'-X'Y|\le |c_2|T L^{-B_s(A)}
}
\]

is deletable by incidence alone. This stronger primitive deletion automatically contains the raw small-shift/raw-determinant range `1<=|r|<=T L^{-B_s(A)}`.

Again, any fixed-power range `|s|<=T^{1-delta}` is power-negligible.

**Hostile limitation:** a dyadic primitive determinant block with `|s|` a fixed positive proportion of `T`, or merely `|s|>=T/L^C` for a fixed `C` independent of the final requested `A`, has positive/logarithmic density and is not deleted by this counting argument. The medium/large primitive-determinant bulk remains the analytic obstruction.

---

## 6. Clean survivor after the two incidence deletions

For each final `A`, after fixing the legal puncture/localizer ledger and then `B_g(A),B_s(A)`, the off-diagonal may be restricted at arbitrary-log cost to

\[
\boxed{
1\le g,h<L^{B_g(A)},\quad (g,h)=1,
}
\]

\[
\boxed{
r=ghs,\qquad |s|>T L^{-B_s(A)},}
\]

with

\[
\boxed{XY'-X'Y=-c_2s,}
\]

and every original squarefree, target-sieve, gcd, support, one-count and physical Fourier/localizer selector still imposed.

Because the large-gcd and small-primitive-determinant pieces were removed by absolute incidence estimates before any Cauchy/positive norm, all four surviving Möbius signs remain available in the exact reduced form

\[
\boxed{\mu(X)\mu(X')\mu(Y)\mu(Y').}
\]

---

## 7. Exact growing-coefficient two-Möbius reparametrization with gcd layers retained

Fix a surviving pair `E,E'=E+ar` and nonzero `r`. Since `(a,E)=1`, the endpoint equation forces one residue class

\[
\kappa\equiv c_2\bar E\pmod a.
\]

Write

\[
k=\kappa+aj,
\qquad
q_E=\frac{c_2-\kappa E}{a},
\qquad
q_{E'}=\frac{c_2-\kappa E'}{a}.
\]

Then exactly

\[
n=q_E-Ej,
\qquad
n'=q_{E'}-E'j,
\]

and

\[
E'q_E-Eq_{E'}=c_2r.
\]

Now impose the **exact** n-side same-side gcd `h=(n,n')`. Because `(E,h)=1` and `h|r`, the condition `h|n` fixes one class

\[
j\equiv j_0\pmod h,
\]

and then automatically `h|n'`. Put `j=j_0+h\ell` and

\[
Q_E=\frac{q_E-Ej_0}{h},
\qquad
Q_{E'}=\frac{q_{E'}-E'j_0}{h}.
\]

Then

\[
\frac nh=Q_E-E\ell,
\qquad
\frac{n'}h=Q_{E'}-E'\ell,
\]

\[
E'Q_E-EQ_{E'}=\frac{c_2r}{h}=c_2gs.
\]

Finally write `E=gX`, `E'=gX'` and set

\[
u=g\ell.
\]

The reduced n-side signs become the literal growing-coefficient two-Möbius pair

\[
\boxed{
Y(u)=Q_E-Xu,
\qquad
Y'(u)=Q_{E'}-X'u,
\qquad u\equiv0\pmod g,
}
\]

with coprime growing coefficients

\[
\boxed{(X,X')=1}
\]

and primitive determinant

\[
\boxed{X'Q_E-XQ_{E'}=c_2s.}
\]

Exact same-side gcd extraction imposes

\[
(Y(u),Y'(u))=1,
\qquad
(h,Y(u)Y'(u))=1,
\]

and squarefree support gives

\[
\mu(n)\mu(n')=\mu(Y(u))\mu(Y'(u)).
\]

Likewise the endpoint common sign has already squared out:

\[
\mu(E)\mu(E')=\mu(X)\mu(X').
\]

The small modulus/progression condition `u≡0 (mod g)` **must remain**; it may not be dropped merely because `g` is polylogarithmic.

---

## 8. Parent-safe successor theorem target

The cleanest remaining theorem is not a free pointwise Chowla statement. It is the exact physical aggregate obtained by pulling the original tau-Plancherel kernel into the variables above.

For every final `A`, uniformly in one fixed adversarial target and every hard Route287 state `de<Y^eta`, prove an arbitrary-log saving for the signed survivor

\[
\sum_{\substack{g,h<L^{B_g(A)}\\(g,h)=1}}
\sum_{\substack{X,X',s\ \text{physical endpoint/localizer support}\\
X'-X=ahs,\ |s|>T L^{-B_s(A)}}}
\mu(X)\mu(X')
\sum_{\substack{u\equiv0\pmod g\\
Y=Q_E-Xu,\ Y'=Q_{E'}-X'u}}
\mu(Y)\mu(Y')\,\mathcal W_{d,e;g,h,X,X',s}(u),
\]

where

\[
X'Q_E-XQ_{E'}=c_2s,
\]

and `mathcal W` is the **exact pulled-back physical weight/kernel**, not an arbitrary replacement. In particular it retains:

- `k(u)\asymp K/e` and both endpoint factor-cell supports;
- physical products `m=de\,kE`, `m'=de\,kE'`;
- the actual punctured tau Fourier-overlap kernel from Route308/G647;
- `(de,En)=(de,E'n')=1` and all squarefree/one-count masks;
- `(E,c_2)=(E',c_2)=1`, `(a,E)=(a,E')=1`, `(a,k)=(k,c_2)=1`;
- the target sieve `(n,c)=(n',c)=1`, equivalently the corresponding masks on `Y,Y'` after the exact `h` extraction;
- exact `g=(E,E')`, `h=(n,n')`, hence `(X,X')=(Y,Y')=1`, `(g,h)=1`, and the small progression modulus `g`.

A sufficient aggregate bound is a fixed negative power of `L` relative to

\[
\boxed{MT^2\asymp Y^2/(d^2eK),}
\]

with the exponent enlarged to pay the already certified `D(A)` tau-band and localizer restoration losses. It is preferable to keep the `(g,h)` layers aggregated at their natural `1/(g^2h^2)` incidence density rather than take a worst-case bound and pay their raw count.

This theorem remains **OPEN**. The incidence work above only removes sparse geometry; it does not furnish Möbius cancellation in the medium/large primitive-determinant bulk.

---

## 9. Claim classification

| Claim | Provisional status |
|---|---|
| `g=(E,E')=(E,r)`, `h=(n,n')=(n,r)` | `proved_lemma` |
| `(g,h)=1`, `gh|r` on exact selector domain | `proved_lemma` |
| exact sign squaring under same-side gcd extraction | `proved_lemma` |
| primitive determinant `XY'-X'Y=-c_2s` | `proved_lemma` |
| exact `(g,h)` layer incidence `O((T/(gh)+1)^2)` per `k` | `proved_lemma` |
| `max(g,h)>=L^{B_g(A)}` arbitrary-log negligible | `proved_lemma` from elementary incidence + inherited hard-fibre size |
| `0<|s|<=T L^{-B_s(A)}` arbitrary-log negligible | `proved_lemma` from elementary incidence + inherited hard-fibre size |
| all nontrivial gcd layers negligible | **false / not claimed** |
| all nonzero determinant layers negligible | **false / not claimed** |
| reduced two-Möbius reparametrization with `u≡0 mod g` | `proved_lemma` |
| arbitrary-log estimate for the surviving two-Möbius aggregate | `open` |
| whole H4 | `open` |
| Goldbach | `open` |

## 10. Diagnostics

`outputs/G668/checker.py` is diagnostic only. On the exact target-coprime selector domain it checks 152,811 affine/gcd/determinant/reparametrization instances and reports PASS. A deliberately over-broad first incidence diagnostic failed `(g,h)=1`; restricting it to the exact target-coprime populated support repaired the check. This is evidence that the target selectors are logically essential and must not be erased.

**End of blind provisional.**
