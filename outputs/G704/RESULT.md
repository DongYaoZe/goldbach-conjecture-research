# G704 RESULT — hostile duplicate/source audit of U1 Stage-B short-shift and anisotropic ternary reduction

Date: 2026-08-31  
Durable child: `goldbach-g704-260831`  
Logical session: `s_83e0de66cbcb296ebb39da95`

## Verdict

**PASS WITH PRECISION REPAIR / NO SOURCE-LEGAL STAGE-B EXTRA LOG FOUND.**

G704 independently reconstructed the Stage-B geometry before reading Route347/G689, froze that reconstruction as `PRECHECK.md`, and then audited the candidate against primary sources.

The main Route347/G689 geometry survives:

\[
\boxed{T\asymp G^2/P},
\qquad
\boxed{A,B\asymp P/G},
\qquad
\boxed{A p_1-Bp_2=c n}.
\]

On the strict U1 equality strip
\[
\frac9{16}<\beta<\frac7{12},
\]
one has
\[
\boxed{T<G^{1/2}},
\]
with equality only at the excluded lower endpoint, and the slopes are genuinely polynomial:
\[
\boxed{P^{1/3}<A,B<P^{3/7}}
\]
at exponent level, with fixed margins on every compact strict substrip.

However, the classical Perelli--Pintz comparison needs a precision repair. Their shift variable is a **literal additive prime shift**, while the U1 product energy produces sparse dilated shifts `Bt` and `At`, not the normalized parameter `t` itself. Since
\[
BT\asymp AT\asymp G,
\qquad
B,A\asymp P/G,
\]
the physical shifts have cardinality `T` across a span of size `G`, with spacing of order `P/G`. In the strict strip,
\[
A,B>G^{1/2}>T.
\]
Thus a square-root-length interval of literal shifts contains at most `O(1)` physical shifts, whereas using Perelli--Pintz on the full `G`-span and then restricting by positivity incurs a polynomial sparsity loss `A` or `B`, which cannot be absorbed by fixed logarithmic savings.

So the candidate conclusion remains correct -- classical centered shift mean-square technology does not attach -- but **not solely because `T<G^{1/2}`**. The source-safe obstruction is the combination of:

1. sub-square-root cardinality `T`;
2. polynomial dilation/sparsity `A,B`;
3. unequal affine slopes;
4. the exact conditioned physical weight.

The modern finite-complexity/short-interval sources audited below are also only near-matches. Bienvenu permits polylogarithmically growing coefficients, not `P^{1/3+}` coefficients. Matomäki--Shao--Tao--Teräväinen reaches `X^{5/8+eps}` short intervals with strong discorrelation, but its finite-complexity prime-pattern theorem assumes fixed bounded linear coefficients and gives a qualitative `o(1)` application error. Neither source supplies a fixed-log relative error for the exact anisotropic U1 weight.

Therefore Route347 may be promoted only as a **hostile-certified structural/theorem-interface statement with the Perelli--Pintz wording repaired**. No Stage-B `L^{-delta}` gain is proved here.

**U1 equality remains OPEN. Goldbach remains OPEN.**

---

## 1. Independent-first audit fence

G704 is a hostile duplicate, not a strict-blind child. To prevent candidate leakage into the derivation, G704 first read only hostile-certified/earlier U1 ancestry, principally Routes253, 262 and 342, and independently derived the Stage-B scales.

Before opening Route347 or G689, G704 froze

`outputs/G704/PRECHECK.md`

with SHA-256

`58B007D2FDAF2FD0F42E7EF6A61D2D867EFCDF80DD9DC6FFAB768850C4917C23`.

Only after that freeze were Route347, Route352 and G689 read for hostile comparison.

The independent precheck and the candidate agree on the core power geometry.

---

## 2. Strict U1 equality scales

