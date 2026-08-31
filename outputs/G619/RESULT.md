# G619 RESULT — hostile source and normalization audit of G612 H4 target-gcd descent

Date: 2026-08-31
Durable child: `goldbach-g619-260831`
Logical session: `s_ee3572722e6fce085d882b7c`

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

G612's two-stage target-gcd **algebra is correct**, and its fixed-power deletion of packets with large target-gcd product survives hostile normalization after a small repair. However, the claimed Möbius Type-I re-entry is **not source-legal as written**. The exact descended packet is not a bare Möbius progression: its gcd selectors force

\[
\boxed{(n_2,c)=1,}
\]

where `c` is the fixed adversarial reduced H4 target. Murty--Vatwani Proposition 3 / Siebert--Wolke Corollary 1 control bare `mu(n)` in arithmetic progressions; they do not state the required estimate for the growing target-sieved sequence

\[
f_c(n):=\mu(n)1_{(n,c)=1}
\]

uniformly in the H4 target `c`. The displayed threshold

\[
\frac d e\ge \frac{E_0^2}{Y}(\log N)^{2B}
\]

is algebraically the correct square-root threshold **if** such a uniform target-sieved Möbius BV theorem is supplied, but that theorem is not the cited printed input.

The tau-gauge no-go is essentially correct, with a quantifier repair: multiplication by `(k_2/E_1)^{i tau}` preserves the actual G609 mixed smooth class only after enlarging the fixed logarithmic seminorm budget by an explicit amount depending on the derivative order and the material exponent `D`. Thus it gives an equivalence for a theorem quantified over **all legal smooth weights with adjustable fixed-polylog budgets**; it does not gauge away the actual coupled Fourier integral.

Accordingly the strongest unconditional parent statement presently justified is:

\[
\boxed{
\text{exact target-gcd descent}
\; +\;
 de\ge Y^\eta\text{ fixed-power deletion}
\; +\;
\text{pointwise all-weight tau-gauge no-go},
}
\]

with no unconditional `d/e` Type-I deletion. The hard survivor may be restricted to `de<Y^eta`, but the further Route284 ratio restriction must be demoted to a **conditional interface** pending a uniform target-sieved Möbius BV input.

Whole H4 remains open. **Goldbach remains OPEN.**

---

## 1. Exact two-stage descent: PASS, with two useful coprimalities added

Start on nonzero Möbius support with

\[
kE+an=c,\qquad (a,c)=1,
\tag{1.1}
\]

so `E,n` are squarefree.

Define

\[
d=(E,c).
\]

Since `d|E,c`, equation (1.1) gives `d|an`; because `(a,d)=1`,

\[
d|n.
\]

Write

\[
E=dE_1,\qquad n=dn_1,\qquad c=dc_1.
\]

Then

\[
kE_1+an_1=c_1,
\]

and squarefreeness/exactness gives

\[
(d,E_1n_1)=1,\qquad (E_1,c_1)=1.
\tag{1.2}
\]

The two physical `d`-Möbius signs cancel:

\[
\mu(E)\mu(n)=\mu(E_1)\mu(n_1).
\]

Now define

\[
e=(k,c_1).
\]

A populated tuple has `(a,k)=1`, since a common prime divisor of `a,k` would divide `c`, contradicting `(a,c)=1`. Hence `(a,e)=1`, and from the descended equation `e|n_1`. Thus `e` is squarefree. Also `(d,e)=1`, because `e|n_1` while `(d,n_1)=1`.

Write

\[
k=e k_2,\qquad n_1=e n_2,\qquad c_1=e c_2.
\]

Then exactly

\[
\boxed{k_2E_1+an_2=c_2.}
\tag{1.3}
\]

The G612 coprimalities are valid:

\[
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\tag{1.4}
\]

\[
(de,E_1n_2)=1.
\tag{1.5}
\]

Two additional identities should be made explicit in the parent statement:

\[
\boxed{(a,E_1)=1,\qquad (E_1,c)=1.}
\tag{1.6}
\]

The first follows already from `(a,E)=1`, forced by (1.1); the second follows from `(E_1,de)=1` and `(E_1,c_2)=1` because `c=de c_2`.

The physical sign and material ratio phase transport exactly as G612 states:

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\tag{1.7}
\]

No sign is reused after a positive norm, and `(d,e)` is a deterministic one-count partition of each original tuple.

**Classification:** `proved_lemma / PASS`.

---

## 2. Hidden exact selector: the descendant is target-sieved Möbius

The decisive hostile observation is that (1.4) is not merely an outer harmless gcd condition.

Let `p|c_2`. Since `(aE_1,c_2)=1`, reducing (1.3) modulo `p` gives

\[
k_2E_1\equiv -a n_2\pmod p.
\]

Therefore

\[
p|k_2\quad\Longleftrightarrow\quad p|n_2.
\]

Hence

\[
\boxed{(k_2,c_2)=1\quad\Longleftrightarrow\quad(n_2,c_2)=1.}
\tag{2.1}
\]

Combining (2.1) with `(de,n_2)=1` from (1.5) and `c=de c_2`, one obtains the exact target selector

\[
\boxed{(n_2,c)=1.}
\tag{2.2}
\]

Thus, after fixing `(d,e)` and `E_1`, the Möbius progression occurring in the **exact** packet is of the form

\[
\boxed{
\sum_{\substack{n_2\asymp Y'\\
n_2\equiv c_2\bar a\pmod{E_1}\\
(n_2,c)=1}}
\mu(n_2)\,W_{E_1,d,e,\tau}(n_2),
}
\tag{2.3}
\]

where

\[
Y'=Y/(de),
\qquad
k_2=(c_2-an_2)/E_1\asymp K/e.
\]

The residue is legitimate because `(a,E_1)=1`.

The indicator `1_{(n_2,c)=1}` is arithmetic and discontinuous. It cannot be absorbed into the smooth partial-summation weight. Dropping it changes the packet and can add a main-scale set of artificial terms.

This is the first source-interface failure in G612 Section 7/T08.

**Classification:** `proved_lemma`; G612's phrase “all target/coprimality conditions are source-legal” is `FAIL` as written.

---

## 3. Transformed lengths and localizer geometry

On a live balanced block

\[
KE_0\asymp aY\asymp c,
\tag{3.1}
\]

the exact scales after fixing `(d,e)` are

\[
\boxed{
K'=K/e,\qquad
E'=E_0/d,\qquad
Y'=Y/(de),\qquad
c'=c/(de)=c_2.
}
\tag{3.2}
\]

Balance is preserved:

\[
K'E'\asymp aY'\asymp c'.
\tag{3.3}
\]

For the physical product and ratio coordinates

\[
m=kE,\qquad z=\log(k/E),
\]
put

\[
m'=k_2E_1,\qquad z'=\log(k_2/E_1).
\]
Then

\[
\boxed{m=de\,m',\qquad z=z'+\log(e/d).}
\tag{3.4}
\]

Therefore a ratio cell `k/E~R` is relabeled as

\[
\boxed{k_2/E_1\asymp (d/e)R.}
\tag{3.5}
\]

This ratio-scale transport is not displayed in G612 but is needed for a complete localizer ledger. It causes no analytic loss: it is a constant dilation/translation of normalized factor coordinates.

For fixed `k_2`, all solutions of (1.3) are

\[
E_1=E_{1,*}+at,
\qquad
n_2=n_{2,*}-k_2t.
\]

The continuous fiber scale is

\[
T_{d,e}\asymp
\min\!\left(\frac{E_0}{ad},\frac{Y}{dK}\right).
\tag{3.6}
\]

For integer counting the hostile upper bound must retain the discrete `+1`:

\[
\#\{t\}\ll 1+T_{d,e}.
\tag{3.7}
\]

