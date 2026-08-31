# G619 TRACE — hostile source and normalization audit of G612 H4 target-gcd descent

Date: 2026-08-31
Durable child: `goldbach-g619-260831`
Logical session: `s_ee3572722e6fce085d882b7c`
Write boundary: `outputs/G619/` only.

No Lean/lake. No push. Fixed adversarial even Goldbach target throughout. No target averaging is used positively.

## T00 — durable setup and task scope

Started a new Local Shell MCP logical session in Goal mode and bound

`goldbach-g619-260831 -> s_ee3572722e6fce085d882b7c`.

Read before substantive audit:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G619.md`.

Task requires a hostile audit of G612 / Route284, specifically the exact target-gcd descent, all transformed lengths and signs, large-`de` normalization, source legality of the `d/e` Möbius Type-I re-entry, and the tau-gauge with the actual smooth seminorm class.

The required categorical verdict is PASS / REPAIR / FAIL. Whole-route closure is forbidden unless actually proved.

## T01 — project inputs read

Read in full:

- `outputs/G612/RESULT.md`, SHA-256
  `6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe`;
- `outputs/G612/TRACE.md`, SHA-256
  `f5a0c699e6b4fdb78b2b9432901d65bb54cc6865b72b8bd708e4141784dd0f51`;
- Route261, SHA-256
  `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`;
- Route278, SHA-256
  `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`;
- Route284, SHA-256
  `baf5c912e3db8e7b708e3b3dbf72135058c5f864c41040c4664f3ee88f14d7a7`;
- Route219 whole outer-family ledger, SHA-256
  `f640327c683c9b85a89853abf052219502d5428abefae20218cffd189d6eea47`.

To audit the tau-gauge against the actual theorem-facing smooth class rather than an informal derivative slogan, also read:

- G609 RESULT/TRACE, the hostile functional audit underlying Route278;
- G595 RESULT/TRACE, the punctured-ratio precursor.

Key inherited but independently checked structural facts:

1. physical heavy-H4 bulk has `BXY~C`, with physical `u~X` a one-count family and actual `B,X=N^{o(1)}`;
2. Route278's legal ratio-Fourier localizer has mixed normalized `(m,z)` seminorms with fixed powers of `L=log N`;
3. G612's target-gcd descent is applied only after the hostile-certified all-material primitive collapse / repaired puncture.

## T02 — primary sources directly audited

### Murty--Vatwani

Primary PDF copied into G619:

`outputs/G619/sources/murty_vatwani_chowla.pdf`

SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Proposition 3 was inspected directly. It states the maximal Möbius Bombieri--Vinogradov estimate

\[
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{r\bmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv r\ (q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

The theorem is for **bare `mu(n)`**. It does not contain a growing target-coprimality indicator.

### Siebert--Wolke 1971

Directly inspected original scan pages copied into G619:

- printed p.327, SHA-256
  `BBAD1FC0C440FF778B9A8C44959871E865AE77896152558893C466EECF327E89`;
- printed p.328, SHA-256
  `B814B2A9BF385A45635133BA9B719282D3214776DA958A103175E3C4F37F409E`.

Printed Corollary 1 is the same root-minus-log maximal theorem for bare Möbius.

Printed Satz 1 is more general: it treats a fixed real multiplicative function `f`, but the admissible constant `B` and implied constants are explicitly permitted to depend on `f`. This dependence is decisive below because the exact descended sequence is `f_c(n)=mu(n)1_{(n,c)=1}` and the adversarial target `c` grows with `N`.

### Tao--Teräväinen

Primary source copied into G619:

`outputs/G619/sources/tao_teravainen_orthogonality.tex`

SHA-256:

`053E2EB33641DB6B8A6C115AF44413BC5A42ACF999F90C048E1A631562CB38EB`.

The source's Vaughan-type decomposition gives:

- Type I with divisor-bounded coefficients and divisor scale up to `N^(2/3)`;
- twisted Type I;
- Type II with both factors greater than `N^(1/3)`;
- a negligible remainder;

and records explicit Vaughan / Möbius decomposition identities. G612 uses this source only structurally, not as a new cancellation theorem for the H4 Type-II survivor.

## T03 — exact first gcd descent

Start with a nonzero Möbius tuple

\[
kE+an=c,\qquad(a,c)=1.
\]

Set

\[
d=(E,c).
\]

Because `d|E,c`, the equation gives `d|an`; since `(a,d)=1`,

\[
d|n.
\]

Write

\[
E=dE_1,\qquad n=dn_1,\qquad c=dc_1.
\]

Then

\[
kE_1+an_1=c_1.
\]

Squarefreeness of the nonzero Möbius variables and exactness of the gcd imply

\[
(d,E_1n_1)=1,
\qquad
(E_1,c_1)=1.
\]

The two physical `d` signs cancel:

\[
\mu(E)\mu(n)=\mu(E_1)\mu(n_1).
\]

This part of G612 is exact.

## T04 — exact second gcd descent

Set

\[
e=(k,c_1).
\]

A populated original tuple forces `(a,k)=1`: any common prime would divide `kE+an=c`, hence would divide `c`, contradicting `(a,c)=1`.

Thus `(a,e)=1`; the first descended equation yields `e|n_1`. Therefore `e` is squarefree. Since `(d,n_1)=1`, also

\[
(d,e)=1.
\]

Write

\[
k=e k_2,\qquad n_1=e n_2,\qquad c_1=e c_2.
\]

Then exactly

\[
\boxed{k_2E_1+an_2=c_2.}
\]

The advertised G612 primitive conditions all pass:

\[
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\]

\[
(de,E_1n_2)=1.
\]

Two useful additional coprimalities were derived:

\[
(a,E_1)=1,
\qquad
(E_1,c)=1.
\]

The first is inherited from the populated original equation; the second follows because `c=de c_2` and `E_1` is coprime to `de c_2`.

## T05 — exact sign and material phase transport

Squarefreeness and the pairwise gcds give

\[
\mu(E)=\mu(d)\mu(E_1),
\]

\[
\mu(n)=\mu(d)\mu(e)\mu(n_2).
\]

Hence

\[
\mu(E)\mu(n)=\mu(e)\mu(E_1)\mu(n_2).
\]

Also

\[
\frac{k}{E}
=\frac{e k_2}{dE_1}
=\frac ed\frac{k_2}{E_1},
\]

so

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\]

No sign is lost in the descent; `d` disappears because it occurs twice, while the physical `e` sign remains once.

The `(d,e)` state is deterministic from each original tuple, hence one-count.

## T06 — hidden target-coprimality selector

This is the decisive hostile repair.

For any prime `p|c_2`, the final equation modulo `p` is

\[
k_2E_1\equiv -a n_2\pmod p.
\]

Because `(aE_1,c_2)=1`,

\[
p|k_2\iff p|n_2.
\]

Therefore

\[
\boxed{(k_2,c_2)=1\iff(n_2,c_2)=1.}
\]

Since `(de,n_2)=1` and `c=de c_2`, the exact descended support has

\[
\boxed{(n_2,c)=1.}
\]

Thus after fixing `(d,e)` and `E_1`, the exact inner Möbius progression is

\[
\sum_{n_2\asymp Y/(de)
\atop n_2\equiv c_2\bar a\ (E_1),\ (n_2,c)=1}
\mu(n_2)W(n_2).
\]

The target sieve `1_{(n_2,c)=1}` is not a smooth coefficient. It cannot be removed by Abel summation.

This is absent from the G612 theorem-interface ledger and is the first actual source failure.

## T07 — finite diagnostic

A stdlib-only Local Shell Python enumeration tested 17,089 populated squarefree tuples with small `a,c,E,n`.

For each tuple it checked:

- both gcd descents;
- all displayed coprimalities;
- `(de,E_1n_2)=1`;
- exact final equation;
- physical Möbius sign identity;
- phase identity for several real `tau`;
- `(k_2,c_2)=1 iff (n_2,c_2)=1`;
- `(n_2,c)=1`.

Output:

```text
PASS descent tuples 17089 selector-collapse 17089 max phase err 1.1430445635548515e-15
```

This is diagnostic only; the general statements are proved algebraically above.

## T08 — transformed lengths and ratio scale

Original live balance:

\[
KE_0\asymp aY\asymp c.
\]

After fixing `(d,e)`:

\[
K'=K/e,
\qquad
E'=E_0/d,
\qquad
Y'=Y/(de),
\qquad
c'=c/(de)=c_2.
\]

Then

\[
K'E'\asymp aY'\asymp c'.
\]

For product/ratio coordinates

\[
m=kE,\qquad z=\log(k/E),
\]

and descended

\[
m'=k_2E_1,\qquad z'=\log(k_2/E_1),
\]

one has exactly

\[
m=de\,m',
\qquad
z=z'+\log(e/d).
\]

Therefore a physical ratio scale `R` maps to

\[
R'=(d/e)R.
\]

This ratio-scale relabel is missing from G612 but costs nothing in normalized smoothness.

## T09 — integer affine-fiber normalization

For fixed `k_2`, all solutions are

\[
E_1=E_{1,*}+at,
\qquad
n_2=n_{2,*}-k_2t.
\]

The continuous scale is

\[
T_{d,e}\asymp
\min(E_0/(ad),Y/(dK)).
\]

For an honest upper count one needs

\[
\#\{t\}\ll 1+T_{d,e}.
\]

Thus with `O(K/e)` choices of `k_2`,

\[
\#\text{tuples}_{d,e}
\ll
K/e+Y/(de).
\]

Using `K~aY/E_0` and `d\ll E_0`,

\[
K/e\ll aY/(de).
\]

Since maintained H4 only supplies `a=N^{o(1)}` in full generality, the robust packet estimate is

\[
|T_{\tau;d,e}|
\ll
\frac{Y}{de}N^{o(1)},
\]

not literally `Y/(de)L^{O(1)}` without an extra fixed-polylog hypothesis on the slope/localizer packet.

This repairs G612's normalization without changing its fixed-power conclusion.

## T10 — large-de deletion after every outer family

For every fixed `eta>0`, summing the preceding packet estimate over deterministic target-divisor states with `de>=Y^eta` gives

\[
\sum_{de\ge Y^\eta}|T_{\tau;d,e}|
\ll
Y^{1-\eta}N^{o(1)}.
\]

The `(d,e)` multiplicity is at most `tau(c)^2=N^{o(1)}` and is not an independent polynomial family.

Route219 shows the physical outer `u` family is one-count of length `X`; `g=(Bu,C)` and the later target gcds are deterministic functions of the physical state. Hence on a strict maintained H4 cell with

\[
Y=N^{\delta+o(1)},\qquad\delta>0,
\]

restoring everything absolutely gives

\[
XY N^{-\delta\eta+o(1)}.
\]

Therefore `de>=Y^eta` is genuinely fixed-power negligible. The `N^{o(1)}` repair is harmless because it is paid against a fixed power rather than against a logarithm.

No Möbius cancellation is used here.

Verdict: **PASS component / REPAIR packet normalization.**

## T11 — direct source audit of the claimed Type-I re-entry

G612 applies the bare Möbius maximal BV theorem to the descended variable `n_2`. The exact packet T06 shows that this is not the theorem's sequence.

The theorem would need to estimate

\[
f_c(n)=\mu(n)1_{(n,c)=1}
\]

uniformly over the growing fixed adversarial H4 target `c`.

Murty--Vatwani Proposition 3 and Siebert--Wolke Corollary 1 do not state this; they state the theorem for bare Möbius.

Siebert--Wolke Satz 1 does treat a fixed multiplicative function. For any one fixed integer `c`, `f_c` is multiplicative and formally satisfies the prime-value hypothesis with integer parameter `tau=1`. But the printed theorem explicitly allows `B` and constants to depend on the entire function `f`. As `c` varies with `N`, no uniform target-family estimate follows from that printed formulation.

Thus G612's sentence that “all target/coprimality conditions are source-legal” fails.

Verdict: **FAIL unconditional literature attachment.**

## T12 — d/e threshold arithmetic

If a uniform target-sieved BV theorem were available for the exact sequence, the descended modulus/variable scales are

\[
E_1\asymp E_0/d,
\qquad
x\asymp Y/(de).
\]

The exact root-minus-log condition is

\[
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}.
\]

This rearranges exactly to

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
}
\]

Hence G612's exponent algebra is correct. Under `de<Y^eta` with fixed `eta<1`, the logarithms are comparable and its schematic `(log N)^{2B}` version is harmless after fixed-constant adjustment.

The failure is theorem-side, not algebraic.

## T13 — exact missing source input

A sufficient replacement theorem is a target-uniform maximal Möbius BV estimate:

\[
\sum_{q\le x^{1/2}(\log x)^{-B},\ (q,c)=1}
\max_{r\bmod q}\max_{y\le x}
\left|
\sum_{n\le y\atop n\equiv r\ (q),\ (n,c)=1}
\mu(n)
\right|
\ll_A x(\log x)^{-A},
\]

uniformly in every relevant growing adversarial target `c`.

If this input were supplied, G612's partial summation would be legal and the fixed-state errors `Y/(de)L^{-A'}` could be restored using

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\le(1+\log c)^2.
\]

