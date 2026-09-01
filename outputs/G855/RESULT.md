# G855 RESULT — end-to-end repaired Bado `(1+1.768)` proof gate

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Parameter: `a=221/125=1.768`.  
Task SHA-256: `e816a1ca5c42ce08ea00db57878d87dd53cc4c301179be2c38c30ea54409fdc2`.  

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

The **scalar endgame is verified**: the fixed-`N` count implication, one-count normalization, sign direction, primary-source residue substitutions, support inequalities used at `a=221/125`, and the exact rational numerical gap are mutually compatible. If a fully source-legal repaired bad-semiprime upper theorem supplies

\[
B_a(N)\le \left(\frac{182658044}{92726625}+o(1)\right)
C(N)\frac{N}{(\log N)^2},
\tag{855.1}
\]

then Runbo Li's published fixed-target lower bound gives

\[
D^*_{1,2}(N)-B_a(N)
\ge
\left(\frac{1365209}{463633125}+o(1)\right)
C(N)\frac{N}{(\log N)^2}-O(1)>0
\tag{855.2}
\]

for every sufficiently large even `N`, and hence Proposition `(1+221/125)=(1+1.768)` follows.

But the **analytic repair gate is not closed at this child's dependency cutoff**. The exact next-wave modules intended to turn the repair ledger into a promotion-grade theorem — G850 (fully repaired Proposition 4.5), G851 (hostile duplicate), G852 (two-log removal), G853 (small-`nu` endpoint), and G854 (prime-power/survivor cleanup) — had **no `RESULT.md` at the G855 dependency gate**. They therefore cannot be used positively. Frozen G798–G809 show that the written preprint has concrete repairable defects, not a verified Proposition 4.5. G855 is forbidden to replace absent audited lemmas by “standard/plausible” prose.

Thus the correct classification is neither `VERIFIED` nor `FAIL`:

- **not VERIFIED:** the repaired analytic upper theorem (855.1) is not yet a frozen, independently audited dependency;
- **not FAIL:** no contradiction was found in the fixed-target architecture, the main exponent polytope, normalization, signs, or exact final coefficient; all known defects have localized plausible repairs with visible room.

Bado's August-2026 source remains a recent author preprint/candidate breakthrough, not verified literature. **Binary Goldbach remains OPEN.**

---

## 1. Dependency gate and chronology

Only evidence already frozen/hash-valid when G855 closed its dependency gate is used positively.

### 1.1 Frozen Bado-axis inputs available to G855

The following `RESULT.md` files were hash-sidecar valid and read-only at the gate:

| child | SHA-256 | usable conclusion |
|---|---|---|
| G796 | `33b96003b023326fba3c3c0e47064c0f1fa5bd44cb62923cc0ca9605e77d6200` | strict-blind baseline bad coefficient reconstructed |
| G797 | `b2bd37cf77b1855996f64328327e76a855b60fe47346530608209ee567b5b250` | Bado provenance/status only |
| G798 | `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd` | distribution transfer: `REPAIR`, exponent mechanism survives |
| G799 | `008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03` | Lichtman interface: residue compatibility, but written Prop. 4.5 incomplete |
| G800 | `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5` | double HB ranges: concrete repair gaps |
| G801 | `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289` | one-count/sign chronology: `REPAIR` with explicit local fixes |
| G802 | `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1` | normalization PASS after endpoint/deweighting repair |
| G803 | `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8` | exact numerical inequality PASS |
| G804 | `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446` | prior end-to-end gate: NOT PROMOTED / REPAIR |
| G805 | `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355` | independent bad-semiprime route context |
| G806 | `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf` | Runbo Li published fixed-N lower bound source audit |
| G808 | `50badacfbd3087acf7d1dfa2c612b591abfee07ca4ad923e6d5c920f2236e5a1` | adversarial failure search: REPAIR, no fatal contradiction found |
| G809 | `a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98` | modern distribution source audit: conditional pass with explicit repair |

