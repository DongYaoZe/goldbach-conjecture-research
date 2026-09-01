# G735 RESULT — H4 exceptional-zero repulsion quantitative component deletion

Date: 2026-09-01  
Durable child: `goldbach-g735-260831`

## Verdict

**QUANTITATIVE ADVANCE / COMPONENT-INTERFACE SHARPENING.** At the hostile-certified H4 cutoff, a single synchronized Landau--Siegel zero forces every other Dirichlet zero occurring in the H4 real-character family a distance

\[
\boxed{
1-\Re\rho\gg_A
\frac{\log\log N}{\sqrt{\log N}}
}
\tag{735.1}
\]

from `1` throughout the polylogarithmic vertical range actually needed by H4.

This has two sharp consequences.

1. Any **source-legally isolated macroscopic one-variable nonexceptional transform** of H4 length `N^{1-o(1)}` receives a decay at least of shape
   \[
   \exp\{-c_A\sqrt{\log N}\log\log N\},
   \]
   hence arbitrary saving in fixed powers of `log N`.
2. The width in (735.1) still tends to zero. It therefore does **not** imply any fixed saving `N^{-epsilon}`.

Applied to the exact G709 unmatched mask ledger:

- **projector-only** (`xi=chi_*`, `eta!=chi_*`): after a future/source-legal extraction of the exceptional projector pole, the remaining macroscopic `n` direction is quantitatively harmless with arbitrary logarithmic saving, on both short-`v` and long-`v` branches. Thus the remaining obstacle here is a **localized fixed-reflection contour/interface theorem**, not insufficient zero-free strength. G735 does not promote the full physical projector-only branch to deleted because that contour separation is not currently supplied by the audited sources.
- **outer-only** (`xi!=chi_*`, `eta=chi_*`): the long physical `n` direction is itself exceptional, and on completed long-`v` blocks the `v` direction is exceptional as well. Deuring--Heilbronn repels the nonexceptional projector label but does not decouple it from the fixed affine reflection. Hence repulsion alone does **not** delete outer-only.
- **matched `chi_*`--`chi_*`**: untouched. The double/triple-pole or finite short exceptional main remains explicit.

So the new frontier is cleaner:

\[
\boxed{
\text{DH supplies enough numerical cancellation for separated nonexceptional labels; the surviving difficulty is H4 fixed-reflection localization and the genuinely exceptional outer main.}
}
\tag{735.2}
\]

**H4 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Certified H4 cutoff

Route357, hostile/source-certified after G692/G698/G699, fixes for the requested precision parameter `A`

\[
R_N=(\log N)^{1/5},\qquad x=N,
\]

with

\[
\beta=5,\quad \rho=5/2,\quad \gamma=15/4,\quad a=1/2000,\quad \kappa=73/20.
\]

The complete restored real-mask conductor family lies below

\[
T_{N,A}=\mathcal Q_NQ_{\partial,A},
\qquad
\mathcal Q_N=e^{R_N^{\rho}}R_N^2,
\]

and therefore

\[
\boxed{
\log T_{N,A}=(1+o_A(1))(\log N)^{1/2}.
}
\tag{735.3}
\]

At this cutoff ordinary Landau--Page leaves at most one primitive real exceptional direction. Call it

\[
\chi_*:=\chi^*_{N,A}
\]

when it exists, with exceptional zero `beta_*`. The inherited KMT bad-zero depth satisfies

\[
\boxed{
1-\beta_*\ll R_N^{-\kappa}
=(\log N)^{-73/100}.
}
\tag{735.4}
\]

Route278 separately hostile-certifies that for any requested `A` the relevant material ratio frequencies can be restricted to

\[
(\log N)^{-J(A)}\le|\tau|\le(\log N)^{D(A)},
\tag{735.5}
\]

with the complementary sectors already arbitrary-log negligible in the complete physical aggregate. Thus only polylogarithmic vertical heights are needed below.

