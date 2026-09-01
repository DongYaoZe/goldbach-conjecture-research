# G716 RESULT — hostile audit of the H4 matched-pole mask deletion

Date: 2026-08-31
Durable child: `goldbach-g716-260831`

## Verdict

**REPAIR — the mathematical matched-pole deletion survives hostile audit, but it needs an explicit primitive/imprimitive invariance lemma, and G709 has a real frozen-artifact provenance defect. No resurrected matched third pole was found. H4 remains OPEN. Goldbach remains OPEN.**

G716 audited G709 / candidate Route363 against hostile-certified Route357 synchronization, the repaired H4 pole algebra, the exact gcd-mask conductor ledger, the hostile short-`v` rule, and the primary Landau–Page/KMT exceptional-character statements.

The central mathematical claim is correct after one precision repair:

> **Pole labels must always mean primitive inducing characters.** A restored nonprincipal dangerous-mask term changes the moving primitive label from `xi` to
> \[
> \eta_d=\operatorname{prim}(\xi\psi_d),
> \]
> and on the exact H4 support
> \[
> (d,q_\xi)=1,\qquad \operatorname{cond}(\eta_d)=q_\xi d.
> \]
> Hence `d>1` forces `eta_d != xi`. Passing either side to an imprimitive presentation on a larger common modulus cannot change that primitive label or create a new near-one pole.

Consequently, after Route357 supplies the unique primitive near-one label `chi_*`, a genuinely nonprincipal mask term can never satisfy simultaneously

\[
\boxed{\xi=\chi_*,\qquad \eta_d=\chi_*}.
\]

It is therefore **exactly absent** from the matched projector+`n` double pole and from the matched long-`V` triple-pole continuation.

However, G709/Route363 should not be read as deleting all auxiliary exceptional terms. The two one-sided classes remain:

- `xi=chi_*`, `eta_d!=chi_*`: projector-only exceptional;
- `xi!=chi_*`, `eta_d=chi_*`: outer-only exceptional, with one moving exceptional direction on short `v` and two on a completed long block.

These are additive mask summands. A projector-only pole from one summand and outer-only poles from another cannot multiply across the sum to manufacture a matched triple pole.

There is also a reproducibility repair. Current disk state has

\[
\operatorname{SHA256}(\texttt{outputs/G709/RESULT.md})
=
\texttt{7086b9e2...65f6},
\]

and `RESULT.sha256` records the same value. The file still contains one form-feed byte in the intended token `\\frac`. But G709 TRACE lines 521--526 say that this byte was repaired and that the final frozen hash is `4ed52b...4152`. That claimed corrected artifact is not the current workspace artifact. G716 does **not** modify G709. This is a provenance/text-integrity defect, not a mathematical counterexample to the pole-label argument.

Thus the parent-safe classification is:

\[
\boxed{\text{Route363 mathematical core: PASS after primitive-label repair; G709 artifact provenance: REPAIR.}}
\]

No whole H4 deletion follows.

---

## 1. Exact object being audited

On a target-sharing coherent row write

\[
u=hv,\qquad g_h=(Bh,C)=h t_h,
\qquad a_h=B/t_h,
\qquad c_h=C/(h t_h).
\]

The hostile-certified squarefree sign identity is

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h),}
\tag{716.1}
\]

so no independent `mu(h)` remains.

For a primitive real quadratic projector label `xi` of conductor `q_xi`, the repaired affine eigenrelation is

\[
\xi(c_h-a_hvn)
=\sigma_\xi(r_h)\xi(-a_h)\xi(v)\xi(n),
\qquad
r_h=\frac{q_\xi}{(q_\xi,c_h)}\in\{1,2\}.
\tag{716.2}
\]

At an odd dangerous mask prime

\[
p\mid g_h,\qquad p\nmid a_hvc_hq_\xi,
\]

the exact excluded-residue identity is

\[
1_{p\nmid(c_h-a_hvn)}
=1-\frac1{p-1}
\sum_{\psi\bmod p}
\overline\psi(c_h(a_hv)^{-1})\psi(n).
\tag{716.3}
\]

For the real nonprincipal quadratic `psi_p`, quadraticity gives

