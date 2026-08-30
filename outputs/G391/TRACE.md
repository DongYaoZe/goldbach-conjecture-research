# G391 TRACE — hostile end-to-end anatomy integration of Route153 plus good-prime selector

Date: 2026-08-30
Durable child: `goldbach-g391-260830`
Logical session: `s_81f58fcbf0b34f1917e363f2`

## 0. Scope, isolation, and protocol

Task: build a disjoint primitive squarefree H5 anatomy map after Route153 plus a legal theorem-good-prime selector, independently source-check the theorem inputs, restore multiplicity/principal/factorability/fixed-N issues, and avoid any whole-H5 inference.

Isolation followed:

- read `tasks/G391.md` and `00_RESEARCH_PROTOCOL.md` first;
- read current Routes138, 142, 150, 153, 154, 155 only as project interfaces to be checked/reconstructed;
- read G385, G390, G397 **task packets only** to understand adjacent task boundaries;
- did **not** read `outputs/G385`, `outputs/G390`, or `outputs/G397` RESULT/TRACE;
- did not read a sibling result to obtain the selector proof or anatomy classification;
- independently inspected primary Fouvry–Shparlinski 2011 and Baker 2012 sources;
- fixed even target `N` remains pointwise;
- no Lean/lake;
- no push;
- deliberate project writes only under `outputs/G391`.

## 1. Source hashes before drafting

