# G300 RESULT — Route124 boundary is endpoint-artificial; live theorem deficit remains

## Verdict

**Exact boundary correction + quantitative current-theorem no-go.**

The requested line

\[
11\alpha+2\gamma=6
\]

is **not a live frontier of the inherited post-Route117 problem**. For the exact Route124 smooth dyadic block, a deterministic lattice count gives

\[
\boxed{|S_{A,B,Y}(N)|\ll (B+Y)\log N,\qquad AB\asymp N.}
\]

Since Route111 leaves `A\ge N^{1/2-o(1)}`, hence `B\le N^{1/2+o(1)}`, every fixed-power reflected cell

\[
\boxed{\alpha\ge\tfrac12,\qquad \gamma<1}
\]

is already `o(N/log N)`, without any Kloosterman theorem. This includes a large nonempty region **beyond** `11 alpha+2 gamma=6`; for example `(alpha,gamma)=(1/2,1/3)` has BC exponent `49/48>1` but the exact support bound is only `N^{1/2+o(1)}log N`.

However this is not new parent-level coverage: Route117 had already deleted the endpoint region much more strongly, allowing the surviving residual to be restricted to `y>N/(log N)^C`. Thus the correct live power-scale is

\[
\boxed{\gamma=1-o(1).}
\]

On that live scale the Route124 Bettin--Chandee/Wright input is not a near-miss. Its binding term is

\[
\boxed{E_{live}(\alpha)=\frac{11}{10}+\frac45\alpha+o(1),}
\]

so the exact missing power relative to `N` is

\[
\boxed{\Delta_{live}(\alpha)=\frac1{10}+\frac45\alpha+o(1).}
\]

At the square-root collar `alpha=1/2`, Route124 gives `N^{3/2+o(1)}`: a missing factor `N^{1/2-o(1)}`. Wright's fixed-denominator-factor improvement, Baker's prime-variable theorem, Blomer--Pascadi 2026, and direct spectral completion do not repair the **complete** live family after all outer families are restored.

So G300 does not produce a new live Goldbach region. It does produce a reusable correction: **do not optimize the Route124 `11 alpha+2 gamma=6` wall; it lies inside an already-easy endpoint zone.** The live Route124 coordinate has a much larger fixed-power deficit.

## Averaging source

Start with the exact Route124/G279 smooth dyadic block

\[
S_{A,B,Y}(N)=
\sum_{ab+y=N}\mu(a)\mu(y)(\log b)
W_A(a)W_B(b)W_Y(y),
\qquad AB\asymp N.
\tag{1}
\]

Let `d=(a,y)`, `a=dm`, `y=dn`, `K=N/d`. On nonzero Möbius support `d,m,n` are pairwise coprime and

\[
mb+n=K.
\tag{2}
\]

Route124's exact quotient-isolating Poisson transform gives, for nonzero Fourier modes,

\[
\boxed{e(-K h\bar n/m)},
\qquad |h|\lesssim H\asymp A/d,
\tag{3}
\]

with a `1/m` coefficient. The fixed target occurs only through

\[
\vartheta=-K=-N/d.
\]

The Wright/BC map is

\[
A_{th}\asymp A/d\ (h),\qquad
M_{th}\asymp Y/d\ (n),\qquad
N_{th}\asymp A/d\ (m),\qquad R=1.
\tag{4}
\]

The three coefficient norms multiply to `(Y/d)^{1/2}` and

\[
\frac{|\vartheta|A_{th}}{M_{th}N_{th}}\asymp\frac NY.
\tag{5}
\]

Thus G300 starts from exactly the requested `h,m,n` family; no target average is introduced.

## Exact endpoint polygon before any theorem

The reciprocal transform is algebraically reversible, and the exact equality (1) exposes a stronger bound than Route124's theorem estimate. Fix `b\asymp B`. Then

\[
y\equiv N\pmod b,
\qquad a=(N-y)/b.
\]