\[
\psi_p(c_h(a_hv)^{-1})
=\psi_p(c_ha_h)\psi_p(v).
\tag{716.4}
\]

Thus that mask component changes **both** moving labels:

\[
\xi(v)\xi(n)
\longmapsto
(\xi\psi_p)(v)(\xi\psi_p)(n),
\tag{716.5}
\]

with fixed scalar `-psi_p(c_h a_h)/(p-1)`.

For a squarefree product `d` of selected dangerous odd primes,

\[
\boxed{
\eta_d=\xi\psi_d,
\qquad
\lambda_{\xi,d}(h)
=\frac{\mu(d)}{\varphi(d)}\psi_d(c_ha_h)
}
\tag{716.6}
\]

up to label-preserving local factors at the other mask primes.

This is the correct linear decomposition to audit.

---

## 2. Primitive conductor descent: the key hostile check

The exact G660 ledger gives

\[
(d,q_\xi)=1
\tag{716.7}
\]

for every genuinely nonprincipal dangerous-mask product `d`. Since `xi` and `psi_d` are primitive quadratic characters on coprime conductors, their product is primitive on the product conductor:

\[
\boxed{
\operatorname{cond}(\eta_d)=q_\xi d.
}
\tag{716.8}
\]

Therefore

\[
d>1\quad\Longrightarrow\quad
\operatorname{cond}(\eta_d)>q_\xi
\quad\Longrightarrow\quad
\boxed{\eta_d\ne\xi.}
\tag{716.9}
\]

This is stronger than merely saying the two characters look different modulo one working modulus: their **primitive labels are distinct**.

In particular, if the projector is already the synchronized exceptional primitive character,

\[
\xi=\chi_*,
\]

then every genuinely nonprincipal mask choice has

\[
\eta_d\ne\chi_*.
\tag{716.10}
\]

So no such term has the two exceptional directions required for the matched projector+`n` double pole. The same term also cannot have the matched third `v` direction on a completed long block.

**Classification:** proved exact from the coprime conductor ledger.

---

## 3. Imprimitive lifting cannot undo the mismatch

This is the main lemma missing explicitly from G709/Route363.

Let `tilde chi` modulo `Q` be induced by the primitive character `chi` of conductor `q|Q`. Then for `Re(s)>1` and by meromorphic continuation wherever both sides are defined,

\[
\boxed{
L(s,\widetilde\chi)
=L(s,\chi)
\prod_{\substack{p\mid Q\\p\nmid q}}
(1-\chi(p)p^{-s}).
}
\tag{716.11}
\]

For every `Re(s)>0`,

\[
|\chi(p)p^{-s}|=p^{-\Re(s)}<1,
\]

so every added Euler factor is nonzero. Hence

\[
\boxed{
\frac1{L(s,\widetilde\chi)}
=
\frac1{L(s,\chi)}
\prod_{\substack{p\mid Q\\p\nmid q}}
(1-\chi(p)p^{-s})^{-1}
}
\tag{716.12}
\]

has exactly the same zeros/poles in the near-one half-plane as the primitive `1/L(s,chi)`.

Likewise