---

## 2. Primary Deuring--Heilbronn theorem used

G735 directly read the current primary source:

Kubra Benli, Shivani Goel, Henry Twiss, Asif Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3 [math.NT], revised 8 January 2026, related DOI `10.1090/proc/17450`.

Their Corollary 1.1 states that for `q>400000`, `T>=4`, if

\[
\mathscr L_q(s)=\prod_{\chi\bmod q}L(s,\chi)
\]

has a real zero

\[
\beta_1>1-\frac1{10\log q},
\]

then every other zero `rho=beta+i gamma`, with `beta>1/2` and `|gamma|<=T`, satisfies

\[
\boxed{
\beta<1-
\frac{
\log\!\left(
\frac{1/16}{(1-\beta_1)(10\log q+\log T+107)}
\right)
}{10\log q+\log T+107}.
}
\tag{735.6}
\]

This is the only new load-bearing external theorem in G735.

For baseline comparison, G735 also directly checked the standard Landau--Page statement in Ford--Maynard--Tao and the KMT primary zero-free/Perron machinery. Those sources support the uniqueness/simple-real-zero framework and the standard fact that a genuinely separated zero-free one-variable Dirichlet transform can be shifted into its zero-free strip. They are not used as fixed-target H4 correlation theorems.

---

## 3. Pairwise common-modulus lemma

Let `psi` be any primitive H4 character distinct from `chi_*`, with

\[
q_\psi\le T_{N,A},
\qquad q_*\le T_{N,A}.
\]

Set

\[
\boxed{
Q=[q_*,q_\psi]\le T_{N,A}^2.
}
\tag{735.7}
\]

Induce both primitive characters to modulus `Q`. Their primitive `L`-zeros remain zeros of the corresponding induced `L`-functions; the finite Euler factors introduced by induction create no zeros near `Re(s)=1`. Thus both the exceptional zero and every zero of `L(s,psi)` occur among zeros of

\[
\mathscr L_Q(s)=\prod_{\chi\bmod Q}L(s,\chi).
\]

Therefore the explicit Deuring--Heilbronn theorem applies **pairwise**. There is no need to form an lcm of the entire H4 character family.

The same theorem also applies to every zero of `L(s,chi_*)` other than the distinguished exceptional zero itself: it is simply “another zero” of the same product.

**Classification:** elementary proved lemma plus the directly read primary theorem.

---

## 4. Explicit H4 repulsion width

Put

\[
L=\log N.
\]

From (735.3) and (735.7),

\[
\log Q\le2\log T_{N,A}=O_A(L^{1/2}).
\tag{735.8}
\]

For the Route278 material heights take

\[
T_\tau\le L^{D(A)},
\]

so

\[
\log T_\tau=O_A(\log L).
\tag{735.9}
\]

Define

\[
H_Q:=10\log Q+\log T_\tau+107.
\]

Then

\[
H_Q=O_A(L^{1/2}).
\tag{735.10}
\]

Write

\[
\delta_*:=1-\beta_*.
\]

Using (735.4),

\[
\delta_*H_Q
\ll_A
L^{-73/100+1/2}
=
L^{-23/100}.
\tag{735.11}
\]

In particular, for sufficiently large `N`, the exceptional zero is close enough to `1` to satisfy the hypothesis of (735.6) at the common modulus `Q`.

Substitution into (735.6) yields

\[
\begin{aligned}
1-\Re\rho
&\ge
\frac{
\log\!\left(\dfrac{1}{16\delta_*H_Q}\right)
}{H_Q}\\
&\gg_A
\frac{\log L}{L^{1/2}}.
\end{aligned}
\]

Thus

\[
\boxed{
1-\Re\rho
\gg_A
\frac{\log\log N}{\sqrt{\log N}}.
}
\tag{735.12}
\]

This holds uniformly, throughout the H4 polylogarithmic material height, for

