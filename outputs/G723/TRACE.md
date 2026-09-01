# G723 TRACE — U1 Stage-B simultaneous two-slope delta/circle method

Date: 2026-08-31
Durable child: `goldbach-g723-260831`
Logical session: `s_e1bacc89606744971a9f5bad`

## T00 — protocol / scope

Task: attack the hostile-certified Route360 Stage-B pattern

\[
A p_1-Bp_2=c n,
\qquad A,B\asymp P/G,
\qquad p_1,p_2\asymp G,
\qquad n\asymp P,
\]

with `A,B` retained jointly until after the first positive norm. Fixed adversarial even Goldbach target `N` throughout. Exact singular-series arithmetic centering is inherited from the hostile-certified ancestry; G723 does not recycle its main term as fluctuation. Physical smooth/gcd/one-count coefficients are retained conceptually as one joint coefficient. No Möbius sign is credited on the prime-residual pair after positivity.

Only `outputs/G723` is written. No Lean/lake. No push.

Task SHA-256:

`887c47ede45f0f9acbad735e3eaac9fc15e5338f85c9112648228561813d65c4`

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

The durable child was bound to this logical session by the standard LWS command.

## T01 — ancestry and primary sources

Main project inputs:

- Route360: `bfef5a81559d19a3d0d48a944a3bd64afa909a1830b270e20d1d832fcf8f1f81`;
- G707 RESULT: `5b4610dd40d2212c42acdeef7484939498996f1ad74e983f6867c5ca8769b045`;
- G704 RESULT: `4eb75997bc8e63e5bbe62c0a98db2a349d94bc8607601b99c02d73add3ecc417`;
- G689 RESULT: `615ae4792e9de3f1bf0f8c7f4301ef6493e30b02627bed9a8f4de60c30d4f6d8`.

Primary sources read directly:

1. Duke–Friedlander–Iwaniec delta symbol as quoted in Assing–Blomer–Li, primary TeX `outputs/G616/sources/assing_blomer_li_2005.13915.tex`, SHA-256 `d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`. Their Lemma `lem4` gives an exact delta expansion with auxiliary modulus `q << T^(1/2)` for an equation of size `T`.
2. Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, primary TeX `outputs/G55/bettin_chandee_primary.tex`, SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`. Theorem `thm:boundTri` is the arbitrary-coefficient trilinear Kloosterman-fraction theorem used below only as an optimistic nonzero-mode benchmark.
3. Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, current local primary TeX `outputs/G550/sources/blomer_pascadi_2026_main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`. Its main theorems are fixed-modulus complete-Kloosterman bilinear estimates; they do not estimate the same-arc zero-determinant variance isolated below.

A current web search through 2026-08-31 also checked recent Kloosterman-product papers, including the August 2026 prime-power-modulus product result of Milićević–Robinson–Shupe, only as a no-match comparison. It is not used positively. The corrected/withdrawn Dong–Robles–Zeindler improvement is not used.

## T02 — exact simultaneous two-slope circle packet

Let one physical two-slope tuple be denoted by `xi`, with

\[
u_\xi=A p_1-Bp_2
\]

and exact joint physical coefficient `z_xi`. Define

\[
F(\alpha)=\sum_\xi z_\xi e(\alpha u_\xi).
\]

The raw incidence against the internal hard prime is exactly

\[
\mathcal C=\int_0^1F(\alpha)S_P(-c\alpha)\,d\alpha,
\]

where `S_P` is the inherited weighted hard-prime sum. This keeps `A` and `B` inside the same `F` before any norm.

If the first positive step is Cauchy only in the hard-prime coordinate, the resulting two-frequency energy is

\[
\boxed{
\mathcal E
=
\iint_{[0,1]^2}
F(\alpha)\overline{F(\beta)}
K_P(c(\beta-\alpha))\,d\alpha d\beta,
}
\]

where `K_P` is the exact hard-prime square kernel (with the inherited smooth weight). Opening by orthogonality gives

\[
\boxed{
u_\xi=u_{\xi'}
\]

that is

\[
\boxed{
A p_1-Bp_2=A' p_1'-B'p_2'.
}
\tag{723.1}
\]

This is a genuine four-variable/two-slope off-diagonal. It is **not** G707's one-sided product diagonal `Ap=A'p'`.

Thus the simultaneous architecture is not vacuous.

## T03 — why a fake second circle variable does not help a single scalar delta

For a single equation one can introduce an intermediate integer `t` and write schematically

\[
\delta(x-y-z)=\sum_t\delta(x-y-t)\delta(t-z).
\]

Two additive-character integrals then contain a factor

\[
\sum_t e(t(\beta-\alpha)),
\]

which enforces equality of the two exact frequencies (with the usual finite-interval kernel in a truncated implementation). Thus one scalar equation has only one genuine Fourier rank. A real two-frequency geometry appears only after introducing a second physical copy/dispersion, as in T02.

This prevents counting an artificial second circle coordinate as a new averaging resource.

## T04 — simultaneous energy remains power-critical

The hostile-certified one-side prime-residual physical family has coefficient-blind cardinality

\[
M_{\rm side}
\asymp
H\cdot\frac R{L}\cdot\frac G{L}
=\frac{P}{L^2},
\qquad L=\log N.
\]

A two-slope pair therefore has natural mass `M_side^2`. The difference variable `u=Ap_1-Bp_2` spans an interval of length `~P`. If it had the ideal uniform distribution, the natural collision energy in (723.1) would be

\[
\frac{M_{\rm side}^4}{P}.
\]

The hard-prime Cauchy factor is `sqrt(P)` at power scale, hence

\[
\boxed{
\sqrt P\,\sqrt{M_{\rm side}^4/P}=M_{\rm side}^2.
}
\tag{723.2}
\]

So even the fully simultaneous joint-difference energy is exactly critical at power scale. The desired Stage-B fifth logarithm is a **centered covariance saving** inside this joint equality energy; it is not supplied by the extra slope averaging itself.

Equation (723.2) is a family-count/exponent identity, not an asserted Hardy–Littlewood asymptotic.

## T05 — two DFI deltas and the exact root conductor

To inspect the two-frequency energy spectrally, expand the two exact constraints

\[
\delta(u-cn),\qquad \delta(u'-cn)
\]

separately with the DFI delta symbol. Since each equation has size `T~P`, the primary source gives

\[
\boxed{q_1,q_2\ll Q:=P^{1/2+o(1)}.}
\tag{723.3}
\]

Thus

\[
\boxed{Q^2=P}
\tag{723.4}
\]

exactly at exponent level. This endpoint identity will be binding below.

The two delta characters contain a common hard-prime phase

\[
e\!\left(cn\left(\frac{r_2}{q_2}-\frac{r_1}{q_1}\right)\right).
\]

For general bounded nonzero `c`, first split the finitely many states `d_i=(c,q_i)` and reduce the fractions `cr_i/q_i` to lowest terms. This changes every denominator only by a bounded factor. Smooth summation in `n~P` then forces the two reduced rational points to lie within Fourier resolution `P^{-1}` up to an arbitrarily prescribed polylogarithmic core. Equivalently, for reduced denominators `m,n` one gets a determinant

\[
\Delta=s_1 n-s_2 m
\]

with

\[
|\Delta|\ll \frac{mn}{P}L^B
\tag{723.5}
\]

for any fixed chosen core budget `B`, while the complementary tail is arbitrary-log small by smooth Fourier decay.

Consequences:

1. if `mn << P L^{-B}`, the only core state is `Delta=0`;
2. every genuine `Delta !=0` state is forced to
   \[
   mn=P L^{O(1)},
   \qquad m,n=P^{1/2}L^{O(1)},
   \]
   so it lives at the **top DFI conductor**;
3. `gcd(m,n)|Delta`, hence the cross-modulus gcd is only polylogarithmic on the retained core and can be restored at fixed-log cost.

Thus simultaneous two-frequency dispersion creates a genuine cross-arc family, but only at the exact endpoint `Q^2=P`.

## T06 — genuine off-arc reciprocal phase

Fix one nonzero determinant core state and split the polylogarithmic gcd. Up to bounded/polylogarithmic `c`-dependent residue classes, write the coprime reduced denominators as `m,n` and determinant as `d`. The determinant equation gives

\[
s_1\equiv d\bar n\pmod m,
\qquad
s_2\equiv-d\bar m\pmod n.
\]

The two delta characters on the physical difference values `u,u'` therefore contain, after the finite bounded-`c` residue split, a phase of the form

\[
e\!\left(\vartheta_c d\left(
 u\frac{\bar n}{m}+u'\frac{\bar m}{n}
\right)\right),
\]

where `vartheta_c` is a fixed nonzero bounded rational/unit factor depending only on the bounded `c`-state.

For `(m,n)=1`, exact additive reciprocity gives

\[
\frac{\bar n}{m}+\frac{\bar m}{n}
\equiv\frac1{mn}\pmod1.
\]

