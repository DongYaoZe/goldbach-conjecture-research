# G610 RESULT — hostile duplicate of the H4 exceptional Fourier/pole channel

Date: 2026-08-31  
Durable child: `goldbach-g610-260831`

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

The central G596/Route273 exceptional-pole mechanism **survives** independent reconstruction:

- the twisted primitive projector has the exceptional Dirichlet-series pole claimed by G596;
- the odd-prime same-character Fourier factors are correct;
- slope/conductor collisions give exact zero faces;
- partially misaligned odd conductor primes contribute exactly `1/(p-1)` attenuation;
- on a fully coherent affine face the reflected exceptional character becomes the same character of the outer variable, and the physical `mu(n)` sign becomes `mu(n)chi(n)`, whose Dirichlet series has the **same exceptional pole**.

However, G596/Route273 identifies the maximally coherent branch too narrowly as

\[
q_0\mid c.
\]

For an even primitive quadratic conductor this is not necessary. Writing

\[
q_0=2^\nu q_{\rm odd},\qquad \nu\in\{0,2,3\},
\]

the exact sharp condition is

\[
\boxed{
\frac{q_0}{(q_0,2)}\mid c.
}
\tag{610.1}
\]

Equivalently:

- if `nu=0`, `q0|c` as before;
- if `nu=2` (conductor 4 times an odd squarefree part), only `2 q_odd|c` is needed;
- if `nu=3` (conductor 8 times an odd squarefree part), only `4 q_odd|c` is needed.

On these extra 2-adic collar faces the same-character coefficient still has absolute value one and, more strongly,

\[
\boxed{
\chi(c-an)=\varepsilon_\chi(a,c)\chi(n)
\quad\text{for every integer }n,
\qquad |\varepsilon_\chi(a,c)|=1.
}
\tag{610.2}
\]

Thus the true coherent exceptional hard core is **larger** than Route273 records. In G596's residual notation

\[
r_g=\frac{q_0}{(q_0,c)},
\]

the coherent branch is

\[
\boxed{r_g\in\{1,2\},}
\tag{610.3}
\]

with `r_g=2` possible only for even `q0`; it is not restricted to `r_g=1`.

No whole-H4 estimate follows. The aligned exceptional double-pole outer sum remains open, and the generic nonexceptional fixed-target H4 survivor also remains open. **Goldbach remains OPEN.**

---

## 1. Certified starting coordinate

Route261 gives the exact all-material primitive collapse. Put

\[
q=Bu=ga,\qquad C=gc,\qquad C-qn=gM,
\qquad (a,c)=1.
\]

Then on the nonzero squarefree support

\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
}
\tag{610.4}
\]

where

\[
\mathcal P_1^{(\tau)}(M)
=\sum_{uv=M}\mu(v)\log u\,(u/v)^{i\tau}.
\tag{610.5}
\]

The H4 reflection is

\[
M=c-an,
\]

and the physical outer variable retains its original coefficient `mu(n)`. No averaging over the fixed adversarial target `C` or `N` is introduced in G610.

---

## 2. Exact exceptional pole of the twisted primitive projector

For `Re(s)>1`, direct separation of the two factors in (610.5) gives

\[
\sum_{M\ge1}\frac{\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
\]

For a primitive Dirichlet character `chi`, coefficientwise twisting gives the exact identity

\[
\boxed{
F_{\chi,\tau}(s)
:=\sum_{M\ge1}\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
}
\tag{610.6}
\]

Indeed,

\[
\sum_u \chi(u)\log u\,u^{-(s-i\tau)}=-L'(s-i\tau,\chi),
\]

and

\[
\sum_v\mu(v)\chi(v)v^{-(s+i\tau)}=L(s+i\tau,\chi)^{-1}.
\]

Let `chi` now be the possible primitive real quadratic Landau--Page character, of conductor `q0`, with simple real zero

\[
L(\beta_0,\chi)=0.
\]

Then the denominator of (610.6) vanishes at

\[
s_0=\beta_0-i\tau,
\]

and the exact residue is

\[
\boxed{
\mathfrak c_\chi(\tau)
=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
}
\tag{610.7}
\]

At the central material frequency,

\[
\boxed{\mathfrak c_\chi(0)=-1.}
\tag{610.8}
\]

Since the exceptional zero is simple, `L'(beta0,chi) != 0`; continuity shows that the numerator in (610.7) remains nonzero for all sufficiently small `|tau|`. Therefore this exceptional pole survives on a genuine neighborhood of `tau=0`; puncturing the single central frequency does not eliminate it.

With a smooth Mellin localizer `V(M/X)`, contour shifting produces the corresponding pole contribution

\[
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}
X^{\beta_0-i\tau}\widetilde V(\beta_0-i\tau),
\tag{610.9}
\]

