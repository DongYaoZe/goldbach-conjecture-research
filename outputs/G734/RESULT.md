# G734 RESULT — H4 unmatched auxiliary exceptional directions after global synchronization

Date: 2026-09-01  
Durable child: `goldbach-g734-260831`  
Logical session: `s_34636b711f84d49620827dd0`

## Verdict

**PARTIAL POSITIVE STRUCTURAL DELETION / EXACT ONE-SIDED POLE-AND-CONDUCTOR CLASSIFICATION. The lower-pole family is substantially narrowed, but no source-safe arbitrary-log deletion of every unmatched physical H4 functional is proved. H4 remains OPEN. Goldbach remains OPEN.**

Route357 supplies one global primitive real near-one label, denoted here by

\[
\chi_*,\qquad q_*:=\operatorname{cond}(\chi_*),
\]

if such a character exists. If the enlarged Landau–Page slot is empty, every “projector-only” and “outer-only” exceptional term below is empty and G734 has nothing further to retain.

Assume therefore that `chi_*` exists. On a target-sharing H4 row, let `xi` be the primitive real quadratic projector label, let `d>1` be the squarefree product of selected dangerous odd mask primes, and put

\[
\psi_d=\prod_{p\mid d}\psi_p,
\qquad
\eta_d=\operatorname{prim}(\xi\psi_d).
\]

The hostile-certified mask conductor ledger gives

\[
(d,q_\xi)=1,
\qquad
\boxed{\operatorname{cond}(\eta_d)=q_\xi d.}
\tag{734.1}
\]

With pole labels always interpreted as primitive inducing characters, the unmatched exceptional terms split exactly as follows.

### Projector-only

\[
\boxed{\xi=\chi_*,\qquad \eta_d\ne\chi_*}
\]

and hence

\[
\boxed{q_\xi=q_*,\qquad q_{\eta}=q_*d>q_*.}
\tag{734.2}
\]

The completed near-one pole ledger contains **one** exceptional direction, the projector factor

\[
-\frac{L'(s-i\tau,\chi_*)}{L(s+i\tau,\chi_*)}.
\]

Thus the unmatched projector-only order is `1` on both short-`v` and completed long-`v` packets. At `tau=0` its residue is exactly `-1`, so this simple pole is genuine there. At nonzero `tau`, an accidental zero of the numerator may lower the actual residue, but can never raise the order.

### Outer-only

\[
\boxed{\xi\ne\chi_*,\qquad \eta_d=\chi_*}.
\]

Equation (734.1) now forces the exact conductor factorization

\[
\boxed{q_*=q_\xi d,\qquad d=q_*/q_\xi.}
\tag{734.3}
\]

Therefore `d` is not a free auxiliary label in an outer-only term: it is the **unique odd squarefree complementary conductor factor** of the source projector label `xi`. The 2-primary part of `q_*` remains entirely in `q_xi`.

The near-one completed pole ledger is then

\[
\boxed{\text{short }v:\ 1\text{ exceptional direction }(n),}
\tag{734.4}
\]

and

\[
\boxed{\text{completed long }v:\ 2\text{ exceptional directions }(n,v).}
\tag{734.5}
\]

There is no projector exceptional pole because `xi!=chi_*`. As in G716, (734.4)--(734.5) count legal Dirichlet-series exceptional directions; they are not by themselves localized physical asymptotic formulae.

The exact conductor factorization yields new unconditional row deletions:

\[
\boxed{
\text{outer-only can occur only if }
 d_*=q_*/q_\xi>1
 \text{ is an odd squarefree divisor of the dangerous mask product }D_+(h).
}
\tag{734.6}
\]

Hence if `d_*` is not supported on the row's dangerous primes, that outer-only term is **identically absent**. In particular,

\[
\boxed{q_*\in\{4,8\}\Longrightarrow\text{no outer-only auxiliary quadratic mask term}.}
\tag{734.7}
\]

because the mask product `d` is odd. More generally, any row with `(D_+(h),q_*^{\rm odd})=1` has no outer-only term.

These are exact component deletions, not density heuristics.

---

## 1. Certified starting point and provenance repair

G734 uses Route357 as hostile-certified input. Its only role here is synchronization: after fixing the explicit `N`-dependent Guo parameter convention, every primitive real character produced by the complete one-mask H4 restoration lies under one common cutoff `T_{N,A}`, and the relevant near-one strip lies inside one Landau–Page uniqueness window. Thus there is at most one primitive real exceptional label `chi_*`.

Task-cited G709 contains the correct candidate anatomy but has a frozen-artifact provenance defect: its current `RESULT.md`/sidecar hash is `7086b9e2...9465f6`, while its TRACE claims a repaired `4ed52b...` artifact that is not on disk. G734 therefore does not use that nonexistent corrected artifact as certified evidence.

Instead, the primitive-label and imprimitive-lift repair is imported from frozen hostile audit G716, whose current RESULT hash and sidecar agree:

`c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`.

G716 proves that a nonprincipal mask product changes both moving labels to the primitive character `eta_d=xi psi_d`, that `(d,q_xi)=1`, and that imprimitive lifting only adds finite nonzero Euler factors in the near-one half-plane. Distinct primitive labels therefore cannot merge after restoration.

**Classification:** Route357/G716 are frozen hostile-certified project inputs; G709 is comparison/anatomy evidence with a documented provenance repair.

---

## 2. Exact dangerous-mask coefficient and why orthogonality does not kill one-sided terms

On a coherent H4 row write

\[
u=hv,
\qquad
g_h=(Bh,C)=h t_h,
\qquad
a_h=B/t_h,
\qquad
c_h=C/(h t_h).
\]

The physical sign collapses exactly to

\[
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h),
\tag{734.8}
\]