- `00_RESEARCH_PROTOCOL.md`:
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G391.md`:
  `a9f4dca22788cb0aefb114cf18effa7943ded4c69b40182e1905e8858ea5ddfa`
- Route138:
  `0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c`
- Route142:
  `0b5046d487566198056e9e4f948a5f3be1ba3037f5c94ae55fe8d0f838283fbb`
- Route150:
  `f798a5f4831ff6ce11e97208d38f7db85f763fb972e52765a5a55bbbb69e8886`
- Route153:
  `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`
- Route154:
  `959c159aa21499a3b6db6213b7fe2642fac8f8e1d218e87418ca0165303201bb`
- Route155:
  `a8d5a19170a2a005d96f896b4d250d5c5cc46a288126c7c47d638c889c07b65d`
- Fouvry–Shparlinski 2011 primary PDF:
  `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`
- Fouvry–Shparlinski extracted primary text:
  `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`
- Baker 2012 primary PDF:
  `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`
- Baker 2012 extracted primary text:
  `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`

Temporary primary-page renders were placed under `outputs/G391/_tmp` and are removed before the final scope gate.

## 2. Primary theorem audit

### 2.1 Fouvry–Shparlinski Lemmas 2.3–2.4

Primary paper:

E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

The extracted primary text and a visual rendering of printed p.295 were checked.

The paper defines

\[
\mathfrak S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})
\right|,
\]

where `(a,q)=1`, `1<=M_ell<=M`, and `beta_m` is an arbitrary finite complex sequence with sup norm `||beta||_infty`.

Lemma 2.4 requires

\[
L,M\le q
\]

and gives three branches. Lemma 2.3 gives

\[
\sum_{q\sim Q}J_K(q)\ll(K^2Q+K^4)K^\varepsilon.
\]

The exact source placement of the absolute value is important: it is around the **inner** sum before the outer `ell` summation. This is compatible with Route153's use of the peeled prime as the outer variable and the signed `kappa(r)` sequence as the inner coefficient.

### 2.2 Fouvry–Shparlinski Theorem 3.3

Printed p.301 was independently rendered and visually checked. It states

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon
\]

uniformly for

\[
1\le x\le Q^{3/2}.
\]

This is the primary input behind the Route143 prime-only upper/giant attachment after absolute restoration of the residual family.

### 2.3 Baker 2012 Theorem 2

Primary paper:

R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372.

Printed p.352 was independently rendered and visually checked. Theorem 2 states

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon
\]

for

\[
Q^{1/2}\le x\le2Q.
\]

Thus the physical prime scale must satisfy `1/4<=tau<=1/2` at `Q=N^(1/2)`.

## 3. Independent reconstruction of Route153 tagged windows

At the primitive squarefree root

\[
Q=N^{1/2},\qquad P=N^\tau,
\qquad R=N^{\beta-\tau}.
\]

### FS branch from `q^(1/4) M^(3/4) J_L(q)^(1/4)`

Using Lemma 2.3 and Hölder gives

\[
Q^{5/4}P^{1/2}R^{3/4}+QPR^{3/4}.
\]

The two `N`-exponents are

\[
\frac58+\frac34\beta-\frac14\tau,
\qquad
\frac12+\frac34\beta+\frac14\tau.
\]

Both are `<1` iff

\[
3\beta-\frac32<\tau<2-3\beta.
\tag{3.1}
\]

### FS branch from `q^(1/4) L^(3/4) J_M(q)^(1/4)`

The modulus average is

\[
Q^{5/4}P^{3/4}R^{1/2}+QP^{3/4}R,
\]

with exponents

\[
\frac58+\frac12\beta+\frac14\tau,
\qquad
\frac12+\beta-\frac14\tau.
\]

Saving is equivalent to

\[
4\beta-2<\tau<\frac32-2\beta.
\tag{3.2}
\]

Inside (3.1) or (3.2), `P,R<Q` is automatic with fixed margin. The two windows overlap for `beta<4/7` and separate for `4/7<beta<7/12`.

This independently reproduces Route153's exponent statement.

## 4. Independent reconstruction of Baker and Route143 tagged thresholds

### Baker

Restoring the residual `R` absolutely to Baker Theorem 2 gives

\[
N^{\beta+11/20-\tau/5}
+N^{\beta+1/2-\tau/12+o(1)}.
\]

Thus one needs

\[
\tau>5\beta-\frac94,
\qquad
\tau>12\beta-6,
\]

inside `1/4<=tau<=1/2`.

The two nontrivial thresholds cross at `beta=15/28`.

### FS Theorem 3.3 / Route143

Restoring `R` absolutely gives

\[
N^{\beta+13/20-2\tau/5}
+N^{\beta+13/24-\tau/6+o(1)}.
\]

Hence

\[
\tau>\frac52\beta-\frac78,
\qquad
\tau>6\beta-\frac{11}{4}.
\]

The two prime-only thresholds cross at `beta=15/28`. Above this value the second threshold binds. It equals `1/2` at `beta=13/24` and reaches the physical ceiling `tau=beta` at `beta=11/20`.

The source range `P<=Q^(3/2)` is automatic because `tau<=beta<7/12<3/4`.

## 5. Exact selector derivation, independent of Route154 conclusion

Let `G` be a deterministic union of theorem-good prime cells and let squarefree `u>1`. Define

\[
\Omega_G(u)=\#\{p\mid u:p\in G\}.
\]

If `Omega_G(u)>0`, define

\[
\lambda_p(u)=\frac{1_G(p)}{\Omega_G(u)};
\]

if `Omega_G(u)=0`, define `lambda_p(u)=1/omega(u)`.

Then

\[
\sum_{p\mid u}\lambda_p(u)=1.
\]

On squarefree support

\[
\kappa(u)=(-2)^{\omega(u)},
\qquad
\kappa(u/p)=(-2)^{\omega(u)-1},
\]

so

\[
\kappa(u)=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
\tag{5.1}
\]

For a selected good `p`, write `u=pr`. Since `u` is squarefree, `p not|r`, and

\[
\Omega_G(pr)=1+\Omega_G(r).
\]

Therefore

\[
\lambda_p(pr)=\frac1{1+\Omega_G(r)}.
\tag{5.2}
\]

The theorem-facing residual coefficient is

\[
\beta_r=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)}.
\tag{5.3}
\]

This is one fixed sequence in `r`, independent of outer `p`, modulus `q`, frequency, or phase numerator. Also

\[
|\beta_r|\le|\kappa(r)|\le\tau(r).
\]

Thus it matches the exact primary Lemma-2.4 arbitrary-inner-coefficient slot.

For Baker/Route143 the residual is restored in absolute value, and the factor `(1+Omega_G(r))^-1<=1` can only improve the bound.

### Why largest-prime or first-crossing is not needed

A selector based on a relative ordering such as “largest good prime” can make the allowed residual set depend on the outer `p`. The uniform-good-divisor selector avoids that coupling exactly. The denominator counts all good prime divisors of `r` without referring to the chosen outer `p`.

## 6. Finite exact guardrail

A dependency-free Python checker was used only as an algebra guardrail.

It verified:

1. the selector identity and formula (5.2) for 1,000 random squarefree factor sets and random deterministic good-prime sets;
2. the exact beta breakpoints
   `10/19, 15/28, 13/24, 11/20, 4/7, 7/12`;
3. equality of direct/Baker/Route143 transition formulas at the stated breakpoints;
4. on rational grids, the theorem-good union has exactly the five bad-tag complements written below;
5. in `4/7<beta<7/12`, the exact multiplicity inequalities
   \[
   3m_->\beta,
   \quad2b>\beta,
   \quad m_-+b>\beta,
   \]
   and residual identities
   \[
   \beta-b=a,
   \quad\beta-m_-=m_+,
   \quad\beta-2m_-=7\beta-4<a.
   \]

The finite checker is not a proof input for the asymptotic theorem; it guards algebra and endpoint transcription.

## 7. Combined theorem-good and theorem-bad tag sets

Define

\[
a=3\beta-\frac32,
\qquad
b=\frac32-2\beta,
\qquad
c=12\beta-6,
\qquad
d=6\beta-\frac{11}{4},
\]

and

\[
m_-=2-3\beta,
\qquad
m_+=4\beta-2.
\]

The independent union computation gives:

### I. `10/19<beta<15/28`

Good tags: `tau>a`.

Bad tags:

\[
B_\beta=[0,a].
\]

### II. `15/28<beta<13/24`

Good tags: `(a,b) union (c,beta]`.

Bad tags:

\[
B_\beta=[0,a]\cup[b,c].
\]

### III. `13/24<beta<11/20`

Good tags: `(a,b) union (d,beta]`.

Bad tags:

\[
B_\beta=[0,a]\cup[b,d].
\]

### IV. `11/20<beta<4/7`

Good tags: `(a,b)`.

Bad tags:

\[
B_\beta=[0,a]\cup[b,\beta].
\]

### V. `4/7<beta<7/12`

Good tags:

\[
(a,m_-)\cup(m_+,b).
\]

Bad tags:

\[
B_\beta=[0,a]\cup[m_-,m_+]\cup[b,\beta].
\]

The strict order in V is

\[
a<m_-<m_+<b<\beta.
\]

## 8. Component-to-anatomy deletion

Split squarefree `u` by `Omega_G(u)`.

If `Omega_G(u)>0`, selector identity (5.1) assigns all weight to theorem-good divisors. Every bad divisor tag of that same `u` receives weight zero. Each selected tagged theorem applies with coefficient (5.3). Summing `O(log N)` dyadic prime cells costs only `N^{o(1)}`.

Hence the complete `Omega_G(u)>0` class is deleted by a fixed power.

Survivors are exactly `Omega_G(u)=0`, so **every prime divisor lies in the relevant bad set**.

This is the key step that the raw logarithmic prime peel could not perform.

## 9. Whole-`u` arithmetic classification

### Regime I

All primes have exponent `<=a`. Therefore

\[
P^+(u)\le N^{a+o(1)}.
\]

This proves the first requested claim in fixed-margin closure form.

### Regimes II–IV

In all three ranges, non-tiny survivor primes begin at exponent `b`. Since throughout `beta<4/7<3/5`,

\[
2b-\beta=3-5\beta>0.
\]

Thus at most one non-tiny survivor prime can occur.

Also

\[
\beta-b=a.
\]

Therefore, if a non-tiny survivor prime `p` occurs, the complementary product `r=u/p` has total exponent at most `a` and consequently all of its prime factors are tiny.

The allowed p-collars are:

- Regime II: `[b,c]`;
- Regime III: `[b,d]`;
- Regime IV: `[b,beta]`.

Thus every survivor is either an all-tiny core or one survivor prime times a tiny residual. In particular, G391 confirms the `15/28<beta<13/24` one-medium-prime statement.

### Regime V

Set

\[
T=[0,a],\qquad M=[m_-,m_+],\qquad U=[b,\beta].
\]

The inequalities

\[
3m_->\beta,
\qquad
2b>\beta,
\qquad
m_-+b>\beta
\]

show:

- no three M primes;
- no two U primes;
- no M+U combination for fixed positive distance below `beta=7/12`.

Hence the only shapes are:

1. T-only;
2. one M prime times a T-smooth residual;
3. two M primes times a T-smooth residual;
4. one U prime times a T-smooth residual.

Residual size maxima:

- one M:
  \[
  \log_N r\le\beta-m_-=m_+;
  \]
- two M:
  \[
  \log_N r\le\beta-2m_-=7\beta-4<a;
  \]
- one U:
  \[
  \log_N r\le\beta-b=a.
  \]

No other primitive squarefree whole-u shape survives in the fixed-margin open range.

## 10. Boundary-collar audit

Every theorem is used only with fixed positive power margin.

To make the selector deterministic and legal, fix `eta>0` and define `G_eta` as the union of dyadic prime cells that lie at least `eta` inside one of the theorem-good intervals. Any cell meeting an `eta` boundary neighborhood is declared bad.

Consequences:

- the bad intervals are enlarged by `O(eta)`;
- the multiplicity inequalities remain strict if `eta` is chosen smaller than the beta-box separation margins;
- at `4/7<beta<7/12`, the no-M+U inequality must use a beta box with fixed positive distance from `7/12`;
- all breakpoint lines remain transition collars.

Thus shorthand such as

\[
P^+(u)\le N^{a+o(1)}
\]

means “for every fixed eta>0, the survivor satisfies `P^+(u)<=N^(a+O(eta))` after all theorem-good cells with eta margin are deleted.” It is not a single theorem uniform as eta tends to zero with N.

## 11. `p|r`, logarithms, and family restoration

### `p|r`

The exact squarefree relation has `p not|r`. Direct FS may enlarge away this coupled restriction and subtract the artificial `p|r` diagonal. Route153 already certifies this diagonal as power-saving. The selector inserts a factor at most one, so it cannot worsen that estimate.

### Log weights

The selector identity is a new exact decomposition of `kappa(u)` and is not forced to retain Route139's old `log p/log u` prime-peel weight. The certified theorem interfaces allow smooth/dyadic outer weights; removing or adding a logarithm in a dyadic prime cell costs only polylogarithmic factors/partial summation.

### Prime-cell count

There are only `O(log N)` dyadic prime cells. Selector weights sum to one within each u-fiber; there is no `omega(u)` multiplicity loss. The remaining cell count is `N^{o(1)}`.

## 12. Fixed-N audit

No target averaging occurs.

The good set `G_eta` is deterministic once the fixed target scale `N`, beta box, and theorem margins are chosen. The inner coefficient

\[
\mu^2(r)\kappa(r)/(1+\Omega_G(r))
\]

may depend on that fixed external scale but is one fixed sequence in r for each theorem application. Primary Lemma 2.4 permits arbitrary such coefficient sequences.

The phase numerator can remain adversarial for the fixed even N; the theorem takes a maximum over primitive numerators where needed. Nonprimitive descent is a separate attachment and is not used to convert this result into a nonprimitive whole-H5 theorem.

## 13. Principal/factorable/nonfactorable bookkeeping

The selector acts on the squarefree u-factor of `kappa(m)`. Factorability in Routes138/142 concerns the physical modulus `a`, a different anatomy axis.

Current project ledger:

1. Route138 hostile-certifies the centered discrepancy on deterministically selected reduced factorable moduli at `alpha=1/2` for fixed-margin `2/5<beta<3/5`.
2. Route142 gives a direct reduced principal-term cancellation for arbitrary reduced modulus subfamilies in the long-M range.
3. Since the whole G391 interval ends at `7/12<3/5`, reduced factorable moduli are already separately deleted under the current Route138+142 ledger.
4. Reduced nonfactorable principal terms are covered by Route142, but their centered discrepancy survives except where the selector-compressed Route153/Baker/Route143 anatomy theorem applies.

G391 does not re-prove Route142 and does not upgrade its audit status; it records this distinction so the selector result is not misreported as a whole-box theorem.

Nonreduced `(a,N)>1`, squareparts `m=uv^2` with `v>1`, and `u=1` remain separate obligations.

## 14. Final mathematical verdict before freeze

The hostile audit finds **no selector obstruction** on the primitive squarefree root.

The uniform-good-divisor selector is the correct component-to-anatomy mechanism because its residual denominator depends only on `r`. The claimed low-beta compression is correct, and the exact extension through `beta<7/12` is the finite anatomy list in Sections 7–9.

The strongest new structural conclusion is the split-range classification:

for `4/7<beta<7/12`, every primitive squarefree survivor is one of only four shapes: all-tiny, one-middle, two-middle, or one-upper; middle+upper coexistence is impossible away from the endpoint collar.

This does not imply whole-H5 closure. The remaining hard work lies in the reduced nonfactorable centered discrepancy on these survivor fibers, plus nonprimitive/squarepart/nonreduced layers not included here.

Goldbach remains **OPEN**.

## 15. Final shared-source stability before freeze

Immediately before finalization, the current shared synthesis hashes were rechecked and remained unchanged from the drafting snapshot:

- Route153: `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`
- Route154: `959c159aa21499a3b6db6213b7fe2642fac8f8e1d218e87418ca0165303201bb`
- Route155: `a8d5a19170a2a005d96f896b4d250d5c5cc46a288126c7c47d638c889c07b65d`

No shared-source drift was detected during the G391 derivation.

## 16. Freeze record

`RESULT.md` was set read-only after the final full review.

Frozen RESULT SHA-256:

`1505718107ffec1f892083e77cf351671030358641ef56a48a46efa37b244cf2`