That `+1` matters for the exact normalization of very short fibers, although it does not destroy the fixed-power `de` deletion below.

**Classification:** scale map `PASS`; G612's fiber normalization needs `REPAIR` by (3.7).

---

## 4. Large `de` deletion: PASS after normalization repair

There are `O(K/e)` possible `k_2` values. From (3.7),

\[
\#\{(k_2,E_1,n_2)\}_{d,e}
\ll
\frac Ke\left(1+\frac{Y}{dK}\right)
=
\frac Ke+\frac{Y}{de}.
\tag{4.1}
\]

G612 records only the second term. The first cannot always be discarded when the affine fiber has fewer than one continuous unit.

However (3.1) and `d\ll E_0` give

\[
\frac Ke
\ll
\frac{aY}{E_0e}
\ll
\frac{aY}{de}.
\tag{4.2}
\]

Thus, with inherited logarithmic weights,

\[
\boxed{
|T_{\tau;d,e}|
\ll
\frac{Y}{de}\,N^{o(1)}.
}
\tag{4.3}
\]

Here the harmless `N^{o(1)}` includes the subpower H4 slope `a` and fixed localizer/divisor bookkeeping. Unless a stronger fixed-polylog bound on `a` is separately imposed, G612's literal `Y/(de)L^{O(1)}` should not be promoted.

For one fixed adversarial row the possible `(d,e)` states satisfy `de|c` and are at most `tau(c)^2=N^{o(1)}`. Hence, for every fixed `eta>0`,

\[
\sum_{de\ge Y^\eta}|T_{\tau;d,e}|
\ll
Y^{1-\eta}N^{o(1)}.
\tag{4.4}
\]

The physical `u` family is one-count of length `X`; `g=(Bu,C)` and then `(d,e)` are deterministic, not independent polynomial families. On a maintained strict heavy-H4 cell

\[
Y=N^{\delta+o(1)}
\]

for some fixed `delta>0`. Therefore restoring every physical outer family gives

\[
\boxed{
\sum_u\sum_{de\ge Y^\eta}|T_{u,\tau;d,e}|
\ll
XY\,N^{-\delta\eta+o(1)},
}
\tag{4.5}
\]

a genuine fixed-power saving. The `N^{o(1)}` normalization is harmless here because it is paid against a fixed power, not against a mere logarithm.

No Möbius cancellation is used in (4.1)--(4.5).

**Classification:** G612's **component conclusion PASS**, packet normalization `REPAIR`.

---

## 5. What the primary Möbius-BV sources actually state

### Murty--Vatwani Proposition 3

The directly inspected primary paper *A remark on a conjecture of Chowla*, Proposition 3, states that for every `A>0` there is `B=B(A)>0` such that

\[
\boxed{
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{r\pmod q}\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv r\pmod q}}
\mu(n)
\right|
\ll_A x(\log x)^{-A}.
}
\tag{5.1}
\]

The maximum is over all residue classes and endpoints. This is exactly the source used by G595/G612 for the **bare** Möbius Type-I range.

It contains no factor `1_{(n,c)=1}` with a growing target `c`.

### Siebert--Wolke Corollary 1

The original 1971 scan on printed p.328 gives the same root-minus-log maximal theorem for the bare Möbius function. Again, no growing target sieve is present.

### Siebert--Wolke Theorem 1 does not automatically repair the uniformity

The original p.327 theorem treats a fixed real multiplicative function `f`, under prime-value hypotheses, with the constants and the admissible `B` explicitly allowed to depend on `f`.

For a **fixed** integer `c`, the function

\[
f_c(n)=\mu(n)1_{(n,c)=1}
\tag{5.2}
\]

is multiplicative and formally fits Theorem 1 with the root exponent `1/2`: at primes, `f_c(p)=-1` unless `p|c`, where it is `0`, so choosing the theorem's integer parameter `tau=1` leaves only the finitely many prime divisors of that fixed `c` in its prime-value error condition.