Write
\[
P=N^\beta,
\qquad
\frac9{16}<\beta<\frac7{12}.
\tag{704.1}
\]
At strict U1 equality,
\[
H=P/N^{1/2}=N^{\beta-1/2},
\qquad
R=H^2=N^{2\beta-1},
\tag{704.2}
\]
and since
\[
RG=N^{1/2},
\]
we have
\[
\boxed{G=N^{3/2-2\beta}}.
\tag{704.3}
\]
Also
\[
HRG=P.
\tag{704.4}
\]

For one fixed bounded nonzero equality shift, hostile-certified Route253 gives
\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad
n\asymp P\text{ prime},
\tag{704.5}
\]
with
\[
h_i\asymp H,
\qquad
r_i\asymp R,
\qquad
p_i\asymp G.
\tag{704.6}
\]

Put
\[
g=(h_2r_1,h_1r_2).
\tag{704.7}
\]
Route262 proves exactly that
\[
\boxed{g\mid k}.
\tag{704.8}
\]
Since `k` is fixed bounded and nonzero on the compact physical packet, `g=O_k(1)`. Define
\[
A=\frac{h_2r_1}{g},
\qquad
B=\frac{h_1r_2}{g},
\qquad
c=\frac{k}{g}\ne0.
\tag{704.9}
\]
Then
\[
\boxed{A p_1-Bp_2=c n},
\qquad
(A,B)=1,
\tag{704.10}
\]
and on nonempty primitive support the inherited local conditions also give the corresponding coprimality with the bounded right-hand coefficient/target layer.

At power scale,
\[
\boxed{A,B\asymp HR=P/G=N^{3\beta-3/2}}.
\tag{704.11}
\]

Thus the physical slopes are not bounded or polylogarithmic.

---

## 3. Exact prime-pair solution length

Fix `A,B,c,n` with `(A,B)=1`, and assume one integer solution `(p_{1,0},p_{2,0})` of (704.10). Every integer solution is exactly
\[
\boxed{
p_1=p_{1,0}+Bt,
\qquad
p_2=p_{2,0}+At,
}
\tag{704.12}
\]
for an integer `t`.

Intersecting both prime variables with fixed dyadic `G`-boxes gives
\[
|t|\ll \min(G/A,G/B),
\]
and on a populated central cell with `A\asymp B\asymp P/G`, the available parameter interval has scale
\[
\boxed{T\asymp \frac{G^2}{P}}.
\tag{704.13}
\]
Equivalently,
\[
T=N^{3-5\beta}.
\tag{704.14}
\]

Meanwhile
\[
G^{1/2}=N^{3/4-\beta}.
\tag{704.15}
\]
Therefore
\[
T<G^{1/2}
\iff
3-5\beta<\frac34-\beta
\iff
\boxed{\beta>9/16}.
\tag{704.16}
\]
At the excluded lower endpoint,
\[
\boxed{\beta=9/16\Longrightarrow T=G^{1/2}}.
\tag{704.17}
\]
The exact ratio is
\[
\boxed{\frac{T}{G^{1/2}}=N^{9/4-4\beta}}.
\tag{704.18}
\]
Hence every compact strict substrip has a fixed-power gap, but there is no uniform fixed-power gap as `beta downarrow 9/16`.

`checker.py` verifies the exponent identities with exact rational arithmetic and checks the affine parameterization in 113,340 finite Diophantine instances.

---

## 4. Exact slope exponent range

Relative to `N`,
\[
A,B=N^{3\beta-3/2+o(1)}.
\tag{704.19}
\]
At the strip endpoints the exponent runs from
\[
3(9/16)-3/2=3/16
\]
to
\[
3(7/12)-3/2=1/4.
\]

Relative to `P=N^\beta`, write
\[
A,B=P^{\alpha(\beta)+o(1)},
\qquad
\alpha(\beta)=3-\frac{3}{2\beta}.
\tag{704.20}
\]
Then
\[
\alpha(9/16)=1/3,
\qquad
\alpha(7/12)=3/7,
\tag{704.21}
\]
and `alpha(beta)` is increasing. Thus throughout the strict strip
\[
\boxed{
P^{1/3+o(1)}<A,B<P^{3/7+o(1)}
}
\tag{704.22}
\]
in exponent language, with strict fixed margins on compact substrips.

