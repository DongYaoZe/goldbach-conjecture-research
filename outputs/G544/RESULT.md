# G544 RESULT — blind end-to-end duplicate of the M1 full-covariance induced-conductor projection

Date: 2026-08-31
Status: **REPAIR — G531 core low-conductor conclusion is independently validated and strengthened to the genuinely full numerator-gcd covariance. No M1 deletion. Goldbach OPEN.**

Blind provisional SHA-256:

`6ABB62DECAF127DD750658C357726A8E78773C285CA1D9C12950DF69E4ACB088`

## Final verdict

\[
\boxed{\textbf{REPAIR}}
\]

The central G531 claim is correct:

> the apparent `d<K` primitive-conductor obstruction is created by detaching a positive product energy before the induced characters are projected inside the actual q-dependent covariance.

Independently, before reading G531, G544 derived

\[
\boxed{
|\mathcal D_{d,\psi}^{nr}|
\ll XYd^{-1/2}N^{o(1)}
}
\tag{544.1}
\]

for one primitive character `psi mod d`, and hence

\[
\boxed{
\mathcal D_D^{nr}
\ll XYD^{3/2}N^{o(1)}
}
\tag{544.2}
\]

on a dyadic conductor block `d~D`. Therefore

\[
\boxed{
\mathcal D_{2\le d<K}^{nr}
\ll XYK^{3/2}N^{o(1)}
=QH^2K^{3/2}N^{o(1)}.
}
\tag{544.3}
\]

Since

\[
Q=N^{1/2},\qquad H,K<N^{1/12+o(1)},
\]

the ratio to the raw critical covariance `Q^2H` is

\[
\boxed{
\frac{HK^{3/2}}Q
\le N^{-7/24+o(1)}.
}
\tag{544.4}
\]

So the complete former low-conductor band is not a physical M1 obstruction.

The reason for the **REPAIR rather than literal PASS** is a scope issue in G531's written proof. Its displayed main projection `(531.2)`--`(531.6)` uses the primitive/unit numerator specialization

\[
c_s(Nh)=\mu(s),
\]

and its later discussion explicitly places nonunit numerator sectors into separate project components. Thus the literal phrase “whole full covariance” is stronger than what those displayed formulas prove.

G544 closes that gap. For arbitrary numerator

\[
A=Nh,
\]

the exact induced Gauss factor is

\[
\boxed{
G_{ds}(\chi_{\psi,s};A)
=c_s(A)\psi(s)\overline{\psi(A)}\tau_d(\psi),
}
\tag{544.5}
\]

with zero when `(A,d)>1`. If `s` is squarefree and

\[
g=(A,s),
\]

then

\[
\boxed{c_s(A)=\mu(s/g)\phi(g).}
\tag{544.6}
\]

Writing `s=gv`, the extra `phi(g)` cancels **exactly** against the `phi(g)` inside the Fourier denominator `phi(ds)`. After grouping by `g|Nh`, the whole lift family still has weight

\[
\boxed{
\sum_{s:ds\sim Q}
\frac{|G_{ds}(\chi_{\psi,s};Nh)|}{\phi(ds)}
\ll d^{-1/2}N^{o(1)}.
}
\tag{544.7}
\]

Thus the same bound `(544.1)` is valid with all numerator-gcd layers, inducing-cofactor exclusions, nonunit support restrictions, fixed adversarial target dependence and q-dependent complementary `(h,t_2)` packet retained.

So G531's physical conclusion survives completely after a local theorem-scope repair and becomes stronger: **the induced low-conductor projection is genuinely end-to-end on the full covariance, not merely on the primitive numerator subpacket.**

What remains open is the high-conductor signed/subcritical theorem. The already-audited large-sieve side reaches the raw critical `Q^2H` scale but no `K^{-eta}` or adequate arbitrary-log improvement. M1 and Goldbach remain OPEN.

---

## 1. Blindness certificate

G544 obeyed the task's blind gate.

Before `PROVISIONAL.md` was frozen read-only, G544 did **not** read:

- G531;
- Route230;
- Route233;
- Route234;
- any synthesis derived from G531.

The blind inputs were only:

- `00_RESEARCH_PROTOCOL.md`;
- Route207;
- G496;
- G497;
- G511;
- G512;
- G514;
- exact induced-character/Gauss identities already present in that pre-G531 infrastructure.

The independent provisional was then frozen read-only with SHA-256

`6ABB62DECAF127DD750658C357726A8E78773C285CA1D9C12950DF69E4ACB088`.