The `y\asymp Y` support has length `O(Y)`, so there are

\[
O(1+Y/b)=O(1+Y/B)
\]

eligible `y` for each `b`. Therefore the complete equality lattice has

\[
\#\text{terms}\ll B+Y.
\]

Since `|\mu|\le1`, the smooth weights are bounded, and `|\log b|\ll\log N`,

\[
\boxed{|S_{A,B,Y}(N)|\ll(B+Y)\log N.}
\tag{6}
\]

This is a fixed-`N` theorem with no probabilistic input, no Cauchy step, and no omitted `q=1` or `b=2` atom. It includes zero and nonzero Poisson modes together.

A scale-free sufficient condition is

\[
\boxed{B+Y=o\!\left(\frac{N}{(\log N)^2}\right).}
\tag{7}
\]

After Route111,

\[
A\ge N^{1/2-o(1)},\qquad B\asymp N/A\le N^{1/2+o(1)},
\]

so for fixed exponents `A=N^alpha`, `Y=N^gamma`, every compact region

\[
\boxed{\alpha\ge\frac12,\qquad \gamma<1}
\tag{8}
\]

satisfies the target `o(N/log N)`.

This strictly crosses Route124's published-theorem wall. At

\[
(\alpha,\gamma)=\left(\frac12,\frac13\right),
\]

one has

\[
11\alpha+2\gamma=\frac{37}{6}>6,
\]

and Route124's fifth Wright/BC exponent is

\[
E_5=\frac{49}{48}>1,
\]

whereas (6) is only `N^{1/2+o(1)}log N` because `B=N^{1/2+o(1)}` dominates `Y=N^{1/3}`.

In fact the entire Route124 positive polygon is deeply inside (8): for `alpha>=1/2`, its wall starts at `gamma=1/4` when `alpha=1/2` and reaches `gamma=0` at `alpha=6/11`.

### Parent-flow correction

Route117 already proves an arbitrary-log endpoint deletion and permits imposing

\[
x,y>\frac{N}{(\log N)^C}
\tag{9}
\]

for a suitable fixed `C`. Hence every fixed-power `gamma<1` cell in (8), including all of Route124's positive region and its fixed-power beyond-wall extensions, was already non-live in the current parent architecture.

Therefore (8) is an **exact Route124-coordinate polygon**, but not new progress relative to the inherited parent reductions. Its value is corrective: the line `11 alpha+2 gamma=6` should not be treated as the next hard frontier.

## Fixed-N audit

Everything in (6)--(9) is deterministic at one fixed even `N`.

- No average over Goldbach targets is used.
- No reduced-residue hypothesis is used.
- No signs are discarded in order to manufacture cancellation. Absolute values are taken only after the exact support count has already placed the entire block below the target by a fixed power/log margin.
- `b=2`, `q=1`, nonprimitive residues, gcd layers, zero modes, and endpoints are all included in the exact lattice count.
- Hence Route126's `q=1/b=2` atom warning is not bypassed by a hidden ordinary-modulus localization.

The actual post-Route117 live scale is `Y>=N/(log N)^C`, so in fixed-power notation

\[
\gamma=1-o(1).
\tag{10}
\]

## Quantitative live-scale ledger for Bettin--Chandee / Wright R=1

For `A=N^alpha`, `Y=N^gamma`, Route124's five exact power exponents are

\[
E_1=\frac14+\frac78\alpha+\frac34\gamma,
\quad
E_2=\frac14+\frac98\alpha+\frac12\gamma,
\]
\[
E_3=\frac14+\frac45\alpha+\frac{17}{20}\gamma,
\quad
E_4=\frac14+\alpha+\frac{11}{20}\gamma,
\]
\[
E_5=\frac14+\frac{11}{8}\alpha+\frac14\gamma.
\tag{11}
\]

At (10), these become

