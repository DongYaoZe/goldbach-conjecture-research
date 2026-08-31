# G679 RESULT — one-extra-log attack on the near-primitive M2 signed Gauss/root-number cubic covariance

Date: 2026-08-31  
Durable child: `goldbach-g679-260831`  
Logical session: `s_4f23890a7d29eca8aa642883`

## Verdict

\[
\boxed{\textbf{PARTIAL POSITIVE / SHARP LOG-BOUNDARY REDUCTION; NO M2 DELETION}}
\]

G679 attacks the strongest maintained M2 bottleneck after hostile-certified conductor decomposition, rather than the secondary Bettin--Chandee fixed-power deficit.

On the balanced M2 strip
\[
\frac47<\beta<\frac7{12},
\qquad
Q=N^{1/2},
\qquad
H=Q^{2\beta-1},
\qquad
P=Q^\beta,
\qquad
P^2=QH,
\]
the repaired near-primitive character family has primitive conductor
\[
r=Q^{1-o(1)}
\]
and theorem-facing signed cubic moment
\[
\mathfrak G_{\rm near}
\sim
\sum_r\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\]
with the exact small proper quotient and numerator/coprimality descendant ledger retained. The maintained generic estimate is only
\[
\mathfrak G_{\rm near}\ll Q^2H\,L^{O(1)},
\qquad L=\log N,
\]
and any true factor `L^{-delta}` beyond the critical scale would be valuable.

G679 does **not** prove such a factor for the full family. It proves four sharper facts.

1. **Exceptional characters/conductors are not the wall.** Any `Q^{o(1)}` exceptional characters at conductor `~Q` are fixed-power small by a direct deterministic bound.
2. **Prime primitive conductors admit a genuine source-legal sparse-modulus improvement.** Iwaniec's 2022 large sieve with prime moduli, combined with exact short-`h` orthogonality and the two-prime coefficient norm, places one normalized prime-conductor tensor at the precise `N/log N` physical boundary. There is no spare logarithm.
3. **h-Poisson before positivity reaches the same boundary by a different route.** It turns the missing logarithm into an explicit centered `Q`-sized-prime-divisor / Titchmarsh-type incidence for
   \[
   N-jp_1p_2,
   \qquad j\asymp Q/H.
   \]
   Absolute divisor switching gives only `O(1)` possible `Q`-sized prime divisors, exactly one logarithm weaker than the heuristic `1/log Q` density.
4. **Prime-modulus sparsity cannot be promoted to the whole near-primitive family.** Near primitive means a subpower inducing quotient, not a prime conductor. Squarefree composite primitive conductors `r~Q` have positive density and remain at the original critical scale under the audited generic tools.

Therefore the first genuinely missing theorem is now localized more sharply: one needs an `L^{-delta}` gain in the **full signed near-primitive covariance** or in its exact common-frequency centered large-prime-factor form, uniformly through the `m,t,c` descendants. No current audited theorem supplies this.

