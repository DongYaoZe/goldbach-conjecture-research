# G668 RESULT — blind hostile certification and strengthening of G659 H4 incidence deletions

Date: 2026-08-31  
Durable child: `goldbach-g668-260831`  
Logical session: `s_e10d06a1fd44009c7e9d569e`

## Verdict

\[
\boxed{\textbf{INDEPENDENT HOSTILE PASS + STRICT STRUCTURAL STRENGTHENING}}
\]

G668 was executed as the required strict-blind duplicate of G659. Before the provisional result was frozen, G668 did **not** read `outputs/G659`, Route321, Route325/328, or their forbidden derivatives. The blind provisional was frozen read-only with SHA-256

```text
57D5BA283C3455AC15B756E22FAD80341259B19AFB8516BEA0E810AE67D95D38  PROVISIONAL.md
```

Only afterward were G659 and the later parent routes opened for comparison.

The hostile replay independently confirms both G659/Route321 structural incidence deletions:

1. a sufficiently thin nonzero determinant neighborhood is arbitrary-log negligible;
2. sufficiently large same-side gcd layers are arbitrary-log negligible;

and proves a stronger statement not present in G659/Route321:

> after peeling the **exact** same-side gcds
> \[
> g=(E,E'),\qquad h=(n,n'),
> \]
> one has `r=ghs`, and the **primitive determinant** is `-c_2s`; the entire range
> \[
> 0<|s|\le T(\log N)^{-B(A)}
> \]
> is arbitrary-log negligible by incidence counting alone.

Thus G668 deletes a larger geometric set than the raw G659 band `0<|r|<=T L^{-B}`: raw `r` may itself be macroscopic while the reduced determinant parameter `s=r/(gh)` is still logarithmically small.

No Möbius cancellation is used in any of these deletions. No positive norm is taken before them. The four physical Möbius signs survive in exact reduced form. The medium/large primitive-determinant bulk remains OPEN, so neither H4 nor Goldbach is closed.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Exact inherited packet

The blind proof starts from hostile-certified Routes287 and 302 and the exact Route308/G647 tau-Plancherel packet.

Fix one adversarial target and one unconditional hard target-gcd state `(d,e)`. G668 uses only Route287's unconditional power-large target-gcd deletion during the blind proof:

\[
\boxed{de<Y^\eta}
\]

for arbitrarily small fixed `eta`; it does not use the then-conditional `d/e` Möbius-BV gate.

For fixed descended

\[
k\asymp K/e,
\]

one smooth affine fibre is

\[
\boxed{
E_t=E_*+at,\qquad n_t=n_*-kt,\qquad kE_t+an_t=c_2,
}
\]

with

\[
\boxed{T\asymp Y/(dK).}
\]

Tau-Plancherel gives the exact off-diagonal sign

\[
\boxed{
\mu(E_t)\mu(E_{t+r})\mu(n_t)\mu(n_{t+r}),
}
\]

and

\[
E_{t+r}=E_t+ar,
\qquad
n_{t+r}=n_t-kr,
\]

\[
\boxed{
E_tn_{t+r}-E_{t+r}n_t=-c_2r.
}
\]

The number of descended `k` values is

\[
M\asymp K/e,
\]

so the natural unsaved mean-square incidence scale is

\[
\boxed{
MT^2\asymp \frac{Y^2}{d^2eK}.
}
\]

All statements below remain on the exact populated selector domain. In particular the proof retains:

- squarefree/nonzero Möbius support at both endpoints;
- `(a,k)=1`;
- `(a,E_t)=1` and the endpoint analogue;
- `(k,n_t)=1` and the endpoint analogue;
- target coprimality such as `(E_t,c_2)=1`;
- the target sieve `(n_t,c)=1` and its shifted endpoint analogue;
- `(de,E_tn_t)=1` and the shifted analogue;
- both physical support/localizer conditions;
- the actual `m`-dependent punctured-tau Fourier-overlap kernel.

After the legal `J(A),D(A)` puncture/localizer choices are fixed, all absolute smooth/log/Fourier bookkeeping in an incidence deletion costs only a fixed power `L^{C_*(A)}`, `L=log N`. The incidence thresholds below are chosen only after that budget is known.

**Classification:** hostile-certified / parent-checked project input.

---

## 2. Exact same-side gcd anatomy

For one nonzero off-diagonal tuple abbreviate

\[
E=E_t,\quad E'=E_{t+r},\quad n=n_t,\quad n'=n_{t+r},
\]

