# G673 RESULT — exact signed root-number reassembly gives no proportional linear gain below J=8

Date: 2026-08-31

Durable child: `goldbach-g673-260831`

Logical session: `s_a2fd389d665cda2aac1d9c7f`

## Verdict

\[
\boxed{\textbf{PROVED LINEAR-ALGEBRA / GAUSS-REASSEMBLY NO-GO; NO }J\le7\textbf{ DELETION.}}
\]

G673 does **not** construct the requested genuinely signed linear U1 proportional-dispersion theorem below `J=8`.

Instead it proves a sharper theorem-interface obstruction after preserving the physical hard-prime/root-number packet all the way to the linear level:

1. the nonprincipal Gauss/root-number sum can be evaluated exactly and is nothing more than the principal-centered reciprocal kernel
   \[
   K_n(x)=e_n(-Nx)+\frac1{n-1};
   \]
2. the original linear packet sees only the mod-`n` residue aggregate of the exact rational-slope amplitudes, whereas the proportional zero shift is the finer **two-copy** Gram
   \[
   \mathfrak G_n=\sum_\rho |A_n(\rho)|^2;
   \]
   consequently there is no independent one-copy “proportional main” that can be subtracted for free;
3. exact prescribed-`J` components contain legitimate singleton literal slope fibres. On such a fibre the proportional-subtracted quadratic form satisfies
   \[
   \mathfrak D_n=0,
   \]
   while the physical centered reciprocal/root-number linear term is nonzero;
4. even after quotienting all directions invisible to the physical linear functional, the formal `1/(n-1)` quadratic saving from proportional subtraction is exactly paid back by the dual root-number kernel norm. The resulting linear bound is unchanged at conductor scale and gains **no fixed logarithm**;
5. if one abandons the signed linear route and repairs the indefinite form back to a coefficient-uniform positive energy, the literal Gram is larger than the nonzero-shift target by `L^{J+1+o(1)}`. Combined with hostile-certified Route301 this forces the strict threshold back to
   \[
   \boxed{J\ge8}.
   \]

Thus every algebraic mechanism tested in G673 has effective additional signed linear gain

\[
\boxed{\sigma=0}.
\]

No prescribed-window `J<=7` component is newly proved `o(N/\log N)`.

A genuine future improvement must prove a new **cross-slope and/or cross-hard-prime signed arithmetic covariance theorem** before positivity. For `J=7`, any fixed extra linear factor `L^{-\sigma}` with `\sigma>0` after full restoration would already suffice.

Goldbach remains **OPEN**.

---

## 1. Certified equality packet

Let

\[
L=\log N,
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\]

on the maintained strict U1 equality range. Hostile-certified Route253 gives

\[
R=H^2,
\qquad
RG=Q_0,
\qquad
HRG=P.
\tag{1.1}
\]

Fix one hard prime modulus

\[
n\asymp P.
\]

Route314 packages every actual one-count, prescribed-window, smooth/localizer, Möbius/`\kappa`, normalized root-number and fixed-target weight into the joint coefficient

\[
\alpha_n(h,r,p).
\]

Define the exact rational slope

\[
\rho(h,r,p)=\frac{h}{rp}\in\mathbb Q^\times
\tag{1.2}
\]

and exact fibre amplitude

\[
A_n(\rho)
=
\sum_{h/(rp)=\rho}\alpha_n(h,r,p).
\tag{1.3}
\]

Then the physical multiplicative-character packet is exactly

\[
T_n(\chi)
=
\sum_\rho A_n(\rho)\chi(\rho).
\tag{1.4}
\]

The full exact proportional zero shift is the hostile-certified Gram

\[
\boxed{
\mathfrak G_n
=
\sum_\rho |A_n(\rho)|^2.
}
\tag{1.5}
\]

No physical sign has been discarded in (1.3) or (1.4).

**Classification:** hostile-certified project input.

---