so G734 never invents a second `mu(h)` sign.

At a dangerous odd mask prime

\[
p\mid g_h,\qquad p\nmid a_hvc_hq_\xi,
\]

the excluded-residue identity has a quadratic nonprincipal component. Its normalized coefficient is

\[
-\frac{1}{p-1}\psi_p(c_ha_h)
\tag{734.9}
\]

(up to the already-retained `v` character factor). Since the dangerous support has `p\nmid c_ha_h`,

\[
\boxed{\psi_p(c_ha_h)\in\{\pm1\};}
\tag{734.10}
\]

so (734.9) never vanishes.

For squarefree `d`, the coefficient is

\[
\boxed{
\lambda_{\xi,d}(h)
=
\frac{\mu(d)}{\varphi(d)}\psi_d(c_ha_h)
}
\tag{734.11}
\]

up to label-preserving finite local factors. Thus exact finite-character orthogonality does **not** delete either one-sided class.

There is, however, a useful exact `l^1` identity for the whole quadratic mask expansion. For squarefree `D_+`,

\[
\boxed{
\sum_{d\mid D_+}\frac1{\varphi(d)}
=
\prod_{p\mid D_+}\left(1+\frac1{p-1}\right)
=
\frac{D_+}{\varphi(D_+)}.
}
\tag{734.12}
\]

Hence restoration of all quadratic mask descendants costs only the usual Euler factor `D_+/phi(D_+)`, not the cardinality of the divisor set. This is useful bookkeeping, but it is not an arbitrary-log saving: `d=3,5,...` can give a constant coefficient.

**Classification:** `proved_lemma`.

---

## 3. Projector-only conductor and pole order

Take

\[
\xi=\chi_*.
\]

Every genuinely nonprincipal mask descendant has `d>1` and `(d,q_*)=1`. Because the product of primitive quadratic characters on coprime conductors is primitive,

\[
\eta_d=\chi_*\psi_d,
\qquad
q_\eta=q_*d.
\]

Thus `eta_d!=chi_*` before any analytic theorem is invoked.

Route357 plus the directly checked Ford–Maynard–Tao Landau–Page statement now has a clean consequence: `eta_d` is not the unique near-one primitive real label. Therefore its `L`-function is zero-free in the synchronized exceptional window. Imprimitive presentation on a larger working modulus cannot change this conclusion.

The projector transform is

\[
F_{\chi_*,\tau}(s)
=-\frac{L'(s-i\tau,\chi_*)}{L(s+i\tau,\chi_*)}.
\tag{734.13}
\]

If `L(beta_*,chi_*)=0` is the synchronized simple real zero, then the denominator contributes at most a simple pole at

\[
s=\beta_*-i\tau,
\]

with residue

\[
-\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)}.
\tag{734.14}
\]

At `tau=0`, (734.14) equals `-1`. Neither moving factor `mu(n)eta_d(n)` nor, on a completed long block, `mu(v)eta_d(v)`, has a near-one exceptional pole. Therefore the projector-only maximal pole order is exactly the one-row entry

\[
\boxed{1.}
\tag{734.15}
\]