### 1.2 Repair modules unavailable at the gate

The task packets exist, but **no `outputs/G850/RESULT.md` through `outputs/G854/RESULT.md` existed at G855's dependency gate**:

- G850 — write a fully repaired Bado Proposition 4.5;
- G851 — hostile duplicate of that repaired theorem;
- G852 — uniform two-log removal lemma;
- G853 — exact small-`nu` Type-II endpoint repair;
- G854 — AP-specific prime-power deweighting and terminal-survivor repair.

This absence is decisive. G855 may explain the intended repairs, but cannot promote them to established lemmas.

### 1.3 Required G824/G830 chronology

The G855 packet records both as unfinished at dispatch.

- **G824:** by the G855 dependency gate it had subsequently become frozen/hash-valid, SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`. It concerns the separate H4/M2 line and is **not used** in the Bado implication.
- **G830:** at the same gate its `RESULT.md` was neither sidecar-valid nor read-only; it remained **unusable**. It too concerns H4 and is not used here.

No result is smuggled across these chronology rules.

---

## 2. Exact physical implication

Define the repaired Chen count

\[
D^*_{1,2}(N)
:=\#\{p\in\mathbb P:p<N,\ 2\le N-p,\ \Omega(N-p)\le2\}.
\tag{855.3}
\]

The only difference from the convenient literal `Omega(N-p)<=2` rewrite is the possible isolated endpoint `N-p=1`; hence

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\tag{855.4}
\]

For `1<a<2`, let

\[
B_a(N):=\#\{(p,r,q):N=p+rq,\ p,r,q\in\mathbb P,\ r\le q,\ r>q^{a-1}\}.
\tag{855.5}
\]

The convention `r<=q` canonically orients every semiprime complement, including `r=q`. Therefore one bad semiprime is counted exactly once, and no factor `2` is present. Prime complements counted by `D^*_{1,2}` are outside `B_a` and already give a good `(1+a)` representation using the auxiliary factor `r=1`.

Consequently

\[
B_a(N)<D^*_{1,2}(N)
\Longrightarrow
\text{Proposition }(1+a)\text{ for this fixed }N.
\tag{855.6}
\]

This elementary implication is independent of Bado's analytic transfer.

G801 also identifies the terminal-sieve cleanup required before a local sifted set can literally be identified with the prime-complement count. Because the sieve product omits primes dividing `N`, a composite terminal survivor has least prime divisor dividing `N`, which in the prime-pair geometry forces `r|N` or `q|N`. Excising those pairs costs `o(N/log^2N)` in the Bado range. This is part of the required repaired theorem and is exactly the kind of detail assigned to G854; G855 does not silently declare that absent module proved.

---

## 3. Published lower-bound side: Runbo Li

G855 directly re-read the preserved primary source of Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, and the official published PDF.

The source fixes a sufficiently large even integer `N`, defines `P_r` as an integer with at most `r` prime factors counted with multiplicity, and states

\[
D_{1,2}(N)=\#\{p\le N:p\in\mathbb P,\ N-p=P_2\}.
\tag{855.7}
\]

It defines

\[
C(N)=
\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\tag{855.8}
\]

and Theorem 1.1 states

\[
\boxed{
D_{1,2}(N)\ge \frac{1233}{625}
C(N)\frac{N}{(\log N)^2}}
\qquad
\left(\frac{1233}{625}=1.9728\right).
\tag{855.9}
\]

Primary published PDF SHA-256:
`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.
Preserved arXiv-v4 `main.tex` SHA-256:
`15ba8738602051e6916d772e92b225755fa8448f2eb7974e11d38fe5d6c328b1`.

A current status check again located the 2026 *Mathematical Reports* publication and no correction/retraction affecting this theorem. G806's caveat remains attached: the decimal constant is a published literature theorem, while the project's own hostile audit has not replaced all of Li's numerical quadrature by interval certificates. G855 uses (855.9) strictly as the published theorem it is, not as a newly internally proved numerical lemma.

