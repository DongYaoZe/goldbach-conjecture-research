# G756 RESULT — hostile source audit of G735 Deuring–Heilbronn H4 quantitative reduction

Date: 2026-09-01  
Durable child: `goldbach-g756-260901`  
Logical session: `s_633fc9b84dc0f009a9db9a8b`

## Verdict

\[
\boxed{\textbf{PARTIAL HOSTILE CERTIFICATION + ONE NECESSARY HEIGHT-INTERFACE REPAIR}}
\]

G756 hostile-audits the quantitative Deuring–Heilbronn reduction claimed in frozen G735. The core arithmetic substitution survives. The source-safe statement, however, needs one explicit hypothesis that G735 left implicit.

Let

\[
L:=\log N.
\]

At the hostile-certified H4 synchronized cutoff,

\[
\log T_{N,A}=O_A(L^{1/2}),
\qquad
1-\beta_*\ll_A L^{-73/100}.
\]

For any other primitive H4 Dirichlet character `psi`, the pairwise common modulus

\[
Q=[q_*,q_\psi]\le T_{N,A}^2
\]

is legitimate. Direct application of the current Benli–Goel–Twiss–Zaman Corollary 1.1 is source-legal after inducing both characters to modulus `Q`.

If the **independent vertical height used by the isolated one-variable contour** is also synchronized so that

\[
\boxed{\log T_c=O_A(L^{1/2})}
\tag{756.1}
\]

(in particular, any polylogarithmic height is allowed), then every relevant zero other than the distinguished exceptional zero satisfies

\[
\boxed{
1-\Re\rho\gg_A \frac{\log L}{\sqrt L}
=\frac{\log\log N}{\sqrt{\log N}}.
}
\tag{756.2}
\]

Consequently, a genuinely source-legally isolated smooth nonexceptional one-variable H4 factor of macroscopic length

\[
Z=N^{1-o(1)}
\]

whose Mellin/Perron representation is truncated in the range (756.1), with the standard reciprocal/log-derivative and finite-Euler-factor losses controlled below `exp(o(sqrt(L) log L))`, gains

\[
\boxed{
\exp\{-c_A\sqrt L\log L\}
\ll_{A,B} L^{-B}
\quad\text{for every fixed }B.
}
\tag{756.3}
\]

Thus the **arbitrary-log conclusion is certifiable after an explicit low-height smooth-isolation guardrail**. It does not give a fixed power of `N`, because the displacement in (756.2) is `o(1)`:

\[
Z^{-c_A\log L/\sqrt L}=N^{-o(1)},
\]

not `N^{-\varepsilon}` for a fixed `\varepsilon>0`.

The hostile repair is this:

\[
\boxed{
\text{Route278 controls the physical ratio frequency }\tau;\text{ it does not by itself control a new Perron/Mellin height }T_c.
}
\tag{756.4}
\]

G735 used the Route278 polylogarithmic `tau` window as though it automatically supplied the height needed for any later isolated one-variable contour. That implication is not source-certified. A smooth isolated factor often does permit an independent polylogarithmic truncation, but that must be proved or included in the interface theorem. Without such a height guardrail, the numerical DH bound can become vacuous at sufficiently high contour heights.

At the component level:

- **projector-only** (`xi=chi_*`, `eta!=chi_*`): G735 is essentially correct after repair. Once the exceptional projector pole is legally extracted from the literal fixed-reflection H4 kernel and the remaining long `n` factor is genuinely isolated at controlled height, its nonexceptional label `eta` has arbitrary-log strength. This holds for both finite short-`v` and completed long-`v` branches. The surviving wall is the localized projector-pole/fixed-reflection interface, not zero-free width.
- **outer-only** (`xi!=chi_*`, `eta=chi_*`): Deuring–Heilbronn alone still does **not** delete the physical branch. The only nonexceptional label is the reflected projector label `xi`, while the macroscopic moving outer direction(s) are exceptional. Existing audited sources do not isolate the `xi` projector through the fixed affine reflection after the exceptional outer residue(s). The correct hostile formulation is therefore narrower than G735's rhetoric: the exceptional outer poles must remain explicit, but they are not by themselves a proof that the branch is intrinsically large. If a new source-legal fixed-reflection projector theorem exposed the nonexceptional `xi` direction with controlled exceptional residues and height, the same DH numerical width would be ample for arbitrary-log decay. What is missing is that interface theorem.
- **matched exceptional** (`xi=eta=chi_*`): untouched. No DH estimate is spent against `beta_*`; the synchronized matched short/long exceptional main remains open.