This sharpens Route347's correct lower statement `A,B>P^{1/3}`.

A second useful identity follows from (704.13):
\[
\boxed{AT\asymp BT\asymp G}.
\tag{704.23}
\]
Combining (704.16) and (704.23),
\[
\boxed{A,B>G^{1/2}>T}
\tag{704.24}
\]
throughout the strict strip at power scale.

This identity is crucial for the correct Perelli--Pintz comparison.

---

## 5. Hostile audit of the Perelli--Pintz comparison

Primary source read directly:

Alberto Perelli and János Pintz, *On the exceptional set for the 2k-twin primes problem*, Compositio Mathematica 82 (1992), 355--372.

Project-owned source copy:

`outputs/G704/sources/perelli_pintz_1992.pdf`

SHA-256:

`EDC0CD4B76ED70ED10D7990653627D096835975BDD1B56D10AAE27861929862B`.

The theorem on printed p.356 gives an arbitrary-log centered mean-square estimate for prime-pair correlations averaged over a **consecutive interval of literal additive shifts** of length `H`, under the fixed-margin condition
\[
\boxed{H> X^{1/2+\varepsilon}}
\tag{704.25}
\]
(up to the source's strict endpoint convention), for fixed `epsilon>0`.

Two points matter for U1.

### 5.1 The source shift is not the normalized `t`

From (704.12), differences in a product energy are of the form
\[
p_1-p_1'=B(t-t'),
\qquad
p_2-p_2'=A(t-t').
\tag{704.26}
\]
So the literal additive prime shifts are `Bs` and `As`, not `s` itself.

The physical normalized shift parameter has only
\[
|s|\ll T,
\]
but the literal shifts occupy the sparse sets
\[
\{Bs:|s|\ll T\},
\qquad
\{As:|s|\ll T\}.
\tag{704.27}
\]
By (704.23), each sparse set spans an interval of length comparable with `G`, while containing only `asymp T` shifts. Its spacing is `A` or `B`.

### 5.2 Why neither possible use attaches

If one tries to identify the theorem's consecutive shift interval with the normalized `t`-range `T`, this is not a literal source mapping: the physical additive shifts are spaced by `A,B`, and (704.24) says that spacing itself already exceeds `G^{1/2}` on the strict strip.

Even granting the most favorable comparison in which the literal `G`-scale span is covered by `O(1)` admissible classical shift intervals, the positive Perelli--Pintz mean-square controls **all** shifts in those intervals. Restricting that positive sum to the sparse physical set still loses the density factor
\[
\boxed{G/T\asymp A\asymp B\asymp P/G},
\tag{704.28}
\]
which is a fixed power of `N` on every compact strict substrip. No choice of a fixed logarithmic saving exponent absorbs this power loss.

There is also an unequal-slope mismatch: the original fixed-fibre prime pair is
\[
\Lambda(p_{1,0}+Bt)\Lambda(p_{2,0}+At),
\tag{704.29}
\]
not the equal-slope translate pair in the Perelli--Pintz theorem.

Therefore the source-safe conclusion is
\[
\boxed{
\text{Perelli--Pintz does not directly estimate the U1 Stage-B physical family.}
}
\tag{704.30}
\]

Route347/G689's final no-attachment conclusion is correct, but its shorthand “`T<G^{1/2}` is below the Perelli--Pintz shift threshold” should be read only as a cardinality diagnostic, not a literal theorem-variable identification. G704 recommends repairing the parent wording accordingly.

At `beta=9/16`, `T=G^{1/2}` is merely a structural crossing. The source still requires `G^{1/2+epsilon}` for a fixed positive margin, and the sparse/dilated-shift mismatch remains. Thus the excluded endpoint is **not** a source theorem point.

---

## 6. Exact anisotropic ternary reassembly