This rules out any hidden projector-only double/triple exceptional main.

---

## 4. Outer-only conductor is a complementary factor of `q_*`

Now suppose

\[
\eta_d=\chi_*,
\qquad
\xi\ne\chi_*.
\]

Since both sides are primitive and (734.1) is exact,

\[
q_*=q_\xi d.
\]

Because `d` consists only of dangerous **odd** primes and `(d,q_xi)=1`, the factorization is CRT-exact. Equivalently, at every odd prime of `d`, the local mask quadratic character must equal the corresponding local component of `chi_*`, while `xi` is the complementary primitive factor.

This has several consequences.

1. `d` is uniquely determined by `xi` and `q_*`.
2. `d|q_*^{\rm odd}` and `d|D_+(h)` are necessary.
3. The full 2-primary conductor of `chi_*` lies in `xi`.
4. If `q_*` has no dangerous odd conductor prime on a row, the outer-only row is empty.
5. In particular, conductors `4` and `8` have no outer-only mask descendant.

There is also an alignment separation. The source projector `xi` is coherent on the row, so its odd conductor primes lie in the primitive target `c_h` (up to the repaired factor-2 collar). Every prime in `d` is dangerous and therefore does **not** divide `c_h`. Hence the enlarged character `chi_*=xi psi_d` cannot simultaneously become the same coherent projector label on that row. The term remains genuinely one-sided; no row-local relabeling turns it into the matched channel.

**Classification:** `proved_lemma`.

---

## 5. Outer-only near-one pole orders

The moving coefficient is

\[
\mu(m)\chi_*(m),
\qquad
\sum_{m\ge1}\frac{\mu(m)\chi_*(m)}{m^s}
=rac1{L(s,\chi_*)}.
\tag{734.16}
\]

Because the synchronized exceptional zero is simple, each completed moving copy supplies one simple near-one pole.

### Short `v`

The hostile short-`v` rule keeps `v` as a finite transform rather than a completed Dirichlet series. Only the long moving `n` variable supplies (734.16), so

\[
\boxed{\operatorname{ord}_{\rm exc}^{\rm outer,short}=1.}
\tag{734.17}
\]

### Completed long `v`

If the physical long block is legally completed in both moving variables, both `n` and `v` carry `mu chi_*`, hence

\[
\boxed{\operatorname{ord}_{\rm exc}^{\rm outer,long}=2.}
\tag{734.18}
\]

The projector label `xi` is nonexceptional and contributes no near-one pole. Formula (734.18) is a completed pole ledger, not permission to replace a localized physical block by a global product of two `1/L` series.

---

## 6. Quantitative zero-free test: what is actually source-safe

G734 directly inspected the preserved primary sources rather than importing a slogan.

### 6.1 Ford–Maynard–Tao Landau–Page input

Preserved primary text:

`outputs/G699/sources/ford_maynard_tao_1511.04468.txt`

SHA-256:

`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Its Lemma 2.1 gives the standard alternative for primitive characters up to a cutoff: a zero sufficiently near one is either outside the stated zero-free region or belongs to the unique real quadratic exceptional character. This is exactly the source needed to conclude that every primitive label distinct from `chi_*` is nonexceptional in Route357's common window.

### 6.2 KMT one-dimensional Möbius test

Preserved primary files inspected directly:

- `kmt_mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- `kmt_linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`;
- `kmt_src/multiplicative.tex`, SHA-256 `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`.

KMT's proof of its Möbius corollary uses a twisted-prime estimate whose exceptional term is removable for every fixed character except the one exceptional real direction. Re-running that proof for a **fixed primitive nonexceptional** label `theta` does not require declaring an entire modulus good; the possible induced exceptional character modulo the same working modulus is simply a different character.

On a macroscopic one-dimensional variable `X_0=N^{delta+o(1)}`, the source permits the choice

\[
\varepsilon=(\log X_0)^{-1/200}
\]

at the edge of its displayed range, giving the naked fixed-character test

\[
\boxed{
\sum_{m\le 3X_0}\mu(m)\theta(m)
\ll
X_0(\log X_0)^{-1/400}
}
\tag{734.19}
\]

up to the harmless `phi(q)/q` factor, for the fixed nonexceptional primitive label under the source hypotheses. The H4 moving scale is macroscopic: frozen G698 records `Y=N^{delta+o(1)}` with fixed `delta>0` on the maintained hard packet.