Only after that fence were G531 and Routes230/233/234 opened.

The blind provisional already contained the one-character scale, dyadic block scale, whole low-conductor deletion, numerator-gcd repair, exceptional-character treatment and high-conductor splice appearing below.

---

## 2. Exact M1 geometry

On a strict nonresonant M1 cell,

\[
Q=N^{1/2},\qquad X=PT_1=QK,\qquad Y=HT_2,\qquad K=H/T_2.
\]

Therefore

\[
\boxed{XY=QH^2.}
\tag{544.8}
\]

Route207/G496 gives the centered physical covariance

\[
\boxed{
\mathcal D_{nr}
=\sum_{q\asymp Q}\mu(q)
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
\Delta_q(a)B_q(a).
}
\tag{544.9}
\]

The principal/Ramanujan packet is already separated, and the exact resonance `t_2|h` is already deleted by the pre-G531 infrastructure.

G496's detached positive product variance produces the formal low-conductor obstruction `E_<K`. G544 instead returns to `(544.9)` before the separate positive Cauchy step.

---

## 3. Fourier expansion for arbitrary numerator

Set

\[
A=Nh,\qquad u=pt_1t_2.
\]

The physical reciprocal packet has `(u,q)=1`. Fourier inversion on the unit group is exact for **every integer A**:

\[
\boxed{
 e_q(A\bar u)
=\frac1{\phi(q)}
\sum_{\chi\bmod q}G_q(\chi;A)\chi(u),
}
\tag{544.10}
\]

where

\[
G_q(\chi;A)
=\sum_{x\bmod q}^{*}\chi(x)e_q(Ax).
\tag{544.11}
\]

No assumption `(A,q)=1` is needed for `(544.10)`.

Because the physical outer coefficient is `mu(q)`, contributing q are squarefree.

---

## 4. General induced-character Gauss law

Let

\[
q=ds,\qquad (d,s)=1,
\]

and let `chi mod q` be induced from a primitive nonprincipal character `psi mod d`.

CRT gives

\[
\boxed{
G_{ds}(\chi;A)
=c_s(A)\psi(s)\overline{\psi(A)}\tau_d(\psi).
}
\tag{544.12}
\]

The extension convention makes the right side zero if `(A,d)>1`. For primitive `psi`,

\[
\boxed{|\tau_d(\psi)|=\sqrt d.}
\tag{544.13}
\]

If `s` is squarefree and `g=(A,s)`, then

\[
\boxed{c_s(A)=\mu(s/g)\phi(g).}
\tag{544.14}
\]

This is the exact identity needed for the task's numerator-gcd audit. G531 uses only the special primitive-numerator case `g=1` in its displayed main formula.

---

## 5. Exact cancellation of the lift numerator-gcd enlargement

Fix `d`, primitive `psi mod d`, and one physical tuple `(p,t_1,h,t_2)`. Only lifts `s` satisfying the physical local exclusions occur. In particular `(s,pt_1t_2)=1`; this restriction can only reduce an upper bound.

Using `(544.12)`--`(544.14)`,

\[
\frac{|G_{ds}(\chi;A)|}{\phi(ds)}
=
\frac{\sqrt d\,\phi((A,s))}{\phi(d)\phi(s)}.
\tag{544.15}
\]

Write

\[
s=gv,\qquad g=(A,s).
\]

Squarefreeness gives

\[
\phi(s)=\phi(g)\phi(v),
\]

hence

\[
\boxed{
\frac{|G_{ds}(\chi;A)|}{\phi(ds)}
=rac{\sqrt d}{\phi(d)\phi(v)}.
}
\tag{544.16}
\]

The entire numerator-gcd factor is gone.

Summing `ds~Q` and grouping by squarefree `g|A`,

\[
\sum_s\frac{|G_{ds}(\chi;A)|}{\phi(ds)}
\ll
\frac{\sqrt d}{\phi(d)}
\sum_{g|A}
\sum_{v\asymp Q/(dg)}
\frac{\mu^2(v)}{\phi(v)}.
\tag{544.17}
\]

Uniformly,

\[
\sum_{v\asymp V}\frac{\mu^2(v)}{\phi(v)}=N^{o(1)},
\qquad
\tau(A)=\tau(Nh)=N^{o(1)},
\qquad
\frac d{\phi(d)}=N^{o(1)}.
\]

Therefore