Until then, the Route284 `d/e` deletion is conditional, not an unconditional literature consequence.

## T14 — tau-gauge with the actual mixed seminorm class

G609 supplies the legal mixed seminorms

\[
\mathfrak N_{R,S}(F)
=
\sup_{\xi,m}
\sum_{j\le R,r\le S}
\|(m\partial_m)^r\partial_z^jF_{\xi,m}\|_{L^1(dz)}
\le L^{C_{R,S}}.
\]

After descent define

\[
F^{d,e}_{\xi,m'}(z')
=F_{\xi,de m'}(z'+\log(e/d)).
\]

Because `m=de m'` and the ratio change is a translation, the descent alone preserves the mixed seminorms exactly.

Multiplying by the variable gauge

\[
e^{i\tau z'}=(k_2/E_1)^{i\tau}
\]

costs, by Leibniz and `|tau|<=L^D`, at most

\[
\mathfrak N_{R,S}(e^{i\tau z'}F^{d,e})
\ll_{R,S}L^{C_{R,S}+DR}.
\]

The inverse gauge has the same bound. The outer state phase `(e/d)^{i tau}` is unit modulus and does not change seminorms.

Therefore the correct theorem-level no-go is:

> for fixed `D` and fixed derivative order, a pointwise theorem uniform over **all legal smooth weights**, with its constants and log budget allowed to depend on the fixed seminorm budget, is equivalent after a fixed budget enlargement to the corresponding `tau=0` theorem.

This supports G612's strategic no-go. It does **not** allow one to remove the actual coupled Fourier kernel inside the integrated tau statement.

Verdict: **PASS mechanism / REPAIR quantifiers.**

## T15 — Tao--Teräväinen decomposition audit

The directly read v4 TeX verifies G612's stated decomposition interface. The source use is structural only: exact Type-I/II decomposition does not itself control the fixed-target two-Möbius Type-II survivor, and G612 does not invoke the Gowers theorem as if it did.

Verdict: **PASS**.

## T16 — final mathematical verdict before freeze

Categorical verdict:

\[
\boxed{\textbf{REPAIR}}
\]

Retain unconditionally:

1. exact two-stage target-gcd descent with all physical signs;
2. transformed scales and primitive reduced-target anatomy;
3. `de>=Y^eta` fixed-power deletion, after repairing the per-state count to allow `N^{o(1)}`;
4. pointwise universal all-weight tau-gauge no-go, with explicit seminorm-budget enlargement.

Demote / remove from unconditional Route284:

- the `d/e` Type-I re-entry claimed from Murty--Vatwani / Siebert--Wolke bare-Möbius BV.

Its algebraic threshold is correct, but the exact descendant carries the growing target selector `(n_2,c)=1`. A new uniform target-sieved Möbius BV theorem is required.

Strongest unconditional hard survivor:

\[
de<Y^\eta
\]

for arbitrary fixed `eta>0`, together with all displayed primitive/gcd/target-coprimality selectors. No unconditional ratio restriction from the cited sources is currently certified by G619.

Whole H4 remains OPEN. Goldbach remains OPEN.

## T17 — files and provenance before finalization

Authored under owned scope:

- `outputs/G619/RESULT.md`;
- `outputs/G619/TRACE.md`.

Primary provenance copies under owned scope:

- `outputs/G619/sources/murty_vatwani_chowla.pdf`;
- `outputs/G619/sources/siebert_wolke_p327.jpg`;
- `outputs/G619/sources/siebert_wolke_p328.jpg`;
- `outputs/G619/sources/tao_teravainen_orthogonality.tex`.

No file outside `outputs/G619/` has been written by this child.

Freeze, hash, scope validation, secret scan, and durable completion follow after a final hostile read-back.

## T18 — freeze checkpoint and terminal validation

The final hostile read-back found no further mathematical repair to `RESULT.md`.

Pre-freeze validation:

- authored RESULT/TRACE: strict UTF-8, no replacement/control characters, zero trailing whitespace;
- display-math delimiter counts balanced;
- `git diff --check -- outputs/G619`: clean;
- scoped Git status: only `?? outputs/G619/` for this child;
- Local Shell secret scan under `outputs/G619`: zero findings;
- no Lean/lake and no push.

`RESULT.md` was then frozen read-only. Final SHA-256:

`3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`

`RESULT.sha256` contains the same digest. RESULT is not modified after this checkpoint.

## T19 — durable completion

LWS durable completion succeeded for `goldbach-g619-260831` with completion reference

`file:outputs/G619/RESULT.md#sha256=3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`.

Registry response:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`.

Goldbach remains OPEN.