Hence G756 certifies the numerical Deuring–Heilbronn reduction, repairs its height quantifier, and sharpens the component frontier:

\[
\boxed{
\text{DH numerical strength is not the current unmatched-H4 bottleneck; legal low-height fixed-reflection isolation is.}
}
\tag{756.5}
\]

This is **not** a whole-H4 estimate and does not prove binary Goldbach.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Audited certified H4 inputs

### 1.1 Route357 synchronized cutoff

Hostile/source-certified Route357 fixes, for requested precision `A`,

\[
R_N=L^{1/5},
\qquad
\rho=5/2,
\qquad
\kappa=73/20,
\]

and

\[
T_{N,A}=\mathcal Q_NQ_{\partial,A},
\qquad
\mathcal Q_N=e^{R_N^{5/2}}R_N^2.
\]

Therefore

\[
\boxed{
\log T_{N,A}=(1+o_A(1))L^{1/2}.
}
\tag{756.6}
\]

The inherited exceptional depth is

\[
\boxed{
\delta_*:=1-\beta_*\ll_A R_N^{-73/20}=L^{-73/100}.
}
\tag{756.7}
\]

Route357 already hostile-certifies only the synchronization of the character/zero family. It explicitly forbids attaching the source growing-shift theorem to the macroscopic physical H4 target.

### 1.2 Route278 punctured physical ratio frequency

Route278 gives, for every requested `A`,

\[
L^{-J(A)}\le |\tau|\le L^{D(A)}
\tag{756.8}
\]

for the non-negligible **physical ratio-Mellin frequency**. The small- and large-`tau` tails of the complete physical aggregate are already arbitrary-log negligible.

The distinction emphasized in G756 is that `tau` is one physical Fourier/Mellin variable already present in the H4 ratio projector. A later Perron/Mellin inversion introduced to isolate an `n`, `v`, or reflected-projector factor carries its own vertical variable and its own truncation height. Equation (756.8) does not automatically prove a bound for that new height.

### 1.3 G709 exact two-label pole ledger

Frozen G709 proves that one real mask term has ordered labels `(xi,eta)` with global Dirichlet-series directions