\[
-\frac{L'}{L}(s,\widetilde\chi)
=
-\frac{L'}{L}(s,\chi)
+\mathcal E_{Q/q}(s;\chi),
\tag{716.13}
\]

where `E` is a finite sum of logarithmic derivatives of factors in (716.11), analytic for `Re(s)>0`. The same remains true at shifted arguments `s+itau` because the real part is unchanged.

Therefore induction to a larger ambient modulus:

1. does not change the primitive exceptional label;
2. does not move a near-one zero from one primitive `L`-function to another;
3. does not increase the near-one pole order;
4. only multiplies residues by finite nonzero Euler factors or adds analytic terms.

A Dirichlet character has a unique primitive inducing character. Hence two distinct primitive labels `xi!=eta` cannot become one label merely because both are displayed modulo a common multiple.

This rules out the exact loophole asked about in G716:

\[
\boxed{
\text{primitive label mismatch cannot disappear under imprimitive lift/descent.}
}
\tag{716.14}
\]

No external analytic theorem is required for (716.11)--(716.14); they are elementary Euler-product/conductor facts.

---

## 4. No cross-summand recombination of pole orders

There is a second possible meaning of “recombine”: perhaps one mask summand has the projector pole and another has the outer poles, and the restored sum somehow behaves like a triple pole.

That is impossible because mask restoration is linear. Write the exact restored exceptional piece schematically as

\[
\mathcal H=\sum_{d\mid D_+}\mathcal H_{\xi,d},
\tag{716.15}
\]

with moving primitive label `eta_d` in each summand. Meromorphic continuation is also linear:

\[
\operatorname{PP}_{\beta_*}\mathcal H
=
\sum_{d\mid D_+}
\operatorname{PP}_{\beta_*}\mathcal H_{\xi,d}.
\tag{716.16}
\]

Pole orders do not multiply across different summands. A first-order projector pole in one term plus a second-order outer pole in another remains an additive sum of orders one and two; it is not a third-order pole.

Thus the synchronized primitive-label table is stable:

| primitive projector label | primitive moving label | long completed pole directions | short-`v` directions |
|---|---|---:|---:|
| `xi=chi_*` | `eta=chi_*` | 3 | 2 |
| `xi=chi_*` | `eta!=chi_*` | 1 | 1 |
| `xi!=chi_*` | `eta=chi_*` | 2 | 1 |
| neither | neither | 0 | 0 |

The entries count possible exceptional Dirichlet-series directions, conditional on the corresponding localized contour shifts being legal. They are not claims of physical asymptotics.

---

## 5. Exactly which mask pieces can carry the matched pole

After the primitive-label repair, the answer is sharp.

### 5.1 Label-preserving pieces — may carry the matched pole

Only mask factors that do **not** change the primitive moving label can remain in the matched channel. These are:

- the principal component at every dangerous odd mask prime;
- mask cases where the coprimality condition is automatic;
- finite local Euler/parity corrections, including the exact prime-2 factor.

They combine into the finite label-preserving multiplier

\[
\Gamma_{h,*}(s).
\]

At the synchronized exceptional zero this multiplier is finite and nonzero on the hostile-certified coherent support. The matched physical condition is still

\[
\boxed{
\frac{q_*}{(q_*,2)}\mid c_h
\iff
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.
}
\tag{716.17}
\]

### 5.2 Genuinely nonprincipal pieces — cannot carry the matched pole

Every selected nonprincipal real mask component has `d>1`, so (716.8)--(716.10) give

\[
\boxed{\eta_d\ne\xi.}
\tag{716.18}
\]

It is therefore absent from the matched `(chi_*,chi_*)` row.

Complex mask components cannot be the unique Landau–Page real exceptional direction. Because the local moduli are coprime, a product character is real only if every local component is real; thus the quadratic sector is exhaustive for possible auxiliary exceptional descendants.

**Central Route363 deletion: PASS.**

---

## 6. Smallest surviving matched long functional

G709's displayed triple residue is not yet a source-legal physical asymptotic. Therefore the smallest honest long theorem interface is one step earlier: the matched **localized double-residue functional with the long `v` sum still explicit**.

Using G709 notation, for each long physical block define

\[
\boxed{
\mathcal L_{\rm match}^{(2)}
:=
\int
\sum_{\substack{h\\r_h^*\in\{1,2\}}}
\sum_{v\in\mathcal V_h^{\rm long}}
\mathfrak D_{h,v,\lambda}^*(\tau)
\frac{d\tau}{2\pi},
}
\tag{716.19}
\]

where

\[
\begin{aligned}
\mathfrak D_{h,v,\lambda}^*(\tau)
={}&-\frac{q_*}{\varphi(q_*)}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\mu(v)\chi_*(v)\\
&\times
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^2}
\Gamma_{h,*}(\beta_*)\\
&\times
\int_{I_{h,v}}
 x^{\beta_*-1}(c_h-a_hvx)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)\,dx.
\end{aligned}
\tag{716.20}
\]

All literal H4 supports, endpoints, one-count conditions, and localizers remain present.

The bare completed `v` Dirichlet series has another `1/L(s,chi_*)` pole, but the hostile G639 guardrail remains: no audited theorem justifies replacing (716.19) by a localized third-residue asymptotic. G709's `T_lambda^*` is therefore a **future residue template**, while (716.19) is the smaller honest current theorem wall.