## 2. Exact nonprincipal Gauss/root-number reassembly

Set

\[
m=n-1.
\]

Assume first `(N,n)=1`. If `n|N`, the reciprocal phase is constant on `\mathbb F_n^\times`, hence its nonprincipal multiplicative Fourier component is exactly zero; that exceptional hard prime contributes only to the already separated principal mode.

For a character modulo prime `n`, define

\[
\tau(\overline\chi)
=
\sum_{u\in\mathbb F_n^\times}
\overline\chi(u)e_n(u).
\tag{2.1}
\]

For every `y\in\mathbb F_n^\times`, character orthogonality gives directly

\[
\begin{aligned}
\frac1m\sum_{\chi\bmod n}
\tau(\overline\chi)\chi(y)
&=
\frac1m
\sum_u e_n(u)
\sum_\chi \chi(y)\overline\chi(u)\\
&=e_n(y).
\end{aligned}
\tag{2.2}
\]

For the principal character,

\[
\tau(\chi_0)=\sum_{u=1}^{n-1}e_n(u)=-1.
\tag{2.3}
\]

Therefore

\[
\boxed{
\frac1m\sum_{\chi\ne\chi_0}
\tau(\overline\chi)\chi(y)
=
e_n(y)+\frac1m.
}
\tag{2.4}
\]

For nonprincipal characters modulo prime `n`, write the normalized root number

\[
\varepsilon(\overline\chi)
:=\frac{\tau(\overline\chi)}{\sqrt n}.
\]

Then

\[
\boxed{
K_n(y)
:=e_n(y)+\frac1m
=
\frac{\sqrt n}{m}
\sum_{\chi\ne\chi_0}
\varepsilon(\overline\chi)\chi(y).
}
\tag{2.5}
\]

Thus the physical nonprincipal hard-prime/root-number linear packet is exactly

\[
\boxed{
\mathcal L_n(A)
=
\sum_\rho
A_n(\rho)
K_n(-N\rho\bmod n).
}
\tag{2.6}
\]

Equivalently,

\[
\mathcal L_n(A)
=
\frac1m
\sum_{\chi\ne\chi_0}
\tau(\overline\chi)\chi(-N)T_n(\chi).
\tag{2.7}
\]

Equation (2.4) is proved here directly; no external theorem is imported.

The key conclusion is structural:

> normalized Gauss/root-number multiplication is an exact change of coordinates. Summing the root numbers reconstructs the centered physical reciprocal phase; it does not create an extra logarithmic saving by itself.

**Classification:** `proved_lemma / exact identity`.

---

## 3. Observable residue quotient and exact linear centering

Let

\[
\pi_n:\mathbb Q^\times\to\mathbb F_n^\times
\]

be the residue map on the legal unit slopes, and aggregate exact slopes only at the final observable level:

\[
B_n(x)
:=
\sum_{\pi_n(\rho)=x}A_n(\rho),
\qquad
S_n:=\sum_x B_n(x).
\tag{3.1}
\]

Then

\[
T_n(\chi)=\sum_x B_n(x)\chi(x).
\tag{3.2}
\]

The principal-centered character energy is exactly

\[
\boxed{
\mathfrak E_n^\circ
=
\sum_x|B_n(x)|^2
-
\frac{|S_n|^2}{m}.
}
\tag{3.3}
\]

Define

\[
B_n^\circ(x)=B_n(x)-\frac{S_n}{m}.
\tag{3.4}
\]

Then

\[
\boxed{
\mathfrak E_n^\circ
=
\sum_x|B_n^\circ(x)|^2.
}
\tag{3.5}
\]

Moreover, since multiplication by `-N` permutes `\mathbb F_n^\times` and

\[
\sum_{x\in\mathbb F_n^\times}e_n(-Nx)=-1,
\]

(2.6) becomes the exact one-copy centering identity

\[
\boxed{
\mathcal L_n(A)
=
\sum_x
B_n^\circ(x)e_n(-Nx).
}
\tag{3.6}
\]