Do not freeze the internal hard prime `n`. Equation (704.10) itself is
\[
\boxed{A p_1-Bp_2=c n},
\tag{704.31}
\]
with
\[
p_1,p_2\asymp G,
\qquad
n\asymp P,
\qquad
A,B\asymp P/G,
\qquad
0<|c|=O(1).
\tag{704.32}
\]
Every term has size `asymp P`.

Keeping `n` does **not** average the adversarial Goldbach target `N`; `n` is an internal physical prime already present in the U1 reconstruction.

After splitting into the finitely many legal residue classes modulo bounded `|c|`, one may regard the third prime condition as the integral affine form
\[
\psi_3(x,y)=\frac{Ax-By}{c}
\tag{704.33}
\]
on the corresponding sublattice, together with
\[
\psi_1(x,y)=x,
\qquad
\psi_2(x,y)=y.
\tag{704.34}
\]
This is a finite-complexity-looking ternary-prime pattern, but the physical application is **anisotropic and moving**:

- `x,y` live at scale `G`;
- `psi_3(x,y)` lives at the larger scale `P`;
- coefficients `A,B` grow like a fixed power between `P^{1/3}` and `P^{3/7}`;
- the U1 packet carries conditioned local factors, smooth selectors, gcd/one-count constraints and outer physical coefficients inherited from Route342.

An unweighted or fixed-coefficient prime-pattern asymptotic is therefore not automatically a theorem for the Stage-B packet.

---

## 7. Bienvenu source audit

Primary source read directly:

Pierre-Yves Bienvenu, *A higher-dimensional Siegel--Walfisz theorem*, Acta Arithmetica 179 (2017), 79--100; arXiv:1607.06625.

Owned copy:

`outputs/G704/sources/bienvenu_1607.06625.pdf`

SHA-256:

`440AB085D68922005E9A4824CE32EAE5A8D27E293E6FC8DD8105304593EFFDEE`.

Bienvenu's Theorem 1.3 allows finite-complexity affine systems whose linear coefficients grow at most like a fixed power of `log N`, encoded by the bound
\[
\|\Psi\|_{N,B}\le L
\tag{704.35}
\]
for fixed `B,L`. Its conclusion is a singular-product asymptotic with a qualitative relative `1+o(1)` error.

The physical U1 slopes satisfy
\[
A,B\ge P^{1/3+o(1)}
\tag{704.36}
\]
on the strict strip, so they lie far outside the source's polylogarithmic coefficient range. The U1 application also asks for a specified fixed-log relative error after exact conditioning and for an anisotropic box.

Therefore
\[
\boxed{\text{Bienvenu is a conceptual near-match, not a positive Stage-B attachment.}}
\tag{704.37}
\]

---

## 8. Matomäki--Shao--Tao--Teräväinen source audit

Primary source read directly:

Kaisa Matomäki, Xuancheng Shao, Terence Tao and Joni Teräväinen, *Higher uniformity of arithmetic functions in short intervals I. All intervals*, arXiv:2204.03754v4 (2024).

Owned copy:

`outputs/G704/sources/mstt_2204.03754.pdf`

SHA-256:

`57B39066EB74DE6FC5AFA40E357FD5CC1CABE8884BCC60D52EC5C8AB30BA14B1`.

### 8.1 Strong short-interval input

Their Theorem 1.1 gives arbitrary-log discorrelation for `Lambda-Lambda^sharp` against bounded-complexity nilsequences on intervals
\[
H\ge X^{5/8+\varepsilon}.
\tag{704.38}
\]
Thus `5/8` is a genuine modern short-interval exponent relevant to the geometry.

Writing
\[
G=P^\theta,
\qquad
\theta=\frac{3}{2\beta}-2,
\tag{704.39}
\]
one has `theta=5/8` exactly at `beta=4/7`. Purely as an interval-length diagnostic, the lower substrip `beta<4/7` lies on the long side of the `5/8` crossing.

### 8.2 Why the prime-pattern application still does not attach

Their Theorem 1.7, the generalized Hardy--Littlewood theorem in small boxes, assumes that every linear coefficient is bounded by one fixed constant `L`, and the box variables live in a common short interval `(X,X+H]`. Its prime-pattern error is qualitative `o(H^d)`.