Since every local factor `(ell-1)/(ell-2)` in the first product is greater than `1`, `C(N)` is bounded below by the fixed positive base Euler product. Hence

\[
C(N)\frac{N}{(\log N)^2}\to\infty,
\tag{855.10}
\]

so all `O(1)` endpoint corrections are eventually dominated by any fixed positive coefficient gap.

---

## 4. Same normalization on the upper-bound side

G796 reconstructed the ordinary bad-semiprime baseline independently, and G802 re-derived its normalization from the local sieve. Both give

\[
K_0(a)
=4\int_{\tau(a)}^{1/2}\frac{d\rho}{\rho(1-\rho)^2}
=4\bigl(2-a-\log(a-1)\bigr),
\tag{855.11}
\]

where

\[
\tau(a)=\frac{a-1}{a}.
\tag{855.12}
\]

The associated bad-count theorem is in the same units

\[
C(N)\frac{N}{(\log N)^2}
\tag{855.13}
\]

as Li's lower bound. There is no conversion between `C(N)` and `2C(N)` at the comparison point, no ordered-pair factor, and no residual `log r log q` weight after a valid deweighting. The common Hardy--Littlewood convention `2C(N)` is irrelevant because both inequalities compared here intentionally use `C(N)`.

The improvement sought by Bado replaces the local coefficient by `4/L-Delta(L)`, and hence

\[
K(a)=K_0(a)-E(a)
\tag{855.14}
\]

for the positive Buchstab/anatomy correction `E(a)`. G803 certifies the numerical lower bound on `E(a)` conditional on this analytic formula. What G855 lacks is a frozen, independently audited repaired theorem proving that the formula survives all transfer/deweighting interfaces.

---

## 5. Fixed-target Lichtman source substitutions

G855 directly re-read the preserved primary Lichtman source

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`,  
SHA-256 `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

### 5.1 Three-factor convolution estimate

The source's “Well-factorable estimate for convolutions” assumes `NM asymp x`, three modulus scales `Q1,Q2,Q3`, and

\[
Q_1<Nx^{-\varepsilon},
\tag{855.15}
\]

\[
N^2Q_2Q_3^2<x^{1-8\varepsilon},
\tag{855.16}
\]

\[
a^\theta NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon},
\tag{855.17}
\]

\[
(NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon}.
\tag{855.18}
\]

It requires 1-bounded coefficient arrays, a rough Siegel--Walfisz short coefficient, coprimality `(q_i,a)=1`, and concludes an arbitrary-log discrepancy estimate uniformly under

\[
0<|a|<x^{1+\varepsilon}.
\tag{855.19}
\]

For Bado the residue is the fixed Goldbach target `a=N_target`, while the local prime-pair product scale satisfies `x=N_target^{1+o(1)}` after the small-product cutoff. Thus, for each fixed theorem epsilon and sufficiently large target,

\[
N_{target}<x^{1+\varepsilon}.
\tag{855.20}
\]

This is a genuine fixed-target substitution, not average-`N` reasoning.

G798/G799/G809 recomputed the Bado modulus exponents and obtained the anatomy function

\[
\vartheta(s)=
\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\},
\tag{855.21}
\]

with `theta=7/32`. G855 sees no contradiction in these source substitutions. The obstruction is instead that the coefficient-class and endpoint repairs must be written as one theorem and hostilely re-audited.

### 5.2 Two-large-variable fallback

Lichtman's “Divisor function in progressions” proposition is uniform over every nonzero residue and permits a divisor-bounded small grouped coefficient, with two rough large variables and an optional one-log factor. Its modulus condition is

\[
Q\le (x/M)^{2/3-3\varepsilon}.
\tag{855.22}
\]

The anatomy ceiling is at most `153/256` before small epsilon losses, leaving the exact raw reserve