This is the strongest free linear centering visible in the exact Gauss transform: the uniform/principal residue mode is removed exactly.

The kernel

\[
K_n(x)=e_n(-Nx)+\frac1m
\]

satisfies

\[
\boxed{
\sum_xK_n(x)=0,
\qquad
\sum_x|K_n(x)|^2
=m-\frac1m.
}
\tag{3.7}
\]

Hence the sharp coefficient-uniform quotient Cauchy inequality is

\[
|\mathcal L_n(A)|^2
\le
\left(m-\frac1m\right)
\mathfrak E_n^\circ.
\tag{3.8}
\]

**Classification:** `proved_lemma`.

---

## 4. Why the proportional Gram has no one-copy linear main

The exact proportional object (1.5) and the linear packet (2.6) live at different algebraic levels.

For one exact slope `rho`, the original physical linear contribution is simply

\[
A_n(\rho)K_n(\pi_n(\rho)).
\tag{4.1}
\]

The quantity

\[
|A_n(\rho)|^2
\]

appears only after a second copy is introduced. There is no canonically distinguished one-copy term whose subtraction removes `|A_n(\rho)|^2` while leaving (4.1) intact.

More precisely:

- a fibre-internal alteration whose total coefficient change is zero leaves `A_n(\rho)` unchanged, hence leaves both the physical fibre contribution and the proportional Gram unchanged;
- an alteration that changes `A_n(\rho)` changes the physical linear contribution by exactly the same slope phase.

Therefore a useful linear proportional compensation must couple **different slopes** or be accompanied by an already-existing opposite physical linear term. Exact fibre-local centering cannot do the job.

This is the linear analogue of Route314's PSD no-go, but it is stronger for G673's requested interface because it is stated before a positive norm is formed.

**Classification:** `proved structural lemma`.

---

## 5. Physical prescribed-J singleton fibres

The obstruction above is not merely an arbitrary-sequence toy.

At exact proportional zero shift, Route253 gives

\[
p_1=p_2=p,
\qquad
h_1=\sigma ad,
\quad
h_2=\sigma bd,
\qquad
r_1=as,
\quad
r_2=bs,
\quad
(a,b)=1.
\tag{5.1}
\]

The common rational slope is

\[
\rho=\frac{\sigma d}{sp}.
\tag{5.2}
\]

Now take a deterministic prescribed-window residual `s` already consisting of exactly `J` squarefree primes. The physical tuple with `a=1` has residual `r=s`.

Any other tuple in the same exact slope fibre has residual

\[
r'=a s,
\qquad a>1.
\]

Squarefreeness forces `(a,s)=1`, so `r'` has strictly more than `J` prime factors and leaves the exact prescribed-`J` component. Therefore the literal tuple is a genuine singleton exact-slope fibre of that component.

For a one-slope packet with coefficient `A\ne0`, one has

\[
\mathfrak E_n^\circ
=
\left(1-\frac1m\right)|A|^2,
\qquad
\mathfrak G_n=|A|^2.
\tag{5.3}
\]

Define the exact proportional-subtracted quadratic form

\[
\mathfrak D_n
:=
\mathfrak E_n^\circ
-
\left(1-\frac1m\right)\mathfrak G_n.
\tag{5.4}
\]

Then

\[
\boxed{\mathfrak D_n=0.}
\tag{5.5}
\]

But the physical linear contribution is

\[
\mathcal L_n=A K_n(x),
\]

and

\[
\boxed{
|K_n(x)|
\ge1-\frac1m>0.
}
\tag{5.6}
\]

Consequently there is no finite coefficient-uniform/fibre-local inequality

\[
|\mathcal L_n|^2
\le C(N)|\mathfrak D_n|
\]

with any finite `C(N)`, logarithmic or otherwise.