subject to the standard contour hypotheses. This is an exact pole component, not a complete asymptotic for the entire H4 packet.

This part of G596/Route273 is **PASS**.

---

## 3. Same-character multiplicative Fourier coefficient

A primitive real nonprincipal Dirichlet character is quadratic. Write its conductor as

\[
q_0=2^\nu d,
\qquad \nu\in\{0,2,3\},
\]

with `d` odd squarefree. On the reduced residue group modulo `q0`, define

\[
\boxed{
\kappa(a,c;q_0)
:=\frac1{\varphi(q_0)}
\sum_{x\bmod q_0}\chi(x)\chi(c-ax).
}
\tag{610.10}
\]

Because `chi(x)=0` on nonunits, this equals the normalized unit-group coefficient. It is exactly the coefficient of the same exceptional character `chi(n)` in the multiplicative Fourier expansion of

\[
n\longmapsto \chi(c-an).
\]

CRT factors (610.10) into the local quadratic-character coefficients below.

---

## 4. Odd-prime local factors: exact PASS

For an odd prime `p|d`, let `chi_p` be the Legendre character modulo `p`. Since `(a,c)=1`, direct summation gives

\[
\boxed{
\kappa_p(a,c)=
\begin{cases}
0,&p\mid a,\\[2mm]
\chi_p(-a),&p\mid c,\\[2mm]
-\chi_p(-a)/(p-1),&p\nmid ac.
\end{cases}}
\tag{610.11}
\]

The three cases have distinct structural meanings.

### 4.1 Slope collision

If `p|a`, then `p\nmid c` and

\[
\chi_p(c-ax)=\chi_p(c)
\]

is constant, while `sum_x chi_p(x)=0`. Hence

\[
\kappa_p=0.
\]

This is an exact deletion of the **same full-conductor exceptional mode**, not merely a norm saving.

### 4.2 Target alignment

If `p|c`, then `p\nmid a` and

\[
\chi_p(c-ax)=\chi_p(-a)\chi_p(x),
\]

so the normalized coefficient is exactly `chi_p(-a)`, of magnitude one.

### 4.3 Ordinary misalignment

If `p\nmid ac`, scaling the classical quadratic Jacobi sum yields

\[
\sum_x\chi_p(x)\chi_p(c-ax)=-\chi_p(-a),
\]

and hence the normalized factor has magnitude exactly `1/(p-1)`.

Thus the odd-prime formulas (596.6) of G596 are fully confirmed.

---

## 5. The 2-adic local factors: the decisive repair

G596 explicitly observed that a partially aligned 2-adic factor can have magnitude one, but Route273 nevertheless recorded the coherent branch as `q0|c`. Exact evaluation shows the sharper condition.

### 5.1 Primitive conductor 4

Let `chi_{-4}` be the primitive quadratic character modulo `4`. For `(a,c)` primitive modulo `2`,

\[
\boxed{
\kappa_4(a,c)=0
\quad\text{unless }a\text{ is odd and }2\mid c.
}
\tag{610.12}
\]

If `a` is odd and `c` even, then

\[
\boxed{
\kappa_4(a,c)
=\chi_{-4}(-a)(-1)^{c/2},
\qquad |\kappa_4|=1.
}
\tag{610.13}
\]

In particular `4|c` is not required.

A literal counterexample to the stronger G596 alignment condition is

\[
q_0=4,\qquad a=1,\qquad c=2.
\]

Here `4\nmid2`, but

\[
\kappa_4(1,2)=1
\]

and

\[
\chi_{-4}(2-n)=\chi_{-4}(n)
\]

for every integer `n`.

### 5.2 Primitive conductor 8

For either primitive quadratic character modulo `8`, `chi_8` or `chi_{-8}`,

\[
\boxed{
\kappa_8(a,c)=0
\quad\text{unless }a\text{ is odd and }4\mid c.
}
\tag{610.14}
\]

On the nonzero face,

\[
\boxed{
\kappa_8(a,c)
=\chi(-a)(-1)^{c/4},
\qquad |\kappa_8|=1.
}
\tag{610.15}
\]

Again `8|c` is not required. For example,

\[
q_0=8,\qquad a=1,\qquad c=4
\]

has a unit-magnitude same-character coefficient for both primitive quadratic characters modulo `8`, and the affine reflection is an exact character eigenmap.