\[
\boxed{
\frac23-\frac{153}{256}=\frac{53}{768}>0.}
\tag{855.23}
\]

This confirms that the complementary exponent geometry itself has fixed room. It does **not** solve the double-Heath--Brown two-log bookkeeping: that is precisely the missing G852 certification target.

---

## 6. Exact support checks at `a=221/125`

Set

\[
a=\frac{221}{125},
\qquad
a-1=\frac{96}{125},
\qquad
\tau(a)=\frac{96}{221},
\qquad
\frac1a=\frac{125}{221}.
\tag{855.24}
\]

The bad interval starts strictly inside the enhanced-transfer range:

\[
\boxed{
\frac{96}{221}-\frac{21}{50}
=\frac{159}{11050}>0.}
\tag{855.25}
\]

The two numerical correction rectangles used by G803 also lie within the required rational support with fixed margins. In particular,

\[
\frac{25}{128}-\frac{37}{200}
=\frac{33}{3200}>0,
\tag{855.26}
\]

\[
\frac1a-\frac{27}{50}
=\frac{283}{11050}>0,
\tag{855.27}
\]

\[
\frac7{40}-\frac19
=\frac{23}{360}>0,
\tag{855.28}
\]

and even the stronger cross-rectangle check for `s>2L-1` gives

\[
\frac7{40}-\left(2\frac{27}{50}-1\right)
=\frac{19}{200}>0.
\tag{855.29}
\]

The lower-sieve line `L<=3s` is met sharply at the intended corners:

\[
\frac{21}{40}=3\frac7{40},
\qquad
\frac{27}{50}=3\frac9{50}.
\tag{855.30}
\]

The only numerical-domain repair is measure zero: the analytic region uses strict `L>1/2` while the convenient rectangles were written closed at `L=1/2`. Replace their bottom edges by `L>1/2`, or truncate at `1/2+eta` and let `eta downarrow 0`. This leaves the area integral and strict coefficient bound unchanged.

---

## 7. Sign and one-count chronology

The repaired sign ledger required for a valid proof is:

\[
S_{terminal}=S_{initial}-\sum_{\ell}S_{\ell}.
\tag{855.31}
\]

The initial physical count is upper-sieved, while every extracted positive Buchstab layer is lower-sieved. Therefore

\[
S_{initial}\le UB,
\qquad S_\ell\ge LB_\ell
\quad\Longrightarrow\quad
S_{terminal}\le UB-\sum_\ell LB_\ell.
\tag{855.32}
\]

An improved distribution level increases a positive lower bound `LB_ell`; because the layer was already globally subtracted, this produces a **negative correction to the bad-count upper coefficient**. This is the source of `-Delta(L)`. No favorable sign needs to be recovered from an absolute discrepancy estimate.

For the moving-cutoff freeze, if `Y<ell`, Buchstab gives

\[
S(A_\ell,Y)-S(A_\ell,\ell)=E_{\ell,Y}\ge0,
\tag{855.33}
\]

so the exact outer sign is

\[
\boxed{
-S(A_\ell,\ell)=-S(A_\ell,Y)+E_{\ell,Y}.}
\tag{855.34}
\]

The positive freezing error must be retained and bounded by `o(main)`; dropping it would make the proposed upper bound artificially too small.

Heath--Brown and Möbius signs may be carried algebraically into discrepancy sums. Once an absolute-value/norm theorem is invoked, those internal signs are dead for subsequent physical main-term saving. G801 found no post-norm sign resurrection in the intended Bado chronology. There is no independent Bado Chen-switching sign; Runbo Li's switching is internal to the imported published theorem and does not cross its theorem boundary.

No spectral root-number or `kappa` sign is used by the Bado upper-bound main term. Such signs, if present inside a cited distribution theorem, remain internal to that theorem's absolute discrepancy bound.

---

## 8. The unresolved repaired Proposition 4.5 obligations

