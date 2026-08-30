# G202 TRACE — additive-convolution attack on balanced-semiprime residual

Date: 2026-08-30  
Durable child: `goldbach-g202-260830`  
Logical session: `s_4637dc1f60eed6eddb4ccc9b`  
Goal run: `r_f35c60e4082fdcaf899c604b`

## Scope

Task: `tasks/G202.md`. Only `outputs/G202/` was written. No Lean/lake command and no push. Shared synthesis/audit files were not edited.

## Project sources read independently

Read `00_RESEARCH_PROTOCOL.md`, G202, Routes085/086/093/097/098, and supporting local audits G165/G166/G183/G187/G188. Route086 gives on `d>1`

\[
T_N^{(d>1)}=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\log d.
\]

On `a=q_1q_2`, `c=p_1p_2` with squarefree semiprimes, `mu(a)mu(c)=+1`.

## Literature inspected

- Assing–Blomer–Li, local primary source `literature/assing_blomer_li_2005.13915.tex`: Theorem `thm1` is a smooth ternary-product / GL(2)-Hecke shifted convolution; Proposition `lem9` is a bilinear product against one Hecke coefficient; Section 7 recalls the DFI delta symbol. None is a two-sided restricted ternary-divisor theorem.
- Duke–Friedlander–Iwaniec, *A quadratic divisor problem*, Invent. Math. 115 (1994), DOI `10.1007/BF01231758`, author-hosted primary PDF: basic object `sum_{am+bn=h} tau(m)tau(n) f(am,bn)`, with complete divisor coefficients. Prime-slot restrictions are not part of the black box.
- Topacogullari, arXiv:`1506.02608`: fixed-shift and dual fixed-target `d_3 x d_2` results; three-factor decomposition is unweighted divisor structure, not arbitrary prime-slot sequences.
- Topacogullari, arXiv:`1512.05770`: uniform linear-form `d_2 x d_2` additive divisor theorem.
- Topacogullari, arXiv:`1605.02364` / IMRN 2018: generalized `d_k x d_2`, not `d_3 x d_3`.
- Pitt, Duke Math. J. 77 (1995), DOI `10.1215/S0012-7094-95-07711-4`, scope checked through ABL's exact generalization/restatement and bibliographic record: ternary divisor against automorphic/Hecke coefficients.
- Pitt, JAMS 26 (2013), DOI `10.1090/S0894-0347-2012-00750-4`: prime/Mobius against cusp-form coefficients and bilinear forms in `a(mn-1)`.
- Lau, arXiv:`2509.07556` (2025): current smoothed theorem still has shape `d_k x d_2`.
- Matomaki–Radziwill–Tao, arXiv:`1707.01315`: `d_k x d_l` and analogous Goldbach circle-method results are averaged over shifts/targets, not pointwise for every fixed even `N`.
- Ng, arXiv:`1610.04977`: ternary additive-divisor formulae of `d_3 x d_3` type occur as conjectural input to the sixth-moment problem.

Targeted search through 2026 found no primary theorem directly matching the fixed-target, two-sided, four-prime-restricted coefficient below. This is an audit result, not a theorem that no such result exists anywhere.

## Exact additive coefficient

Let `S_A(a)` be the exact one-count balanced-semiprime selector/weight on `a~A=N^t`, with prime factors in dyadic windows `q_i~Q_i`, `Q_i=N^{t/2+O(eta)}`; define `S_C(c)` analogously. If factor windows overlap, impose `q_1<q_2` / `p_1<p_2`, or use `1/2` on ordered distinct pairs; squares are excluded. For smooth shell weights,

\[
\alpha(x)=\sum_{a\mid x}S_A(a)W_A(a/A)W_B((x/a)/B)\log(x/a),
\]
\[
\beta(y)=\sum_{c\mid y}S_C(c)W_C(c/C)W_D((y/c)/D)\log(y/c).
\]

Equivalently `alpha(x)` is the exact sum over `q_1q_2b=x` in the anatomy box of the dyadic weights times `log b`, and `beta(y)` is the analogous sum over `p_1p_2d=y` times `log d`. Therefore

\[
\boxed{\mathcal B_t(N)=\sum_{x+y=N}\alpha(x)\beta(y)}
\]

(up to a one-dimensional fixed-share smooth factor, attachable to `alpha(x)` exactly). No Mobius sign remains.

Throughout `17/33<t<9/17`, `Q_i,P_i~N^{t/2}` with `t/2` about `0.258–0.265`, while `B,D~N^{1-t}` with exponent about `0.471–0.485`.

## Elementary exceptional layers

Because `t>1/2`, `B,D<A,C`. If `(a,c)=1`, solutions differ by `(b,d)=(b_0+ck,d_0-ak)`, so a fixed `(a,c)` has at most one solution in the dyadic quotient boxes.

If `a,c` share one prime `g~N^{t/2}`, then `g|N`, so there are `O_t(1)` possible `g`. Writing `a=gq`, `c=gp`, the lattice step is `~N^{t/2}` and there are `O(N^{1-3t/2})` quotient solutions per `(q,p)`. Total weighted size is `N^{1-t/2+o(1)}`, fixed-power negligible. If `a=c`, the size is `N^{1-t+o(1)}`. If `(a,c)=1` but one of the four large prime factors divides `N`, that prime has `O_t(1)` choices; the remaining `(a,c)` family has size at most `N^{3t/2+o(1)}`, and `3t/2<27/34<1`. Hence only the primitive four-varying-prime core can reach the decision scale.

## Main-term scale and legality

Each side has about `N/log^2 N` triples before its quotient log, so standard PNT smoothing gives one-sided mass `~N/log N`. The expected fixed-target local main is therefore

\[
\frac{(N/\log N)^2}{N}\asymp \frac{N}{\log^2N}.
\]

This is a heuristic/main-scale calculation, not an asymptotic theorem. Four prime restrictions supply `log^{-4}N`; `log b log d` returns `log^2N`.

Thus Route085 only needs a direct bound

\[
\mathcal B_t(N)\ll N/\log^{1+\delta}N
\]

for some `delta>0`; no power saving in `N` is necessary.

Route093 does **not** allow deleting this partial arithmetic cell's zero/major mode by complete-shell Mobius cancellation. A direct cell asymptotic or upper bound retaining its own main is legal, and its expected `N/log^2N` main would itself be subcritical.

## Black-box audit

DFI/Topacogullari `d_2 x d_2` lose all four prime-slot restrictions. Topacogullari `d_3 x d_2` has only one ternary side. Pitt/ABL require the second side to be a GL(2) Hecke coefficient. Lau 2025 remains `d_k x d_2`. MRTT is averaged over shifts/targets. The delta/circle method alone only transforms the fixed equation into Kloosterman/reciprocal sums; retaining four prime slots recreates the unresolved two-sided dispersion problem.

Domination by `d_3` is useless: `alpha(x)<=log N*d_3(x)` and similarly for `beta`, throwing away the decisive `log^{-4}N` prime density. Raw Parseval/Cauchy is also too weak: the quotient logs restore `||alpha||_2^2,||beta||_2^2` to `N^{1+o(1)}`, yielding `N^{1+o(1)}` rather than `o(N/log N)`.

## Conclusion

No nonempty interval inside `17/33<t<9/17` is certified by the audited existing fixed-target shifted-convolution/circle-method black boxes for the entire balanced-semiprime cell.

The additive viewpoint nevertheless sharpens the missing input: seek a fixed-even-`N` restricted `(P_2*1) x (P_2*1)` additive convolution theorem retaining four prime slots and saving just more than one logarithm after the exact `log b log d` weights.