### 5.3 Sharp unified 2-adic condition

The primitive quadratic conductor's 2-part is `1`, `4`, or `8`. Combining (610.12)--(610.15) with the odd factors gives the sharp full-coherence condition

\[
\boxed{
q_0^\sharp:=\frac{q_0}{(q_0,2)}\mid c.
}
\tag{610.16}
\]

This is the principal correction to G596/Route273.

---

## 6. Exact zero / attenuated / coherent classification

Put

\[
u_{\rm mis}:=\prod_{\substack{p\mid d\\p\nmid c}}p.
\]

If no exact-zero local condition occurs, CRT and (610.11)--(610.15) give

\[
\boxed{
|\kappa(a,c;q_0)|
=\prod_{p\mid u_{\rm mis}}\frac1{p-1}.
}
\tag{610.17}
\]

Therefore:

### Exact zero faces

The same full-conductor exceptional character coefficient vanishes identically if

- an odd `p|q0` divides the primitive slope `a`; or
- `4|q0` and the conductor-4 parity gate fails; or
- `8|q0` and the conductor-8 `4|c` gate fails.

The first class confirms G596's odd residual-prime deletion. The latter two sharpen its 2-adic bookkeeping.

### Attenuated odd-misalignment faces

If all zero gates pass but `u_mis>1`, then the exact attenuation is (610.17), i.e.

\[
|\kappa|=u_{\rm mis}^{-1+o(1)}.
\]

This can be a strong saving when the misaligned radical grows, but it is **not uniformly a fixed power**: `u_mis` can be bounded or polylogarithmic for a fixed adversarial target.

### Fully coherent face

If (610.16) holds, then every local factor has magnitude one and the local pointwise relations combine to

\[
\boxed{
\chi(c-an)=\varepsilon_\chi(a,c)\chi(n)
\quad\text{for every }n\in\mathbb Z.
}
\tag{610.18}
\]

The sign is explicitly

\[
\varepsilon_\chi(a,c)=
\begin{cases}
\chi(-a),&\nu=0,\\
\chi(-a)(-1)^{c/2},&\nu=2,\\
\chi(-a)(-1)^{c/4},&\nu=3.
\end{cases}
\tag{610.19}
\]

The identity holds also on nonunit `n`, because the conductor-prime zero sets on the two sides coincide.

When the stronger `q0|c` happens, the extra sign in (610.19) is `+1`, recovering G596's formula `chi(-a)`.

---

## 7. Corrected residual-conductor geometry

G596 defines

\[
r_g:=\frac{q_0}{(q_0,c)}.
\tag{610.20}
\]

Its Guo/KMT arithmetic-good statement remains correct: if `r_g>Omega`, the possible exceptional KMT branch is absent. The correction concerns the internal **reflection alignment** inside the bad branch.

For odd `q0`, full coherence is `r_g=1`.

For even `q0`, (610.16) says full coherence is

\[
\boxed{r_g=1\ \text{or}\ 2.}
\tag{610.21}
\]

Thus `r_g=2` is a genuine fully coherent exceptional collar omitted from Route273's maintained hard-core description. Since Guo's major-arc cutoff `Omega` is much larger than `2`, this face lies inside the arithmetic bad branch rather than being eliminated by the condition `r_g>Omega`.

In physical valuations, G596's full-alignment condition

\[
v_p(C)\ge v_p(Bu)+v_p(q_0)
\]

is correct for every odd `p|q0`. At `p=2`, it should be replaced by

\[
\boxed{
v_2(C)\ge v_2(Bu)+\nu-1
}
\tag{610.22}
\]

on an even exceptional conductor `2^nu||q0`. The previous `+nu` condition is sufficient but not necessary.

---

## 8. Outer physical Möbius direction: G596 PASS

On the coherent face (610.18), the physical outer coefficient becomes

\[
\mu(n)\chi(c-an)
=\varepsilon_\chi(a,c)\mu(n)\chi(n).
\tag{610.23}
\]

But

\[
\boxed{
\sum_{n\ge1}\frac{\mu(n)\chi(n)}{n^s}
=\frac1{L(s,\chi)}.
}
\tag{610.24}
\]

Therefore the same exceptional zero `beta0` is a simple pole of the outer Möbius-character transform, with residue