The following defects are real in the written candidate proof. Frozen hostile audits classify them as repairable, but G855 has no right to promote the repairs because G850--G854 were unavailable at its dependency gate.

### R1 — lower Type-II small-`nu` endpoint

Bado allows

\[
\varepsilon\le\nu\le\frac13-\varepsilon
\]

but prescribes a modulus factor

\[
D_1=x^{\nu-2\varepsilon}.
\tag{855.35}
\]

For `nu<2 epsilon`, this is below `1`; the displayed factorization is therefore not a literal application of the source theorem. A two-margin HB hierarchy or a separate small-`nu` case looks viable, but the exact repaired cell and every source inequality must be proved and audited. This is G853's designated task.

### R2 — two Heath--Brown logarithms

Applying a `k=3` Heath--Brown expansion separately to `Lambda(r)` and `Lambda(q)` can produce two logarithmic factors. The fallback source theorem explicitly permits one `log n_1`, not a generic two-log weight. A uniform two-variable partial-summation/log-removal lemma is needed before the source interface is literal. This is G852's designated task.

### R3 — long divisor-tail truncation

The candidate text cites Lichtman Lemma 4.3 as if it deleted a divisor-bounded long tail. It does not. Lichtman's own proof first uses a divisor-function progression bound (his Lemma 4.1 pattern) to discard large divisor values and only then invokes the Siegel--Walfisz-preservation lemma where necessary. G809 supplies a credible source-legal local repair with fixed exponent reserve, but G855 still requires that repair to be integrated into the complete theorem rather than used as a slogan.

### R4 — coupled HB range separation

After both HB decompositions, the product constraints belonging to the original `r` and `q` boxes remain coupled. A finite monomial-inequality separation lemma such as Lichtman's range-separation device must be instantiated locally. Regrouping coefficients alone is not a proof that all source intervals are legal.

### R5 — moving cutoff freeze

The candidate's residual upper-sieve sentence is not justified uniformly at the hostile endpoint. G798/G808 give an elementary congruence-count route that can make the total packet-freezing error arbitrarily logarithmically small, but the repaired proposition must carry it explicitly with the positive sign (855.34).

### R6 — coprimality support

The source discrepancy theorems require modulus factors coprime to the residue. Noncoprime moduli cannot be discarded merely because the congruence term is empty: the expected `1/phi(q)` term may remain. The valid route is to inherit `(ell d,N)=1` from the physical sieve support before invoking the theorem.

### R7 — prime-power deweighting

The generic Appendix-A assertion for an arbitrary bounded kernel is false because it drops the outer modulus sum. For the actual AP discrepancy, the congruence part should be controlled by divisor support `d|(uv-N)` and the expected part by reciprocal-phi summability. That repair appears strong enough to make proper prime powers power-negligible on the compact ranges, but G854 was specifically assigned to prove this complete fixed-`N` lemma and was unavailable at G855's gate.

### R8 — terminal physical cleanup

Carry explicitly:

- the at-most-one `N-p=1` endpoint;
- the `r|N` or `q|N` composite terminal survivors;
- the small-product deletion;
- the diagonal endpoint band.

All are lower order in the frozen audits, but they must appear in the final theorem's error ledger.

Until R1--R8 are contained in a single source-legal proof and independently hostilely duplicated, (855.1) is a **conditional target theorem**, not a certified result.

---

## 9. Exact rational numerical gap

No floating-point quadrature is required for the hand-certified `a=221/125` endpoint.

The two correction rectangles give the strict rational lower bounds

\[
E_1>\frac4{615},
\qquad
E_2>\frac{1152}{150775}.
\tag{855.36}
\]

The logarithmic certificates are proved by rational exponential-series inequalities:

\[
\log\frac{23}{18}>\frac6{25},
\qquad
\log\frac{89}{74}>\frac9{50},
\qquad
\log\frac{125}{96}<\frac{33}{125}.
\tag{855.37}
\]

Hence