and define

\[
\boxed{g=(E,E'),\qquad h=(n,n').}
\]

Since

\[
E'-E=ar
\]

and `(a,E)=1`,

\[
\boxed{g=(E,r).}
\]

Likewise, `(k,n)=1` follows from the inherited unit selectors and the equation `kE+an=c_2`; with `n'-n=-kr`,

\[
\boxed{h=(n,r).}
\]

If a prime divided both `g` and `h`, it would divide `E` and `n`, hence `c_2=kE+an`, contradicting `(E,c_2)=1`. Therefore

\[
\boxed{(g,h)=1,\qquad gh\mid r.}
\]

Write uniquely

\[
\boxed{r=ghs,\qquad s\ne0.}
\]

On nonzero four-Möbius support the four entries are squarefree. Hence `g,h` are squarefree and

\[
E=gX,\qquad E'=gX',\qquad n=hY,\qquad n'=hY'
\]

with

\[
\boxed{(X,X')=(Y,Y')=1.}
\]

The common same-side signs square out algebraically:

\[
\boxed{
\mu(E)\mu(E')=\mu(X)\mu(X'),
}
\]

\[
\boxed{
\mu(n)\mu(n')=\mu(Y)\mu(Y').
}
\]

This is exact factorization, not cancellation; no sign has been spent.

The shifted differences reduce to

\[
\boxed{X'-X=ahs,}
\]

\[
\boxed{Y'-Y=-kgs.}
\]

Dividing the original determinant by `gh` yields

\[
\boxed{
XY'-X'Y=-c_2s.
}
\]

This is the primitive determinant exposed by G668.

**Classification:** `proved_lemma`.

---

## 3. Exact `(g,h)` layer incidence

Fix `k` and one exact same-side gcd pair `(g,h)`. Every tuple in that layer obeys

\[
g\mid E_*+at,
\qquad
h\mid n_*-kt,
\qquad
gh\mid r.
\]

Because `(a,g)=1`, the first congruence determines at most one residue class of `t mod g`. Because `(k,h)=1`, the second determines at most one residue class of `t mod h`. Since `(g,h)=1`, CRT determines at most one class modulo `gh`.

Both endpoints lie in an `O(T)` fibre window. Therefore the exact layer contains at most

\[
\boxed{
O\!\left(\left(\frac{T}{gh}+1\right)^2\right)
}
\]

incidences per `k`.

The main density is genuinely

\[
\boxed{1/(g^2h^2),}
\]

not a divisor-count or `N^{o(1)}` loss.

This joint exact-layer estimate is cleaner than treating the E-side and n-side gcd tails as unrelated one-dimensional events.

**Classification:** `proved_lemma`.

---

## 4. Large same-side gcd deletion — independent PASS of G659, with stronger joint accounting

Let `G>=2`. Sum the exact-layer estimate over coprime `g,h` with `max(g,h)>=G` and `gh=O(T)`:

\[
\begin{aligned}
\#\{\max(g,h)\ge G\}
\ll M\Bigg(&
T^2\sum_{\max(g,h)\ge G}\frac1{g^2h^2}
+T\sum_{gh\ll T}\frac1{gh}
+\#\{gh\ll T\}
\Bigg).
\end{aligned}
\]

The elementary bounds

\[
\sum_{\max(g,h)\ge G}\frac1{g^2h^2}\ll G^{-1},
\]

\[
\sum_{gh\le T}\frac1{gh}\ll (\log(2T))^2,
\]

\[
\#\{(g,h):gh\le T\}\ll T\log(2T)
\]

give

\[
\boxed{
\#\{\max(g,h)\ge G\}
\ll
M\left(\frac{T^2}{G}+T(\log(2T))^2\right).
}
\]

Relative to the natural scale `MT^2`,

\[
\boxed{
O\!\left(G^{-1}+\frac{(\log(2T))^2}{T}\right).
}
\]

The maintained hard fibre is longer than every fixed polylogarithm required by the tau ledger. Hence for each requested `A`, after fixing the final localizer/Fourier budget, choose

\[
G=L^{B_g(A)},
\qquad
B_g(A)>A+C_*(A)+10.
\]

Then

\[
\boxed{
g\ge L^{B_g(A)}\quad\text{or}\quad h\ge L^{B_g(A)}}
\]

is arbitrary-log negligible without Möbius cancellation.

Thus G659/Route321's large same-side-gcd deletion receives an independent hostile **PASS**. G668 additionally records the useful reciprocal-square exact-layer density.

**Hostile boundary:** counting does not justify setting `g=h=1`, nor does it delete every fixed/polylogarithmic nontrivial layer. The small layers must remain in the theorem target.

**Classification:** `proved_lemma`; independent PASS and strengthening of G659 accounting.

---

## 5. Small **primitive** determinant deletion — strict strengthening of G659

G659 counts the raw small-shift band `0<|r|<=R`, whose volume is `O(MTR)`. G668 instead counts

\[
\boxed{s=r/(gh)}
\]

after exact same-side gcd peeling.

Fix `k,g,h,s`. Then `r=ghs` is fixed, and the two same-side divisibility constraints place `t` in at most one residue class modulo `gh`. Hence

\[
\#\{1\le |s|\le S\}
\ll
M\sum_{1\le |s|\le S}
\sum_{gh\ll T/|s|}
\left(\frac{T}{gh}+1\right).
\]

Using

\[
\sum_{gh\le X}\frac1{gh}\ll(\log(2X))^2,
\qquad
\#\{gh\le X\}\ll X\log(2X),
\]

one obtains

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
O\!\left(
\frac{S}{T}(\log(2T))^2
+
\frac{(\log(2T))^2}{T}
\right).
}
\]

