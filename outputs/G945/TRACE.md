# G945 TRACE

Date: 2026-09-01
Durable child: `goldbach-g945-260901`
Logical session: `s_f719df3be05cfd422d39e6bc`

## 0. Task and protocol

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G945.md`, SHA-256 `217699a24eeb17621dc67bd962b8dea63fb81cc72518522045c873e1d1643bbf`;
- `tasks/G945_PROMPT.txt`, SHA-256 `bf43e7f80bd2492547bcddd2510f6736b5df9783b31270733f4864982e886be7`.

Constraints honored: fixed adversarial even target, exact one-count/sign chronology, no Lean/lake, no push, writes only under `outputs/G945`.

A new Goal-mode durable logical session was started and bound to child `goldbach-g945-260901`.

## 1. Dependency gate

The following files were read and then explicitly hash/sidecar/read-only checked before positive reuse:

```text
G831  5a3353b3ef6439ab003c7d1352b603e3dcc017136778fa63d89154051e8df517  match=True readonly=True
G883  a4c983658cc3993610ce61d2d4ed85aee9a71f5ea420132cc3692bf8c3a2001a  match=True readonly=True
G785  008a687a9c4c9d6738e55b424af99f3e1b477f1308346d8a416f3f882390b98f  match=True readonly=True
G734  e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf  match=True readonly=True
G609  40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  match=True readonly=True
G567  bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66  match=True readonly=True
```

Also read for scope comparison, not silently imported across branches:

- G834 fixed-master ordinary H4;
- G885 fixed-master Walsh/Gram ordinary H4;
- G610 exceptional reflection coherence audit;
- G882 conductor-1 outer-only closure;
- Route412 exceptional frontier synthesis.

Important firewall: G834/G885 concern the common-discriminant/Liouville ordinary-H4 packet.  G945 rederived its own fixed-master coordinate directly from the unmatched projector-only row rather than transplanting their theorem.

## 2. Starting exact projector-only core

From hostile-certified G831/G883:

```text
xi = chi_*
eta_d = chi_* psi_d != chi_*
d > 1, (d,q_*)=1, cond(eta_d)=q_* d
```

and

```text
u = h v
g_h = (B h,C) = h t_h
a_h = B/t_h
c_h = C/(h t_h)
```

with exact physical sign

```text
mu(hv) mu(g_h) = mu(v) mu(t_h).
```

The surviving centered core is the G831 functional with `Q^circ_{*,tau}(c_h-a_hvn)`.

## 3. First new derivation: fixed-master lift

Set

```text
z = h v n = u n
R_C(z) = C - B z.
```

Then directly

```text
g_h(c_h-a_h v n)
= h t_h [C/(h t_h) - (B/t_h) v n]
= C - B h v n
= R_C(z).
```

Therefore the primitive reflected argument is `(C-Bz)/g_h` and the master intercept `C` and slope `B` are fixed across all descendants.

For fixed `(h,v)`, changing `n` changes `R_C` in steps `B h v = B u`, so the physical row is a sparse progression `R_C ≡ C (mod Bu)`.

Grouping by `z` is exact if the complete weighted factorization sum over `vn=z/h` is retained.  No complete divisor convolution was substituted.

## 4. Second new derivation: exact exceptional-character cancellation

Projector coherence from the frozen ancestry gives

```text
q_*/gcd(q_*,c_h) in {1,2}
(a_h,c_h)=1.
```

For odd conductor primes, `p|c_h` and `p∤a_h`, so locally

```text
chi_p(c_h-a_h w) = chi_p(-a_h) chi_p(w).
```

At conductor 4, coherence gives `2|c_h` and `a_h` odd.  At conductor 8, coherence gives `4|c_h` and `a_h` odd.  The primitive quadratic 2-adic character has the same affine eigenmap, with a row-dependent unit sign.  Hence globally

```text
chi_*(c_h-a_h w) = epsilon_h chi_*(w)
```

for every integer `w`, including nonunits (both sides zero there).

Since `eta_d=chi_* psi_d`, with `w=vn`,

```text
chi_*(c_h-a_h w) eta_d(w)
= epsilon_h chi_*(w)^2 psi_d(w)
= epsilon_h 1_(w,q_*)=1 psi_d(w).
```

Thus the raw `chi_* P_1^(tau)` projector times the moving `eta_d` coefficient loses `chi_*` completely.  This is exact pre-positivity algebra.

The centered coefficient differs from the raw coefficient by exactly the exceptional pole model already proved arbitrary-log negligible in G831.  Therefore the centered core is equivalent, at arbitrary-log precision, to an ordinary `P_1^(tau)` fixed-reflection packet weighted by `mu(v)mu(n)psi_d(vn)` and the coprimality selector.

## 5. Third new derivation: second (ordinary) pole centering

Used frozen G567's exact ordinary projector density

```text
p_tau(m) = m^(i tau) [ log(m)/zeta(1+2 i tau) + (1/zeta)'(1+2 i tau) ]
p_0(m)=1
R_tau(m)=P_1^(tau)(m)-p_tau(m)
R_0(m)=Lambda(m)-1.
```

For fixed physical `(h,v,d,tau)`, after the character cancellation the density term is weighted in `n` by

```text
mu(n) psi_d(n) 1_(n,q_*)=1.
```

Its Dirichlet series was checked algebraically as

```text
1/L(s,psi_d) * product_{p|q_*} (1-psi_d(p)p^(-s))^(-1).
```

The finite factors are nonzero for `Re(s)>0` because `(d,q_*)=1`.

`psi_d` is primitive real, nonprincipal (`d>1`), and distinct from `chi_*`.  Its conductor lies in the synchronized H4 conductor box.  Thus the same Deuring--Heilbronn contour mechanism as G831 applies.

G609 gives the legal mixed `m/z` seminorms and an independent polylog Mellin height; multiplication by `p_tau` preserves a fixed-polylog weight class on the material `tau` band.  Therefore the ordinary density term is arbitrary-log negligible before restoring `v,h,d` absolutely.  G734's mask restoration uses `D_+/phi(D_+)`, not a divisor-count loss.

The resulting hard core is the ordinary pole-centered `R_tau` packet in RESULT (945.26)--(945.28).

## 6. Primary/current source audit

### Benli--Goel--Twiss--Zaman — positive use

Current primary arXiv page checked on 2026-09-01:

`https://arxiv.org/abs/2410.06082`

and current HTML v3:

`https://arxiv.org/html/2410.06082v3`

The arXiv page lists v3 revised 2026-01-08 and related DOI `10.1090/proc/17450`.  The current HTML states Corollary 1.1 with

```text
c1=10, c2=1, c3=107, c4=1/16
```

and uniformity for zeros `|gamma|<=T`.  A current author/publication listing identifies the PAMS publication as volume 154 (2026), pp. 509--525.  No withdrawal/correction replacing v3 was found.

This theorem is used positively only for the nonexceptional `psi_d` one-variable contour after the density has been isolated as a smooth macroscopic factor.

### Lichtman — comparison only

Current arXiv page checked:

`https://arxiv.org/abs/2009.08969`

It lists v2 (2021) and QJM publication.  Its abstract still states fixed-shift Möbius cancellation on shifted primes as a folklore conjecture and proves cancellation after averaging the shift.  It is not used positively.

### Carella — comparison only

Current arXiv page checked:

`https://arxiv.org/abs/2206.12956`

It lists v3 (2022).  The full displayed theorem text available through arXiv HTML states Theorem 1.1 under an internal Hypothesis 2.1.  It is therefore not treated as an unconditional fixed-reflection theorem.  It is not used positively.

## 7. Why no further closure was promoted

After both pole deletions, the hard arithmetic is

```text
mu(v) mu(n) psi_d(vn) R_tau(c_h-a_hvn)
```

with all physical localizers/selectors and with `R_tau` ordinary-pole-centered.

At `tau=0`, `R_0=Lambda-1`; the smooth `-1` portion is already covered by the density deletion, leaving the prime-weighted fixed reflection as the diagnostic hard class.

G609 means a future integrated theorem need not estimate the single point `tau=0`; the very small central band is negligible.  But the exact nonzero-`tau` convolution `P_1^(tau)=Lambda_tau*h_tau` introduces an internal divisor variable while keeping the same master equation `g_h a b+Bz=C`.  It does not average the adversarial target.

The grouped coefficient in `z` is a restricted physical factorization sum.  It is illegal to replace it by `(mu*mu)(z/h)` because the actual `v/n` ranges, root support, ratio/factor localizers, and one-count are not covariant under all factor swaps.

No current theorem located in the project or current literature search attaches literally to the resulting fixed-master sparse product-lattice core.  Therefore the result stops at the explicit successor theorem (945.33).

## 8. Diagnostics

Created `CHECKER.py`, stdlib only.

Run output:

```text
PASS master_lift: 20000 cases
PASS sign_chronology: 24393 cases
PASS odd_reflection: 35000 cases
PASS two_adic_reflection: 64512 cases
PASS projector_character_cancellation: 25000 cases
PASS grouping: 1000 cases
ALL_G945_DIAGNOSTICS_PASSED
```

These checks are diagnostic only.

## 9. Final classification

New proved exact structure:

1. one fixed master affine reflection `C-Bz` with `z=hvn`;
2. exact quadratic reflection eigenmap for `chi_*` on projector-only coherent rows;
3. exact cancellation of `chi_*` against the moving label `eta_d=chi_*psi_d`;
4. exact reduction to ordinary `P_1^(tau)` modulo the already-deleted exceptional pole model;
5. second ordinary principal-density subtraction;
6. arbitrary-log deletion of that ordinary density against the nonexceptional `mu psi_d` direction.

Still open:

- the ordinary pole-centered fixed-master core (945.28)/(945.33);
- whole H4;
- binary Goldbach.

No Lean/lake was run.  No push was performed.

## 10. Finalization record

Final `RESULT.md` SHA-256:

```text
f60e03b1ecdc5a53dd6060ff6e69b9d2716ffe5ac5448bcc05e6fb3d6e691451
```

`RESULT.sha256` matches this hash and `RESULT.md` is read-only.

Pre-freeze validation:

- `CHECKER.py`: `ALL_G945_DIAGNOSTICS_PASSED`;
- trailing-whitespace count: `0`;
- `git status --short -- outputs/G945`: only `outputs/G945/` is new;
- secret scan: no findings.

Official LWS completion command succeeded for `goldbach-g945-260901` with:

```text
durable_task_status=completed
legacy_task_state=COMPLETED
generation=0
protocol_revision=1
completion_ref=sha256:f60e03b1ecdc5a53dd6060ff6e69b9d2716ffe5ac5448bcc05e6fb3d6e691451
```

Goldbach remains OPEN.