The U1 ternary system violates the literal interface in several independent ways:

1. `A,B` are polynomially growing, not bounded;
2. `p_1,p_2` are at scale `G` while `n` is at scale `P`;
3. a one-parameter two-prime representation has unequal growing slopes and is not the theorem's independent-linear-part setup;
4. the physical theorem requires the exact conditioned U1 joint weight;
5. the target is a fixed relative `L^{-delta}` saving, not merely an unspecified `o(1)` application error.

Therefore the `beta<4/7` length crossing is only a **near-match diagnostic**. It does not certify any Stage-B substrip.

This is the second recommended precision repair to G689/Route347: do not describe the modern short-interval theory as providing an attachable lower-U1 component unless polynomial-coefficient and physical-weight uniformity are supplied separately.

---

## 9. Exact physical-weight requirement

After hostile-certified Route342 arithmetic centering, Stage B is not merely a raw count of triples of primes. Schematically it is
\[
\mathcal R_{SS}^{E}
=
\sum_\omega W_\omega
\bigl(\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}\bigr),
\tag{704.40}
\]
where the conditioning set of local primes, slope-divisor factors and Ramanujan coordinate have already been normalized exactly.

The coefficient `W_omega` carries the inherited physical smooth/material, gcd, one-count and signed/complex layers. Once a positive mean-square or absolute-value theorem is used, any physical sign erased by that norm cannot be credited again during restoration.

A source-legal positive Stage-B theorem therefore must either:

- accept the exact physical weighted family uniformly; or
- provide enough coefficient-uniformity and derivative/local-condition stability that the exact weight can be restored with a proven fixed-log budget.

None of the three primary sources audited here states such a theorem for polynomial `A,B` and the anisotropic U1 geometry.

---

## 10. Sharpest source-safe Stage-B interface

A clean source-safe successor theorem is the following.

### Interface A: sparse/dilated centered prime-pair energy

For every compact strict U1 equality substrip, after exact Route342 arithmetic centering, prove a fixed-log relative saving for the exact physical energy over
\[
\boxed{
\{Bt:|t|\ll G^2/P\}
\quad\text{and}\quad
\{At:|t|\ll G^2/P\},
}
\tag{704.41}
\]
uniformly for
\[
A,B\asymp P/G,
\tag{704.42}
\]
with the conditioned singular-series main subtracted and all inherited weights restored. The theorem must exploit the sparse/dilated shift family rather than enlarge it to all shifts by positivity.

### Interface B: anisotropic ternary-prime theorem

Equivalently, prove for some fixed `delta>0` that the exact weighted count satisfying
\[
\boxed{A p_1-Bp_2=c n}
\tag{704.43}
\]
with
\[
p_1,p_2\asymp G,
\quad
n\asymp P,
\quad
A,B\asymp P/G,
\quad
0<|c|=O(1),
\tag{704.44}
\]
equals its correctly conditioned local/singular-series main plus an error smaller than the natural Stage-B mass by
\[
\boxed{(\log N)^{-\delta}},
\tag{704.45}
\]
uniformly over the complete physical selector/weight family and for each fixed adversarial Goldbach target `N`.

An integrated theorem over the actual signed outer `h,r` family would also suffice and may be weaker than a theorem uniform for each frozen cell.

These formulations are strictly sharper than asking vaguely for “a prime-pair theorem below square root”: they preserve the polynomial dilation and the anisotropic moving-coefficient structure that the classical source does not see.

---

## 11. Hostile verdict on Route347/G689