This is a **real fixed-log one-dimensional gain**. But G734 does **not** promote (734.19) to a full physical unmatched-term deletion. The physical projector residue contains the affine reflected weight

\[
(c_h-a_hvn)^{\beta_*-i\tau-1}
\]

and the actual localizers, while the shifted-contour remainder retains the original fixed-target coupling. For the full material range `|tau|<=L^D`, naive partial summation can cost a fixed power depending on `D`; KMT's displayed `1/400` gain is not arbitrary and therefore cannot automatically absorb that restoration.

This is precisely consistent with frozen G567: one-dimensional Mertens control of the two factors separately does not control their pointwise product along a fixed affine reflection.

### 6.3 Deuring–Heilbronn

The existence of `chi_*` can only repel zeros of distinct primitive `L`-functions; it cannot create a new one-sided pole. Thus any legal Deuring–Heilbronn input would strengthen the nonexceptional side of the ledger, never weaken (734.15)--(734.18).

G734 does **not** claim a new quantitative Deuring–Heilbronn deletion. No directly audited theorem in this task was found that, with the complete H4 localized weights and conductor cutoff `T_{N,A}`, turns that repulsion into an arbitrary-log bound for the coupled fixed-target functional. That sharper quantitative problem is therefore left as a separate theorem interface rather than being smuggled in through the phrase “zero-free region”.

**Classification:** Landau–Page uniqueness `literature`; fixed-character KMT gain `literature + proved specialization`; full physical arbitrary-log one-sided deletion `open`.

---

## 7. Why the projector-only family is not yet globally deleted

One might try the following invalid shortcut:

1. cross the `chi_*` projector pole;
2. observe that `eta_d` is nonexceptional;
3. bound the remaining `mu eta_d` sum by a one-dimensional zero-free estimate;
4. declare the whole H4 projector-only branch negligible.

Step 4 is not currently justified uniformly over the complete physical material range.

After the projector residue the moving variables still sit inside a row-dependent affine reflected power and localizer. Before the residue, the shifted contour is even more strongly coupled. The target `C` remains fixed; the H4 outer labels change slopes, not the adversarial determinant. Frozen G567 already establishes the relevant no-go principle: separate one-dimensional cancellation does not bound the fixed-reflection product after it has been coupled.

Therefore G734 makes the narrower, source-safe statement:

> **Projector-only has only one exceptional pole, and every moving label is nonexceptional in the synchronized Landau–Page window. Its decoupled one-dimensional Möbius direction has a genuine fixed-log saving, but a uniform arbitrary-log estimate for the complete localized projector-only physical functional remains open.**

This is a substantial reduction of the theorem target, but not a deletion of all projector-only H4 mass.

---

## 8. Why the outer-only family is harder

For outer-only terms, the exceptional sequence itself is the moving sequence:

\[
\mu(n)\chi_*(n)
\]

(and additionally `mu(v)chi_*(v)` on a completed long block). Its reciprocal Dirichlet series has the actual exceptional pole. The nonexceptional object is now the reflected projector

\[
Q_{\xi,\tau}(c_h-a_hvn),
\qquad \xi\ne\chi_*.
\]

A zero-free region for `L(s,xi)` says that the **free projector Dirichlet series** has no near-one exceptional pole. It does not give cancellation of this projector after evaluation at the fixed affine reflection against `mu chi_*`.

Thus:

- exact character orthogonality does not kill it by (734.9)--(734.10);
- the mask attenuation `1/phi(d)` may be constant;
- ordinary Landau–Page removes any *additional* near-one projector pole but not the outer pole;
- separate one-dimensional estimates reproduce the G567 fixed-target obstruction.

The strongest exact progress is therefore the conductor/support filter (734.6)--(734.7) and the sharp order table (734.17)--(734.18).

---

## 9. Final pole/conductor table

The following table is the parent-facing output. “Order” means maximal near-one exceptional pole order in the completed Dirichlet-series ledger; localized physical extraction remains subject to the stated contour guardrails.

| branch | primitive labels | exact conductor relation | short `v` order | completed long `v` order | G734 status |
|---|---|---|---:|---:|---|
| matched | `xi=eta=chi_*` | label-preserving mask only | 2 | 3 | inherited matched wall, not G734 target |
| projector-only | `xi=chi_*`, `eta!=chi_*` | `q_eta=q_* d`, `d>1`, `(d,q_*)=1` | 1 | 1 | exact classification; full localized deletion open |
| outer-only | `xi!=chi_*`, `eta=chi_*` | `q_*=q_xi d`, `d>1` odd squarefree, `(d,q_xi)=1` | 1 | 2 | exact classification; only rows with `d|D_+(h)` survive |
| neither | neither label is `chi_*` | arbitrary legal nonexceptional split | 0 | 0 | centered/nonexceptional remainder |

