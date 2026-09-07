# G1015 RESULT — strict-blind high-shell duplicate retry

Date: 2026-09-01
Durable child: `goldbach-g1015-260901`
Logical session: `s_8aa087b9371b5f2648b4d688`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND PROCEDURE PASSED, BUT THE BLIND MATHEMATICAL DUPLICATE DID NOT DISCOVER THE INTENDED TRANSFORM.}}
\]

After the blind result was frozen and hashed, a direct descendant comparison exposed the missing nonseparable coordinate. A fresh algebraic audit then confirmed:

\[
\boxed{\textbf{FAVORABLE-COPRIME PRIMITIVE RELATIVE TRACE + FIXED-POWER HIGH-DIVISOR-SHELL DELETION IS CORRECT.}}
\]

However that positive theorem is **post-freeze verification, not an independent blind rediscovery in this run**. Therefore G1015 should not be counted as a new independent positive duplicate certificate for the G842/G955 theorem.

The blind attempt did prove a separate exact guardrail: a *separable multiplicative-character primitive shell* of either reciprocal phase is near-isometric on mean-zero coefficient directions and does not by itself create a new operator-norm power. That statement is correct, but it addresses the wrong high-shell mechanism. The intended theorem avoids the tensor/character-shell obstruction by coherently combining the complete dual Poisson frequency before any positive norm.

The confirmed favorable high-divisor shells gain a fixed power, but the small divisor/small rational four-structure core remains open. Non-favorable circle sectors also remain open. Whole M1 remains open. Binary Goldbach remains open.

---

## 1. Strict-blind provenance