Choose

\[
S=T L^{-B_s(A)},
\qquad
B_s(A)>A+C_*(A)+12.
\]

Then the entire nonzero primitive-determinant band

\[
\boxed{
1\le |s|\le T L^{-B_s(A)}
}
\]

is arbitrary-log negligible. Since

\[
XY'-X'Y=-c_2s,
\]

this is precisely

\[
\boxed{
0<|XY'-X'Y|
\le
|c_2|T L^{-B_s(A)}.
}
\]

This is strictly stronger than the raw G659 band

\[
0<|c_2r|\le |c_2|T L^{-B}.
\]

Indeed a tuple can have raw `r=ghs` well outside the raw thin neighborhood while the reduced `s` remains small because of its same-side common divisors.

Any fixed-power subrange `|s|<=T^{1-delta}` is power-negligible by the same count.

**Hostile boundary:** no such incidence saving exists for the macroscopic primitive bulk `|s|asymp T`; a fixed-density determinant range remains genuinely analytic. A fixed `|s|>=T/L^C` threshold with `C` independent of the requested final `A` is not an arbitrary-log deletion for all `A`.

**Classification:** new `proved_lemma`; strict strengthening of G659/Route321.

---

## 6. Clean surviving geometry

For each final requested `A`, after fixing the tau/localizer log ledger and then `B_g(A),B_s(A)`, the off-diagonal may be restricted at arbitrary-log cost to

\[
\boxed{
1\le g,h<L^{B_g(A)},\qquad(g,h)=1,
}
\]

and

\[
\boxed{
r=ghs,\qquad |s|>T L^{-B_s(A)}.
}
\]

The exact primitive four-entry geometry is

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\]

\[
\boxed{(X,X')=(Y,Y')=1,}
\]

\[
\boxed{X'-X=ahs,\qquad Y'-Y=-kgs,}
\]

\[
\boxed{XY'-X'Y=-c_2s,}
\]

and the physical sign remains

\[
\boxed{
\mu(X)\mu(X')\mu(Y)\mu(Y').
}
\]

with all target-sieve/gcd/localizer selectors retained.

Large-gcd and small-primitive-determinant deletions were both performed absolutely **before** any positive norm, so no sign has been consumed or illegally reused.

**Classification:** `proved structural reduction`.

---

## 7. Clean growing-coefficient two-Möbius theorem target

Fix surviving `E,E'` and nonzero `r`. Since `(a,E)=1`, the endpoint equation gives one residue

\[
\kappa\equiv c_2\overline E\pmod a.
\]

Write

\[
k=\kappa+aj,
\]

\[
q_E=\frac{c_2-\kappa E}{a},
\qquad
q_{E'}=\frac{c_2-\kappa E'}{a}.
\]

Then exactly

\[
\boxed{n=q_E-Ej,\qquad n'=q_{E'}-E'j,}
\]

\[
\boxed{E'q_E-Eq_{E'}=c_2r.}
\]

Now impose the **exact** n-side same-side gcd `h=(n,n')`. Since `(E,h)=1` and `h|r`, `h|n` fixes one class

