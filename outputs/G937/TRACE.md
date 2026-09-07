# G937 TRACE — direct mask-aware h-Poisson attack on M2 top `v=1`

Date: 2026-09-01  
Durable logical session: `s_a3fbd30661e156ba39aa1536`  
Owned write scope: `outputs/G937/` only.  
Final classification: **PARTIAL STRUCTURAL PASS / NO ONE-LOG CLOSURE; M2 OPEN; Goldbach OPEN.**

## 1. Protocol intake

Read:

- `tasks/G937.md`, SHA-256 `47cb3d8e5487a0df4e7ad414d3ec4235d50e920a261d08d1e65ec15f4ab3ac5e`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Hard constraints followed:

- fixed adversarial sufficiently large even `N` throughout;
- no target averaging as a positive substitute;
- exact physical Möbius/Ramanujan/sign chronology retained;
- no Lean/lake;
- no push;
- writes only under `outputs/G937/`;
- finite computation classified diagnostic only.

## 2. Dependency gate

Load-bearing frozen/hash-valid results checked:

```text
G718  56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  hash match, read-only
G789  989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  hash match, read-only
G869  408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b  hash match, read-only
```

Also inspected:

- G824, frozen direct Bettin-Chandee top-shell no-closure context;
- G825, frozen one-sided Cauchy + complete Parseval H-repair;
- G828, frozen centered semiprime variance/Kuznetsov reduction;
- G679, frozen prime-conductor and h-Poisson logarithmic boundary.

G932 existed at the later check with RESULT SHA-256

`fe509b690f41372e258d488ffdfedc253c092a395228d280f2f32f15f9efa507`

but had no `RESULT.sha256` and remained writable. It was therefore treated only as provisional comparison evidence. No G932 claim is load-bearing in G937.

Tasks G934--G936 were inspected, but corresponding outputs were absent at the time of the G937 dependency check, so no result from those siblings was used.

No external theorem is used positively in the G937 proof.

## 3. Exact algebra reconstructed

### 3.1 Top state

From G718 clean notation:

```text
q = s r
r = v d
```

Set the requested top projector shell `v=1`, hence `r=d`.

The exact masked pre-Poisson h-sum is

```text
sum_{(h,s)=1} W(h/H) e_d(N h inv(s p1 p2)).
```

The finite Fourier transform over period `ds` is

```text
sum_{x mod ds,(x,s)=1} e_d(Ax)e_ds(-kx)
 = d 1_{k == A s (mod d)} c_s(k).
```

With `A=N inv(s p1 p2) mod d`, the congruence becomes

```text
k == N inv(p1 p2) (mod d)
<=> d | N-k p1 p2.
```

Thus exact h-Poisson gives common frequency `j=k`, localizer scale

```text
J ~ ds/H = q/H ~ Q/H,
J/d ~ s/H = Q^{-eta+o(1)},
```

and, after the common H amplitude is factored, state coefficient

```text
mu(d)c_s(k)/(s phi(s)).
```

### 3.2 Centered residue rewrite

Defined

```text
F_d(a) = sum_{p1 p2 == a mod d} b1(p1)b2(p2)
T_d    = sum_{p1,p2} b1(p1)b2(p2)
F_d^o(a) = F_d(a)-T_d/phi(d).
```

Then the literal centered top packet is

```text
mu(d)/(s phi(s)) * sum_k c_s(k) W_{s,d}(k) F_d^o(N inv(k)).
```

This is the main direct-h-Poisson coordinate recorded in RESULT.

### 3.3 Character dual

Using multiplicative orthogonality,

```text
F_d^o(a)
 = 1/phi(d) sum_{chi != chi0} conjugate(chi(a)) P1(chi)P2(chi).
```

Therefore exact h-Poisson merely turns the h-character polynomial into

```text
K_{s,d}(chi)=sum_k c_s(k)W(k)chi(k),
```

while retaining the same-character two-prime covariance and the external physical `mu(d)`.

## 4. New exact obstruction lemma

For any set of distinct sampled reduced residues `r_k=N inv(k) mod d` and arbitrary coefficients `a_k`, define

```text
D(r)=sum_k a_k(1_{r=r_k}-1/phi(d)).
```

Direct expansion proves

