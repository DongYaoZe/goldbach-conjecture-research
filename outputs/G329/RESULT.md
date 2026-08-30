# G329 RESULT — independent audit of matched-moving-shift H3 reduction

## Verdict

**The matched-moving-shift H3 reduction is correct.** Preserving the exact selector signs through a legitimate share-first vdC/TT* step yields
\[
\boxed{
C_h(N)=\sum_{y=1}^{N-2-h}
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h).
}
\]
The endpoint range above is exact. No averaging over the adversarial fixed even target `N` occurs.

The exact signed `q,r` expansion is
\[
\boxed{
C_h(N)=
\sum_{\substack{q,m,r,n\ge1\\rn-qm=h\\qm\le N-2-h}}
c_R(q)c_R(r)\mu(m)\mu(n)
\Lambda(N-qm)\Lambda(N-rn).
}
\]
Thus the `c_R(q)c_R(r)` signs are not lost; once grouped by the physical shares, they push forward coefficientwise to `nu_R(y)nu_R(y+h)`. The genuine new averaging variable is the additive-share difference `h`, not an independent selector-modulus family.

Goldbach remains **OPEN**.

## Exact Fejer/vdC normalization

Put
\[
M=N-2,
\qquad
a_y=\nu_R(y)\Lambda(N-y),\quad 1\le y\le M,
\]
and extend `a_y` by zero. For `1<=H<=M`, define
\[
C_h=\sum_{y=1}^{M-h}a_{y+h}\overline{a_y}.
\]
Then the zero-extension Cauchy/Fejer argument gives
\[
\boxed{
|\mathcal P_R(N)|^2
\le {N+H-3\over H}
\left[
C_0+2\Re\sum_{h=1}^{H-1}\left(1-{h\over H}\right)C_h
\right].
}
\tag{1}
\]
The normalized Fejer weight is exactly
\[
w_H(h)=1-h/H.
\]
There is no hidden endpoint error: the endpoint bookkeeping is exactly the truncation `y<=N-2-h` together with the Cauchy factor `N+H-3`.

The diagonal is
\[
C_0(N)=\sum_{y=1}^{N-2}\nu_R(y)^2\Lambda(N-y)^2.
\]
Using `|nu_R|<=1`, `Lambda(n)^2<=(log N)Lambda(n)`, and the elementary Chebyshev bound `psi(N)<<N`,
\[
\boxed{C_0(N)\ll N\log N.}
\tag{2}
\]

## Weakest h-average bound sufficient for o(N/log N)

Write `L=log N`. If
\[
H/L^3\to\infty,
\qquad H=o(N),
\]
then (2) makes the diagonal contribution in (1) `o(N^2/L^2)`.

Therefore the weakest natural h-average interface directly supplied by this vdC step is a **one-sided signed Fejer estimate**:
\[
\boxed{
\sum_{h=1}^{H-1}\left(1-{h\over H}\right)C_h(N)
\le \varepsilon_N{NH\over L^2},
\qquad \varepsilon_N\to0,
}
\tag{3}
\]
uniformly for every sufficiently large fixed even `N`. Equation (3) implies
\[
\mathcal P_R(N)=o(N/L).
\]
Because the `C_h` are signed, an absolute h-average is stronger than logically necessary.

A convenient stronger sufficient theorem is
\[
\sum_{1\le h<H}|C_h(N)|=o(NH/L^2).
\tag{4}
\]
For a power-log gain `P_R(N)<<N/L^{1+delta}`, it is enough that
\[
\sum_{h<H}|C_h(N)|\ll NH/L^{2+2\delta}
\tag{5}
\]
and
\[
H\gg L^{3+2\delta}.
\tag{6}
\]
Hence Route131's recorded choice `H=L^K`, `K>=4+2delta`, is valid but nonminimal: it follows from the crude pointwise diagonal `C_0<=NL^2`. The sharper elementary estimate (2) lowers the required exponent by one logarithm.