\[
\boxed{\text{M2 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Hostile-certified starting point

Route194's exact conductor decomposition repairs the earlier all-character shortcut. If a character modulo a squarefree physical modulus is induced from primitive conductor `r`, the induced Gauss factor cancels the lift Möbius sign but retains the complementary CRT character twist. Every fixed polynomial conductor drop is already power-small. Thus only
\[
\boxed{r=Q^{1-o(1)}}
\]
can remain critical.

Route249 and its hostile descendants further show that primitive and polylogarithmically small proper projector quotients are one fixed-power geometry. After the corrected numerator/coprimality descent one must retain the full `(m,t,c)` family; no sign or gcd layer may be silently discarded.

Route328, the full maintained Wave28 frontier, confirms that this near-primitive signed Gauss/root-number cubic covariance is still the strongest M2 bottleneck. The repaired grouped-semiprime Bettin--Chandee attachment is genuine but secondary because it still has a fixed-power deficit, whereas the present character normalization is already fixed-power critical and needs only logarithmic improvement.

All statements below are pointwise in the fixed adversarial even target `N`. No target average is introduced.

**Classification:** hostile-certified project input.

---

## 2. Exceptional characters are fixed-power harmless

Take one primitive character `chi mod r`, `r~Q`. The Gauss/phi factor has size
\[
\frac{|\tau_r(\chi)|}{\phi(r)}=Q^{-1/2+o(1)}.
\]
Using only trivial legal lengths,
\[
|H_\chi|\ll H,
\qquad
|P_{1,\chi}P_{2,\chi}|\ll \frac{P^2}{L^2}L^{O(1)},
\]
so one character contributes at most
\[
Q^{-1/2}H\frac{P^2}{L^2}L^{O(1)}
=
Q^{1/2}H^2L^{-2+O(1)}.
\]
After restoring the single macroscopic Route125 logarithm and the unchanged `H^{-1}` normalization, this is
\[
\ll Q^{1/2}H\,L^{O(1)}.
\]
Since `H<=Q^{1/6+o(1)}` on M2,
\[
Q^{1/2}H\le Q^{2/3+o(1)}\ll Q^2L^{-A}
\]
for every fixed `A` after a fixed-power margin.

Hence even `Q^{o(1)}` exceptional characters/layers are harmless. A Landau--Page/Siegel exceptional character is not the generic M2 obstruction.

This does not control the mass of ordinary primitive characters.

**Classification:** proved deterministic scale lemma.

---

## 3. Prime-conductor sparse-modulus attack

Now restrict to the genuine primitive-conductor slice
\[
r=q\sim Q,\qquad q\text{ prime}.
\]
Then every nonprincipal character is primitive and
\[
\mu(q)=-1
\]
identically. Thus no cancellation on this slice can be attributed to oscillation of the physical Möbius sign.

### 3.1 Exact short-h second moment

Because
\[
H<q,
\]
no two distinct supported `h` values are congruent modulo `q`. For arbitrary complex legal coefficients `a_h`, character orthogonality gives exactly
\[
\sum_{\chi\bmod q}
\left|\sum_h a_h\chi(h)\right|^2
=(q-1)\sum_h|a_h|^2
\]
(up to inherited unit masks, which only remove terms).

Summing prime `q~Q` therefore gives the clean scale
\[
\boxed{
M_H^{\rm prime}
\ll \frac{Q^2H}{\log Q}.
}
\tag{3.1}
\]

The factor `1/log Q` here is literal prime-conductor sparsity, not a conjectural cancellation.

**Classification:** exact orthogonality + classical prime-counting upper bound.

### 3.2 Semiprime polynomial and Iwaniec's prime-moduli large sieve

Group the two prime polynomials:
\[
P_{1,\chi}P_{2,\chi}
=
\sum_{u\asymp U}c_u\chi(u),
\qquad U=P^2=QH.
\]
For separated prime boxes, unique factorization gives bounded ordered representation multiplicity, hence
\[
\boxed{
\sum_u|c_u|^2
\ll \frac{U}{(\log P)^2}
}
\tag{3.2}
\]
for normalized smooth prime weights.

Use Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022). Its Theorem 2 gives a true-order prime-modulus large-sieve bound for coefficients supported away from a prescribed product of small primes. Choose the small-prime product below the theorem's subpower cutoff. Since every `u=p_1p_2` in the M2 box has both prime factors `~P`, the coefficient support is automatically coprime to that product.

The sequence length is
\[
U=Q^{2\beta},
\qquad 2\beta<\frac76<2,
\]
so it lies far inside the theorem's short-length range. The parameter
\[
D=\frac{Q}{\sqrt U}=Q^{1-\beta}
\]
satisfies
\[
\log D\asymp\log Q
\]
uniformly on the M2 strip. Consequently, after the standard Gauss-transform from the additive prime-modulus theorem to primitive characters,
\[
\boxed{
M_U^{\rm prime}
\ll
\frac{Q^2}{\log Q}
\frac{U}{(\log P)^2}.
}
\tag{3.3}
\]
The small quotient/unit exclusions occurring in the exact descendants only remove coefficient support or introduce unit-modulus twists at this stage; they do not create a new fixed power.

Primary source SHA-256:

`86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.

**Classification:** literature theorem + source-legal M2 specialization.

### 3.3 Exact logarithmic ledger after Cauchy

On prime conductors
\[
\frac{|\tau_q(\chi)|}{\phi(q)}\asymp Q^{-1/2}.
\]
Applying Cauchy only after the exact character compression and inserting (3.1)--(3.3) gives, for one normalized separated tensor,
\[
\begin{aligned}
|\mathfrak G_{\rm prime}|
&\ll
Q^{-1/2}
\left(\frac{Q^2H}{\log Q}\right)^{1/2}
\left(
\frac{Q^2U}{(\log Q)(\log P)^2}
\right)^{1/2}\\
&=
\boxed{
\frac{Q^2H}{(\log Q)(\log P)}
}.
\end{aligned}
\tag{3.4}
\]
Here `U=QH` was used exactly.

Thus this attack produces **two** negative logarithms in the clean character tensor:

- one `1/log Q` from sparse prime conductors, after the two square roots combine;
- one `1/log P` from the two-prime coefficient norm after square root.

But the physical Route125 coefficient on the macroscopic M2 support carries the positive factor
\[
\frac{\log b\,\log f}{\log(mf)}\asymp L.
\tag{3.5}
\]
Since both `log Q` and `log P` are constant multiples of `L`, restoring (3.5) changes (3.4) only to
\[
\boxed{
|\mathfrak G_{\rm prime}^{\rm physical}|
\ll
\frac{Q^2H}{L}
}
\tag{3.6}
\]
for the clean separated core. Restoring the original `H^{-1}` gives
\[
\boxed{
\mathcal B_{\rm prime}
\ll \frac{N}{L}.
}
\tag{3.7}
\]
This is exactly the required boundary, not `o(N/L)`.

Moreover the complete `(m,t,c)` and tensor/localizer restoration has its own fixed logarithmic budget. Therefore (3.7) is a **boundary benchmark**, not a whole-packet deletion theorem.

This is the sharpest positive G679 component estimate.

### 3.4 Endpoint crop guardrail

Iwaniec's Theorem 4 gives an endpoint `X=Q^2` prime-modulus estimate with the coefficient crop
\[
1-\frac{\log n}{\log X}.
\]
That crop is essential in the printed theorem. On a physical near-top product `n\asymp X` it can be of reciprocal-log size, so removing it can cost one logarithm.

G679 therefore does **not** apply the endpoint theorem as though the crop were absent. The semiprime sequence above has the much shorter length `U<<Q^2` and is handled by Theorem 2 instead.

This prevents a fake extra-log closure.

**Classification:** primary-source hypothesis guardrail.

---

## 4. h-Poisson before positivity gives the same boundary

The hostile-certified Route243/249 common-frequency geometry gives, after the exact coprimality descent and material-frequency Poisson transform, the common top frequency
\[
\boxed{j\asymp J:=Q/H}
\]
and
\[
\boxed{JP^2=Q^2=N.}
\tag{4.1}
\]
On the primitive main layer the incidence is
\[
\boxed{d\mid N-jp_1p_2.}
\tag{4.2}
\]
The complete corrected packet retains the `m,t,c` descendant factors; G679 does not erase them.

Restrict the reduced divisor/conductor to a prime
\[
d=q\sim Q.
\]
For fixed `(j,p_1,p_2)`, the integer
\[
M=N-jp_1p_2
\]
has size `O(Q^2)`. Unless it is the already-audited lower-dimensional exact resonance, it has only `O(1)` prime divisors in a fixed dyadic interval `q~Q`. Hence absolute counting gives
\[
\begin{aligned}
\#\{j,p_1,p_2,q:\ q\mid N-jp_1p_2\}
&\ll
J\left(\frac{P}{\log P}\right)^2\\
&=
\boxed{
\frac{Q^2}{(\log P)^2}
}.
\end{aligned}
\tag{4.3}
\]
The h-Poisson amplitude restores a factor `H`, so the pre-physical-log scale is
\[
\boxed{
\frac{Q^2H}{(\log P)^2}.
}
\tag{4.4}
\]
Restoring the single positive Route125 logarithm and the original `H^{-1}` again lands at
\[
\boxed{N/L}
\]
up to the inherited fixed logarithmic ledger.

Thus the prime-conductor character calculation and the h-Poisson incidence calculation are two forms of the same logarithmic wall.

**Classification:** exact structural reduction + proved absolute incidence bound.

---

## 5. The missing logarithm becomes a centered large-prime-factor theorem

Define schematically
\[
\omega_Q(m)=\sum_{q\sim Q}^{q\,\mathrm{prime}}1_{q\mid m}.
\]
On the nonresonant support, (4.3) uses only
\[
\omega_Q(N-jp_1p_2)=O(1).
\]
For a random integer of size `~Q^2`, the expected density of a divisor prime in the interval `q~Q` is instead of order
\[
\sum_{q\sim Q}\frac1q\asymp\frac1{\log Q}.
\]
This heuristic is exactly the missing logarithm.

A sufficient **new** prime-conductor theorem would therefore be any fixed `delta>0` estimate of the form
\[
\boxed{
\sum_{j\asymp J}
\sum_{p_1,p_2\asymp P}
A_{j,p_1,p_2}
\Big(
\omega_Q(N-jp_1p_2)-\text{exact principal baseline}
\Big)
\ll
J\left(\frac{P}{\log P}\right)^2L^{-\delta},
}
\tag{5.1}
\]
with the actual signed/localized coefficients and the exact inherited unit/gcd masks.

The principal baseline must be the one produced by exact character detection; it may not be invented after positivity. Likewise the exterior signed conductor/root-number structure must be retained in the full composite-conductor form.

Current project-audited large-prime-factor, Titchmarsh, BDH and triple-convolution results do not state (5.1) in this fixed-target M2 range with both physical prime variables, the `j` interval, and the exact descendants. G679 does not promote a literature theorem here.

**Classification:** candidate theorem target / OPEN.

---

## 6. Why prime-modulus sparsity does not solve the full near-primitive family

The key hostile point is:

\[
\boxed{
\text{near-primitive conductor }r\sim Q
\ \not\Rightarrow\ r\text{ prime}.
}
\]
The full Route194 family contains squarefree composite primitive conductors of positive density. Hence:

1. the set of all relevant `r~Q` is not `Q/log Q`-sparse;
2. the generic multiplicative large-sieve conductor term remains `Q^2` on the composite family;
3. splitting by number of prime factors cannot discard the typical squarefree conductors;
4. exact CRT factorization retains the complementary character weight on the same physical variables, as already certified in the conductor ancestry;
5. a theorem for prime conductors alone cannot be summed with a trivial composite-conductor estimate and yield an `L^{-delta}` gain for the whole near-primitive packet.

Therefore the prime-conductor result (3.4) is a real positive subfamily estimate and a sharp benchmark, but it is not a whole-M2 theorem.

**Classification:** proved structural limitation of the sparse-modulus route.

---

## 7. Same-character interpretation

G518's exact prime-modulus centered variance shows why separate positive moments remain dangerous. On prime moduli,
\[
E_q(c)
=
\frac1{q-1}
\sum_{\chi\ne\chi_0}
|H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2.
\]
Fully separating the three factors by Hölder is fixed-power saturated. G679 adds the logarithmic refinement:

- sparse prime conductors can contribute one true prime-family logarithm;
- the semiprime coefficient contributes one prime-density logarithm after the square root;
- the physical M2 weight consumes one logarithm;
- no further negative logarithm is obtained from the separated architecture.

Thus the remaining theorem must be genuinely **mixed on the same character / same common frequency**, not merely a stronger stand-alone estimate for one factor.

This agrees with the h-Poisson centered large-prime-factor target (5.1).

---

## 8. Weakest full successor theorem after G679

A sufficient theorem is still the direct signed one, but its required strength is only logarithmic.

For some fixed `delta>0`, uniformly on compact M2 beta strips, fixed adversarial even `N`, near-primitive conductors `r=Q^(1-o(1))`, all legal separated localizers, and the exact small quotient / numerator descent / coprimality descendants,
\[
\boxed{
\mathfrak G_{\rm near}
\ll
Q^2H\,L^{-\delta}.
}
\tag{8.1}
\]
The precise `delta` needed for a whole physical deletion must exceed the fixed inherited logarithmic restoration budget; an arbitrary-log version is cleaner and stronger:
\[
\boxed{
\mathfrak G_{\rm near}
\ll_A Q^2H L^{-A}
\quad\text{for every fixed }A.
}
\tag{8.2}
\]
Any fixed positive power of `N` is much stronger than necessary.

An equivalent arithmetic successor is a coefficient-uniform centered large-prime-factor/common-frequency theorem strengthening (5.1) and simultaneously covering the squarefree composite near-primitive conductors with the exact CRT weights.

No such theorem is proved here.

---

## 9. Provenance

Project/source hashes used directly:

```text
0E599C5E228840D5EC754EB1AB8F0ED7D3A7C771F89A1BD8EF5E518B6DAE5234  tasks/G679.md
E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58  Route194
11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099  Route249
5391DBD1CF5BF5180C34B6327FA654642DFE9C2F4AA3A0C1693F870630D14BD4  Route328
86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B  Iwaniec 2022 primary PDF
```

Supporting hostile/certified results inspected: G446, G448, G462, G463, G492, G518, G551/G559, G566/G571, G648, G664.

No withdrawn/corrected theorem is used positively. No target average is used. No physical Möbius/root-number sign is reused after a positive norm erases it.

---

## 10. Claim classification

| Claim | G679 status |
|---|---|
| strongest maintained M2 wall is near-primitive signed Gauss/root-number covariance | **hostile-certified maintained input** |
| polynomial conductor drops are power-small | **hostile-certified input** |
| `Q^o(1)` exceptional characters can be removed | **proved deterministic fixed-power bound** |
| prime-conductor h second moment has `Q^2H/log Q` scale | **proved exact orthogonality + prime count** |
| Iwaniec 2022 prime-moduli large sieve attaches to grouped semiprime coefficient | **PASS / source-legal** |
| prime-conductor normalized cubic core gains `1/[(log Q)(log P)]` | **proved ledger** |
| physical Route125 logarithm leaves prime slice at `N/log N` boundary | **proved ledger for normalized separated core** |
| Iwaniec endpoint crop may be silently removed | **NO** |
| h-Poisson common frequency `j~Q/H` | **hostile-certified structural input** |
| prime-divisor absolute incidence gives same `N/log N` boundary | **proved bound** |
| expected `1/log Q` large-prime-factor density is already a theorem here | **NO / heuristic only** |
| current Titchmarsh/BDH/triple-convolution theorem proves the needed centered incidence | **NO verified attachment** |
| prime-modulus sparse large sieve controls all near-primitive conductors | **NO** |
| squarefree composite near-primitive conductors are automatically sparse | **NO** |
| full `L^-delta` signed covariance theorem | **OPEN** |
| whole M2 deletion | **NO** |
| binary Goldbach | **OPEN** |

## Bottom line

G679 does not find the missing logarithm, but it identifies exactly where it must come from.

The prime-conductor slice is not merely fixed-power critical: after a source-legal prime-moduli large sieve and exact prime-density bookkeeping, it lands at the **literal `N/log N` boundary**. The h-Poisson coordinate reproduces that same boundary and reveals the missing step as a centered large-prime-factor statement for
\[
N-jp_1p_2,
\qquad j\asymp Q/H.
\]
Absolute divisor switching sees only `O(1)` possible large prime divisors, while a genuinely distributional theorem would need to recover an extra negative power of `log N` from their average incidence.

That is still insufficient by itself for the whole problem because the near-primitive conductor family also contains a positive-density squarefree composite sector. The full successor theorem must therefore remain joint across conductor/CRT structure, same-character prime polynomials, material frequency, fixed target, and the exact small quotient / `t,c` descendants.

\[
\boxed{\textbf{No M2 deletion is proved. Goldbach remains OPEN.}}
\]