But this does not yield the H4 statement needed here. In the Goldbach problem `c` varies with the adversarial target and with `N`; Theorem 1's `B` and implied constants are allowed to depend on the entire function `f_c`. The printed theorem supplies no uniformity over this growing family.

Thus neither Murty--Vatwani Proposition 3, Siebert--Wolke Corollary 1, nor the printed formulation of Siebert--Wolke Theorem 1 proves the target-uniform estimate required by (2.3).

**Classification:** primary-source mismatch `FAIL` for the G612 Type-I re-entry as an unconditional literature-dependent claim.

---

## 6. The `d/e` threshold algebra is correct — conditionally

If one had a source-legal BV theorem for the exact target-sieved sequence in (2.3), the descended modulus and summation lengths would be

\[
q\asymp E_0/d,
\qquad
x\asymp Y/(de).
\]

The exact root-minus-log condition would be

\[
\boxed{
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}.
}
\tag{6.1}
\]

Squaring and rearranging gives

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
}
\tag{6.2}
\]

Thus G612's ratio algebra is correct. On the retained range `de<Y^eta` with any fixed `eta<1`, the logarithms `log(Y/(de))`, `log Y`, and `log N` are comparable on a strict macroscopic H4 cell, so after changing fixed constants one may write schematically

\[
\frac d e\gtrsim \frac{E_0^2}{Y}(\log N)^{2B}.
\]

The failure is **not** exponent arithmetic; it is the theorem hypothesis at (2.3).

Accordingly Route284 must not currently delete all states satisfying (6.2).

**Classification:** threshold derivation `PASS`; unconditional theorem attachment `FAIL`.

---

## 7. Exact missing theorem for the ratio deletion

A sufficient repair is the following new uniform target-sieved Möbius BV statement.

For every `A>0` there exists `B=B(A)>0` such that, uniformly for every relevant fixed adversarial H4 target `c` and every `x` in the maintained macroscopic range,

\[
\boxed{
\sum_{\substack{q\le x^{1/2}(\log x)^{-B}\\(q,c)=1}}
\max_{r\pmod q}\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv r\pmod q\\(n,c)=1}}
\mu(n)
\right|
\ll_A x(\log x)^{-A},
}
\tag{7.1}
\]

with constants uniform in `c`.