\[
4\bigl(2-a-\log(a-1)\bigr)
=4\left(\frac{29}{125}+\log\frac{125}{96}\right)
<\frac{248}{125}.
\tag{855.38}
\]

Therefore, conditional only on the analytic correction formula,

\[
\begin{aligned}
K\left(\frac{221}{125}\right)
&<\frac{248}{125}-\frac4{615}-\frac{1152}{150775}\\
&=\boxed{\frac{182658044}{92726625}}=:U.
\end{aligned}
\tag{855.39}
\]

Against Li's exact rational constant,

\[
\begin{aligned}
\frac{1233}{625}-U
&=\frac{1233}{625}-\frac{182658044}{92726625}\\
&=\boxed{\frac{1365209}{463633125}}>0.
\end{aligned}
\tag{855.40}
\]

Thus the coefficient gap itself is unquestionably positive. Its decimal rendering `0.002944589...` is diagnostic only.

The task-owned `check_g855.py` rechecks all load-bearing rational support identities and (855.36)--(855.40) using `fractions.Fraction` only.

---

## 10. Error budget and asymptotic gate

Suppose the missing repaired Proposition 4.5 eventually proves (855.1) with errors satisfying the following already-required ledger:

1. distribution discrepancies: `O_A(x log^{-A}x)` before finitely/polylogarithmically many dyadic/restoration steps;
2. moving-cutoff freeze: arbitrary-log small after the elementary repaired packet estimate;
3. divisor tails: arbitrary-log small after a source-legal progression divisor bound;
4. proper prime powers: `o(C(N)N/log^2N)` using the actual AP modulus ledger;
5. small products: `o(C(N)N/log^2N)`;
6. `r|N`/`q|N` terminal survivors: `o(C(N)N/log^2N)`;
7. diagonal band: `O(delta C(N)N/log^2N)+o(main)`, with `N->infinity` before `delta->0`;
8. `N-p=1`: `O(1)`.

For fixed `a=221/125`, the gap

\[
g:=\frac{1365209}{463633125}
\tag{855.41}
\]

is constant. If the accumulated analytic error is `o(C(N)N/log^2N)`, choose `N` sufficiently large that its coefficient magnitude is `<g/3`; then choose the endpoint-band parameter so its coefficient is `<g/3`. By (855.10), the remaining `O(1)` endpoint is also `<g C(N)N/(3log^2N)` for sufficiently large `N`. Therefore the conditional scalar difference is positive.

This verifies that **there is ample asymptotic bookkeeping room once the repairs are genuinely proved**. It does not prove those repairs.

---

## 11. End-to-end conditional theorem

Assume a future frozen repaired theorem establishes for every sufficiently large fixed even `N`

\[
B_{221/125}(N)
\le
\left(U+o(1)\right)
C(N)\frac{N}{(\log N)^2},
\qquad
U=\frac{182658044}{92726625},
\tag{855.42}
\]

with the physical cleanup and sign chronology of Sections 2, 7 and 10.

Then Li's published theorem and (855.4) give

\[
\begin{aligned}
D^*_{1,2}(N)-B_{221/125}(N)
&\ge D_{1,2}(N)-1-B_{221/125}(N)\\
&\ge \left(\frac{1233}{625}-U+o(1)\right)
C(N)\frac{N}{(\log N)^2}-1\\
&=\left(\frac{1365209}{463633125}+o(1)\right)
C(N)\frac{N}{(\log N)^2}-1.
\end{aligned}
\tag{855.43}
\]

The right side is positive for all sufficiently large even `N`. Thus at least one representation in `D^*_{1,2}` is not `a`-bad, and therefore

\[
N=p+rq,
\qquad
p,q\in\mathbb P,
\qquad r=1\text{ or }r\in\mathbb P,
\qquad r\le q^{a-1},
\tag{855.44}
\]

with `a=221/125`.