\[
E_1=1+\frac78\alpha+o(1),
\quad E_2=\frac34+\frac98\alpha+o(1),
\]
\[
\boxed{E_3=\frac{11}{10}+\frac45\alpha+o(1),}
\]
\[
E_4=\frac45+\alpha+o(1),
\quad E_5=\frac12+\frac{11}{8}\alpha+o(1).
\tag{12}
\]

For every `1/2<=alpha<=1`, `E3` is the maximum. Indeed the four differences are affine and positive at both endpoints; the exact checker verifies this. Hence the current Route124 reciprocal theorem would need an **additional** fixed power

\[
\boxed{N^{-\Delta(\alpha)},\qquad
\Delta(\alpha)>\frac1{10}+\frac45\alpha}
\tag{13}
\]

(up to `o(1)` and logarithms) to prove the target on the live central scale.

At `alpha=1/2`,

\[
E_3=\frac32,
\qquad \Delta=\frac12.
\tag{14}
\]

Thus Route124 is power-worse than the elementary `O(N\log N)` central count; it is not a useful near-miss there.

## Wright fixed-factor audit

### Primary theorem

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026), **Theorem 2.1, p.4**.

For

\[
\mathcal B(M,N,A;R)=
\sum_{a\sim A,m\sim M,n\sim N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e(\vartheta a\bar m/(nR)),
\]

with arbitrary complex coefficients, `M\ll N^2`, and polynomially bounded fixed `R`, Wright proves

\[
\ll M^\varepsilon\|\alpha\|_2\|\beta\|_2\|\nu\|_2
(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\]

times

\[
N^{-1/8}
+\frac{R^{1/8}N^{1/8}}{M^{1/4}}
+\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}}
+\frac{N^{3/20}}{A^{3/20}M^{1/5}}
+\frac{N^{3/8}}{M^{1/2}}.
\tag{15}
\]

The paper explicitly states that `R=1` is Bettin--Chandee equation (7.2). Direct Route124 therefore receives no new saving.

### Exact attempt to manufacture R

There is a legal exact factorization

\[
\boxed{
\mu(m)=
\sum_{Rq=m\atop(R,q)=1}
\frac{\mu(R)}{\tau(R)}\frac{\mu(q)}{\tau(q)}.
}
\tag{16}
\]

Let the original denominator length be `C=A/d`, and write `m=Rq`, `q\asymp C/R`. For one **fixed integer** `R`, map (3) into (15) with

\[
A_W=C\ (h),\quad M_W=V=Y/d\ (n),\quad N_W=C/R\ (q).
\]

The q-coefficient contains `1/(Rq)\asymp1/C`. Its L2 norm is `C^{-1/2}R^{-1/2}`; together with the h and n norms this is `V^{1/2}R^{-1/2}`. The conductor is

\[
\frac{|\vartheta|A_W}{M_WN_W}\asymp\frac{NR}{Y}.
\]

Relative to the `R=1` estimate, the five per-fixed-R theorem contributions improve by exactly

\[
\boxed{
R^{-3/8},\quad R^{-1/2},\quad R^{-1/2},\quad
R^{-13/20},\quad R^{-7/8}.
}
\tag{17}
\]

But (15) contains **no average over R**. Restoring a dyadic family `R\asymp R_0` requires `R_0^{1+o(1)}` separate theorem applications. The coefficients `1/\tau(R)` save no fixed power. Consequently the complete-family factors are

\[
\boxed{
R_0^{5/8},\quad R_0^{1/2},\quad R_0^{1/2},\quad
R_0^{7/20},\quad R_0^{1/8},
}
\tag{18}
\]

all worse than `R=1`. Moreover Wright's hypothesis requires

\[
V\ll(C/R)^2.
\tag{19}
\]

Thus a polynomial varying denominator factor cannot cross any complete-family boundary using Wright Theorem 2.1 alone. A fixed/subpower factor gives no fixed-power improvement. This is the exact family-count obstruction requested by G300.

## Baker prime-variable audit

### Primary theorem