If (7.1) were proved, then G612's partial summation is legal: the remaining `log(e k_2)`, Mellin phase, and actual descended smooth localizer have fixed-polylog variation on `|tau|<=L^D`; the outer `E_1` restrictions are harmless because (5.1)/(7.1) already sum absolute maxima over moduli. The fixed `(d,e)` error would have natural scale `Y/(de)L^{-A'}`, and full state restoration would cost only

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\le(1+\log c)^2.
\]

Therefore (7.1) would indeed validate the ratio deletion at (6.2).

But (7.1) is a **new theorem input**, not a restatement of the cited Murty--Vatwani/Siebert--Wolke corollary.

---

## 8. Tau-gauge audit with the actual mixed seminorms

Route278/G609 supplies the legal physical factor-cell seminorms. In `(m,z)` coordinates the actual cell satisfies, for every fixed `R,S`,

\[
\mathfrak N_{R,S}(F)
:=
\sup_{\xi,m}
\sum_{j\le R}\sum_{r\le S}
\left\|(m\partial_m)^r\partial_z^jF_{\xi,m}\right\|_{L^1(dz)}
\le L^{C_{R,S}},
\tag{8.1}
\]

for fixed exponents `C_{R,S}`.

Under the `(d,e)` descent, define the descended physical profile by

\[
F^{d,e}_{\xi,m'}(z')
:=F_{\xi,de\,m'}\!\left(z'+\log(e/d)\right).
\tag{8.2}
\]

By (3.4),

\[
(m'\partial_{m'})^r\partial_{z'}^jF^{d,e}_{\xi,m'}
=
\left[(m\partial_m)^r\partial_z^jF_{\xi,m}\right]_{
 m=de m',\ z=z'+\log(e/d)}.
\]

Hence the descent itself preserves the mixed seminorm budget exactly:

\[
\mathfrak N_{R,S}(F^{d,e})\le L^{C_{R,S}}.
\tag{8.3}
\]

Now multiply pointwise by the variable material phase

\[
e^{i\tau z'}=(k_2/E_1)^{i\tau}.
\]

Leibniz gives, for `|tau|<=L^D`,

\[
\boxed{
\mathfrak N_{R,S}\!\left(e^{i\tau z'}F^{d,e}\right)
\ll_{R,S}
L^{C_{R,S}+DR}.
}
\tag{8.4}
\]

The inverse gauge `e^{-i tau z'}` has the same bound. The state phase `(e/d)^{i tau}` has modulus one and costs no seminorm. In Fourier language it is exactly the phase generated by translating the ratio coordinate by `log(e/d)`.

Therefore the correct no-go is:

> For fixed material exponent `D` and fixed finite derivative budget, a pointwise theorem that is uniform over **all** legal smooth weights, allowing the theorem constants/log losses to depend on the fixed seminorm budget, is equivalent up to the budget change `C_{R,S}->C_{R,S}+DR` to the corresponding `tau=0` theorem.

This is enough to support G612's strategic conclusion that a universal arbitrary-coefficient pointwise punctured-tau theorem gains nothing merely from the Mellin phase.

But two overstatements must be avoided:

1. the gauged weight need not have the **same numerical seminorm exponent** as the original physical weight;
2. this does not apply to the actual integrated Fourier kernel as a coupled object in `tau`. The physical theorem may exploit cancellation across `tau`, and G612 correctly keeps that possibility in its integrated successor target.

**Classification:** tau-gauge mechanism `PASS`; theorem-facing quantifiers `REPAIR` as above.

---

## 9. Tao--Teräväinen source check

The directly inspected current v4 source of Tao--Teräväinen's quantitative Gowers-uniformity paper gives the Vaughan-type decomposition used structurally by G612:

- Type I: divisor-bounded coefficients with divisor variable up to `N^(2/3)`;
- twisted Type I;
- Type II: two factors larger than `N^(1/3)` with divisor-bounded coefficients;
- a negligible remainder.

The source also records the explicit Vaughan identity for `Lambda` and an analogous decomposition for `mu`.

G612 uses this only to explain that exact decomposition does not itself solve the surviving fixed-target two-Möbius Type-II packet. That source use is accurate; no Tao--Teräväinen Gowers theorem is silently imported as an H4 cancellation theorem.

**Classification:** `PASS / structural literature interface only`.

---

## 10. PASS / REPAIR / FAIL ledger

| G612 / Route284 item | G619 verdict |
|---|---|
| `d=(E,c)` forces `d|n` | **PASS** |
| `e=(k,c/d)` forces `e|n/d` | **PASS** |
| `d,e` squarefree and `(d,e)=1` | **PASS** |
| final equation `k_2E_1+an_2=c_2` | **PASS** |
| physical Möbius sign transport | **PASS** |
| material phase `(e/d)^{itau}(k_2/E_1)^{itau}` | **PASS** |
| displayed coprimalities | **PASS**, but add `(a,E_1)=(E_1,c)=1` |
| hidden equivalence `(k_2,c_2)=1 <=> (n_2,c_2)=1` | **PROVED; missing from G612** |
| exact target selector `(n_2,c)=1` | **PROVED; missing source-interface condition** |
| scales `K/e,E_0/d,Y/(de),c/(de)` | **PASS** |
| ratio scale transport `R -> (d/e)R` | **REPAIR / add to ledger** |
| continuous fiber length | **PASS** |
| integer fiber count without `+1` | **REPAIR** |
| literal packet bound `Y/(de)L^{O(1)}` | **REPAIR to `Y/(de)N^{o(1)}` in current H4 normalization** |
| `de>=Y^eta` fixed-power deletion after all outer families | **PASS** |
| algebraic `d/e` square-root threshold | **PASS** |
| Murty--Vatwani Prop.3 directly applies to exact descendant | **FAIL** |
| Siebert--Wolke Cor.1 directly applies to exact descendant | **FAIL** |
| Siebert--Wolke Theorem 1 gives required target-uniform family | **NOT IN PRINTED UNIFORM FORM / FAIL as a citation** |
| current unconditional ratio deletion in Route284 | **REMOVE / REPAIR TO CONDITIONAL (7.1)** |
| tau-gauge for universal all-weight pointwise theorem | **PASS after explicit seminorm-budget enlargement** |
| tau-gauge deletes actual integrated Fourier kernel | **NO; not claimed by repaired statement** |
| whole punctured H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Strongest exact parent theorem statement

A parent-safe replacement for Route284 is the following.

### Unconditional target-gcd descent theorem

On every maintained macroscopic primitive punctured-H4 tensor with fixed adversarial target and

\[
kE+an=c,\qquad(a,c)=1,
\]

partition each nonzero Möbius tuple deterministically by

\[
d=(E,c),\qquad e=(k,c/d).
\]

Then `d,e` are squarefree and coprime, and after

\[
E=dE_1,\quad k=e k_2,\quad n=de n_2,\quad c=de c_2,
\]

one has (1.3)--(1.7), together with

\[
(a,E_1)=(E_1,c)=1,\qquad(n_2,c)=1,
\]

and scales

\[
K'=K/e,\quad E'=E_0/d,\quad Y'=Y/(de),\quad c'=c/(de),
\quad R'=(d/e)R.
\]

For every fixed `eta>0`, the complete restored contribution of all states with

\[
\boxed{de\ge Y^\eta}
\]

is fixed-power negligible on each strict macroscopic H4 cell. Consequently the unconditional hard survivor may be restricted to

\[
\boxed{de<Y^\eta}
\]

for arbitrary fixed `eta>0`, with all selectors above retained.

For `|tau|<=L^D`, the descended ratio phase is a reversible gauge on the universal legal smooth-weight class after a fixed seminorm-budget enlargement. Hence a universal pointwise all-weight punctured-tau theorem is no easier than its `tau=0` counterpart; the actual integrated Fourier kernel remains the natural place where puncturing may matter.

### Conditional ratio re-entry

If the uniform target-sieved Möbius BV theorem (7.1) is supplied, then the hard states can be further restricted by negating (6.1), equivalently by deleting states satisfying

\[
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
\]

This final ratio deletion is **conditional on (7.1)** and must not be attributed to the currently cited bare-Möbius BV theorem.

That is the strongest exact repair supported by the present source audit.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 12. Primary-source provenance

Directly audited primary files preserved under `outputs/G619/sources/`:

- Murty--Vatwani, *A remark on a conjecture of Chowla*, PDF SHA-256
  `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`;
- Siebert--Wolke original 1971 p.327 scan SHA-256
  `BBAD1FC0C440FF778B9A8C44959871E865AE77896152558893C466EECF327E89`;
- Siebert--Wolke original 1971 p.328 scan SHA-256
  `B814B2A9BF385A45635133BA9B719282D3214776DA958A103175E3C4F37F409E`;
- Tao--Teräväinen v4 source TeX SHA-256
  `053E2EB33641DB6B8A6C115AF44413BC5A42ACF999F90C048E1A631562CB38EB`.

Finite diagnostic enumeration independently checked 17,089 populated squarefree tuples for the full descent, gcd assertions, physical sign/phase transport, and the selector collapse `(k_2,c_2)=1 <=> (n_2,c_2)=1`; maximum numerical phase discrepancy was below `1.2e-15`. Finite checks are diagnostic only.