## q-dependent Type-I restoration before squaring

Route118's survivor deletes, for each selector `q`, the actual-modulus Type-I range
\[
{d\over(d,q)}\le (N/q)^{1/2}(\log(N/q))^{-B}.
\]
Writing `d=ga`, `q=gb`, `(a,b)=1`, the equation `dk+qm=N` becomes
\[
ak+bm=N/g.
\]
Thus `m` lies in one residue class modulo `a`, of length at most `X_q=N/q`; the `log k` weight has total variation `O(log N)`.

The primary input is Murty--Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, p.115 (citing Siebert--Wolke, Corollary 1): for every `A>0` there is `B=B(A)` such that
\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\pmod a}\max_{Y\le X}
\left|\sum_{m\le Y\atop m\equiv r\,(a)}\mu(m)\right|
\ll_A X(\log X)^{-A}.
\]
It maximizes over **all** residue classes, so the possibly nonprimitive class causes no hypothesis failure. The gcd splitting costs only divisor factors of `q`, already absorbed by Route118's selector coefficient ledger. Thus the q-dependent Type-I deletion plus high-q tail is an arbitrary-log pointwise error in the complete signed aggregate.

Therefore:

\[
\boxed{\text{Restoring the Type-I pieces before squaring is legal.}}
\]

If `T_R(N)` is the q-dependent survivor, then for every requested `A`,
\[
\mathcal P_R(N)=T_R(N)+O_A(NL^{-A}).
\]
Since `|P_R(N)|<=psi(N)<<N`, this restoration is negligible at the `o(N/L)` target and even after squaring when done once at the whole-aggregate level.

The important limitation is:

\[
\boxed{\text{The same first-moment BV theorem does not justify termwise restoration inside }C_h.}
\]
After TT*/vdC, the cross terms couple two q/d systems and would require a new paired, h-uniform theorem. The correct order is: **restore the full signed aggregate first, then square/difference**.

## Independent duplicate comparison with G308

G329's independent derivation was frozen before reading G308:

`INDEPENDENT_DERIVATION.md`

SHA-256:
`e284639cb5d867a5897c62103694bd6db1990b6804a62c762bddf4efbaca3166`.

Only after that freeze were G308's `RESULT.md` and `TRACE.md` opened.

The two derivations agree on:

- exact signed selector pushforward;
- the matched-moving-shift `C_h(N)`;
- `h=z-y` as the genuine new averaging source;
- legality of restoring the already-paid q-dependent Type-I aggregate before squaring;
- absence of a currently audited closure theorem for the fixed-N matched shift.

G329 sharpens G308 in two places:

1. the exact zero-extension normalization is `(N+H-3)/H` with endpoint `1<=y<=N-2-h`; G308's `(N+H)/H` is a harmless coarse upper bound;
2. `C_0<<N log N` lowers the sufficient power-gain condition from G308's `K>=4+2delta` to `K>=3+2delta` up to the standard strict/little-o margin.

G308 already remarks that a signed Fejer average is weaker than its absolute theorem interface; G329 makes that weakest one-sided condition explicit in (3).

No substantive contradiction with G308 was found.

## Exact checker and classification

`vdC_selector_checker.py` exactly verifies on several finite examples:

- `nu_R=c_R*mu`;
- the full signed q,r expansion of `C_h`;
- the Fejer energy identity with endpoints;
- the Cauchy/vdC inequality.

`CHECK_OUTPUT.txt` reports `ALL EXACT CHECKS PASS`.

Classification:

- matched-shift reduction: **proved_lemma**;
- exact Fejer/vdC normalization: **proved_lemma**;
- selector-sign preservation: **proved_lemma**;
- Type-I restoration before squaring: **legal**, using the cited maximal Möbius-BV input plus Route118's coefficient ledger;
- termwise restoration after squaring: **not justified** by that input;
- theorem (3)/(4)/(5): **open premise**;
- Goldbach conjecture: **OPEN**.