```text
sum_{r mod d}^* |D(r)|^2
 = sum_k |a_k|^2 - |sum_k a_k|^2/phi(d).
```

Since the physical k support has cardinality `O(J)` and `J/phi(d) << s/H * d/phi(d)`, Cauchy gives

```text
centered energy >= (1-Q^{-eta+o(1)}) * uncentered energy.
```

Thus exact principal centering does not supply a negative logarithm in a complete positive norm. This remains true with `a_k=c_s(k)W(k)`.

## 5. Exact comparison to G828

For `s=1`, `c_1(k)=1` and `J~d/H`. Cauchy in k gives

```text
|sum_k W(k)F_d^o(N inv(k))|
 <= sqrt(d/H) * sqrt(V_d),
```

where

```text
V_d=sum_r^* |F_d^o(r)|^2.
```

Restoring the common Poisson amplitude H gives

```text
sqrt(d H V_d),
```

which is exactly the maintained G828 centered spectral/Parseval scale. Therefore the direct coordinate produces no new gain once a positive k-norm is taken.

## 6. Ramanujan mask audit

Used the exact identity

```text
c_s(k)=sum_{e|(s,k)} e mu(s/e).
```

Hence

```text
sum_k c_s(k)W(k)F_d^o(N inv(k))
 = sum_{e|s} e mu(s/e)
   sum_l W(e l) F_d^o(N inv(e) inv(l)).
```

Every inner packet is the same centered incidence kernel at shortened frequency length `J/e` and a fixed unit twist of `N`.

Consequences:

- mask preservation is essential for exactness;
- the mask does not create a new independent oscillatory variable;
- any cancellation among `e|s` must remain linear;
- the full family contains `s=1`, where the mask is identically 1, so a full top-collar theorem cannot rely on Ramanujan cancellation alone.

## 7. Successor theorem isolated

After the G937 reductions, the primitive-lift core is

```text
sum_{d~Q}^{sf} mu(d) A_d
  sum_{k~d/H,(k,d)=1} W_d(k) F_d^o(N inv(k)),
```

with the still-legal frozen external physical coefficients `A_d` kept linear.

The sharp next target is a signed cross-level estimate for this object before Cauchy/triangle in d, strong enough to leave `Q^2 log^{-delta}N` after the already-declared restoration budget.

Ordinary scalar Mertens cancellation is not sufficient because the inner coefficient depends arithmetically on d.

The alternative remains a genuinely new per-level bound on `V_d` or its sampled restriction. Formal centering/Parseval alone is ruled out by the exact energy identity above.

## 8. Finite diagnostics

Created `outputs/G937/CHECKER.py`.

Recorded run:

```text
masked_finite_FT_cases 4741 PASS
ramanujan_opening_cases 7437 PASS
centering_energy_cases 30 PASS
centered_incidence_rewrite_cases 6 PASS
G937 EXACT DIAGNOSTICS PASS
finite checks are diagnostic only
```

The finite program verifies only exact finite algebra; it is not evidence for the infinite one-log theorem.

## 9. Final claim status

```text
exact v=1 masked h-Poisson                PROVED / frozen-consistent
common frequency j=k                      PROVED
centered semiprime residue rewrite         PROVED
character dual                             PROVED
sparse-selector centering energy identity  NEW PROVED LEMMA
centering gives a log gain                 REFUTED for complete L2 norms
Cauchy-in-k beats G828                     NO; exact same sqrt(d H V_d) scale
Ramanujan mask divisor opening             PROVED
mask alone closes full shell               NO; s=1 firewall
signed cross-level mu(d) theorem           OPEN successor target
full M2 one-log theorem                    OPEN
binary Goldbach                            OPEN
```

No external theorem was used positively. No target average, Lean/lake, push, reset, clean, or shared synthesis edit was performed.

## 10. Completion validation

Final RESULT SHA-256:

```text
efc76d90d4301907bad10ee35f80566e27b5dfaa0d4f641d985dbb7c45fde74f  RESULT.md
```

Validation record:

```text
RESULT.sha256 written and matched
RESULT.md frozen read-only
owned files: CHECKER.py, RESULT.md, RESULT.sha256, TRACE.md, checker.txt
git status --short -- outputs/G937 : only task-owned untracked directory
git diff --check -- outputs/G937 : PASS
secret_scan outputs/G937/** : 0 findings
```
