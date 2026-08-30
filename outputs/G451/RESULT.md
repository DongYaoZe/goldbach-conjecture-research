# G451 RESULT — asymmetric Vaughan removes the old endpoint, but exposes an unmatched balanced Type III cell

Date: 2026-08-30
Status: **NEGATIVE CERTIFICATE / EXACT DECOMPOSITION-LEVEL OBSTRUCTION. No new beta interval certified. Goldbach remains OPEN.**

Target only:

\[
r=1,\qquad \tau=\beta,\qquad
Q=N^{1/2},\qquad P=N^\beta,\qquad
\frac{9}{16}<\beta<\frac{7}{12}.
\]

Route188 is taken as certified: standard symmetric Vaughan + Irving Lemma 3.1 is exhausted at `beta=9/16`. At the hostile top its binding bilinear shadow is

\[
Q^{5/4}P^{2/3}=N^{73/72},
\]

so only an additional

\[
\boxed{N^{-1/72}=P^{-1/42}}
\]

would be needed there.

## 1. A genuinely different Vaughan decomposition works structurally

Helfgott's literal two-parameter Vaughan identity is

\[
\Lambda
=\mu_{\le U}*\log
-\Lambda_{\le V}*\mu_{\le U}*1
+1*\mu_{>U}*\Lambda_{>V}
+\Lambda_{\le V}.
\]

Choose the asymmetric cutoffs

\[
\boxed{U=P^{2/5},\qquad V=P^{5/8}}.
\]

Then:

- `A=mu_{<=U}*log` is Type I. Irving Lemma 3.4 gives
  \[
  A\ll N^{o(1)}(P+Q^{3/2}U),
  \]
  and at `beta=7/12`, `Q^{3/2}U=N^{59/60}`. Thus A has fixed power saving over the entire target strip.
- `C=1*mu_{>U}*Lambda_{>V}` is empty on `n\asymp P`, because `U V=P^{41/40}>2P` for large P.
- `D=Lambda_{<=V}` has no support on `n\asymp P` because `V=o(P)`.

So the old mandatory symmetric Type-II endpoint is **actually removed**. The only remaining non-Type-I term is

\[
B=\mu_{\le P^{2/5}}*\Lambda_{\le P^{5/8}}*1.
\]

This is the main structural conclusion of G451: Route188's `9/16` wall is not forced by Vaughan's identity itself; an asymmetric choice moves the obstruction from Type II to Type III.

## 2. Exact new obstruction: a balanced reciprocal Type III cell

The B term necessarily contains the dyadic cell

\[
d\asymp \ell\asymp k\asymp P^{1/3}.
\]

On a fixed Route125 material-frequency/gcd-descent layer it has the literal reciprocal form

\[
\boxed{
T_q(K)=
\sum_{d\asymp P^{1/3}}
\sum_{\ell\asymp P^{1/3}}
\sum_{k\asymp P^{1/3}}
\mu(d)\Lambda(\ell)c(k)
 e_q\!\left(K\overline{d\ell k}\right)
}
\]

with primitive squarefree `q\asymp Q`, fixed K on each descent layer, and only divisor/logarithmic coefficient losses.

Every partition of the three inverse factors into two nonempty groups is exactly

\[
P^{1/3}\times P^{2/3}.
\]

Hence any bilinear regrouping returns the Route188 shadow and cannot cross `beta=9/16`. A proof beyond the wall must retain genuine three-factor cancellation.

## 3. Literal theorem audit

### Irving higher moments

Regrouping the Type III cell into two variables gives precisely the already-certified `P^{2/3} x P^{1/3}` endpoint. Route188's all-integer-k audit therefore applies verbatim. No fixed saving survives for `beta>9/16`.

### Bourgain–Garaev, arbitrary modulus

Their explicit residue-ring bilinear theorem can be applied after grouping to lengths

\[
N_1=P^{1/3},\qquad N_2=P^{2/3}.
\]