---

## 7. Smallest surviving matched short functional

Hostile-certified Route332/Route361 says the short `v` transform is finite and entire. There is no third short-`v` pole.

Put

\[
z=un=hvn,
\qquad
R(z)=C-Bz.
\]

After the legal first projector residue, the smallest exact synchronized matched short object is

\[
\boxed{
\mathcal S_{\rm sh,match}^{(1)}
=
\frac{q_*}{\varphi(q_*)}
\int
\rho_{\rm proj}^*(\tau)
\sum_{z:R(z)>0}
R(z)^{\beta_*-i\tau-1}
\mathcal C_{\lambda,\tau}^{\rm sh,*}(z)
\frac{d\tau}{2\pi},
}
\tag{716.21}
\]

with exact finite coefficient

\[
\begin{aligned}
\mathcal C_{\lambda,\tau}^{\rm sh,*}(z)
:=
\sum_{\substack{h\mid z\\r_h^*\in\{1,2\}}}
&\sigma(r_h^*)\mu(t_h)(h t_h)^{1-\beta_*}
\chi_*(-B/t_h)\chi_*(z/h)\varepsilon(z/h)\\
&\times
1_{(R(z)/(h t_h),h t_h)=1}
\mathcal A_{h,\lambda,\tau}^{\rm sh,0}(z/h).
\end{aligned}
\tag{716.22}
\]

No divisor-split Möbius cancellation, free `g_h^{-i tau}` oscillation, or factor-2 toggle supplies a universal saving here. Arbitrary-log control of (716.21), or of its post-`n`-residue finite-`v` version, remains open.

---

## 8. Smallest unmatched auxiliary exceptional functional

The matched-pole deletion does not dispose of one-sided exceptional descendants.

For one real quadratic mask descendant `eta_d=xi psi_d`, retain

\[
Q_{\xi,\tau}(M)=\xi(M)\mathcal P_1^{(\tau)}(M).
\]

The exact common theorem-facing functional is