\[
j\equiv j_0\pmod h.
\]

Put

\[
j=j_0+h\ell,
\]

\[
Q_E=\frac{q_E-Ej_0}{h},
\qquad
Q_{E'}=\frac{q_{E'}-E'j_0}{h}.
\]

Then

\[
\frac nh=Q_E-E\ell,
\qquad
\frac{n'}h=Q_{E'}-E'\ell.
\]

Write `E=gX`, `E'=gX'` and define

\[
u=g\ell.
\]

The two remaining n-side Möbius forms are

\[
\boxed{
Y(u)=Q_E-Xu,\qquad
Y'(u)=Q_{E'}-X'u,\qquad
u\equiv0\pmod g.
}
\]

Their growing coefficients are coprime:

\[
\boxed{(X,X')=1,}
\]

and their primitive affine determinant is

\[
\boxed{X'Q_E-XQ_{E'}=c_2s.}
\]

Exact gcd peeling gives

\[
\boxed{(Y(u),Y'(u))=1,}
\]

and the squarefree signs satisfy

\[
\boxed{
\mu(n)\mu(n')=\mu(Y(u))\mu(Y'(u)).
}
\]

The small progression condition

\[
\boxed{u\equiv0\pmod g}
\]

is part of the exact geometry and cannot be silently removed.

### Weakest parent-safe missing theorem

Let `W_phys` denote the exact coefficient obtained by pulling back the real physical support/log factors and the punctured tau Fourier-overlap kernel. It depends on the physical products

\[
m=de\,kE,\qquad m'=de\,kE',
\]

and must not be replaced by an arbitrary independent weight unless separately justified.

A sufficient missing input is an arbitrary-log bound, relative to

\[
\boxed{MT^2=Y^2/(d^2eK),}
\]

for the exact cleaned signed aggregate

\[
\boxed{
\sum_{\substack{g,h<L^{B_g(A)}\\(g,h)=1}}
\sum_{\substack{X,X',s\ \mathrm{physical\ support}\\
X'-X=ahs,\ |s|>T L^{-B_s(A)}}}
\mu(X)\mu(X')
\sum_{\substack{u\equiv0\ (g)\\
Y=Q_E-Xu,\ Y'=Q_{E'}-X'u}}
\mu(Y)\mu(Y')
W_{\rm phys}(u).
}
\]

The summation domain must retain, not average away:

- fixed adversarial target `c,c_2`;
- all `(d,e)` target-gcd selectors;
- endpoint squarefree selectors;
- `(de,En)=(de,E'n')=1`;
- `(E,c_2)=(E',c_2)=1`;
- `(a,E)=(a,E')=(a,k)=(k,c_2)=1` in their exact inherited sense;
- target sieve `(n,c)=(n',c)=1`, equivalently its reduced form after exact `h` extraction;
- exact `g=(E,E')`, `h=(n,n')` and thus `(X,X')=(Y,Y')=1`;
- `u=0 mod g`;
- the physical factor/ratio support and one-count selectors;
- the actual `m`-dependent Fourier-overlap kernel.

It is analytically preferable to keep `(g,h)` aggregated with their natural reciprocal-square incidence density rather than take a worst-case bound over all retained layers and pay their raw count.

This target is a **growing-coefficient two-Möbius affine correlation theorem inside the exact physical aggregate**, not generic four-point Chowla and not a free fixed-coefficient two-point theorem.

**Status:** `open`.

---

## 8. Comparison with G659 and current parent frontier

The blind provisional was frozen before this comparison.

### G659 / Route321

G659 proves:

- raw small `r` deletion;
- large E-side or n-side same-side gcd deletion;
- the growing-coefficient `j` reparametrization.

G668 independently rederives all three and therefore gives the requested hostile replay. No counterexample to G659's structural claims was found.

G668 strengthens them by:

1. proving the **joint exact-layer** count
   \[
   O((T/(gh)+1)^2)
   \]
   and reciprocal-square density;
2. extracting `r=ghs` with `(g,h)=1`;
3. proving the stronger small **primitive** determinant deletion in `s`;
4. deriving the reduced coprime-slope two-Möbius form with the exact small progression `u=0 mod g`.

Thus the Route321 structural incidence component is suitable for promotion from one-child candidate to independently hostile-replayed status, with the G668 strengthening added. The open analytic theorem remains open.

### Later Route326 / Route328

After the blind freeze, G668 also checked the later hostile-certified Route326. That route makes the large-`d/e` target-sieved Möbius-BV deletion unconditional. G668's incidence proofs are internal to each surviving fixed `(d,e)` state and never use the old conditional ratio theorem. Therefore they remain valid verbatim on the narrower current Route328 ordinary-H4 survivor.

If parent integration uses the current frontier, the final cleaned theorem should therefore be intersected with Route326's surviving ratio sector; no change to the G668 incidence proofs is required.

Route322 concerns the exceptional short-`v` branch and does not alter this ordinary linked packet.

---

## 9. Exact finite diagnostic

`outputs/G668/checker.py` is diagnostic only. It verifies the gcd/determinant/reparametrization identities on 152,811 populated finite configurations.

A first intentionally over-broad incidence sample failed `(g,h)=1` because it included points that violated the exact target-coprime selectors. Restricting to the true populated selector domain repaired the diagnostic. Final output includes

```text
identity/reparam cases: 152811
incidence diagnostic tuples: 358202
G668 checker: PASS
```

This failed-then-repaired diagnostic is itself useful hostile evidence: the target-coprime selectors are essential hypotheses and must remain visible in any parent theorem statement.

No finite computation is used as proof of an infinite claim.

---

## 10. Claim classification

| Claim | G668 status |
|---|---|
| Route287/302/308 exact starting packet | **hostile-certified / parent-checked input** |
| G659 raw small nonzero determinant band | **independent PASS** |
| G659 large same-side gcd deletion | **independent PASS** |
| `g=(E,E')=(E,r)` | **proved_lemma** |
| `h=(n,n')=(n,r)` | **proved_lemma** |
| `(g,h)=1`, `r=ghs` | **proved_lemma** |
| exact same-side sign squaring | **proved_lemma** |
| joint exact layer density `O((T/(gh)+1)^2)` | **new proved_lemma** |
| large `max(g,h)>=L^{B_g(A)}` tail | **proved arbitrary-log deletion** |
| primitive determinant `XY'-X'Y=-c_2s` | **new proved_lemma** |
| `0<|s|<=T L^{-B_s(A)}` | **new arbitrary-log deletion / strict strengthening** |
| all nontrivial gcd layers removable | **NO / not claimed** |
| all nonzero determinant layers removable | **NO / not claimed** |
| reduced two-Möbius forms with coprime slopes and `u=0 mod g` | **new proved_lemma** |
| surviving exact growing-affine two-Möbius aggregate | **OPEN** |
| Route326 compatibility | **PASS as post-freeze project comparison** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance and source policy

Blind project inputs:

```text
dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5  Route287
de9160f8ab8fc9f9a622afbbfa88154ec71ffa5af5daa20e6b7ff6095f89a17d  Route302
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530  Route308
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  G647 RESULT
```

Post-freeze comparison:

```text
1d590c75a93787422b729dfaa9ad00300eaaf3a4b6b076cce6d5898d3e9ac966  G659 RESULT
4a56d15bdda2f08c20f0d47dc9be529c2a6b3a38c116e38ed0a0a17f781b3c94  Route321
c7a2af0eec1a258f5303c278f8f6f4dd34a7a4739999321e4502f260906922c9  Route326
5391dbd1cf5bf5180c34b6327fa654642dfe9c2f4aa3a0c1693f870630d14bd4  Route328
```

No external analytic theorem is newly used positively in G668's incidence proofs. The only new positive statements are elementary exact algebra, CRT counting, and divisor-hyperbola estimates proved directly above. Therefore no additional literature theorem is being silently imported.

No withdrawn/corrected theorem is used positively. No target averaging is used.

---

## Bottom line

G668 supplies the strict-blind hostile replay requested for G659 and confirms the two Route321 incidence deletions. More importantly, exact same-side gcd peeling reveals a stronger invariant:

\[
\boxed{
r=ghs,\qquad
XY'-X'Y=-c_2s,
}
\]

with

\[
\boxed{(g,h)=1,\quad (X,X')=(Y,Y')=1.}
\]

The large same-side gcd tails and the logarithmically thin **primitive** determinant neighborhood can both be removed absolutely before any sign is spent. The remaining ordinary H4 problem is therefore a cleaner macroscopic primitive-determinant growing-coefficient two-Möbius physical aggregate, still with all exact target-sieve/localizer selectors and outer endpoint Möbius signs present.

This is a real structural narrowing, not a proof of H4 or Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
