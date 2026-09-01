# G735 TRACE — H4 exceptional-zero repulsion quantitative component deletion

Date: 2026-09-01
Durable child: `goldbach-g735-260831`
Logical session: `s_6c8666559b183f1a29b9fb4d`

## 0. Protocol and scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G735.md`. The task is not STRICT BLIND. I nevertheless use only frozen/hash-validated project results as certified inputs. No target averaging is introduced. No Lean/lake. No push. Writes are confined to `outputs/G735`.

Task objective: exploit the Route357 fact that the full H4 real-character family has at most one global exceptional direction at cutoff `T_{N,A}`, and determine quantitatively what this forces for every other Dirichlet `L`-function. In particular test arbitrary-log versus fixed-power deletion for G709's unmatched projector-only / outer-only long/short mask components, while leaving the matched exceptional main untouched.

## 1. Certified project inputs read

### 1.1 Route357 cutoff synchronization

Read `synthesis/PARENT_ROUTE_357_hostile_certified_H4_exceptional_scale_sync.md`, SHA-256

`830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`.

It fixes, for requested H4 precision `A`,

\[
R_N=(\log N)^{1/5},\qquad x=N,
\]

and

\[
\beta=5,\quad \rho=5/2,\quad \gamma=15/4,\quad a=1/2000,\quad \kappa=73/20.
\]

The complete real-mask conductor family lies below

\[
T_{N,A}=\mathcal Q_N Q_{\partial,A},\qquad
\mathcal Q_N=e^{R_N^\rho}R_N^2,
\]

with

\[
\log T_{N,A}=(1+o_A(1))R_N^{5/2}
=(1+o_A(1))(\log N)^{1/2}.
\]

The inherited KMT bad-zero depth is

\[
1-\beta_*\ll R_N^{-\kappa}
=(\log N)^{-73/100}.
\tag{T1}
\]

Ordinary Landau--Page therefore gives at most one global primitive real exceptional label `chi_* = chi^*_{N,A}` over the whole H4 auxiliary family.

### 1.2 Route278 material tau range

Read `synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md`, SHA-256

`38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`.

For every requested `A`, the complete heavy-H4 contribution from very small and very large material frequencies is already arbitrary-log negligible. The surviving band is

\[
(\log N)^{-J(A)}\le |\tau|\le (\log N)^{D(A)}.
\tag{T2}
\]

Thus the vertical heights required by the H4 ratio transform are only polylogarithmic in `N`.

### 1.3 G709 exact unmatched pole ledger

Read frozen `outputs/G709/RESULT.md`, SHA-256

`7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`.

For a real auxiliary mask term the exact ordered labels are `(xi,eta)`, where the projector uses