Hence

\[
\boxed{
 e\!\left(\vartheta_c d\left(
 u\frac{\bar n}{m}+u'\frac{\bar m}{n}
\right)\right)
=
 e\!\left(\vartheta_c d\frac{u}{mn}\right)
 e\!\left(\vartheta_c d(u'-u)\frac{\bar m}{n}\right).
}
\tag{723.6}
\]

This is the requested genuine Kloosterman-fraction off-diagonal. Its reciprocal frequency is exactly

\[
\boxed{a=u'-u.}
\tag{723.7}
\]

The exact congruence and reciprocity identities were checked on tens of thousands of finite instances in `checker.py`; those checks are diagnostic only.

## T07 — nonzero cross-arc modes have ample theorem strength in the favorable model

Equation (723.6) suggests Bettin–Chandee with

\[
M\asymp N\asymp P^{1/2},
\qquad A_f\asymp |u'-u|\le P.
\]

The source theorem requires a nonzero reciprocal frequency and arbitrary separate coefficient sequences. The full G723 DFI amplitude is not proved here to tensor exactly into those three coefficient slots, so this is deliberately an **optimistic separable benchmark**, not a positive full-packet theorem.

Write

\[
A_f=P^\kappa,
\qquad0\le\kappa\le1.
\]

Relative to the trivial theorem factor

\[
(A_fMN)^{1/2},
\]

the first Bettin–Chandee term saves

\[
P^{-1/40-3\kappa/20},
\]

and the second saves

\[
P^{-1/16}.
\]

Therefore every nonzero frequency dyad has, in this favorable source-legal parameter geometry, at least

\[
\boxed{P^{-1/40+o(1)}}
\tag{723.8}
\]

of fixed-power room before any later square root, and still at least `P^-1/80` after one root. Polylogarithmic determinant/gcd restoration is negligible compared with this margin.

This is strategically important: the new two-slope cross-arc is not blocked by weak Kloosterman exponents. The obstruction lies in the complementary zero-determinant/same-arc sector.

The extra Archimedean factor `e(vartheta_c d u/(mn))` is smooth on normalized `u~P`, `m,n~P^(1/2)` cells and can be tensor-separated in the favorable benchmark with bounded/fixed-polylog smooth mass. G723 does **not** claim that all inherited physical joint weights have been fully tensorized into a legal BC application.

## T08 — exact same-arc sector: the new hard core

When `Delta=0`, equality of the two reduced rational points implies, after the bounded `c`-gcd split,

\[
q_1=q_2,
\qquad r_1=r_2
\]

up to the corresponding bounded alias state. There is then **no cross-modulus reciprocal phase**.

The zero-determinant contribution is a same-rational-arc energy of the schematic form

\[
\boxed{
\sum_{q\lesssim Q}\sum_{r\bmod q}^{*}
|F_q(r)|^2,
}
\tag{723.9}
\]

with the exact physical two-slope coefficient retained in `F_q`. Opening (723.9) yields the congruence/limit version of the genuine joint equality

\[
A p_1-Bp_2=A' p_1'-B'p_2'.
\]

This is **not** a tuple diagonal. It is a large four-variable off-diagonal covariance, but it sits on the same circle arc and has no Kloosterman-fraction numerator.

At the exact DFI range

\[
Q^2=P,
\]

ordinary additive large-sieve spacing is also at its endpoint: the generic constant is `P+Q^2 ~ P`, so no fixed logarithmic gain exists for arbitrary coefficients. Exact singular-series centering removes the known arithmetic main, but it does not by itself prove that the centered variance in (723.9) has an additional `L^-delta` saving. Route360/G707 already identify that missing centered covariance as Stage B.

Thus the simultaneous two-slope architecture **moves** the obstruction:

- G707 one-sided positivity: exact product diagonal `Ap=A'p'`;
- G723 joint positivity: genuine two-slope equality (723.1), equivalently the centered same-arc endpoint variance (723.9).

The obstruction is no longer a fake diagonal, but it remains power-critical.

## T09 — current Kloosterman/spectral theorems do not touch the same-arc core

Bettin–Chandee Theorem `thm:boundTri` explicitly assumes nonzero reciprocal frequency `vartheta != 0`; the gain in T07 belongs to `u'-u !=0` cross-arc modes.

Blomer–Pascadi 2026 proves strong bilinear bounds for **complete Kloosterman sums at one fixed modulus** `c`, with arbitrary coefficient sequences and a `c^-1/32` saving at square-root lengths. This is valuable for genuine Kloosterman oscillation, but (723.9) is a centered same-arc residue variance at the additive-large-sieve endpoint and has no nonzero complete-Kloosterman argument created by the determinant transform. The theorem therefore does not attach to the binding zero-determinant sector.

The very recent August-2026 product-of-shifted-Kloosterman result for high prime-power moduli is likewise a no-match: the G723 auxiliary moduli are moving general root-scale moduli, and the binding sector is zero determinant rather than a generic shifted Kloosterman-product configuration.

No current source checked supplies a fixed-log improvement for the exact physical, singular-series-centered variance (723.9) at `Q^2=P`.

## T10 — why squaring with independent hard primes does not immediately repair this

One can instead square the whole Stage-B scalar before identifying the hard-prime variables, leaving `n` and `n'` independent. Then `u'-u=c(n'-n)` is genuinely nonzero on most tuples, so the reciprocal frequency in (723.7) need not vanish.

But in that organization there is no common long hard-prime variable coupling the two delta fractions. The two DFI systems factor until another common-variable/positive operation is introduced. The standard choices reproduce known obstructions:

1. identify/square over the hard prime `n`: obtains G723's same-arc endpoint sector;
2. norm one `(A,p)` side first: triggers G707's exact product diagonal;
3. fix `A,B` and Cauchy the hard prime: returns G707's critical `T=G^2/P` short-shift energy.

This is an architecture no-go for the **standard two-delta + one positive norm + current Kloosterman black-box pipeline**, not an impossibility theorem for a new signed relative-trace or genuinely four-way spectral theorem.

## T11 — shortest honest successor theorem

G723 isolates a sharper theorem target than Route360's general ternary statement.

A sufficient new input is a **centered same-arc two-slope endpoint variance theorem**: after exact singular-series centering and with the physical joint smooth/gcd/one-count coefficient retained, prove for some fixed `delta>0` that the `Q^2=P` same-arc energy (723.9), or an equivalent dual formulation of

\[
A p_1-Bp_2=A'p_1'-B'p_2',
\]

beats its natural centered scale by `L^-delta` uniformly for the strict U1 geometry and fixed adversarial target ancestry.

Equivalent alternatives remain:

- a genuinely signed two-slope relative trace formula that couples the two DFI spectra before the same-arc diagonal is made positive;
- an anisotropic growing-coefficient ternary-prime singular-series theorem as in Route360/G707;
- a sub-square-root centered prime-pair energy theorem after fixing slopes.

Current nonzero-frequency Kloosterman technology is already strong enough in power scale on the cross-arc benchmark; the missing information is the centered endpoint variance on the same arc.

## T12 — exact diagnostics

`outputs/G723/checker.py` verifies:

- DFI endpoint identity `Q^2=P`;
- inherited strict U1 exponent ranges;
- the Bettin–Chandee nonzero-mode relative exponents, with worst saving `P^-1/40` before a root and `P^-1/80` after one root;
- 1,120 exact additive-reciprocity instances;
- 44,496 determinant parametrization instances;
- 24,442 exact phase-reduction instances identifying reciprocal frequency `u'-u`.

Final checker output begins `G723 exact diagnostics: PASS`. Finite computations are diagnostics only; all structural identities above are algebraic.

## T13 — verdict / classification

**SHARPENED NEGATIVE / NEW TWO-SLOPE SAME-ARC CERTIFICATE. NO STAGE-B EXTRA LOG.**

Proved structural content:

- keeping `A,B` jointly really replaces G707's one-sided diagonal by a genuine four-variable equality;
- a real two-frequency delta geometry requires the second physical copy; a fake second frequency for one scalar equation collapses;
- two DFI deltas have exact conductor `Q=P^(1/2)` and nonzero cross-arc determinant only at the top conductor;
- nonzero determinant produces a genuine Kloosterman-fraction phase with reciprocal frequency `u'-u`;
- the binding `Delta=0` sector is the same-arc, centered joint two-slope variance at the exact additive-large-sieve endpoint `Q^2=P`.

Literature/source comparisons:

- DFI delta statement: primary-source verified;
- Bettin–Chandee: nonzero-mode power strength is ample in the favorable separable benchmark, but G723 does not promote this benchmark to a full exact physical-weight theorem;
- Blomer–Pascadi/current Kloosterman improvements: do not estimate the same-arc zero-determinant centered variance.

Open:

- any fixed `L^-delta` gain for Stage B;
- the centered same-arc endpoint variance theorem;
- U1 equality;
- Goldbach.

**Goldbach remains OPEN.**