\[
\boxed{1/L'(\beta_0,\chi).}
\tag{610.25}
\]

This is decisive. One cannot keep the physical `mu(n)` sign and then call it generic Möbius cancellation on the coherent exceptional branch. It has become exactly the pretentious direction singled out by KMT's exceptional-character mechanism.

Primary KMT explicitly states that the Möbius progression theorem must exclude moduli divisible by one possible `q0` because Siegel zeros bias the distribution of `mu`. Primary Guo v3 organizes all bad KMT calls by the same possible primitive real conductor. The source-level picture agrees with (610.24), rather than contradicting it.

No claim is made that the complete physical H4 contribution is large. What is proved is the **failure of the proposed automatic-cancellation mechanism** on this component.

---

## 9. Corrected double-pole main

G596's progression-density normalization `q0/phi(q0)` passes the hostile check: `1/phi(q0)` belongs to a single reduced residue-class sum, while physical density restores the spacing factor `q0`.

Combining

- the projector residue (610.7),
- the physical density `q0/phi(q0)`,
- the same-character coefficient `kappa`, and
- the outer `1/L` residue (610.25),

produces the clean-unit double-pole functional

\[
\boxed{
\mathfrak M_{\rm dbl}^{(\tau)}(a,c;W)
=-\frac{q_0}{\varphi(q_0)}
\kappa(a,c;q_0)
\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)^2}
\int x^{\beta_0-1}(c-ax)^{\beta_0-i\tau-1}W(x)\,dx.
}
\tag{610.26}
\]

The G610 repair is that (610.26) remains maximally coherent not only when `q0|c`, but throughout the sharper collar (610.16). On the new `r_g=2` faces, simply use the exact sign (610.19) in `kappa`.

As in G596, (610.26) is the exact **product of the two pole residues in the clean model**. It is not promoted to a complete localized H4 asymptotic without controlling the inherited gcd conditions, smooth ratio-Mellin weights, and centered remainder.

---

## 10. Primary-source audit

### Guo 2026

Task-owned source archive:

`outputs/G610/sources/guo_2608.23500v3.tar`

SHA-256:

`9DBF542383507343814ACDA2B4DCCB19D81CF6EA77F58C54A5767E807F843EB3`.

The preserved source identifies itself as Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, dated 26 August 2026. Section 9 uses KMT's real-valued hybrid variance, proves one global possible primitive real exceptional conductor, and defines the exceptional shift set through divisibility by that conductor. It explicitly distinguishes the exceptional real-character branch from ordinary principal density.

A current arXiv check on 31 August 2026 still lists arXiv:2608.23500 by Jizhou Guo; no withdrawal was found in that check. G610 uses the locally preserved v3 theorem text actually audited, not an inferred theorem from a tertiary summary.

### Klurman--Mangerel--Teräväinen

Task-owned source archive:

`outputs/G610/sources/kmt_1909.12280.tar`

SHA-256:

`FD7F866A7A9FEB16A2341FBB62B66E1272CAE6401A3B8AAD963CFECC026CC7B6`.

KMT, *Multiplicative functions in short arithmetic progressions*, is published in *Proceedings of the London Mathematical Society* 127 (2023), DOI `10.1112/plms.12546`. The primary TeX checked here states the real-character main term, the Möbius corollary excluding multiples of one possible exceptional modulus, and the zero-free statement with at most one real simple exceptional zero.

No withdrawn/corrected theorem is imported positively.

---

## 11. Post-freeze comparison with G596 / Route273 / Route274

The blind-stage provisional was frozen read-only before these files were opened. Its SHA-256 is

`92CC493BC8EC8863CD15444E36FA0D53E3B8AF211BEF9E18FAB6F02722163F6F`.

Comparison gives:

| Item | G610 verdict |
|---|---|
| twisted projector `-L'/L` identity | **PASS** |
| exceptional pole `beta0-i tau` | **PASS** |
| residue `-L'(beta0-2itau)/L'(beta0)` | **PASS** |
| central residue `-1` | **PASS** |
| odd-prime Jacobi factors | **PASS** |
| odd residual prime in `a` kills same-character mode | **PASS** |
| odd misalignment attenuation `1/phi(r_odd)` | **PASS** |
| 2-adic factor may have magnitude one | **PASS, sharpened exactly** |
| coherent branch requires `q0|c` | **REPAIR: sufficient, not necessary** |
| sharp coherent condition | **`q0/(q0,2)|c`** |
| sharp residual form | **`r_g in {1,2}`**, not only `1` |
| outer `mu chi` automatically cancels | **NO; G596 correctly rejects this** |
| `1/q0` normalization saving | **NO; G596 correctly rejects this** |
| double-residue functional | **PASS with enlarged 2-adic coherent support** |
| whole exceptional branch deleted | **NO** |
| whole H4 deleted | **NO** |