Before the blind freeze, G1015 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G1015.md`;
- allowed pre-G842 `outputs/G736/RESULT.md`;
- allowed pre-G842 `outputs/G787/RESULT.md`;
- allowed pre-G842 `outputs/G710/RESULT.md`;
- their corresponding allowed task packets.

No broad repository grep/search was run. G842, G891, G892, G955, Route415, Route424, Route425, and derivatives were not read before the freeze.

The blind conclusion was written to `BLIND_FREEZE.md`, made read-only, and hashed as

```text
ea431894901c740dc08879a8fba992efdbe60715baeb991b78ef9c377a66252b  BLIND_FREEZE.md
```

Only after that event were G842/G891/G892/G955 opened for comparison.

Thus the **procedural blind fence passed**.

---

## 2. What the blind attempt actually proved

Let `p` be an odd prime and let `A,x` be units modulo `p`. Put

\[
f_{A,p}(x)=e_p(A\bar x).
\]

For a multiplicative character `chi mod p`, write

\[
\tau_p(\chi)=\sum_{y\in(\mathbf Z/p\mathbf Z)^\times}\chi(y)e_p(y).
\]

Finite multiplicative Fourier inversion gives exactly

\[
\boxed{
f_{A,p}(x)
=\frac1{p-1}\sum_{\chi\bmod p}
\tau_p(\chi)\overline{\chi(A)}\chi(x).
}
\tag{2.1}
\]

The principal coefficient is `-1`; every nonprincipal character modulo a prime is primitive and has Gauss magnitude `sqrt(p)`. Hence the full primitive/nonprincipal shell is

\[
\boxed{
H_{A,p}(x)
:=\frac1{p-1}\sum_{\chi\ne\chi_0}
\tau_p(\chi)\overline{\chi(A)}\chi(x)
=f_{A,p}(x)+\frac1{p-1}.
}
\tag{2.2}
\]

Therefore this primitive character shell is not pointwise power-small.

For units `u,v`, its normalized relative character trace is

\[
R_p(u,v)
:=\frac1{p-2}\sum_{\chi\ne\chi_0}\chi(u)\overline{\chi(v)}
=\begin{cases}
1,&u\equiv v\pmod p,\\
-1/(p-2),&u\not\equiv v\pmod p.
\end{cases}
\tag{2.3}
\]

So the off-diagonal trace really has `p^{-1+o(1)}` suppression. But the Gauss-weighted Gram kernel produced by (2.1) is

\[
G_p(u,v)
=\frac{p}{(p-1)^2}
\sum_{\chi\ne\chi_0}\chi(u)\overline{\chi(v)}.
\tag{2.4}
\]

For coefficients `a_u` supported on distinct unit residues,

\[
\boxed{
\sum_{u,v}a_u\overline{a_v}G_p(u,v)
=\frac{p}{(p-1)^2}
\left((p-1)\sum_u|a_u|^2-\left|\sum_u a_u\right|^2\right).
}
\tag{2.5}
\]

In particular, if `sum a_u=0`,

\[
\boxed{
\sum_{u,v}a_u\overline{a_v}G_p(u,v)
=\frac{p}{p-1}\sum_u|a_u|^2.
}
\tag{2.6}
\]

Thus this high primitive **character** shell is a near-isometry on mean-zero directions. For two coprime prime moduli the corresponding character spaces tensor-factorize.

This proves a valid no-free-lunch statement: a proof that expands the two G736 reciprocal phases into separate multiplicative character shells and then obtains its gain only through an ordinary positive `L2`/tensor step does not automatically create the missing fixed `K` power. This is consistent with the G736/G787 separable criticality guardrail.

But it is **not** the primitive high-shell theorem requested by G1015.

**Classification:** proved exact guardrail for a separable character-shell architecture.

---

## 3. The missing nonseparable observation found only after freeze

Return to the allowed G736 favorable-coprime dual packet. Put

\[
C=c_1c_2,
\]

and

\[
\nu=h_1q_1c_2-h_2q_2c_1+mC,
\tag{3.1}
\]

where the circle numerators `h_i mod c_i` are primitive and

\[
(q_1c_2,c_1)=(q_2c_1,c_2)=1.
\tag{3.2}
\]

The key point missed in the blind attempt is that (3.2) immediately implies

\[
(c_1,c_2)=1.
\tag{3.3}
\]

Reducing (3.1) modulo `c_1`,

\[
\nu\equiv h_1q_1c_2\pmod{c_1},
\]

and every factor on the right is a unit. Therefore `(nu,c_1)=1`. Similarly `(nu,c_2)=1`. Hence

\[
\boxed{(\nu,C)=1.}
\tag{3.4}
\]

Consequently `nu=0` is impossible on this favorable sector when `C>1`.

This corrects the favorable-sector zero-mode warning inherited from G787 and repeated in the blind freeze. The true identity obstruction is geometric after coherent primitive-frequency inversion, not a `nu=0` dual frequency.

**Classification:** proved exact post-freeze audit.

---

## 4. Exact CRT collapse of the two reciprocal phases

G736's favorable reciprocal kernel is

\[
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right),
\qquad X_i=a_0b_i-N_0.
\tag{4.1}
\]

Define `rho mod C` by

\[
\boxed{
\rho\equiv X_1\overline{q_1}\pmod{c_1},
\qquad
\rho\equiv X_2\overline{q_2}\pmod{c_2}.
}
\tag{4.2}
\]

Because `(c_1,c_2)=1`, CRT gives a unique class `rho mod C`. The standard decomposition of an additive character modulo a coprime product then gives

\[
\boxed{
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right)
=e_C(\nu\rho).
}
\tag{4.3}
\]

Thus the favorable packet is not intrinsically a tensor of two independent reciprocal phases. It is one additive character on a single relative quotient coordinate.

Moreover, for every integer `nu` with `(nu,C)=1`, the congruences

\[
h_1\equiv\nu\overline{q_1c_2}\pmod{c_1},
\qquad
h_2\equiv-\nu\overline{q_2c_1}\pmod{c_2}
\tag{4.4}
\]

determine unique primitive numerator classes, and then (3.1) determines a unique integer `m`. Hence

\[
\boxed{
(h_1\bmod c_1)^*,(h_2\bmod c_2)^*,m\in\mathbf Z
\longleftrightarrow
\nu\in\mathbf Z,\ (\nu,C)=1
}
\tag{4.5}
\]

bijectively.

**Classification:** proved exact post-freeze audit.

---

## 5. Primitive relative trace

Absorb the fixed smooth common-quotient localizer and the two delta kernels into the same normalized `R`-scale weight used in the G736 Poisson step. The complete favorable numerator packet becomes

\[
\boxed{
\mathcal T_C(\rho)
=R\sum_{\substack{\nu\in\mathbf Z\\(\nu,C)=1}}
\widehat W\!\left(\frac{R\nu}{C}\right)e_C(\nu\rho).
}
\tag{5.1}
\]

The four physical arithmetic structures remain outside this trace linearly:

\[
\boxed{
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}.
}
\tag{5.2}
\]

No positive norm has been taken.

Open the primitive condition by elementary Möbius inversion,

\[
1_{(\nu,C)=1}=\sum_{d\mid(\nu,C)}\mu(d),
\tag{5.3}
\]

and apply ordinary one-dimensional Poisson summation. One obtains the exact geometric divisor-shell trace

\[
\boxed{
\mathcal T_C(\rho)
=\sum_{d\mid C}\mu(d)\frac{C}{d}
\sum_{\substack{r\in\mathbf Z\\r\equiv\rho\ (\mathrm{mod}\ C/d)}}
W\!\left(\frac rR\right).
}
\tag{5.4}
\]

Equivalently,

\[
\boxed{
\mathcal T_C(\rho)
=C\sum_{d\mid C}\frac{\mu(d)}d
\sum_{k\in\mathbf Z}
W\!\left(\frac{\rho-kC/d}{R}\right),
}
\tag{5.5}
\]

up to the harmless sign convention for the integer translate.

This is the intended nonseparable primitive relative trace. It uses the primitive **dual frequency** `nu`, not separate primitive multiplicative characters of the two reciprocal phases.

**Classification:** proved exact post-freeze audit.

---

## 6. Fixed-power high-divisor-shell deletion

Let

\[
\mathcal T_C^{>D}(\rho)
\]

denote the part of (5.4) with `d>D`. On one compact fixed-complexity physical `R`-cell, for a fixed shell `d`, put

\[
M=C/d.
\]

One residue class modulo `M` intersects an `R`-scale compact support in at most

\[
O\!\left(1+\frac RM\right)
=O\!\left(1+\frac{Rd}{C}\right)
\]

material integers. Therefore the shell size is

\[
O\!\left(\frac Cd+R\right).
\tag{6.1}
\]

Summing only over divisors of `C` costs `tau(C)=N^{o(1)}`. Hence

\[
\boxed{
|\mathcal T_C^{>D}(\rho)|
\ll N^{o(1)}\left(\frac CD+R\right).
}
\tag{6.2}
\]

On the strict M1 favorable scales,

\[
c_1,c_2\asymp Q=N^{1/2+o(1)},
\qquad C\asymp Q^2,
\qquad R\asymp QK^{o(1)}.
\tag{6.3}
\]

Choose

\[
D=K^\eta
\]

for a fixed sufficiently small `eta>0`. Since `R/C=Q^{-1}K^{o(1)}`, (6.2) gives

\[
\boxed{
|\mathcal T_C^{>K^\eta}(\rho)|
\ll C K^{-\eta+o(1)}.
}
\tag{6.4}
\]

The gain is pointwise in the complete outer physical state. Therefore it is obtained **before** taking absolute values of (5.2). Only afterward may the inherited positive M1 envelope be used. Relative to the G736 critical normalization this gives the component bound

\[
\boxed{
\mathfrak F_{\mathrm{high\ shell}}
\ll A R K^{2-\eta+o(1)}.
}
\tag{6.5}
\]

Thus the favorable-coprime high divisor shells are genuinely deleted with a fixed `K` power without reusing either physical Möbius sign or either centered-semiprime structure after positivity.

**Classification:** confirmed fixed-power component theorem, but post-freeze rather than blind-independent evidence in G1015.

---

## 7. Why the blind near-isometry lemma does not contradict the positive theorem

The two mechanisms are different.

The blind calculation first expands **each reciprocal phase separately** in multiplicative characters and then studies a primitive character-shell Gram operator. That route tensorizes the two circle factors and is near-isometric on mean-zero directions. It belongs to the separable/vector `L2` architecture already guarded by G736/G787.

The positive theorem does not do that. It instead:

1. keeps `(h_1,h_2,m)` coupled;
2. identifies the single primitive dual integer `nu`;
3. combines the two reciprocal phases by CRT into one `e_C(nu rho)`;
4. sums the complete primitive frequency coherently;
5. only then applies Möbius inversion and one Poisson transform.

The `K^{-eta}` comes from the geometric `C/d` shell coefficient and support density, not from contraction of an ambient primitive-character Hilbert space.

Therefore the blind no-gain lemma remains valid as an architecture guardrail, but it does not refute (6.5).

---

## 8. Remaining obstruction

The high-shell bound stops at

\[
d\le K^\eta.
\tag{8.1}
\]

The `d=1` part of (5.4) is

\[
C\sum_{r\equiv\rho\ (\mathrm{mod}\ C)}W(r/R),
\tag{8.2}
\]

which can retain the full trace scale on an individual physical residue class because `R\ll C`.

The complete primitive trace has ambient mean zero in the full relative coordinate,

\[
\sum_{\rho\bmod C}\mathcal T_C(\rho)=0,
\tag{8.3}
\]

but the physical M1 measure on `rho` is not uniform; it is weighted by (5.2), the exact affine/common-one-count geometry, and the surviving signs/localizers. Uniform mean zero therefore does not give the required physical discrepancy theorem.

Post-freeze G891/G892 further compress this low shell into small reduced-rational/affine four-structure cores, but no fixed `K` power is known for the complete survivor.

A sufficient successor is a fixed-target theorem which retains

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
\]

linearly and proves some

\[
\ll A R K^{2-\delta}N^{o(1)},
\qquad \delta>0,
\]

for the coherent low-divisor/small-rational relative-trace core before any positive norm destroys the four-way covariance. Non-favorable circle sectors must also be restored with compatible power saving.

**Classification:** OPEN.

---

## 9. Diagnostics

### 9.1 Blind character-shell checker

`CHECKER.py` reports

```text
ALL G1015 EXACT DIAGNOSTIC CHECKS PASSED
multiplicative_expansion_checks 876
primitive_relative_trace_checks 876
mean_zero_energy_checks 6
tensor_factorization_checks 81
```

It verifies (2.1)--(2.6) and the two-prime tensor factorization on finite examples.

### 9.2 Post-freeze primitive-frequency checker

`CHECKER_RELATIVE_TRACE.py` reports

```text
ALL G1015 RELATIVE-TRACE CHECKS PASSED
primitive_frequency_checks 2000
crt_phase_checks 2000
primitive_bijection_checks 2000
gaussian_poisson_shell_checks 126
max_gaussian_error 1.425e-14
```

It verifies finite instances of (3.4), (4.3)--(4.5), and the Möbius-Poisson divisor-shell identity (5.4). These are diagnostics only; the exact proofs are displayed above.

---

## 10. Claim ledger

| Claim | G1015 status |
|---|---|
| strict-blind repository fence before freeze | **PASS** |
| broad search before freeze | **NO** |
| blind multiplicative-character primitive shell is pointwise power-small | **NO; exact refutation** |
| blind primitive-character Gram contracts centered directions by a fixed power | **NO; near-isometry (2.6)** |
| blind attempt independently found the intended nonseparable transform | **NO** |
| favorable conditions imply `(c1,c2)=1` | **POST-FREEZE AUDIT: PROVED** |
| favorable dual integer satisfies `(nu,C)=1` | **POST-FREEZE AUDIT: PROVED** |
| `nu=0` survives on favorable-coprime sector | **NO; corrected** |
| two reciprocal phases collapse to one `e_C(nu rho)` | **POST-FREEZE AUDIT: PROVED** |
| primitive `(h1,h2,m)` ↔ primitive integer `nu` | **POST-FREEZE AUDIT: PROVED** |
| exact divisor-shell relative trace | **POST-FREEZE AUDIT: PROVED** |
| high divisor shells `d>K^eta` gain fixed power | **POST-FREEZE AUDIT: CONFIRMED** |
| G1015 is a new strict-blind positive duplicate certification of that theorem | **NO** |
| low divisor/small-rational four-structure core | **OPEN** |
| non-favorable circle sectors | **OPEN** |
| whole M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 11. Provenance

Pre-freeze project files actually read:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
9882fd3395a197f39db3cca805ff99baa06dd61b55b297442d5d898f4d06df74  tasks/G1015.md
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md
96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b  outputs/G787/RESULT.md
9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b  outputs/G710/RESULT.md
```