This statement is an **architecture no-go**, not a lower bound for the full prescribed-window physical sum: cancellation between distinct slopes remains possible and is exactly what a future signed theorem would need to prove.

**Classification:** `proved_lemma`.

---

## 6. Stronger quotient audit: even the invisible directions do not help

Some negative directions of `\mathfrak D_n` arise from distinct exact slopes that are congruent modulo `n`. Those directions are invisible to `\mathcal L_n`, because the physical reciprocal kernel depends only on the residue `x`.

Therefore a fair signed-linear audit should first quotient them out rather than declaring failure merely because `D_n` is indefinite.

Take the maximally favorable case:

- at most one exact slope occurs in each residue class;
- restrict to the observable mean-zero subspace `S_n=0`.

Then

\[
\mathfrak E_n^\circ
=
\mathfrak G_n
=
\sum_x|B_n(x)|^2,
\]

and (5.4) becomes

\[
\boxed{
\mathfrak D_n
=
\frac1m
\sum_x|B_n(x)|^2.
}
\tag{6.1}
\]

At first sight this looks like a conductor-size quadratic gain.

It is not a linear gain. Since `K_n` has mean zero, choose

\[
B_n(x)=\overline{K_n(x)}.
\]

Then Cauchy is sharp and

\[
\boxed{
\sup_{S_n=0}
\frac{|\mathcal L_n|^2}{\mathfrak D_n}
=
m\|K_n\|_2^2
=m^2-1.
}
\tag{6.2}
\]

Compare:

\[
|\mathcal L_n|^2
\le
\left(m-\frac1m\right)\mathfrak E_n^\circ
\tag{6.3}
\]

before proportional subtraction, while after (6.1)

\[
|\mathcal L_n|^2
\le
(m^2-1)\mathfrak D_n.
\tag{6.4}
\]

Since

\[
\mathfrak D_n=\mathfrak E_n^\circ/m,
\]

(6.3) and (6.4) are the same conductor-scale estimate.

Thus the exact root-number packet consumes the apparent `1/m` quadratic saving in its dual norm. There is no leftover `L^{-\sigma}` for any fixed `\sigma>0`.

This quotient calculation is the main new G673 refinement beyond the simple statement “the quadratic form is indefinite.”

**Classification:** `proved sharp finite-dimensional lemma`.

---

## 7. Comparison with Route320 after independent derivation

Only after Sections 2--6 were derived independently was candidate Route320 opened.

Route320 defines the same algebraic form `D_n` and observes that a one-slope packet prevents using it as a positive norm. G673 agrees, and sharpens the linear explanation through (6.2): even after all linear-invisible directions are quotiented out, the root-number dual constant exactly repays the apparent quadratic saving.

If one nevertheless returns to a coefficient-uniform positive regularization, Route314's PSD argument forces the coefficient of `G_n` back to at least

\[
1-\frac1m.
\]

Hostile-certified Route291 gives, for prescribed `J`, the raw logarithmic scales

\[
\mathfrak G_n^{\rm lit}
\ll
P L^{-J-1+o(1)},
\tag{7.1}
\]

whereas the bounded nonzero-shift target is

\[
P L^{-2J-2+o(1)}.
\tag{7.2}
\]

So positive repair loses at least

\[
\boxed{L^{J+1+o(1)}}
\tag{7.3}
\]

relative to the desired proportional-deleted scale. In Route301 notation,

\[
E_{\rm prop}\ge J+1.
\tag{7.4}
\]

Route301 requires

\[
J>3+\frac{E_{\rm prop}}2.
\]

Using (7.4),

\[
J>3+\frac{J+1}{2}
\iff
J>7.
\tag{7.5}
\]

Hence positive regularization returns exactly to

\[
\boxed{J_{\min}=8.}
\tag{7.6}
\]

This is a no-go for the path

\[
\text{signed quadratic subtraction}
\to
\text{positive regularization}
\to
\text{Cauchy}.
\]