Roger C. Baker, *Kloosterman sums with prime variable*, **Acta Arith. 156 (2012), 351--372**, Theorem 2, p.352, defines

\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p)
\]

and proves

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
}
\tag{20}
\]

for

\[
Q^{1/2}\le x\le2Q.
\tag{21}
\]

Theorem 1 on the same page is pointwise under squarefree/squarefull conditions, but likewise starts above a square-root-type prime length; it does not supply a below-square-root completion.

### Route124 map and restoration

On Möbius support use the exact identity

\[
\boxed{
\mu(n)\log n
=-\sum_{pr=n\atop p\ {
m prime},\ (p,r)=1}\mu(r)\log p.
}
\tag{22}
\]

For a dyadic factor `p\asymp P`, `r\asymp V/P`, split `g=(h,m)`, `h=gh_0`, `m=gq`. From `(m,n)=1` and (2), `(K,m)=1`; also `(r,q)=(h_0,q)=1`. Hence the reduced Baker numerator is primitive and the modulus is `q\asymp C/g`.

For the gcds satisfying (21), restoring the `h_0` and `r` families and the `1/m` coefficient yields

\[
\ll V\left(C^{11/10}P^{-1/5}+CP^{-1/12}\right)N^{o(1)}.
\tag{23}
\]

The complementary large-g range `g\gg C/P`, where `P>2(C/g)` and Baker Theorem 2 no longer applies, contributes under the direct trivial restoration

\[
\ll VP\,N^{o(1)}.
\tag{24}
\]

Thus this attachment alone gives

\[
\boxed{
T_P\ll
V\left(C^{11/10}P^{-1/5}+CP^{-1/12}+P\right)N^{o(1)}.
}
\tag{25}
\]

It can be useful on already-small endpoint slices, but for the live `V=N^{1-o(1)}` scale the restoration term (24) is above the target for every polynomial `P`. In addition, (22) leaves a complementary factor family with no prime in the usable Baker window (21); that family is not power-negligible. Therefore Baker does not give a complete live polygon.

## Blomer--Pascadi / spectral-large-sieve audit

Primary source: Valentin Blomer and Alexandru Pascadi, arXiv:2607.24311v1 (27 Jul 2026).

- **Theorem 1.1, p.1:** bilinear complete Kloosterman sums at one fixed modulus, balanced lengths, arbitrary coefficient sequences, unit multiplier.
- **Theorem 5.5, pp.23--24:** general unbalanced fixed-modulus form with explicit `H(M,N,c)`.
- **Theorem 1.6, p.3:** exceptional-spectrum large sieve for a fixed level/cusp.

For fixed `c=m`, completing the incomplete reciprocal variable gives

\[
\sum_n\beta_n e_c(k\bar n)
=\frac1c\sum_{r\bmod c}\widehat\beta_c(r)S(r,k;c).
\tag{26}
\]

The coefficient array `\widehat\beta_c` depends on `c` and occupies a full dual interval of length `c`. Applying Theorem 5.5 separately at each fixed `c` is legal, but with a full-length argument its displayed saving factor contains a unit term; it is non-saving before the variable modulus family is restored. Treating (26) spectrally does not create a common coefficient array across levels. The Route125/G273 completion/Parseval audit already shows no gain in the more favorable equal-length geometry; Route124's live `V\gg c` case is not better.

The unit-multiplier condition can be restored by gcd splitting, as above, but this does not cure the full-dual-length/family loss. Therefore the 2026 complete-Kloosterman and spectral-large-sieve results do not cross the live Route124 gap.

## Primary-source ledger