| Candidate statement | G704 verdict |
|---|---|
| `T\asymp G^2/P` | **PASS / independently proved** |
| strict strip gives `T<G^{1/2}` | **PASS / exact crossing at 9/16** |
| `A,B\asymp P/G` | **PASS / independently proved** |
| `A,B>P^{1/3}` | **PASS; sharpen to exponent range `(1/3,3/7)`** |
| keep hard prime: `A p1-B p2=c n` | **PASS / exact** |
| keeping `n` averages Goldbach target | **NO; target remains fixed** |
| Perelli--Pintz directly applies | **NO** |
| reason is literally only `T<G^{1/2}` | **REPAIR** |
| literal PP shift family is sparse/dilated by `A,B` | **YES; must be included** |
| PP full-span positivity can recover sparse family at log cost | **NO; loses polynomial `P/G`** |
| endpoint `beta=9/16` is a PP theorem point | **NO; source needs fixed `+epsilon`, and dilation mismatch remains** |
| Bienvenu handles physical slopes | **NO; only polylog coefficients** |
| MSTT Theorem 1.7 handles physical slopes | **NO; fixed bounded coefficients** |
| `beta<4/7` modern short-interval range gives a Stage-B theorem | **NO; length-only near-match** |
| audited source gives fixed-log relative error with exact U1 weight | **NO** |
| Route347 structural/theorem target survives | **PASS WITH PRECISION REPAIR** |
| Stage-B extra log proved | **NO** |
| U1 equality closed | **NO** |
| Goldbach | **OPEN** |

---

## 12. Source/provenance ledger

### Project inputs

- `00_RESEARCH_PROTOCOL.md` SHA-256  
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G704.md`  
  `2808843076F401592546807ABBD7457D99039C7B60C8C0B6E71918F690D186D7`
- `tasks/G704_PROMPT.txt`  
  `3861C4FFDAB5C54866D5EAAB040D850AFB9B608C1D0D80B301A278C4160E4241`
- Route253  
  `43E2A30FB44228AFF8979AFF6E4CC87E8F4A06928D5AA394546B524BB478C089`
- Route262  
  `2D568A8BD77426111B0BED8F6080C09D0D3F02FDF7BED5784B129677F67F723E`
- Route342  
  `A7C16BCE35D6D4105D7A165FC2A2B7A4A879748606B9CCCE4D67625A2A6EA30D`
- candidate Route347  
  `8EF16FA553E14572F891B0C5AA30C84476836F692D53CFF363516CAF0F806C42`
- G689 RESULT  
  `615AE4792E9DE3F1BF0F8C7F4301EF6493E30B02627BED9A8F4DE60C30D4F6D8`
- independent G704 PRECHECK  
  `58B007D2FDAF2FD0F42E7EF6A61D2D867EFCDF80DD9DC6FFAB768850C4917C23`

### Primary sources

- Perelli--Pintz 1992  
  `EDC0CD4B76ED70ED10D7990653627D096835975BDD1B56D10AAE27861929862B`
- Bienvenu 2017 / arXiv:1607.06625  
  `440AB085D68922005E9A4824CE32EAE5A8D27E293E6FC8DD8105304593EFFDEE`
- Matomäki--Shao--Tao--Teräväinen / arXiv:2204.03754v4  
  `57B39066EB74DE6FC5AFA40E357FD5CC1CABE8884BCC60D52EC5C8AB30BA14B1`

Relevant primary-source pages were independently text-extracted and rendered to PNG under `outputs/G704/sources/` for auditability.

No withdrawn/corrected result is used positively. The primary sources are used only for their literal interfaces and no-match comparisons; no new analytic Stage-B estimate is imported from them.

---

## Bottom line

G704 hostile-certifies the central Route347 geometry but repairs its classical-theorem comparison. The true Stage-B wall is not simply “a consecutive shift interval of length `T<G^{1/2}`.” It is a **sparse polynomially dilated unequal-slope shift family** of cardinality `T=G^2/P` spread across literal shift scale `G`, equivalently the anisotropic moving-coefficient ternary-prime equation
\[
A p_1-Bp_2=c n.
\]
Existing Perelli--Pintz, Bienvenu and MSTT interfaces do not provide the required fixed-log relative error with these coefficients and the exact U1 physical weight.

**No Stage-B extra logarithm is proved. U1 equality remains OPEN. Goldbach remains OPEN.**