\[
\boxed{
\mathcal A_{\xi,d}
=
\int\sum_h B_{\xi,d,h,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{\xi,d,h,\tau}(v,n)
\frac{d\tau}{2\pi},
}
\tag{716.23}
\]

where

\[
B_{\xi,d,h,\tau}
\supset
\mu(t_h)(h t_h)^{-i\tau}
\sigma_\xi(r_h)\xi(-B/t_h)
\frac{\mu(d)}{\varphi(d)}\psi_d(c_hB/t_h).
\tag{716.24}
\]

The two live subcases are exactly:

1. **projector-only:** `xi=chi_*`, `eta_d!=chi_*`;
2. **outer-only:** `xi!=chi_*`, `eta_d=chi_*`.

On short `v`, the outer-only case can have the exceptional `n` direction but no `v` pole. On a completed long block it can have the two outer `n,v` exceptional directions, but still no projector pole. The fixed factor `1/phi(d)` can be constant and is not an arbitrary-log deletion.

These are the smallest unmatched exceptional objects that must stay outside the centered nonexceptional remainder.

---

## 9. Primary-source and synchronization audit

G716 directly checked the preserved Ford--Maynard--Tao Landau–Page statement. Its Lemma 2.1 says that among primitive characters of modulus at most `Q`, any zero sufficiently near one is either outside the zero-free region or is the unique real quadratic exceptional character for that cutoff. The preserved KMT `linnik.tex` likewise states that its possible exceptional zero is real and simple and corresponds to a unique real character in its stated family.

G716 does **not** attach Guo's growing-shift theorem to the macroscopic physical H4 target. Route357's already hostile-certified role is only to prove that the complete one-mask H4 primitive conductor family fits one explicit common Landau–Page window. Thus one may use one global primitive label `chi_*`; no stronger Guo application is made here.

The induction-stability lemma (716.11)--(716.14) is elementary and does not enlarge that source claim.

---

## 10. G709 frozen-artifact provenance defect

This audit found an actual reproducibility inconsistency.

Current workspace:

- `outputs/G709/RESULT.md` SHA-256:
  `7086B9E2BC5C38FB68B00C8D40AE2F58B770992286651F97E664B2C2989465F6`;
- `outputs/G709/RESULT.sha256` records the same hash;
- `RESULT.md` contains one byte `0x0c` at byte offset 6342, inside the intended display `1-\\frac1{p-1}...`, currently encoded as `1-<form-feed>rac1{p-1}`.

But G709 TRACE lines 521--526 assert that precisely this form-feed was repaired and that the final frozen result hash became

`4ED52B1972DEF3CC6352E48DD1DE6A499F726752B1458BE3874BCBDDA1224152`.

That corrected hash/artifact is not what is presently on disk. Therefore the TRACE statement about the final frozen artifact and sidecar is false relative to the current workspace.

The malformed token is transparent from the surrounding formula and does not alter G716's independent derivation. Nevertheless, a hostile audit cannot call the G709 artifact provenance fully clean.

**Required administrative repair:** parent integration should cite G716's independent proof for the primitive-label/imprimitive-descent claim and should not cite the nonexistent `4ed52b...` G709 artifact as current disk evidence unless the repository is separately repaired under an authorized scope.

G716 does not modify G709.

---

## 11. Claim-status ledger

| Claim | G716 verdict |
|---|---|
| Route357 provides one common primitive near-one label for complete one-mask family | **hostile-certified input / primary-source boundary rechecked** |
| nonprincipal quadratic mask changes both moving `v,n` labels | **PASS / proved exact** |
| dangerous mask product satisfies `(d,q_xi)=1` | **hostile-certified exact input** |
| `cond(xi psi_d)=q_xi d` | **PASS / proved exact** |
| nonprincipal `d>1` can preserve primitive label `eta=xi` | **NO** |
| imprimitive lifting can turn `eta!=xi` into same primitive label | **NO / proved exact** |
| finite imprimitive Euler factors create a near-one pole | **NO / proved exact for `Re(s)>0`** |
| poles from distinct mask summands multiply across restoration | **NO / linearity** |
| nonprincipal mask term enters matched projector+`n` double pole | **NO / exact deletion PASS** |
| nonprincipal mask term enters matched long triple pole | **NO / exact deletion PASS** |
| principal/label-preserving mask part may remain in matched channel | **YES** |
| projector-only auxiliary branch survives | **YES / theorem wall** |
| outer-only auxiliary branch survives | **YES / theorem wall** |
| long matched bare third direction exists | **hostile-certified bare pole; localized extraction OPEN** |
| smallest honest long matched wall is localized double-residue + explicit long `v` | **YES, (716.19)** |
| short `v` has a third pole | **NO / hostile-certified finite rule** |
| smallest short matched wall is finite `z=un` functional | **YES, (716.21)** |
| G709 current disk matches TRACE's claimed final `4ed52b...` hash | **NO / provenance REPAIR** |
| Route363 central mathematical deletion | **PASS after primitive-label wording/lemma** |
| overall G716 classification | **REPAIR (math core PASS; provenance + explicit induction lemma repair)** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing reusable statement

> **G716 hostile matched-pole audit.** After Route357 synchronization, define every pole label by its unique primitive inducing character. For a source-facing primitive projector label `xi`, every genuinely nonprincipal dangerous gcd-mask product `d` satisfies `(d,q_xi)=1` and produces the primitive moving label `eta_d=xi psi_d` of exact conductor `q_xi d`; hence `d>1` forces `eta_d!=xi`. Imprimitive lifting to any larger working modulus multiplies the corresponding primitive `L`-function only by finite Euler factors `1-chi(p)p^{-s}`, all nonzero for `Re(s)>0`; it cannot alter the primitive label or create a near-one pole. Because mask restoration is a linear sum, one-sided poles in distinct summands cannot recombine multiplicatively. Therefore a nonprincipal mask twist cannot enter the matched `(xi,eta)=(chi_*,chi_*)` double pole or its long triple continuation. The surviving walls are the label-preserving matched long localized double-residue with explicit long `v`, the matched finite short `z=un` functional, and separate projector-only / outer-only auxiliary functionals. The central Route363 deletion passes. G709 itself requires a provenance repair because its TRACE claims a corrected `4ed52b...` frozen artifact while current RESULT/sidecar remain `7086...` and still contain the claimed form-feed defect.

**H4 remains OPEN. Goldbach remains OPEN.**