Thus Route273's qualitative conclusion is sound, but its maintained statement should be repaired before promotion: the exceptional hard core includes the 2-adic half-conductor collar.

Route274's sentence that “exceptional full alignment is a separate double-pole outer-u problem” remains qualitatively correct, but “full alignment” should inherit (610.16), not the stronger `q0|c` shorthand.

---

## 12. Blindness integrity note

The task required strict blindness before `PROVISIONAL.md`. G610 did not open G596, Route273, or Route274 before freezing the provisional. However, a broad grep command intended to exclude Route273 used `Route273` instead of the actual filename fragment `Route_273`; one output line from Route273 leaked before freeze:

`sum_M chi(M) P_1^(tau)(M) M^{-s}`.

No surrounding derivation, residue, local factor, 2-adic statement, alignment condition, or verdict was exposed. The provisional independently rederived the series from (610.5), and in fact found the 2-adic correction absent from the leaked line and from Route273. Nevertheless, by the literal protocol this is **near-blind, not perfectly strict-blind**, and G610 does not conceal that fact.

This procedural blemish does not alter the algebraic counterexamples (conductor `4`, `c=2`; conductor `8`, `c=4`) that force the mathematical REPAIR verdict.

---

## 13. Finite diagnostic guardrails

`outputs/G610/checker.py` uses only the Python standard library and verifies:

- 1,016 odd-prime local-factor cases over `p=3,5,7,11,13,17,19`;
- all primitive input pairs modulo `4`;
- both primitive quadratic characters modulo `8`;
- the fully aligned pointwise identity on local factors;
- partial odd-misalignment magnitude products;
- literal counterexamples to the stronger condition `D|c`:
  - `D=4,a=1,c=2`;
  - `D=8,a=1,c=4` for both primitive quadratic characters.

The final checker output is `ALL G610 CHECKS PASSED`. These finite checks are diagnostic only; the formulas themselves are proved algebraically above.

---

## 14. Claim classification

- Route261 primitive collapse: **certified project input**.
- Twisted projector identity (610.6): **proved lemma**.
- Exceptional pole/residue (610.7): **proved lemma**, conditional only on the existence of the possible simple exceptional zero supplied by the standard Landau--Page alternative.
- Odd local factors (610.11): **proved lemma**.
- Exact 2-adic factors (610.12)--(610.15): **proved lemma**.
- Sharp coherent condition `q0/(q0,2)|c`: **proved lemma**.
- G596 condition `q0|c` as necessary: **refuted / repaired** by exact local computation and symbolic proof.
- Pointwise affine character identity (610.18): **proved lemma**.
- Outer Möbius-character Dirichlet series (610.24): **proved Euler-product identity**.
- KMT/Guo one-exceptional-character organization: **literature**, directly checked in primary sources.
- Double-residue functional (610.26): **exact clean-model pole product / candidate theorem main**, not a complete H4 asymptotic.
- Arbitrary-log cancellation of the signed outer explicit exceptional mains: **OPEN**.
- Generic fixed-target balanced H4 remainder: **OPEN**.
- Binary Goldbach conjecture: **OPEN**.

---

## 15. Parent-facing repaired statement

A safe maintained successor to Route273 is:

> **H4 exceptional Fourier/pole channel, repaired.** Let `chi` be the possible primitive real exceptional character of conductor `q0=2^nu q_odd`, `nu in {0,2,3}`, with simple real zero `beta0`. After Route261 primitive collapse, the `chi`-twisted ratio projector has transform
> \[
> -L'(s-i\tau,\chi)/L(s+i\tau,\chi),
> \]
> and hence an exceptional pole at `beta0-i tau`. The same-character Fourier coefficient of `chi(c-an)` factors exactly. For odd `p|q0`, its local factor is `0`, `chi_p(-a)`, or `-chi_p(-a)/(p-1)` according as `p|a`, `p|c`, or `p\nmid ac`. The primitive 2-adic factor is zero unless `2|c` at conductor 4 or `4|c` at conductor 8, and is then of unit magnitude. Consequently the maximally coherent affine branch is exactly
> \[
> q_0/(q_0,2)\mid c,
> \]
> equivalently `r_g in {1,2}`. On it, `chi(c-an)=epsilon chi(n)` for all integers `n`, and the physical outer sequence is `mu(n)chi(n)`, whose `1/L(s,chi)` transform has the same exceptional pole. The corresponding double-residue main must remain explicit. No current theorem deletes its signed outer H4 sum uniformly.

**H4 remains OPEN. Goldbach remains OPEN.**
