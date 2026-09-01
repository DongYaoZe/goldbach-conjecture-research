# G823 TRACE — primary literature raid for trilinear `h`-prime-prime reciprocal sums

Date: 2026-09-01

## Assignment

Task: `tasks/G823.md`  
Task SHA-256: `174af613301557d0c62cec178f43f2bd34892e9f4f11f7a7fdcaefe565893470`

Protocol: `00_RESEARCH_PROTOCOL.md`  
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Objective: audit primary literature for source-legal bounds on

\[
\sum_h\sum_{p_1,p_2} a_h b_1(p_1)b_2(p_2)
 e_d(C h\overline{p_1p_2})
\]

at the exact M2 scales, and either find a fixed-power theorem or produce a precise no-match matrix.

All work is at one fixed adversarial even target `N`. No target averaging was used positively. No Lean/lake. No push. Writes confined to `outputs/G823/`.

---

## T1 — Recover the live M2 scale and exact coherent shell

Read controlling frozen G794. The theorem-facing physical block is

\[
H^{-1}\sum_{r\asymp Q}^{sf}\mu(r)
\sum_{d|r}\frac1{\phi(r/d)}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W\,e_d(C h\overline{p_1p_2}),
\]

with

\[
Q=N^{1/2},\qquad H=Q^\eta,\qquad
P=Q^\beta,\qquad \beta=(1+\eta)/2,
\qquad 1/7<\eta<1/6,
\]

and therefore

\[
P^2=QH.
\]

For a dyadic divisor shell

\[
D=Q^\delta,\qquad E=Q^{1-\delta},\qquad r=de,
\]

the `(r,d)` count with the coefficient `1/phi(e)` has power mass `D Q^o(1)`. The trivial restored shell is `D P^2`; the M2 critical scale is `Q^2`. Thus the top shell needs a full `H^{-1}` theorem gain.

Status: exact/frozen project input + elementary scale derivation.

---

## T2 — Bettin--Chandee primary theorem

Read cached primary TeX:

`outputs/G55/bettin_chandee_primary.tex`

SHA-256:

`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Key source statement: Theorem `thm:boundTri`, bounding

\[
\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\bar m/n\right)
\]

with arbitrary coefficient sequences and an explicit two-branch power bound.

Performed the most favorable legal M2 shell substitution after the already-certified reciprocity/tensor separation. The restored exponents reduce to

\[
6/5+3\delta/4+19\eta/20,
\qquad
1+\eta+7\delta/8.
\]

The first binding branch is safe only for

\[
\delta<16/15-(19/15)\eta.
\]

Endpoint values:

- `eta=1/7`: `delta<31/35`;
- `eta=1/6`: `delta<77/90`.

At `delta=1` both BC branches are fixed-power supercritical.

Classification: real intermediate component saving, but not a top-shell closure.

---

## T3 — Wright fixed-factor Bettin--Chandee improvement

Read primary TeX:

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`

SHA-256:

`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Key source statement: Theorem `BCimprovement`, a Bettin--Chandee-style trilinear bound when the denominator contains a fixed factor `R`.

Mapped the best fixed-factor orientation onto the M2 reciprocal shell. The top-shell restored deficit simplifies to

\[
(21\eta-1)/20>0
\]

throughout the maintained M2 strip.

Endpoint deficits:

- `1/10` at `eta=1/7`;
- `1/8` at `eta=1/6`.

Classification: no-match for the top collar.

---

## T4 — DFI primary bilinear Kloosterman fractions

Read extracted primary text:

`outputs/G333/duke_friedlander_iwaniec_1997.txt`

SHA-256:

`48b907b639471169d6142a3ca84e90b82a9eb18a5c961ab4f73c768f6b228bcc`.

Audited Theorems 1--3, in particular Theorem 2

\[
B(M,N)\ll ||\alpha||||\beta||(a+MN)^{3/8}(M+N)^{11/48+\varepsilon}.
\]

The favorable top-shell saving benchmark is

\[
(1-5\eta)/48,
\]

which is positive but far smaller than the required `eta`. The remaining top deficit is

\[
\eta-(1-5\eta)/48>0.
\]

Classification: local fixed-power theorem, no restored top-shell match.

---

## T5 — Irving and Fouvry--Shparlinski prime reciprocal averages

Read A. J. Irving primary TeX:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Relevant source interfaces:

- Lemma `typeiinomax` for fixed numerator and average over moduli;
- Theorem `thm2` for average prime reciprocal sums.

The favorable M2 top ledger still leaves

\[
(11\eta-1)/8>0.
\]

Read Fouvry--Shparlinski primary extracted text:

`outputs/G720/sources/fouvry_shparlinski_2011.txt`

SHA-256:

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Audited Theorems 3.1--3.3. These are useful one-prime or average-modulus bounds but do not spend the complete physical `H × P × P` family at fixed target. Their direct placements remain power-supercritical after full restoration.

Classification: no whole-shell match.

---

## T6 — Korolev--Changa / G794 pointwise route

Used frozen hostile audit G794 rather than re-promoting the previously rejected global claim.

G794 independently verified that Korolev--Changa 2020 supplies a legitimate fixed-power pointwise estimate after freezing `(r,h,p2)`, but the largest source-level power is still tiny compared with `H=Q^eta`.

The restored pointwise architecture loses an explicit factor

\[
H Q^{-c},
\]

and remains fixed-power supercritical.

Classification: local source theorem valid; whole M2 promotion invalid.

---

## T7 — Current complete-Kloosterman theorem family

Read Blomer--Pascadi current primary TeX:

`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Their fixed-modulus bilinear complete-Kloosterman theorem gives strong savings in the correct complete kernel, including `c^{-1/32}` in the square-root critical range.