\[
\text{projector: }
-\frac{L'(s-i\tau,\xi)}{L(s+i\tau,\xi)},
\qquad
\text{moving }n:\frac1{L(s,\eta)},
\]

and, after a legal completion of a long `v` block, another `1/L(s,eta)` direction.

Its pole ledger is

\[
\begin{array}{c|c|c|c}
\xi&\eta&\text{finite short-}v&\text{completed long-}V\\ \hline
\chi_*&\chi_*&2&3\\
\chi_*&\ne\chi_*&1&1\\
\ne\chi_*&\chi_*&1&2\\
\ne\chi_*&\ne\chi_*&0&0.
\end{array}
\tag{756.9}
\]

G709 explicitly classifies (756.9) as a **global Dirichlet-series pole ledger**, not as a theorem that the literal H4 fixed-reflection contours may already be shifted independently.

---

## 2. Direct audit of the current explicit Deuring–Heilbronn theorem

G756 directly cached and read the current primary source:

Kübra Benli, Shivani Goel, Henry Twiss, Asif Zaman, *Explicit Deuring–Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3 [math.NT], dated 8 January 2026.

The cached HTML is

`outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html`.

Corollary 1.1 states: for real `T>=4` and integer `q>400000`, if

\[
\mathscr L_q(s)=\prod_{\chi\bmod q}L(s,\chi)
\]

has a real zero

\[
\beta_1>1-\frac1{10\log q},
\]

then every other zero `rho=beta+i gamma` of `mathscr L_q`, with `beta>1/2` and `|gamma|<=T`, satisfies

\[
\boxed{
\beta<1-
\frac{
\log\!\left(
\dfrac{1/16}{(1-\beta_1)(10\log q+\log T+107)}
\right)
}{10\log q+\log T+107}.
}
\tag{756.10}
\]

The constants printed in the current source are exactly

\[
c_1=10,
\quad c_2=1,
\quad c_3=107,
\quad c_4=1/16.
\]

Thus G735 quoted the current primary theorem correctly.

**Classification:** current primary literature directly audited.

---

## 3. Landau–Page synchronization survives hostile audit

G756 directly re-read Ford–Maynard–Tao, *Chains of large gaps between primes*, arXiv:1511.04468, Lemma 2.1. It states that for primitive characters of modulus at most `Q`, every zero either has

\[
1-\sigma\gg \frac1{\log(Q(1+|t|))},
\]

or is the unique real quadratic exceptional zero for that cutoff.

Route357 has

\[
\delta_*\log T_{N,A}
\ll_A
L^{-73/100+1/2}
=L^{-23/100}\to0.
\tag{756.11}
\]

Therefore the inherited bad-zero window is eventually narrower than the ordinary Landau–Page uniqueness width. The conclusion that there is at most one synchronized primitive real exceptional direction over the H4 family is source-safe.

The use here is asymptotic: the implicit constant in the classical Landau–Page width is harmless because the ratio in (756.11) tends to zero.

**Classification:** hostile-certified project consequence of a directly read literature theorem.

---

## 4. Pairwise common-modulus reduction is legal

Let `psi` be any primitive H4 character other than `chi_*`, with primitive conductor `q_psi<=T_{N,A}`. Set

\[
Q=[q_*,q_\psi]\le T_{N,A}^2.
\tag{756.12}
\]

Induce both primitive characters to modulus `Q`. For a primitive character `chi^*` of conductor `q_0|Q`, the induced Dirichlet function has the form

\[
L(s,\chi_Q)
=L(s,\chi^*)
\prod_{\substack{p\mid Q\\p\nmid q_0}}
(1-\chi^*(p)p^{-s}).
\tag{756.13}
\]

The extra finite Euler factors in (756.13) have no zeros near `Re(s)=1`; in particular they do not cancel primitive near-one zeros. Hence `beta_*` and the zeros of `L(s,psi)` occur among the zeros of

\[
\mathscr L_Q(s)=\prod_{\chi\bmod Q}L(s,\chi).
\]

For sufficiently large `N`, `Q>400000` whenever the explicit corollary is needed; bounded exceptional cases are irrelevant to the asymptotic H4 theorem target.

This proves that Corollary 1.1 may be applied **pairwise**. There is no need to form an lcm of the entire H4 character family.

The same observation applies to every zero of `L(s,chi_*)` other than `beta_*`: the corollary excludes only the distinguished real zero by the phrase “another zero.”

**Classification:** proved elementary induction/common-modulus lemma + current primary DH theorem.

---

## 5. Recomputed N-scale repulsion width

Let `T_c` denote the vertical height relevant to the particular isolated one-variable contour under consideration. Define

\[
H_c:=10\log Q+\log T_c+107.
\tag{756.14}
\]

From (756.6) and (756.12),

\[
\log Q=O_A(L^{1/2}).
\tag{756.15}
\]

Assume first the source-interface height condition (756.1):

\[
\log T_c=O_A(L^{1/2}).
\]

Then

\[
H_c=O_A(L^{1/2}).
\tag{756.16}
\]

Together with (756.7),

\[
\delta_*H_c
\ll_A
L^{-73/100+1/2}
=L^{-23/100}.
\tag{756.17}
\]

Thus for sufficiently large `N`, `beta_*` satisfies the explicit DH hypothesis

\[
\beta_*>1-\frac1{10\log Q}.
\]

Moreover

\[
\log\frac1{16\delta_*H_c}
\ge
\frac{23}{100}\log L-O_A(1).
\tag{756.18}
\]

Substituting (756.16)--(756.18) into (756.10) gives

\[
\boxed{
1-\Re\rho
\gg_A
\frac{\log L}{L^{1/2}}.
}
\tag{756.19}
\]

This confirms G735's displayed N-scale width under the explicit height synchronization.

### 5.1 More general height threshold

The hostile issue becomes transparent if

\[
\log T_c=O_A(L^\theta).
\]

Then

\[
H_c=O_A(L^a),
\qquad
a:=\max(1/2,\theta).
\]

The inherited upper bound on exceptional depth only forces

\[
\delta_*H_c\ll_A L^{-73/100+a}.
\]

Therefore the direct logarithmic lower bound in the numerator of the explicit DH formula is forced to grow only when

\[
\boxed{a<73/100.}
\tag{756.20}
\]

At the borderline `a=73/100`, the inherited information alone no longer forces a positive growing logarithm. For `a>73/100`, it can become vacuous.

In particular, a naive polynomial Perron height `T_c=N^C` has `log T_c \asymp L`, so the G735 substitution cannot be justified from the inherited exceptional-depth bound at that height.

This is the quantitative reason the missing height quantifier matters.

---

## 6. Why Route278 is not the missing height theorem

Route278 proves that the **physical ratio variable** `tau` may be restricted to a polylogarithmic band after controlling the complete H4 tails. It does not say that every future Mellin/Perron transform introduced after a localization or residue extraction has the same vertical cutoff.

A new one-variable isolation may introduce, for example,

- a Perron variable for the macroscopic `n` sum;
- a Mellin variable for a completed `v` block;
- a contour variable attached to the reflected projector coordinate.

These are analytically distinct from `tau`.

For a fixed smooth compactly supported one-variable weight with uniformly controlled derivatives, rapid Mellin decay often permits truncation at `T_c=(log N)^K` with an arbitrary-log tail. But in H4 the weight also carries physical endpoints, factor cells, ratio localizers, gcd masks and fixed-reflection dependence. The required uniform seminorm/truncation theorem belongs to the **localization interface** and must not be silently inherited from Route278.

Therefore G756 repairs G735's statement as follows:

> The DH width (756.19) is valid throughout any separately justified contour range satisfying (756.1), but Route278 alone does not justify that range for an independently introduced contour.

**Classification:** hostile source-interface correction.

---

## 7. Arbitrary-log saving for a genuinely isolated macroscopic factor

Assume an H4 manipulation has already been justified with all physical signs, one-count conditions, endpoints, masks and localizers retained, and yields a smooth one-variable transform of length

\[
Z=N^{1-o(1)}
\tag{756.21}
\]

with a nonexceptional Dirichlet label covered by (756.19). Assume additionally that:

1. its independent Mellin/Perron height satisfies (756.1), for example because a uniform smooth Mellin truncation gives a polylogarithmic height;
2. on a contour kept a fixed fraction of the zero distance away, reciprocal/log-derivative and finite-Euler-factor losses are at most
   \[
   \exp(o(\sqrt L\log L)).
   \tag{756.22}
   \]

The directly read KMT source confirms the standard mechanism: away from zeros by the natural logarithmic spacing one controls `L'/L` and performs a smoothed Perron/zero-sum shift. The directly read Menon source gives an explicit `1/L` Perron template, but its stated theorem is only for polylogarithmic conductors and therefore is **not** imported as an H4-range theorem. It is used only to identify the analytic ingredients that the H4 isolation theorem must supply.

Shift a fixed fraction of

\[
\Delta_N\asymp_A\frac{\log L}{\sqrt L}.
\]

By (756.21),

\[
Z^{-\Delta_N}
=
\exp\{-\Delta_N\log Z\}
\le
\exp\{-c_A\sqrt L\log L\}.
\tag{756.23}
\]

For every fixed `B`,

\[
\sqrt L\log L\gg_B \log L,
\]

so

\[
\boxed{
\exp\{-c_A\sqrt L\log L\}
\ll_{A,B}L^{-B}.
}
\tag{756.24}
\]

Condition (756.22) is dominated by this geometric gain. Hence:

\[
\boxed{
\text{a low-height, source-legally isolated, macroscopic nonexceptional factor is arbitrary-log negligible.}
}
\tag{756.25}
\]

This is the correctly quantified version of G735's isolated-factor lemma.

If there is no exceptional direction at all, ordinary Landau–Page separation at synchronized low height already gives width `gg_A L^{-1/2}` and geometric gain `exp(-c_A sqrt L)`, again stronger than every fixed negative power of `L`.

---

## 8. Fixed-power saving is not obtained

The DH displacement is

\[
\Delta_N\asymp_A\frac{\log L}{\sqrt L}=o(1).
\]

Therefore even at `Z \asymp N`,

\[
Z^{-\Delta_N}=N^{-o(1)}.
\]

For a fixed positive `epsilon`, a bound `N^{-epsilon}` would require an exponent displacement bounded below by a positive constant, or an independent fixed-power cancellation mechanism.

Thus

\[
\boxed{
\text{G735/G756 give arbitrary-log strength after legal isolation, but no fixed }N\text{-power.}
}
\tag{756.26}
\]

This part of G735 is hostile-certified.

---

## 9. Projector-only: hostile certification after the height repair

Projector-only means

\[
\xi=\chi_*,
\qquad
\eta\ne\chi_*.
\tag{756.27}
\]

The exceptional direction appears in the projector. The moving outer `n` label is nonexceptional `eta`; on a completed long-`v` block, `v` also has label `eta`.

Suppose a source-legal theorem extracts the `chi_*` projector pole from the **literal fixed-reflection H4 kernel** and leaves the remaining macroscopic `n` factor as a smooth one-variable transform at height satisfying (756.1). G709/Route357 give the bulk `n` scale as `N^{1-o(1)}`.

Then (756.25) applies directly to `eta` and gives arbitrary-log saving.

This does not require `v` itself to be long. Therefore:

- finite short-`v`: the long `n` factor is enough;
- completed long-`v`: both `n` and, if separately isolated, `v` are nonexceptional; one long isolated factor is already sufficient.

Hence the correct projector-only conclusion is

\[
\boxed{
\text{after legal exceptional-projector residue extraction and controlled-height isolation, projector-only is quantitatively deletable to arbitrary logarithmic precision.}
}
\tag{756.28}
\]

What remains missing is exactly the theorem that legalizes that extraction/decoupling while retaining the physical affine reflection, endpoint, gcd masks, ratio/factor localizers, signs and one-count structure.

So **insufficient zero-free width is not the projector-only wall**.

**Classification:** hostile-certified conditional interface theorem; complete physical projector-only deletion remains OPEN.

---

## 10. Outer-only: G735's negative conclusion survives, but its rationale must be narrowed

Outer-only means

\[
\xi\ne\chi_*,
\qquad
\eta=\chi_*.
\tag{756.29}
\]

The moving `n` direction is exceptional. On a completed long-`v` branch, `v` is exceptional as well. The only nonexceptional label is the reflected projector label `xi` inside

\[
Q_{\xi,\tau}(c_h-a_hvn).
\tag{756.30}
\]

Therefore the simple isolated-factor lemma of Section 7 cannot be attached to `n` or `v`: those factors contain the distinguished exceptional pole.

The DH theorem does give the same strong zero separation to `xi`. But exploiting that separation requires a new theorem that keeps the affine reflection (756.30) coupled to the exceptional outer variable(s) long enough to extract their mandatory residues, and then still obtains a controlled low-height nonexceptional projector transform.

No directly audited source supplies that fixed-target theorem.

Thus the source-safe statement is

\[
\boxed{
\text{DH alone does not delete outer-only; its nonexceptional strength is trapped behind the fixed-reflection interface.}
}
\tag{756.31}
\]

A hostile correction to G735's wording is important. The existence of exceptional `n`/`v` poles does **not** itself prove that the complete outer-only functional has a non-negligible main. Those residues remain mandatory theorem terms, but after a hypothetical legal extraction their coefficients still contain the nonexceptional reflected projector. If a new theorem isolated that projector with the guardrails of Section 7 and controlled the residue weights, (756.19) would supply ample arbitrary-log numerical strength.

Accordingly, outer-only should be recorded as:

- **not deleted by present DH + existing source interfaces**;
- **exceptional outer residues retained explicitly**;
- **no numerical zero-free-width obstruction on the nonexceptional projector**;
- **new fixed-reflection/localized projector theorem required**.

This is more precise than saying that the exceptional outer poles alone permanently obstruct deletion.

**Classification:** OPEN fixed-reflection theorem target; G735's “DH alone does not delete” is certified, but any stronger intrinsic-large-main interpretation is rejected.

---

## 11. Matched exceptional row remains untouched

For

\[
\xi=\eta=\chi_*,
\]

there is no nonexceptional macroscopic label to which (756.19) can be spent without first changing the problem. G756 makes no deletion claim.

The synchronized matched finite short main and completed long exceptional continuation remain exactly the theorem targets inherited from G709/Route361.

\[
\boxed{
\text{matched exceptional H4 remains OPEN.}
}
\tag{756.32}
\]

---

## 12. Exact frontier after hostile audit

The unmatched H4 frontier can now be stated without conflating zero-free strength and localization.

### 12.1 Numerically solved after isolation

For any nonexceptional H4 label, at synchronized low height (756.1), the one-exceptional-zero hypothesis supplies width (756.19), which is more than enough for arbitrary logarithmic saving on a macroscopic isolated factor.

### 12.2 Still analytically open

What is not supplied by the audited literature is a theorem that, in the literal fixed adversarial target H4 functional,

1. extracts an exceptional projector or outer residue when required;
2. preserves the physical Möbius/kappa/root-number signs and one-count structure;
3. retains endpoints, gcd masks, ratio/factor localizers and the affine reflection;
4. produces a genuinely isolated smooth nonexceptional factor;
5. proves an independent low-height truncation such as (756.1);
6. controls reciprocal/log-derivative and residue-factor losses strongly enough for (756.23) to dominate.

Projector-only needs this theorem primarily for the initial exceptional-projector extraction. Outer-only needs the more difficult version in which the nonexceptional direction is itself the reflected projector after exceptional outer residue bookkeeping.

This is the exact sense in which the unmatched problem is now a **localization/interface theorem**, not a request for a stronger Deuring–Heilbronn constant.

---

## 13. Diagnostic

`outputs/G756/check_g756.py` verifies only finite/exponent bookkeeping:

- `rho/beta = 1/2` for the synchronized log-conductor exponent;
- `kappa/beta = 73/100` for the inherited exceptional-depth exponent;
- margin `73/100-1/2 = 23/100`;
- if `log T_c=O(L^theta)`, the inherited DH numerator is forced positive for `max(1/2,theta)<73/100`;
- in the default controlled-height case, `exp(-c sqrt(L) log L)` beats every `L^{-B}` while the contour displacement tends to zero.

Execution output:

```text
PASS exact exponents: log-conductor=1/2, exceptional-depth=73/100, margin=23/100
PASS height guardrail: inherited DH numerator is forced positive for log T_c=O(L^theta) with theta<73/100
PASS default controlled-height gain: exp(-c sqrt(L) log L) is arbitrary-log but Delta=o(1), hence no fixed N-power
G756 DIAGNOSTIC PASS
```

This diagnostic is not evidence for the missing H4 interface theorem and is not a proof of Goldbach.

---

## 14. Claim classification

| Claim | G756 hostile status |
|---|---|
| Route357 synchronized conductor cutoff | **hostile/source-certified imported input** |
| one global exceptional H4 label | **hostile-certified from Landau–Page synchronization** |
| Route278 polylog physical `tau` window | **hostile-certified imported input** |
| Route278 also bounds every later Perron/Mellin height | **NO / unsupported implication** |
| Benli–Goel–Twiss–Zaman Cor. 1.1 constants quoted by G735 | **PASS, current v3 directly audited** |
| pairwise `Q=[q_*,q_psi]<=T_{N,A}^2` | **PASS / proved lemma** |
| induced finite Euler factors destroy primitive near-one zeros | **NO** |
| DH width `>>(log log N)/sqrt(log N)` at `log T_c=O(sqrt(log N))` | **PASS / proved consequence** |
| same width unconditionally at arbitrary new contour height | **NO** |
| arbitrary-log saving for low-height source-legally isolated macroscopic nonexceptional factor | **PASS with explicit interface hypotheses** |
| fixed `N^{-epsilon}` from this width | **NO / scale obstruction** |
| projector-only numerically needs stronger zero repulsion | **NO** |
| projector-only after legal projector extraction + height control | **arbitrary-log quantitatively deletable; physical theorem OPEN** |
| outer-only deleted by DH alone | **NO** |
| exceptional outer poles prove outer-only intrinsically large | **NO / overstatement** |
| outer-only nonexceptional projector has enough DH width if legally exposed | **YES numerically; exposure theorem OPEN** |
| matched exceptional main deleted | **NO / untouched** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 15. Provenance and source status

G735 was independently checked before reuse: `RESULT.md` is read-only and its `RESULT.sha256` matches.

Exact hashes used by G756:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
795a2e23b87213202434bcb616332a28cdfc7b7d4ba631b142b99073bd107d08  tasks/G756.md
706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832  outputs/G735/RESULT.md
830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0  synthesis/PARENT_ROUTE_357_hostile_certified_H4_exceptional_scale_sync.md
38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a  synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md
7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6  outputs/G709/RESULT.md
91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803  outputs/G692/sources/landau_page/ford_maynard_tao_1511.04468.txt
39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a  outputs/G692/sources/kmt/linnik.tex
8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b  outputs/G690/sources/menon_src/MAIN.tex
679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f  outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html
2d4ee9d9ad2d037fd01dbbba33aff375c4628dbbd88e75394ce2cb4f3130db6d  outputs/G756/check_g756.py
```

Source-use discipline:

- Benli–Goel–Twiss–Zaman current v3: **load-bearing positive quantitative theorem**.
- Ford–Maynard–Tao Landau–Page statement: **load-bearing uniqueness/synchronization theorem**, together with already certified Route357 scale arithmetic.
- KMT `linnik.tex`: **directly read primary analytic mechanism/guardrail**, especially its explicit discussion of zero-free distance and `L'/L` costs.
- Menon `MAIN.tex`: **directly read Perron template only**. Its lemma assumes polylogarithmic conductor and is **not** promoted to an H4-conductor theorem.

No withdrawn/corrected theorem was used positively. No target averaging was introduced. No Lean/lake command was run. No push was performed.

---

## Parent-facing bottom line

G735's principal N-scale calculation survives hostile audit, but its isolated-factor statement needs a missing quantifier.

The certified form is:

> At the Route357 synchronized cutoff, the unique exceptional zero repels every other relevant H4 zero by `>>_A (log log N)/sqrt(log N)` throughout any independently justified contour range with `log T_c=O_A(sqrt(log N))`. A smooth macroscopic nonexceptional factor genuinely isolated in such a range has arbitrary-logarithmic decay, but no fixed power of `N`. Route278's polylogarithmic physical `tau` truncation does not automatically supply this independent contour-height bound.

For unmatched components, projector-only is therefore numerically solved once the exceptional projector residue is legally isolated; outer-only still has no present source-legal path to expose its nonexceptional reflected projector through exceptional outer residues. Both failures are theorem-interface/localization failures rather than evidence that a stronger DH constant is needed. The matched exceptional main is untouched.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