Additional exact deletion:

\[
q_*\in\{4,8\}
\quad\Longrightarrow\quad
\boxed{\text{outer-only row absent for every quadratic dangerous-mask descendant}.}
\tag{734.20}
\]

---

## 10. Diagnostics

`outputs/G734/check_g734.py` is diagnostic only. It verifies:

- projector-only conductor growth `q_eta=q_*d>q_*` on coprime odd squarefree mask factors;
- outer-only complementary conductor splits `q_*=q_xi d`;
- absence of odd mask complements for exceptional conductor `4` or `8`;
- the short/long pole-order table;
- nonvanishing of the quadratic Fourier coefficient of one excluded nonzero residue.

Final output:

```text
G734 diagnostic: PASS
projector-only conductor checks: 60
outer-only legal coprime conductor splits: 28
pure-2 exceptional conductor absence checks: 2
quadratic excluded-residue nonvanishing checks: 148
```

No finite diagnostic is used as proof of an infinite statement.

---

## 11. Claim-status ledger

| Claim | Status |
|---|---|
| Route357 one global primitive exceptional label under `T_{N,A}` | hostile-certified project input + primary LP boundary rechecked |
| G709 current artifact provenance is clean | **NO; use frozen G716 repair** |
| `eta_d=xi psi_d`, `(d,q_xi)=1`, `cond eta=q_xi d` | **proved / hostile-certified conductor ledger** |
| projector-only conductor `q_eta=q_*d` | **proved_lemma** |
| projector-only near-one exceptional order ≤1; exactly 1 at `tau=0` | **proved_lemma + simple-zero source input** |
| outer-only forces `q_*=q_xi d` | **proved_lemma** |
| outer-only requires complementary `d|D_+(h)` | **proved_lemma** |
| pure 2-power `q_* in {4,8}` admits outer-only odd mask descendant | **NO; exact deletion** |
| quadratic excluded-residue coefficient can vanish on dangerous support | **NO** |
| total quadratic mask `l1` mass equals `D_+/phi(D_+)` | **proved_lemma** |
| outer-only short order | **1** |
| outer-only completed-long order | **2** |
| one-dimensional nonexceptional `mu theta` has a fixed-log KMT gain | **literature + proved fixed-character specialization** |
| that fixed-log gain deletes the whole projector-only physical H4 family | **NOT PROVED** |
| Deuring–Heilbronn gives a fully restored arbitrary-log one-sided deletion here | **NOT CLAIMED / open source-interface** |
| all unmatched auxiliary exceptional terms are deleted | **NO** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing reusable statement

> **G734 unmatched exceptional-direction classification.** After Route357 synchronization and the primitive-label repair of frozen G716, every nonprincipal quadratic dangerous-mask descendant has moving primitive label `eta_d=xi psi_d` with `(d,q_xi)=1` and exact conductor `q_xi d`. Projector-only terms have `xi=chi_*` and therefore `cond(eta_d)=q_*d>q_*`; their only near-one exceptional direction is the simple projector pole (order one on both short and long ledgers), while all moving labels are nonexceptional. Outer-only terms satisfy the much sharper identity `q_*=q_xi d`: the mask factor is the unique odd squarefree complementary conductor factor of `xi`, so the term is absent unless this factor is supported on the row's dangerous primes. In particular exceptional conductors `4` and `8` admit no outer-only quadratic mask term. A surviving outer-only term has one exceptional direction on short `v` and two on a legally completed long `v`. The quadratic excluded-residue coefficient is nonzero, and the whole mask expansion has exact `l1` mass `D_+/phi(D_+)`, so orthogonality supplies no blanket deletion. Primary Landau–Page makes every distinct primitive label nonexceptional in the common window; KMT supplies a genuine fixed-log one-dimensional Möbius saving for such a fixed label, but frozen G567's fixed-target coupling guardrail prevents promoting that fact to an arbitrary-log bound for the complete localized one-sided H4 functional. The surviving theorem wall is therefore the localized projector-only simple-pole functional plus the conductor-filtered outer-only short/simple and long/double functionals, not a matched triple pole. H4 and Goldbach remain open.