Optimizing its literal integer moments in the present strip gives `k_1=2,k_2=1` and only a `Q^{-\beta/6+o(1)}` saving. Consequently

\[
\sum_{q\sim Q}|T_q(K)|
\ll N^{1/2+11\beta/12+o(1)},
\]

which is `o(N)` only for

\[
\beta<\frac6{11}<\frac9{16}.
\]

So the arbitrary-modulus BG bilinear theorem is quantitatively too weak.

Their prime-field multilinear theorem `thm:Kloost 1/2` has exactly the desired three-inverse phase, but assumes **prime modulus** and gives only an existential `p^{-\delta(\varepsilon,3)}`. G451 needs the full primitive-squarefree q-family; moreover a direct pointwise summation would require `\delta>2\beta-1`, i.e. at least `1/8` at the wall and `1/6` at the hostile top. The theorem states no such quantitative lower bound.

The arbitrary-modulus Bourgain lemma in the residue-ring paper instead uses a theorem-selected number `k=k(\gamma)` of **unweighted sets** satisfying projection non-concentration at every large divisor and gives only existential `q^{-\tau(\gamma)}`. It is not a literal theorem for the present weighted three-factor cell. A higher-order Heath–Brown identity does not by itself supply the missing factor-count, weight, projection, and quantitative-q-average hypotheses.

### Bettin–Chandee

This interface can be made literal after collapsing the Type III coefficient and keeping the material-frequency average `H\asymp P/Q`. After the already-certified Poisson restoration `H^{-1}`, their theorem yields

\[
P^{19/20}Q+P Q^{7/8}.
\]

These correspond to

\[
N^{1/2+19\beta/20},\qquad N^{7/16+\beta}.
\]

The first requires `beta<10/19`, below the target; the second is exactly critical at `beta=9/16`. Thus Bettin–Chandee does not exploit the third inverse factor strongly enough.

### Wright fixed-R Kloosterman fractions

With `R=1`, `A=H=P/Q`, `M=P`, `N=Q`, and after `H^{-1}` restoration, Wright's displayed theorem gives five terms

\[
P Q^{7/8},\quad
P^{3/4}Q^{9/8},\quad
P^{21/20}Q^{9/10},\quad
P^{13/20}Q^{13/10},\quad
P^{1/2}Q^{11/8}.
\]

The third already requires `beta<11/21`; the fourth requires `beta<7/13`. Both are below `9/16`. Hence Wright also gives no new interval.

### Heath–Brown / Polymath Type III

For the present prime-sum length `x=P`, the modulus is

\[
Q=P^{1/(2\beta)}\in(P^{6/7},P^{8/9}).
\]

Polymath's literal Type III theorem has modulus scale

\[
d\lessapprox x^{1/2+2\varpi},\qquad \varpi<1/12,
\]

hence at most `x^{2/3+o(1)}`, and additionally restricts to special densely-divisible modulus sets. There is therefore **no modulus-scale overlap** with G451 before any coefficient issue is considered.

## 4. Conclusion

No nonempty interval in

\[
\frac9{16}<\beta<\frac7{12}
\]

is certified by the literal primary theorems audited here.

The useful advance is an exact relocation of the obstruction:

\[
\boxed{
\text{symmetric Type-II wall}
\quad\longrightarrow\quad
\text{balanced weighted Type-III reciprocal cell}
}
\]

via the concrete asymmetric choice `U=P^{2/5}`, `V=P^{5/8}`.

The next theorem actually needed is therefore precise: a **q-averaged, general primitive-squarefree-modulus, weighted trilinear reciprocal estimate** for

\[
P^{1/3}\times P^{1/3}\times P^{1/3}
\]

that keeps all three inverse factors rather than collapsing two of them. At the hostile top it must improve the Route188 bilinear shadow by

\[
\boxed{P^{-1/42-\varepsilon}}
\]

(or provide any fixed additional power sufficient to open a smaller interval immediately above `9/16`).

Goldbach remains open. No Lean/lake was run. No push was performed.