**Classification:** `proved ledger from hostile-certified Routes291/301/314`; consistent with candidate Route320.

---

## 8. Exact signed-gain requirement for J<=7

Hostile-certified Route315 gives the fully restored no-compensation bound

\[
|\mathcal U_J^{\rm eq}|
\ll
N L^{(5-J)/2+o(1)}.
\tag{8.1}
\]

Suppose a future theorem works on the **original physical linear packet before positivity** and supplies a genuine additional factor

\[
L^{-\sigma}
\]

after all Route301 restoration, without target averaging and while preserving the one-count/root-number structure.

Then

\[
|\mathcal U_J^{\rm eq}|
\ll
N L^{(5-J)/2-\sigma+o(1)}.
\tag{8.2}
\]

To beat `N/L` strictly one needs

\[
\boxed{
\sigma>\frac{7-J}{2}.
}
\tag{8.3}
\]

Therefore:

| prescribed J | required extra signed linear gain |
|---:|---:|
| 7 | any fixed `sigma>0` |
| 6 | `sigma>1/2` |
| 5 | `sigma>1` |
| 4 | `sigma>3/2` |
| 3 | `sigma>2` |
| 2 | `sigma>5/2` |
| 1 | `sigma>3` |

G673's exact Gauss/root-number, proportional-fibre and quotient manipulations provide

\[
\boxed{\sigma=0.}
\tag{8.4}
\]

Hence none of `J=1,...,7` is newly deleted.

The particularly sharp successor target is `J=7`: **any** fixed logarithmic saving in the fully restored original signed linear packet would suffice.

---

## 9. What a successful theorem must now do

The G673 audit eliminates several superficially plausible “signed” mechanisms:

1. **Exact Gauss/root-number reciprocity alone:** exact reassembly, no new log.
2. **Fibre-local proportional centering:** no one-copy proportional main; changing a fibre sum changes the original physical term.
3. **Using `D_n` as a norm:** impossible even on a physical singleton literal fibre.
4. **Ignoring the negative directions and quotienting them out:** the root-number dual norm exactly repays the formal quadratic gain.
5. **Regularizing back to positivity:** restores the `J=8` threshold.

Therefore a real `J<=7` theorem must use arithmetic correlation between **distinct observable slopes and/or distinct hard prime moduli** before positivity.

A sufficient `J=7` theorem would be:

> On every maintained normalized prescribed-seven-window equality cell, with fixed adversarial even `N` and the exact deterministic one-count/root-number/smooth coefficient, prove the original principal-centered hard-prime reciprocal/root-number linear packet is smaller than the Route315 fully restored positive bound by `L^{-sigma}` for some fixed `sigma>0`.

For nonzero affine cells, G646 supplies an additional warning: the natural prime-pair main contains a nontrivial singular series. A successful cross-slope theorem must either cancel that arithmetic main against the actual signed physical coefficient or center by the correct singular-series main before proving the fluctuation saving. Uniform principal centering alone is insufficient there.

This theorem is **OPEN**.

---

## 10. Finite diagnostic

`outputs/G673/check_g673.py` verifies for small prime moduli:

- `sum K_n=0`;
- `||K_n||_2^2=m-1/m`;
- the exact quotient dual ratio `m^2-1`;
- nonvanishing of the singleton centered reciprocal kernel;
- negative invisible directions of the unquotiented `D_n`;
- the signed-gain thresholds (8.3);
- the regularized threshold `J>=8`.

The checker ends with

```text
G673 diagnostic checks: PASS
```

The computation is diagnostic only; Sections 2--8 are algebraic proofs/hostile-certified ledgers.

---

## 11. Claim classification