\[
\boxed{
\sum_{s:ds\sim Q}
\frac{|G_{ds}(\chi;Nh)|}{\phi(ds)}
\ll d^{-1/2}N^{o(1)}.
}
\tag{544.18}
\]

If `(Nh,d)>1`, the primitive Gauss term is zero, so such numerator-gcd states are easier still.

This is the main repair to the literal G531 proof scope.

---

## 6. The q-dependent complementary packet remains legal

For an induced character,

\[
\chi(n)=\psi(n)1_{(n,s)=1}.
\]

Consequently the actual `p,t_1` transforms and the complementary `(h,t_2)` packet depend on `s=q/d` through exact local exclusions, moving weights and the physical nonresonant selector.

G544 never replaces this packet by a detached universal positive energy in the low range. For each physical tuple the allowed-lift condition merely removes s from `(544.17)`, while the numerator dependence is already handled exactly by `(544.16)`.

Using only the legal dyadic/tensor `L^1` envelopes

\[
\sum_{p,t_1}|a_{p,t_1}|\ll XN^{o(1)},
\qquad
\sum_{h,t_2}^{nr}|b_{h,t_2}|\ll YN^{o(1)},
\tag{544.19}
\]

we obtain for one fixed primitive character

\[
\boxed{
|\mathcal D_{d,\psi}^{nr}|
\ll XYd^{-1/2}N^{o(1)}.
}
\tag{544.20}
\]

No cancellation in `psi(s)`, `mu(d)`, the prime-character sums, or the complementary packet is claimed or needed.

---

## 7. Dyadic conductor blocks and the low spectrum

The number of primitive characters over `d~D` is at most

\[
\sum_{d\asymp D}\phi(d)\ll D^2.
\]

Therefore `(544.20)` gives

\[
\boxed{
\mathcal D_D^{nr}
\ll XYD^{3/2}N^{o(1)}.
}
\tag{544.21}
\]

Summing dyadically over `2<=d<K`,

\[
\boxed{
\mathcal D_{2\le d<K}^{nr}
\ll XYK^{3/2}N^{o(1)}.
}
\tag{544.22}
\]

With `XY=QH^2`,

\[
\frac{\mathcal D_{2\le d<K}^{nr}}{Q^2H}
\ll
\frac{HK^{3/2}}Q N^{o(1)}.
\tag{544.23}
\]

At the hostile M1 top,

\[
H,K\le N^{1/12+o(1)},
\]

so

\[
\boxed{
\frac{HK^{3/2}}Q
\le N^{-7/24+o(1)}.
}
\tag{544.24}
\]

This independently reproduces the G531 margin.

The same block estimate gives the wider linear frontier

\[
\boxed{
D_{lin}=\left(\frac QH\right)^{2/3},
}
\tag{544.25}
\]

below which any fixed-margin block is power-small. At the hostile top

\[
\log_ND_{lin}\ge\frac5{18},
\]

far above

\[
\log_NK<\frac1{12}.
\]

Thus the repaired low-conductor band lies deeply inside the linear projection range.

---

## 8. Principal, nonunits and fixed-target dependence

### Principal conductor

`d=1` is not part of `(544.22)`. Principal centering removes it from the covariance, and Route207/G496 gives the separate Ramanujan packet

\[
\ll QH^2N^{o(1)},
\]

fixed-power below `Q^2H`.

### Nonunits in `u=pt_1t_2`

The physical inverse requires `(u,q)=1`. A prime factor of d in u is killed by the primitive character extended by zero; a prime factor of s in u is removed by the induced local condition. These restrictions are exact and never enlarge `(544.18)`.

### Numerator gcd

G544 makes no hidden primitive-numerator assumption:

- `(Nh,d)>1` annihilates the primitive Gauss factor;
- `(Nh,s)>1` is included through the Ramanujan factor and the exact cancellation `(544.16)`.

The fixed adversarial target N enters through `g|Nh`. The divisor bound is `N^{o(1)}` uniformly; there is no target averaging.

This is the specific end-to-end repair missing from G531's displayed unit-packet proof.

---

## 9. Exceptional real/quadratic characters

The low-conductor argument uses only the exact Gauss magnitude `sqrt(d)` and an absolute count of primitive characters.

Therefore real, quadratic, Landau--Page exceptional, or Siegel-zero-type characters obey the same `(544.20)` with no zero-free theorem.

For a single exceptional conductor `d_0`, even the crude per-character bound gives