1. every zero of every primitive H4 character `psi!=chi_*`, and
2. every zero of `L(s,chi_*)` other than `beta_*` itself.

This is stronger by a factor of order `log log N` than the ordinary `1/log T_{N,A}` Landau--Page width.

---

## 5. Arbitrary-log deletion for a separated macroscopic factor

The exact consequence of (735.12) must be stated with a localization guardrail.

Suppose an H4 component has already been transformed by a **separately justified** physical localization/contour argument into a smooth one-variable Dirichlet transform of length

\[
Z=N^{1-o(1)}
\]

whose relevant denominator is `L(s,psi)` with `psi!=chi_*`, or whose logarithmic derivative involves only the nonexceptional zeros covered by (735.12).

Shift only a fixed fraction of the available width

\[
\Delta_N\asymp_A
\frac{\log L}{\sqrt L}.
\]

The geometric factor is

\[
Z^{-\Delta_N}
=
\exp\{-\Delta_N\log Z\}
\le
\boxed{
\exp\{-c_A\sqrt L\log L\}
}.
\tag{735.13}
\]

Standard zero-free-region bounds for `1/L` or `L'/L` on a contour kept a fixed fraction of the zero distance away cost only logarithmic/subexponential conductor-height factors here; `log q=O(\sqrt L)` and the vertical height is polylogarithmic. The gain (735.13) dominates these losses and, for every fixed `B`, satisfies

\[
\exp\{-c_A\sqrt L\log L\}
\ll_{A,B}L^{-B}.
\tag{735.14}
\]

Hence:

\[
\boxed{
\text{every source-legally isolated macroscopic nonexceptional one-variable H4 factor has arbitrary-log saving.}
}
\tag{735.15}
\]

If the global exceptional slot is empty, ordinary Landau--Page already supplies a separated width `\gg L^{-1/2}` at this cutoff, producing `exp(-c\sqrt L)`, which is likewise stronger than any fixed negative power of `log N`.

The role of explicit Deuring--Heilbronn is therefore to sharpen and make uniform the nonexceptional separation **in the presence of** the synchronized exceptional zero.

---

## 6. Fixed-power deletion is not supplied

Despite (735.13), the contour displacement is

\[
\Delta_N\asymp
\frac{\log L}{\sqrt L}=o(1).
\]

Even at full scale `Z\asymp N`, this produces

\[
Z^{-\Delta_N}=N^{-o(1)},
\]

not `N^{-epsilon}` for a fixed positive `epsilon`.

Therefore

\[
\boxed{
\text{the current Route357 exceptional depth + explicit DH repulsion gives arbitrary-log but no uniform fixed-power saving.}
}
\tag{735.16}
\]

This is a scale obstruction, not a weakness of constants in Corollary 1.1. Any theorem producing a fixed H4 power by this route would require additional information forcing a zero-free width bounded below by a positive constant, or another independent power-saving mechanism.

---

## 7. Exact G709 unmatched ledger

G709's synchronized real-mask character labels are

\[
(\xi,\eta),
\]

with