\[
-\frac{L'(s-i\tau,\xi)}{L(s+i\tau,\xi)},
\]

while moving `n` and completed long-`v` use `1/L(s,eta)`. Its synchronized pole table is

\[
\begin{array}{c|c|c|c}
\xi&\eta&\text{finite short-}v&\text{completed long-}V\\ \hline
\chi_*&\chi_*&2&3\\
\chi_*&\ne\chi_*&1&1\\
\ne\chi_*&\chi_*&1&2\\
\ne\chi_*&\ne\chi_*&0&0.
\end{array}
\tag{T3}
\]

G709 explicitly warns that this is a global Dirichlet-series pole ledger. It does not itself prove that the corresponding localized H4 contour shifts are legal.

The two unmatched classes are therefore:

- projector-only: `xi=chi_*`, `eta!=chi_*`;
- outer-only: `xi!=chi_*`, `eta=chi_*`.

### 1.4 Short exceptional compression

Read `synthesis/PARENT_ROUTE_361_hostile_certified_H4_short_exceptional_z.md`, SHA-256

`a213eebb51c3f8f21ab97b31351d894ab70f2dda245b73b07402d3908334b4b9`.

On the coherent short branch the physical family compresses to a finite one-dimensional `z=un` sum. Divisor-switch Möbius signs do not cancel, and the apparent independent `g_h^{-i tau}` phase disappears algebraically. Hence a short-`v` branch cannot be declared small merely because `v` itself has little length.

### 1.5 H4 scales and localization guardrails

Read frozen G499/G572/G639/G630/G610 and Route261/Route250. Relevant points:

- `X,B=N^{o(1)}` and the surviving `n` direction is macroscopic (`Y=N^{1-o(1)}` on the H4 bulk).
- formal `1/L` or `-L'/L` poles are not automatically localized contour theorems;
- the physical fixed-reflection kernel and exact endpoint/gcd/mask weights must remain present;
- a global Dirichlet-series pole identity cannot be promoted to a uniform asymptotic on an arbitrarily short moving block.

Hashes recorded during the audit:

- G499 RESULT: `dbcaa04a41b1c8bc25c872ce8a3a4f715ea7a1054554cdc75b210771dce7b9a6`
- G572 RESULT: `cac2ce76dbd141fe9f58ba4b7da6e13c27613034860ce773607fd25db1458ceb`
- G639 RESULT: `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`
- G630 RESULT: `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`
- G610 RESULT: `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`
- Route261: `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`
- Route250: `7089255c325322fba4b6a4f85ec207b8d00346c035fcd3800cb95d3894750e34`

## 2. Primary sources read directly

### 2.1 Benli--Goel--Twiss--Zaman, explicit Deuring--Heilbronn

Directly read current arXiv HTML for

Kubra Benli, Shivani Goel, Henry Twiss, Asif Zaman,
*Explicit Deuring-Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3 [math.NT], revised 8 Jan 2026; related DOI `10.1090/proc/17450`.

The current v3 Corollary 1.1 says: for `q>400000`, `T>=4`, if

\[
\mathscr L_q(s)=\prod_{\chi\bmod q}L(s,\chi)
\]

has a real zero

\[
\beta_1>1-\frac1{10\log q},
\]

then every other zero `rho=beta+i gamma` with `beta>1/2`, `|gamma|<=T` satisfies

\[
\beta<1-
\frac{\log\!\left(
\dfrac{1/16}{(1-\beta_1)(10\log q+\log T+107)}
\right)}
{10\log q+\log T+107}.
\tag{T4}
\]

This is the load-bearing quantitative repulsion input.

### 2.2 Ford--Maynard--Tao Landau--Page source

Read `outputs/G692/sources/landau_page/ford_maynard_tao_1511.04468.txt`, SHA-256

`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Lemma 2.1 supplies the standard uniqueness/type alternative: outside a width comparable to `1/log(Q(1+|t|))`, a near-one zero must be the unique quadratic exceptional character at cutoff `Q`.

### 2.3 KMT primary source

Read `outputs/G692/sources/kmt/linnik.tex`, SHA-256

`39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

It explicitly uses zero-free regions to move Perron contours / obtain Rodosskii-type cancellation and records that the possible exceptional zero is real and simple. This source is used only as a guardrail for what a zero-free strip buys in a separated one-variable transform, not as a theorem for the full H4 fixed-reflection functional.

### 2.4 Menon Perron template

Read Siddarth Menon's current project-cached source `outputs/G690/sources/menon_src/MAIN.tex`, SHA-256

`8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`.

Lemma `pnt_mobius` writes a twisted Möbius dyadic sum by Perron through `1/L(s+it,chi)`, shifts to a zero-free boundary, and obtains arbitrary logarithmic saving when the conductor is in its stated Siegel--Walfisz range. G735 does **not** apply Menon's conductor range directly; it uses this only as a transparent primary-source contour template and supplies the H4-specific zero-free width from (T4).

## 3. Pairwise common-modulus reduction

Let `chi_*` be the synchronized exceptional primitive character of conductor `q_*<=T_{N,A}`, and let `psi` be any other primitive character appearing in the exact H4 real-mask family, with conductor `q_psi<=T_{N,A}`.

Put

\[
Q=[q_*,q_\psi]\le T_{N,A}^2.
\tag{T5}
\]

Induce both primitive characters to modulus `Q`. Their primitive `L`-zeros remain zeros of the corresponding induced `L`-functions; the omitted finite Euler factors have no zeros near `Re(s)=1`. Hence both sets of relevant zeros occur among zeros of

\[
\mathscr L_Q(s)=\prod_{\chi\bmod Q}L(s,\chi).
\]

This avoids taking an lcm of the entire H4 character family. Corollary 1.1 may be applied pairwise.

The same argument applies to every nonexceptional zero of `L(s,chi_*)` itself by taking `psi=chi_*` / the same common modulus: the theorem's phrase “another zero” excludes only the distinguished `beta_*`.

Classification: proved elementary induction/common-modulus lemma + primary-source DH theorem.

## 4. Quantitative substitution at the H4 cutoff

Write

\[
L=\log N.
\]

From Route357 and (T5),

\[
\log Q\le2\log T_{N,A}=O_A(L^{1/2}).
\tag{T6}
\]

From Route278, for the material H4 band we only need height

\[
T_\tau\le L^{D(A)},
\quad\text{so}\quad
\log T_\tau=O_A(\log L).
\tag{T7}
\]

Let

\[
H=10\log Q+\log T_\tau+107.
\]

Then

\[
H=O_A(L^{1/2}).
\tag{T8}
\]

The synchronized exceptional depth obeys (T1),

\[
\delta_*:=1-\beta_*\ll L^{-73/100}.
\]

Hence

\[
\delta_*H\ll_A L^{-73/100+1/2}
=L^{-23/100}.
\tag{T9}
\]

For large `N`, (T9) also guarantees the hypothesis

\[
\beta_*>1-\frac1{10\log Q}
\]

of the explicit DH corollary.

Substitute (T8)--(T9) into (T4): every other relevant zero satisfies

\[
1-\Re\rho
\ge
\frac{\log\!\left(\dfrac{1}{16\delta_*H}\right)}{H}
\gg_A
\frac{\log L}{L^{1/2}}.
\tag{T10}
\]

Equivalently,

\[
\boxed{
1-\Re\rho\gg_A
\frac{\log\log N}{\sqrt{\log N}}
}
\tag{T11}
\]

uniformly for every primitive H4 character other than the unique global exceptional direction, and for every other zero of the exceptional `L`-function itself, throughout the polylogarithmic height needed by Route278.

This is the principal quantitative result of G735.

## 5. What (T11) buys for an actually separated one-variable transform

Suppose a physical H4 manipulation has already, by an independently legal localization/contour theorem, reduced one factor to a smooth one-variable dyadic transform of length

\[
Z=N^{1-o(1)}
\]

whose Dirichlet series is either `1/L(s,psi)` or a logarithmic derivative / finite Euler-factor modification of a nonexceptional `L(s,psi)` covered by (T11).

Shift the contour only a fixed fraction of the width

\[
\Delta_N\asymp_A \frac{\log L}{L^{1/2}}.
\]

Standard bounds away from zeros cost at worst powers/subexponentials in `q` and the polylog height; here `log q=O(L^{1/2})`. The geometric gain is

\[
Z^{-\Delta_N}
=
\exp\{-\Delta_N\log Z\}
\le
\exp\{-c_A L^{1/2}\log L\}.
\tag{T12}
\]

The right side is smaller than `L^{-B}` for every fixed `B`. Thus any **source-legally isolated macroscopic one-variable nonexceptional transform** is quantitatively harmless with arbitrary logarithmic saving.

If no exceptional direction exists at all, ordinary Landau--Page already gives width `\gg1/\log T_{N,A}\asymp L^{-1/2}` to polylog height. A separated macroscopic transform then gains `exp(-c\sqrt L)`, also arbitrary-log. The DH factor `log L` is an improvement, not a prerequisite for mere arbitrary-log decay in the isolated macroscopic case.

## 6. No fixed-power conclusion

The width in (T11) tends to zero:

\[
\Delta_N\asymp \frac{\log L}{\sqrt L}=o(1).
\]

Therefore even the ideal contour factor at scale `Z\asymp N` is

\[
Z^{-\Delta_N}=N^{-o(1)},
\]

not `N^{-epsilon}` for any fixed `epsilon>0`.

Consequently the present exceptional-depth information does **not** imply a uniform fixed-power deletion. A fixed power would require a zero-free width bounded below by a positive constant, or an independent mechanism supplying a fixed exponent.

Classification: exact asymptotic comparison / no-go.

## 7. Application to G709 projector-only terms

Projector-only means

\[
\xi=\chi_*,\qquad \eta\ne\chi_*.
\]

The projector has the exceptional pole. Both moving outer labels are nonexceptional `eta`.

### 7.1 Numerical strength after a legal projector-pole isolation

Assume a future/local theorem legally extracts the projector `chi_*` pole from the literal H4 fixed-reflection kernel, leaving a smooth macroscopic `n` transform carrying `mu(n)eta(n)`. The physical `n` length is macroscopic (`Y=N^{1-o(1)}` on the H4 bulk). Then (T11)--(T12) give arbitrary-log saving in `n` uniformly over the short-`v` and long-`v` mask states.

Thus **short `v` is not a quantitative obstacle for projector-only**: the surviving `n` variable alone is long enough once the projector pole is legitimately isolated.

On a completed long-`v` block the `v` label is also `eta`, so any separately legal long-`v` transform enjoys the same repulsion. It is not needed for the basic numerical saving if the long `n` transform is already available.

### 7.2 Why G735 does not promote whole projector-only deletion

G709's own formulas are explicit that the pole table is a global Dirichlet-series ledger and that the full localized contour theorem is open. The actual projector argument is embedded in

\[
Q_{\chi_*,\tau}(c_h-a_hvn)
\]

with physical endpoint, gcd mask, dyadic factor cells, ratio kernel and fixed adversarial reflection. None of the primary sources read here proves that one may first extract the `chi_*` projector pole from that complete two-variable fixed-target functional with arbitrary-log remainder.

Deuring--Heilbronn supplies zero locations **after a label is separated**; it does not itself perform this affine decoupling.

Therefore the source-safe verdict is:

\[
\boxed{
\text{projector-only has ample arbitrary-log zero-free strength after legal pole isolation, but its full physical H4 deletion remains an interface theorem, not a proved consequence of DH alone.}
}
\tag{T13}
\]

This is genuine progress: the remaining projector-only obstacle is localization/decoupling, not insufficient zero-free width.

## 8. Application to G709 outer-only terms

Outer-only means

\[
\xi\ne\chi_*,\qquad \eta=\chi_*.
\]

Here the long physical `n` coefficient is exactly the exceptional direction `mu(n)chi_*(n)`. On a completed long-`v` block, `v` is also `mu(v)chi_*(v)`.

The DH theorem strongly repels zeros of the projector label `xi`, but that label remains inside the reflected coefficient

\[
Q_{\xi,\tau}(c_h-a_hvn).
\]

The outer variable itself is not nonexceptional and hence cannot be deleted by (T11). In the short-mask case the only long outer direction is already exceptional; in the long-mask case both moving directions are exceptional.

One might hope to first separate the nonexceptional projector factor and gain (T12), but again no current source provides the required fixed-reflection contour/factorization theorem. More importantly, even such a step would leave the explicit exceptional outer main(s), so it would not amount to deleting the branch by zero repulsion alone.

Thus:

\[
\boxed{
\text{outer-only is not deleted by Deuring--Heilbronn repulsion.}
}
\tag{T14}
\]

It remains an explicit exceptional H4 theorem target.

## 9. Matched exceptional main untouched

For

\[
\xi=\eta=\chi_*,
\]

G735 performs no contour deletion and makes no smallness claim. The synchronized matched double-pole / long-`V` triple-pole / finite short exceptional main remains exactly as in G709/Route361.

This obeys the task instruction not to touch the matched exceptional main.

## 10. Generic nonexceptional H4 warning

Equation (T11) should not be misread as a proof of the whole nonexceptional H4 remainder. A zero-free strip controls separated Dirichlet transforms. The generic H4 survivor is a fixed-target affine/two-variable correlation with moving lattice and localizers. The project has repeatedly certified that a positive norm or naive character separation can lose the critical signed structure.

Therefore G735 claims no whole H4 theorem from zero repulsion alone.

## 11. Exact claim classification

- Route357 cutoff/conductor synchronization: **hostile/source-certified imported input**.
- Route278 polylog `tau` truncation: **hostile-certified imported input**.
- G709 pole/label table: **frozen proved project algebra**.
- Benli--Goel--Twiss--Zaman Corollary 1.1: **primary literature, current v3 directly read**.
- Pairwise common-modulus embedding `Q=[q_*,q_psi]<=T_{N,A}^2`: **proved lemma**.
- Uniform repulsion (T11): **proved consequence of primary literature + Route357/278**.
- Arbitrary-log gain for a source-legally isolated macroscopic nonexceptional one-variable transform: **proved analytic consequence / theorem-interface lemma**.
- Uniform fixed `N^{-epsilon}` gain from this repulsion: **refuted by scale calculation**.
- Projector-only numerical zero-free strength after legal projector residue: **proved conditional interface consequence**.
- Complete projector-only physical H4 deletion: **OPEN**.
- Outer-only deletion by repulsion alone: **NO / remains OPEN**.
- Matched `chi_*` exceptional main: **untouched / OPEN**.
- Whole H4 and binary Goldbach: **OPEN**.

## 12. Bottom line for parent integration

The correct parent-facing refinement is:

> At the Route357 cutoff, the single synchronized exceptional zero forces every other H4 Dirichlet zero, to all Route278 material heights, a distance `>>_A (log log N)/sqrt(log N)` from `1`. Thus once any unmatched nonexceptional label is genuinely separated into a macroscopic smooth one-variable transform, it has more than enough decay for arbitrary logarithmic saving. This does not furnish a fixed `N`-power, and it does not by itself legalize the contour separation inside the fixed-reflection H4 kernel. Projector-only is therefore reduced to a localization/interface theorem; outer-only retains exceptional outer directions and is not deleted. The matched exceptional main is untouched.

H4 remains OPEN. Goldbach remains OPEN.