\[
\frac{|\mathcal D_{exc}|}{Q^2H}
\ll
\frac{H}{Q\sqrt{d_0}}N^{o(1)}
\le N^{-5/12+o(1)}.
\tag{544.26}
\]

But uniqueness is not the reason for smallness; the whole low spectrum is already small by `(544.24)`.

Primitive conductors incompatible with squarefree q never occur. In particular squareful conductors, quadratic conductors carrying a mandatory factor 4, and nominal even squarefree conductors whose characters are actually induced from the odd part cannot create an omitted physical sector.

G544 therefore confirms G531's exceptional-character conclusion and removes its dependence on restricting to the unit numerator subpacket.

---

## 10. Exact low/high splice

The conductor spectrum may be partitioned disjointly as

1. `d=1`: principal/Ramanujan packet;
2. `2<=d<K`: linearly projected by `(544.22)`;
3. `d>=K`: already-audited primitive-large-sieve side.

For `d>=K`, G496/G512 proves

\[
V_A^{d\ge K}\ll QX N^{o(1)},
\]

and the exact nonresonant complementary energy is

\[
V_B\ll Q^2Y N^{o(1)}.
\]

Hence

\[
\boxed{
(V_A^{d\ge K})^{1/2}V_B^{1/2}
\ll Q^2H N^{o(1)}.
}
\tag{544.27}
\]

The boundary convention `d<K` / `d>=K` gives no overlap and no gap.

Alternatively one may use the stronger G531 split at `D_lin`: project linearly up to a fixed margin below `D_lin`, then use the large sieve above it. Since `D_lin>>K`, the high large-sieve theorem is already valid throughout that remaining range. This also recovers the raw critical covariance.

Thus the high-conductor coverage is genuine.

What it does **not** do is produce a subcritical theorem.

---

## 11. What is an artifact and what still remains

G496's

\[
\mathcal E_{<K}
\]

is a real obstruction to an architecture that first squares the product transform and sums induced copies positively. That operation loses the Gauss normalization and its correlation with the exact q-dependent complementary packet.

Before that Cauchy step, the same induced family has lift weight only

\[
d^{-1/2}N^{o(1)}
\]

per primitive character. The whole low spectrum is therefore power-small.

Hence:

\[
\boxed{
\text{the previous low-conductor obstruction is an artifact of premature positive energy.}
}
\]

The genuine remaining wall is high conductor / full determinant / signed covariance cancellation. The existing large-sieve side gives only

\[
Q^2H N^{o(1)},
\]

whereas final M1 deletion still requires, on fixed-power K cells, something like

\[
\boxed{
\mathcal D_{high}^{nr}
\ll Q^2H K^{-\eta}N^{o(1)}
}
\tag{544.28}
\]

for some fixed `eta>0`, or sufficient arbitrary-log saving in the subpower regime after all Route125 logarithmic restoration.

G514's determinant coordinate

\[
ab-qr=N
\]

is an equivalent surviving interface. G544 proves no theorem below the critical scale there.

M1 remains OPEN. Binary Goldbach remains OPEN.

---

## 12. Comparison with G531

### Independently matched

G544 independently recovered before opening G531:

- the decisive primitive Gauss size `sqrt(d)`, not `sqrt(q)`;
- one-character scale `XY/sqrt(d)`;
- dyadic conductor scale `XY D^(3/2)`;
- whole `d<K` bound `XY K^(3/2)`;
- hostile-top relative margin `N^(-7/24+o(1))`;
- harmless real/quadratic/exceptional low sectors;
- exact high-conductor large-sieve splice;
- the conclusion that `E_<K` is an architecture artifact rather than the physical M1 wall.

### Repair required

G531's main displayed component `(531.2)` uses

\[
\overline{\psi(N)}\mathcal C_{ds,\psi}^{nr}
\]

with induced local restrictions corresponding to the primitive/unit numerator case. Its proof invokes

\[
\tau_{ds}(\chi)=\mu(s)\psi(s)\tau_d(\psi),
\]

which is the `A=1` / unit-numerator specialization. In its exceptional-case discussion, G531 explicitly says nonunit numerator sectors are separate project components.

Therefore the phrase “whole full covariance” is not literally proved there without an additional numerator-gcd ledger.

G544 supplies exactly that ledger through `(544.12)`--`(544.18)`. The repaired theorem has the same final exponent and is actually stronger because the general numerator-gcd states satisfy the same one-character bound.

### Classification scope