| claim | G673 status |
|---|---|
| exact slope packet / proportional Gram | **hostile-certified Route314 input** |
| `B_eq=6`, `B_lin,eq<=3` restoration | **hostile-certified Route301 input** |
| positivity-only J=8, J=7 boundary | **hostile-certified Route315 input** |
| nonprincipal Gauss/root-number reassembly (2.4) | **proved_lemma / exact** |
| exact centered reciprocal kernel (3.6) | **proved_lemma / exact** |
| proportional Gram has a free one-copy linear main | **NO / refuted structurally** |
| exact prescribed-J literal slope fibre can be singleton | **proved_lemma** |
| `D_n` controls physical root-number linear packet with finite coefficient-uniform constant | **NO / refuted** |
| quotienting linear-invisible directions creates a log saving | **NO / sharp no-gain lemma (6.2)** |
| normalized root numbers alone supply `L^{-sigma}`, `sigma>0` | **NO** |
| positive repair after signed subtraction improves J threshold | **NO; returns J>=8** |
| prescribed J=7 newly `o(N/L)` | **NO / OPEN** |
| any prescribed J<=7 newly `o(N/L)` | **NO / OPEN** |
| cross-slope/cross-modulus signed covariance theorem | **OPEN** |
| whole U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 12. Provenance

Read directly:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G673.md` — `7020733550455FAD34989E227A63C4F1953847360ACDF4E577ADF23023A79EA6`;
- Route301 — `A4AB7BBFC7D9932FCCB6975177AC4D176247EC023B1A7C6227792CC0123EBF38`;
- Route314 — `CB41895DD3BE4549C0EE1ACC1EBDF2FF5C67E368BB0FA39675F8B4D8B4478729`;
- Route315 — `73D4847AE3A323CFBE8817DF592141ECB0AAA50471918BB4343CD3ADF4BA9141`;
- Route253 — `43E2A30FB44228AFF8979AFF6E4CC87E8F4A06928D5AA394546B524BB478C089`;
- Route291 — `D6EBA859159655B9AEF5DF38C9C175A18A751F3367AA1FC9422DC906F17A18E2`;
- G562 RESULT — `EB0855136AD881C54C71AA38F0AE4196523D912F14328A26C37E96C38496DFEE`;
- G605 RESULT — `840F54149A65FBDF4064B6088CFE3ED57F58AEE4168FA3312C88BEC74440B1A7`;
- G646 RESULT — `993A90F3961877EC06DF354CF6101CD951FFA5D8E6D4B3D13CFF2F48CE1ECFC0`;
- G658 RESULT — `7D04D9E1B0CB1CCC6042CDB63691427E1B94F5F3939D9E4DF8212000AE683744`.

Candidate Route320 was opened **only after** the G673 indefinite/linear calculation had been independently derived:

- Route320 — `AC310628325C6DAC1DC2B49A9B77C5F9FC4C6770F60F3569B63C5EC951E237ED`.

No external result is used positively in the new G673 lemmas. The Gauss/root-number identity is proved directly from finite character orthogonality. A fresh literature probe was comparison-only and supplied no theorem used in the proof.

No target averaging. No Lean/lake. No push.

---

## Parent-facing conclusion

The physical root-number packet **can** be exploited before positivity, but the exact exploitation is a reassembly theorem rather than a saving theorem:

\[
\boxed{
\frac1{n-1}
\sum_{\chi\ne\chi_0}
\tau(\overline\chi)\chi(y)
=
e_n(y)+\frac1{n-1}.
}
\]

After this transform, the original U1 linear packet is simply a centered reciprocal-phase sum over observable slope residues. The proportional Gram is a finer quadratic exact-ratio object with no independent one-copy main. A physical singleton prescribed-`J` slope already has `D_n=0` but nonzero linear contribution, and even the optimal observable quotient repays the apparent quadratic saving in the root-number dual norm.

So G673 does **not** lower the certified threshold below

\[
\boxed{J=8}.
\]

For `J=7`, the remaining target is now especially clean: prove **any fixed logarithmic cancellation across distinct observable slopes/hard-prime moduli in the fully restored original signed linear packet**, with the fixed target, exact one-count and arithmetic main handled correctly.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