However the raw G823 reciprocal kernel is not yet a complete Kloosterman sum. Frozen G742/G754 establish the exact one-prime dualization to a signed complete-Kloosterman divisor shell, but simultaneously expose a full conductor-width additive Fourier vector. Exact Parseval shows this width has real physical energy; positive block reconstruction costs more than current fixed-modulus theorems save.

G823 therefore does not stack the `c^{-1/32}` saving illegally on the raw prime-prime bound. An explicitly optimistic stack was kept only as a diagnostic and remains supercritical anyway.

Classification: no direct whole-packet match.

---

## T8 — Decisive positive source: Bourgain--Garaev general modulus

Located and directly read the primary source

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`

SHA-256:

`f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.

Bibliographic status checked against the publisher during G823:

J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014), 43--64, DOI `10.4064/aa164-1-4`.

The exact source corollary is labeled

`cor:doubleKloostWithPrimes`.

For modulus `m`, `(a,m)=1`, prime variables and arbitrary bounded coefficients it gives

\[
|S|<C(k_1,k_2)
A_1^{1/(2k_1k_2)}A_2^{1/(2k_1k_2)}N_1N_2,
\]

where

\[
A_i=N_i^{k_i-1}m^{-1/2}+m^{1/2}N_i^{-k_i}.
\]

M2 substitution:

\[
m=d\asymp D,
\qquad
N_1=N_2\asymp P.
\]

Since `sqrt(D)<P` on the entire M2 divisor range, the literal optimal source choice is simply

\[
k_1=k_2=1.
\]

Therefore

\[
|S_d(h)|
\ll
P^2\left(D^{-1/2}+D^{1/2}/P\right)Q^{o(1)}.
\]

This theorem allows arbitrary general modulus and arbitrary bounded prime coefficients, so the already-certified theorem-facing tensor cell is legal.

Classification: primary literature, used positively.

---

## T9 — Restore the physical shell and derive the new frontier

The exact shell coefficient/count power is `D`; the `H` material count cancels the physical `H^{-1}` prefactor. Thus

\[
|B_D|\ll
D P^2(D^{-1/2}+D^{1/2}/P)Q^{o(1)}
\]

or

\[
|B_D|\ll
(D^{1/2}P^2+D^{3/2}P)Q^{o(1)}.
\]

Using `D=Q^delta`, `P=Q^beta`, `beta=(1+eta)/2`, the branches have exponents

\[
\delta/2+1+\eta,
\qquad
3\delta/2+\beta.
\]

The first is always below `2` for `delta<=1`. The second is below `2` exactly when

\[
\delta<1-\eta/3.
\]

Endpoint frontiers:

- `eta=1/7`: `20/21`;
- `eta=1/6`: `17/18`.

This strictly dominates the BC frontier.

Classification: new proved component theorem from a published primary source.

---

## T10 — Reparameterize the survivor by the complementary divisor

Put

\[
E=Q^\xi,
\qquad
D=Q^{1-\xi}.
\]

The binding Bourgain--Garaev branch has excess over `Q^2`

\[
(\eta-3\xi)/2.
\]

Therefore the exact remaining collar is

\[
0\le\xi\le\eta/3,
\qquad
E\le H^{1/3}.
\]

The restored BG bound can be written

\[
Q^2(H/E^3)^{1/2}Q^{o(1)}.
\]

At `E=H^(1/3)` it is critical. At `E=1` it misses by exactly `H^(1/2)`.

This yields the weakest useful successor gain

\[
(E^3/H)^{1/2}
\]

(up to a fixed logarithmic reserve).

Classification: exact algebraic reformulation.

---

## T11 — Exact exponent diagnostics

Created/updated

`outputs/G823/CHECKER.py`.

The checker uses exact Python `Fraction` arithmetic for every rational exponent. It verifies:

- `beta=(1+eta)/2`;
- BC shell exponents and endpoints;
- BG frontier `delta=1-eta/3`;
- exact equality `3/2*(1-eta/3)+beta=2`;
- top BG excess `eta/2`;
- complement excess `(eta-3xi)/2`;
- BG frontier strictly exceeds BC frontier at both maintained endpoint tests;
- DFI / Irving / Wright endpoint deficits remain positive.

Preserved successful output:

`outputs/G823/CHECKER.txt`.

Final line:

`G823 EXACT EXPONENT DIAGNOSTICS PASS`

Finite arithmetic diagnostics are not proofs of the analytic theorem.

---

## T12 — Final classification

Positive result:

\[
\boxed{D<Q^{1-\eta/3}\text{ is fixed-power negligible on compact cells}.}
\]

Unresolved collar:

\[
\boxed{E=Q/D\lesssim H^{1/3}.}
\]

Top remaining power deficit under the best direct Bourgain--Garaev prime-prime theorem:

\[
\boxed{H^{1/2}.}
\]

No current audited source supplies the missing joint material cancellation while preserving the fixed adversarial target and physical chronology.

M2 remains OPEN. Goldbach remains OPEN.

---

## T13 — Completion validation

Final validation after writing RESULT/TRACE:

- `python outputs/G823/CHECKER.py`: PASS;
- `git diff --check -- outputs/G823`: PASS;
- task scope: repository status for the child is confined to `outputs/G823/`;
- secret scan of `outputs/G823/**`: no findings;
- `RESULT.md` frozen read-only;
- final RESULT SHA-256:
  `54d0ae18ebc6740cec9f39793f431555cf5fca57695097827516cd1c4612b9c5`;
- `RESULT.sha256` written with that hash;
- no Lean/lake command and no push.

Durable child may now be marked complete.