The G544 `REPAIR` classification concerns the induced-conductor/full-covariance claim requested by `tasks/G544.md`. It does not certify every auxiliary zero-free-range statement later developed in G531.

---

## 13. PowerShell-only checker

Because the task explicitly prohibited Python and git, G544 used `CHECKER.ps1` only.

The final reduced grid passed:

- `228` induced Gauss/Ramanujan identity cases;
- maximum complex numerical error `5.57402725057882E-14`;
- numerator/lift gcd local cancellation
  \[
  |c_s(A)|/\phi(s)=1/\phi(s/g)
  \]
  on the tested squarefree lifts;
- hostile-top exponent `-7/24`.

The two initial larger PowerShell grids timed out without producing a mathematical failure; the reduced exact grid then completed successfully.

---

## 14. Source provenance

Blind-stage source hashes:

- G544 task: `6C04F8C416B5978D076578745B73B926CEFC2987CBB9D096A8A5D566E12EEEC8`
- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Route207: `DBF34C4CA0DE5B2AE0DB1BCA1B498EE7F3103ACEFDC402568DC0D7871CCD429D`
- G496 RESULT: `E7833AF41BC74EB4E419738C1CA8CE2CB423037C9DED5B50D8F1EF6297BD6887`
- G497 RESULT: `E0A220EC043347E408935EDEFA55FD43631AAABE73078E933CCB3DFEDABCC0D1`
- G511 RESULT: `77C80ED8A5A5716BA1A9119ABB1AE1DF022A7000217E66CF11490B6499C271B5`
- G512 RESULT: `BA26878353CCBB8C52C29B1A15ED74E542490E0FDB0077734CE0DD818ED04CC5`
- G514 RESULT: `3AAE7CB86F0C85BCD28249205529C1BDAA50A2BABACDADE41E0D89230D279BB6`

Post-freeze comparison hashes from Local Shell reads:

- G531 RESULT: `9BD24833172934F394E5147C90F504B86B517BAEC71332EA3088E487EEE21497`
- G531 TRACE: `8FD96BE4AA72AA7D447EA5BD7F3092033C399230CF9C832AE5BAEBAD07039161`
- Route230: `F5DBFA5F02647AED42627FE97DA7403EC83A93FB8447D272513C65C9EAB3175E`
- Route233: `95556F740DD0D980C9F4B5D07333C2DC6301F2A33AB35DE6F26E8B1B4A38EB3A`
- Route234: `64AE8BD059F1DB1C45C4201F7BF74B02D9D90DD29C1A4D66E75BA32DCE522CA7`

---

## 15. Final classification table

| Claim | G544 verdict |
|---|---|
| G531 core `d<K` projection mechanism | **PASS** |
| literal G531 unit-numerator induced formula | **PASS on its stated packet** |
| literal claim that displayed G531 proof covers the whole numerator-gcd covariance | **REPAIR required** |
| general induced Gauss/Ramanujan formula | **proved + finite checked** |
| q-dependent `(h,t_2)` packet can remain inside linear projection | **PASS** |
| inducing-cofactor local exclusions cause a power loss | **NO** |
| numerator gcd with s causes a power loss | **NO; exact phi(g) cancellation** |
| numerator gcd with d | **primitive Gauss component vanishes** |
| one-character `XY/sqrt(d)` | **PASS / proved** |
| dyadic `XY D^(3/2)` | **PASS / proved** |
| whole `2<=d<K` spectrum | **fixed-power negligible** |
| hostile-top low-spectrum margin | **`N^(-7/24+o(1))`** |
| exceptional real/quadratic low characters | **harmless without zero-free input** |
| incompatible primitive conductors | **absent from squarefree-q family** |
| high conductor coverage by audited large sieve | **PASS at critical power** |
| low/high double counting or gap | **none** |
| raw critical covariance after repaired split | **recovered** |
| high-conductor `K^-eta` theorem | **OPEN** |
| M1 deletion | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

G531 found the right mechanism. G544 independently reproduces its key exponents and confirms that the low primitive-conductor spectrum disappears **before** positive Cauchy. The only substantive repair is to make the phrase “full covariance” literal: replace the primitive-numerator Gauss specialization by the general Ramanujan-factor identity `(544.12)` and retain all numerator gcd states. That repair costs no power and in fact yields the same `XY/sqrt(d)` estimate uniformly.

Accordingly the maintained M1 obstruction should move away from `E_<K`: the hard problem is the high-conductor / high-order / full-determinant signed component below the critical `Q^2H` wall.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