Blind freeze:

```text
ea431894901c740dc08879a8fba992efdbe60715baeb991b78ef9c377a66252b  outputs/G1015/BLIND_FREEZE.md
```

Post-freeze comparison only:

```text
549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8  outputs/G842/RESULT.md
7aa3d0de659809fb68bfa866ea9ca15220f625d58966542ae98cc8a831ad87f6  outputs/G891/RESULT.md
6357629e4b98a917a4347f5a6a2c8042f08e64e23b5b107e5f199cc6c9b7d3af  outputs/G892/RESULT.md
bce5882c0baeb32a4ed3afd880d70efa52006bcf544c1e9bd48aad5fb0a32edd  outputs/G955/RESULT.md
```

No new external theorem is used positively. The new derivations use only finite character orthogonality, CRT, Möbius inversion, divisor counting, and ordinary Poisson summation, each written explicitly.

No target averaging. No Lean/lake. No push. All writes are under `outputs/G1015`.

---

## Final conclusion

G1015 successfully fixes the **procedural** problem that invalidated an earlier blind retry: the forbidden descendants were not seen until after an immutable blind freeze. But the blind mathematical attempt itself pursued a different primitive-character high-shell architecture and therefore did not independently rediscover the requested theorem.

After the freeze, the intended mechanism was exposed and then checked directly. On the favorable-coprime G736 sector, primitive circle numerators force the common dual Poisson integer `nu` to be primitive modulo `C=c1c2`. The two reciprocal phases are CRT components of a single additive character. Coherent primitive-frequency inversion gives an exact divisor-shell relative trace, and every shell `d>K^eta` is pointwise smaller by `K^{-eta+o(1)}` before any physical Möbius or centered-semiprime sign is spent.

So the **high-divisor-shell component theorem is mathematically sound**, but G1015 is not an independent blind positive duplicate of it. The low shell and the non-favorable restoration remain the true M1 obstacles.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