So **the logical implication from a repaired bad-count theorem to `(1+1.768)` is verified**. The missing object is exactly the repaired bad-count theorem itself.

---

## 12. VERIFIED / REPAIR / FAIL matrix

| gate | outcome | reason |
|---|---|---|
| fixed adversarial `N` quantifier | **VERIFIED** | Li is fixed-N; relevant Lichtman estimates are residue-uniform enough for `a=N` |
| physical one-count orientation | **VERIFIED after explicit endpoint cleanup** | `r<=q` gives one semiprime; no factor 2 |
| singular-series normalization | **VERIFIED** | both sides use identical `C(N)N/log^2N` units |
| Buchstab/lower-sieve sign direction | **VERIFIED after explicit freeze-sign repair** | correction is subtracted for a physical reason; no post-norm sign reuse |
| exact support at `221/125` | **VERIFIED** | rational margins (855.25)--(855.30) |
| exact numerical inequality | **VERIFIED** | rational gap (855.40) |
| source legality of printed Bado Prop. 4.5 | **NOT VERIFIED / REPAIR** | known small-`nu`, two-log, truncation, range and freeze defects |
| complete AP-specific deweighting/survivor lemma | **NOT VERIFIED / REPAIR** | G854 absent at dependency gate |
| fully repaired Prop. 4.5 | **NOT VERIFIED / REPAIR** | G850 absent |
| independent hostile duplicate of repaired theorem | **NOT VERIFIED / REPAIR** | G851 absent |
| whole `(1+1.768)` theorem | **REPAIR** | conjunctive proof gate fails despite a verified conditional endgame |
| binary Goldbach | **OPEN** | `(1+1.768)` is not `(1+1)` and is not certified here anyway |

There is no basis for `FAIL`: the project has found no counterexample or incompatible theorem hypothesis forcing the coefficient above `1.9728`. There is also no basis for `VERIFIED`: decisive repair modules did not exist at the dependency gate.

---

## 13. Primary-source/status ledger

### Runbo Li

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), nos. 1--2 (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

- official PDF directly checked;
- theorem/definition/current issue directly checked;
- no correction/retraction located in the current targeted status check;
- used positively only for its published fixed-N `1.9728` theorem.

### Jared Duker Lichtman

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1.

- preserved TeX directly checked for the three-factor convolution and two-large-variable propositions;
- fixed-target residue uniformity directly checked;
- no later arXiv revision/correction/withdrawal located in the current status check;
- used positively only at the exact source interfaces recorded above.

### Idriss Olivier Bado

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

- current search still identifies it as a preprint;
- no later arXiv/journal/revision/correction/withdrawal was located at the G855 cutoff;
- **not used as an established theorem**. Its formulas are audit targets and must be independently reconstructed before promotion.

No withdrawn/corrected result is used positively.

---

## 14. Parent-facing reusable statement

> **G855 repaired-Bado gate: REPAIR, with the conditional endgame verified.** At `a=221/125`, the physical count bridge, common `C(N)` normalization, fixed-target Lichtman residue substitutions, Buchstab sign orientation and exact rational support all check. G803's rational certificates give `K(a)<182658044/92726625`, while Runbo Li's published theorem supplies `D_{1,2}(N)>=(1233/625)C(N)N/log^2N`, leaving the exact gap `1365209/463633125>0`. Hence any fully source-legal repaired bad-count theorem with the advertised coefficient and `o(C(N)N/log^2N)` errors immediately proves `(1+1.768)` for all sufficiently large even `N`. However, G855's dependency gate closed before G850--G854 produced any RESULT: the fully repaired Proposition 4.5, hostile duplicate, two-log removal, small-`nu` endpoint repair and AP-specific prime-power/survivor lemma were therefore unavailable. Frozen G798--G809 still classify the manuscript interfaces as REPAIR. The correct project status is consequently **REPAIR, not VERIFIED and not FAIL**. Bado remains a candidate breakthrough; binary Goldbach remains OPEN.