1. **S. Bettin and V. Chandee**, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769. Primary TeX inspected locally from `literature/bettin_chandee_1502.00769_source`. Theorem 1, pp.2--3; stronger asymmetric intermediate equation (7.2). Arbitrary dyadic coefficients, `(m,n)=1`, fixed nonzero `vartheta`; no target average.
2. **Thomas Wright**, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, 7 Aug 2026. Primary source inspected locally and via current arXiv PDF. Theorem 2.1, p.4; exact hypotheses and five terms are (15). `R` is fixed, not averaged. The paper explicitly identifies `R=1` with BC (7.2).
3. **Roger C. Baker**, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), 351--372. Primary publisher PDF inspected. Theorem 2, p.352, is (20)--(21); Theorem 1, p.352, is the pointwise squarefree/squarefull-modulus alternative. Both require a prime variable at/above a square-root threshold in the relevant modulus geometry.
4. **Valentin Blomer and Alexandru Pascadi**, arXiv:2607.24311v1, 27 Jul 2026. Primary TeX/PDF inspected. Theorem 1.1 p.1, Theorem 1.6 p.3, Theorem 5.5 pp.23--24. These are fixed-modulus/level complete-Kloosterman or spectral results; after (26), the full dual length and level-dependent coefficient arrays prevent a complete Route124 gain.
5. **Dong--Robles--Zeindler**, arXiv:2601.00292v2. Current primary arXiv record inspected only as a candidate check. It is withdrawn; the authors state that a missing `L^2` factor in equation (2.53) destroys the claimed improvement. It is not used.

No theorem above averages the Goldbach target. Every positive/negative comparison here is pointwise in the fixed even `N`.

## Reusable statement

### Lemma (fixed-target endpoint cardinality for the Route111/124 block)

Let `N` be fixed even and let

\[
S_{A,B,Y}(N)=
\sum_{ab+y=N}\mu(a)\mu(y)(\log b)
W_A(a)W_B(b)W_Y(y)
\]

be a smooth dyadic block with bounded normalized weights. Then

\[
\boxed{|S_{A,B,Y}(N)|\ll(B+Y)\log N.}
\]

Consequently, if `AB\asymp N`, `A\ge N^{1/2-o(1)}`, and

\[
B+Y=o(N/(\log N)^2),
\]

then `S_{A,B,Y}(N)=o(N/\log N)` uniformly for the fixed target. In fixed exponent coordinates this covers every compact region `alpha>=1/2`, `gamma<1`.

This lemma includes the small-`b` atom and all gcd/zero-mode layers; it uses no distribution theorem.

### No-go (Wright fixed-factor restoration)

If a polynomial-size denominator factor `R` is introduced into the Route124 family through the exact Möbius factorization (16), Wright Theorem 2.1 gives per-fixed-R factors (17), but restoring the `R\asymp R_0` family produces (18). Hence **no one of the five terms gains a fixed power on the complete family**. A useful Wright upgrade would require a theorem that also averages the newly exposed factor, or another mechanism preserving and exploiting its Möbius sign.

### Live missing-exponent target

After the already-proved Route117 endpoint deletion, the Route124 coordinate has `gamma=1-o(1)`. Any direct replacement for BC/Wright(7.2) in this exact coordinate must improve the binding contribution by at least

\[
\boxed{N^{-\left(1/10+4\alpha/5\right)+o(1)}}
\]

to reach `N^{1+o(1)}` scale, and slightly more to obtain `o(N/log N)`. At `alpha=1/2` this is a half-power saving. This is the quantitative theorem target left by G300.

## Exact checker

`outputs/G300/polygon_check.py` uses exact rational arithmetic to verify:

- the Route124 wall point `(1/2,1/4)` and `E5=1`;
- the beyond-wall witness `(1/2,1/3)` with BC max `49/48`;
- dominance of `E3` over `E1,E2,E4,E5` on `gamma=1`, `1/2<=alpha<=1`;
- the live missing exponent `E3-1=1/10+4alpha/5`;
- the Wright `R` restoration exponents in (17)--(18).

## Goldbach

**OPEN.** G300 corrects the geometry of the Route124 theorem wall and certifies why the tested current theorems do not close the actual post-Route117 live family. It does not prove the remaining fixed-target two-Möbius / selector core.