\[
\text{projector: }-rac{L'(s-i\tau,\xi)}{L(s+i\tau,\xi)},
\qquad
\text{moving }n:\frac1{L(s,\eta)},
\]

and on a completed long-`v` block another `1/L(s,eta)` factor.

Its exact pole-order ledger is

\[
\begin{array}{c|c|c|c}
\xi&\eta&\text{short finite }v&\text{completed long }V\\ \hline
\chi_*&\chi_*&2&3\\
\chi_*&\ne\chi_*&1&1\\
\ne\chi_*&\chi_*&1&2\\
\ne\chi_*&\ne\chi_*&0&0.
\end{array}
\tag{735.17}
\]

The task asks specifically whether the strengthened zero-free region deletes the two unmatched middle rows.

---

## 8. Projector-only row: numerical obstruction removed, localization obstruction remains

Take

\[
\boxed{
\xi=\chi_*,\qquad \eta\ne\chi_*.
}
\tag{735.18}
\]

The projector carries the only exceptional pole. The physical moving outer labels are nonexceptional `eta`.

### 8.1 If the projector pole is legally isolated

Suppose a future theorem justifies extracting the `chi_*` projector residue from the **literal localized H4 fixed-reflection kernel**, with the physical endpoint, gcd mask, one-count structure and ratio/factor localizers retained.

After that extraction, the surviving `n` direction contains

\[
\mu(n)\eta(n),
\]

and on the H4 bulk its length is macroscopic:

\[
Y=N^{1-o(1)}.
\]

By (735.12)--(735.15), this `n` transform is arbitrary-log negligible.

This is true whether the target-coprime `v` block is long or finite/short. In particular, the short-`v` branch does **not** create a new quantitative zero-free obstruction for projector-only: the long `n` variable is enough.

On a legally completed long-`v` transform, its label is also `eta`, so it enjoys the same repulsion; this only strengthens the conclusion.

Thus:

\[
\boxed{
\text{conditional on source-legal projector-pole isolation, projector-only is quantitatively deletable with arbitrary-log saving.}
}
\tag{735.19}
\]

### 8.2 Why this is not yet a complete component deletion

The exact G709 auxiliary term contains

\[
Q_{\chi_*,\tau}(c_h-a_hvn)
\]

inside the physical two-variable fixed-target sum. G709 itself explicitly classifies its pole table as a global Dirichlet-series ledger and does not claim that present literature supplies the localized contour shifts.

The primary Deuring--Heilbronn theorem is a zero-location theorem. It does not separate the affine reflection `c_h-a_hvn`, and it does not prove a fixed-target H4 residue theorem with the required remainder.

Therefore G735 does **not** state

`complete physical projector-only contribution = O_A(XY log^{-A} N)`.

The source-safe conclusion is sharper and narrower:

\[
\boxed{
\text{projector-only is reduced to a localization/decoupling theorem; insufficient zero-free width is no longer the issue.}
}
\tag{735.20}
\]

This is the main positive component-level advance of G735.

---

## 9. Outer-only row: Deuring--Heilbronn does not delete it

Take

\[
\boxed{
\xi\ne\chi_*,\qquad \eta=\chi_*.
}
\tag{735.21}
\]

Here the physical moving `n` direction is exactly

\[
\mu(n)\chi_*(n),
\]

whose global transform is `1/L(s,chi_*)` and therefore has the exceptional pole.

- On the finite short-`v` branch, the only macroscopic moving outer variable `n` is exceptional.
- On a completed long-`v` branch, both `n` and `v` carry the exceptional `mu chi_*` direction.

The projector label `xi` is nonexceptional and is strongly repelled by (735.12). But that label occurs inside the reflected projector coefficient

\[
Q_{\xi,\tau}(c_h-a_hvn).
\]

No primary source read in G735 turns this zero-free information into a legal factorization of the full fixed-target affine sum. Even if the nonexceptional projector could be isolated and bounded, the explicit exceptional outer pole(s) would remain.

Hence

\[
\boxed{
\text{Deuring--Heilbronn repulsion alone does not delete the outer-only row.}
}
\tag{735.22}
\]

The outer-only branch remains an explicit exceptional H4 theorem target.

---

## 10. Matched exceptional row is deliberately untouched

For

\[
\xi=\eta=\chi_*,
\]

G735 performs no deletion. It preserves G709's matched exceptional structure:

- short finite-`v`: the synchronized matched exceptional main remains explicit;
- completed long-`v`: the synchronized triple-pole continuation remains a theorem target;
- Route361's finite `z=un` compression remains an exact short-branch structural reduction, not a cancellation theorem.

No zero-repulsion estimate is spent against the distinguished exceptional zero itself.

---

## 11. Why this does not close the generic nonexceptional H4 core

Equation (735.12) is strong zero information but does not prove a theorem for an arbitrary coupled H4 fixed-target convolution.

The project has hostile-certified that the physical ratio projector, outer Möbius signs, affine reflection, gcd masks, endpoints and one-count structure are coupled. A generic positive norm or an unjustified contour separation can spend the signed structure at the critical scale.

Thus G735 does **not** infer a whole-H4 bound from the statement “all nonexceptional `L`-functions are zero-free in a strong strip.” That implication is valid only after an H4 factor has genuinely been separated into a one-variable transform.

---

## 12. Claim classification

| Claim | G735 classification |
|---|---|
| Route357 global cutoff and one exceptional label | **hostile/source-certified imported input** |
| Route278 polylog material `tau` range | **hostile-certified imported input** |
| G709 synchronized `(xi,eta)` pole table | **frozen proved project algebra** |
| Benli--Goel--Twiss--Zaman Cor. 1.1 | **primary literature, current v3 directly read** |
| common-modulus `Q=[q_*,q_psi]<=T_{N,A}^2` | **proved lemma** |
| repulsion width `(log log N)/sqrt(log N)` | **proved consequence** |
| same repulsion for nonexceptional zeros of `L(s,chi_*)` | **proved consequence of “another zero” clause** |
| arbitrary-log saving for source-legally isolated macroscopic nonexceptional factor | **proved analytic/interface lemma** |
| fixed `N^{-epsilon}` from this width | **NO / scale calculation refutes implication** |
| projector-only arbitrary-log after legal projector residue | **proved conditional interface consequence** |
| complete physical projector-only deletion | **OPEN** |
| outer-only deletion by DH alone | **NO / OPEN** |
| matched exceptional main | **untouched / OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Primary/project provenance

Project files directly used:

- `00_RESEARCH_PROTOCOL.md` SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G735.md` SHA-256 `87aba08c6c9351c928c17494e44304cc4fb729b1001a2e9d5248123ca74cd958`
- Route357 SHA-256 `830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`
- Route361 SHA-256 `a213eebb51c3f8f21ab97b31351d894ab70f2dda245b73b07402d3908334b4b9`
- Route278 SHA-256 `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`
- G709 RESULT SHA-256 `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`
- G499 RESULT SHA-256 `dbcaa04a41b1c8bc25c872ce8a3a4f715ea7a1054554cdc75b210771dce7b9a6`
- G572 RESULT SHA-256 `cac2ce76dbd141fe9f58ba4b7da6e13c27613034860ce773607fd25db1458ceb`
- G639 RESULT SHA-256 `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`
- G630 RESULT SHA-256 `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`
- G610 RESULT SHA-256 `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`
- Route261 SHA-256 `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`
- Route250 SHA-256 `7089255c325322fba4b6a4f85ec207b8d00346c035fcd3800cb95d3894750e34`

Primary local sources directly read:

- Ford--Maynard--Tao Landau--Page text SHA-256 `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`
- KMT `linnik.tex` SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`
- Menon `MAIN.tex` SHA-256 `8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`

Current primary web source directly read:

- Benli--Goel--Twiss--Zaman, arXiv:2410.06082v3, revised 2026-01-08, especially Corollary 1.1 and Theorem 1.3.

No withdrawn/corrected theorem is used positively.

---

## Bottom line

G735 answers the quantitative question cleanly:

\[
\boxed{
\text{one H4 exceptional zero repels every other relevant zero far enough for arbitrary-log decay on any genuinely separated macroscopic factor, but not far enough for a fixed power of }N.
}
\]

This **does not** by itself solve the fixed-target affine H4 interface. It does, however, remove one ambiguity from the unmatched frontier:

- projector-only no longer needs a stronger zero-free theorem; it needs a legal localized projector-pole separation/decoupling theorem;
- outer-only still contains genuinely exceptional moving variables and is not a DH deletion;
- the matched exceptional main remains explicit.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
