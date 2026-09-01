# G830 BLIND FREEZE — actual-conductor matched-long rowwise contour

Date: 2026-09-01
Durable logical session: `s_b911cf0dad0eb1586097c746`

## Blind-status disclosure

G830 was assigned as a strict-blind hostile duplicate of G784. I did not intentionally open or read `outputs/G784/RESULT.md` before this freeze. During a broad recursive `Select-String` audit for the words `localizer`, `smooth`, and `seminorm`, the shell unexpectedly returned two matching one-line snippets from G784 among many project-wide hits. Those snippets only said that a row weight contains the literal localizers and that a rowwise statement assumes a seminorm property. They contained no conductor formula, no contour width, no error term, and no corridor. They were immediately quarantined and were not used below. The quantitative derivation below had already independently reached the `max{(loglog N)^2, log(q_*H)}` corridor before that search. Thus this is a frozen independent derivation with a disclosed minor search-result contamination, not a claim of perfect information-theoretic blindness.

No further G784 content was read before this file was frozen.

## Verdict before comparison

Let

\[
L:=\log N,\qquad \ell:=\log L,\qquad \delta_*:=1-\beta_*.
\]

On the hostile-certified matched exceptional long row, after the projector and long-`n` exceptional residues have been legally extracted, the remaining arithmetic direction is

\[
S_J:=\sum_{(v,C)=1}\mu(v)\chi_*(v)J(v),
\]

where `J` is the complete physical row weight and the exact completed Dirichlet factor is

\[
F_C(s)=\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
      =\frac{G_C(s)}{L(s,\chi_*)},
\qquad
G_C(s)=\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1}.
\]

The pole at the synchronized simple real zero `beta_*` has residue

\[
\operatorname*{Res}_{s=\beta_*}F_C(s)
=\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}.
\]

G830 proves the following **rowwise localized contour theorem conditional on an explicit Mellin-seminorm interface for the complete post-`x` row weight**.

Fix requested logarithmic precision `A`. Suppose the row has physical scale `v\asymp V`, and for some fixed integer `K=K(A)` and fixed exponent `B_{\rm loc}=B_{\rm loc}(A)` its complete physical weight satisfies

\[
\boxed{
\mathcal S_K(J;V)
:=\max_{0\le j\le K}
\int_{V/2}^{2V}
\left|(v\partial_v)^jJ(v)\right|\frac{dv}{v}
\le \mathcal A_J L^{B_{\rm loc}}.
}
\tag{830.1}
\]

Here `J` includes the literal positive affine endpoint, the `u=hv` dyadic window, factor/product/ratio localizers, the one-count coefficient, and all material-`tau` dependence after the `x` integration. No global Euler product is assigned to a sharp physical packet without (830.1).

Choose an independent Mellin height

\[
H=L^{J_A}\ge4
\]

with `J_A` fixed after `A,K,B_loc` are fixed. This height is **not** inferred from the physical ratio frequency `tau`; it is justified by (830.1) and repeated Mellin integration by parts.

Put

\[
d:=\log(q_*(H+3)),
\qquad
D_*:=10\log q_*+\log(H+3)+107.
\tag{830.2}
\]

BGTZ Corollary 1.1 at the actual conductor `q_*` supplies the other-zero gap

\[
\Delta_{\rm DH}
:=
\frac{\log\!\left(1/(16\delta_*D_*)\right)}{D_*},
\tag{830.3}
\]

whenever the logarithm is positive. On the inherited synchronized H4 exceptional scale,

\[
\delta_*\ll_A L^{-73/100},
\qquad
\log q_*\ll_A L^{1/2},
\]

so for all sufficiently large `N`, `\delta_*D_*\to0` and

\[
\boxed{\Delta_{\rm DH}\gg_A \ell/d.}
\tag{830.4}
\]

The source-safe horizontal displacement for **fixed-log control of the full row**, not merely zero avoidance, is

\[
\boxed{
\eta:=c_A\min\left\{\frac1\ell,\frac{\ell}{d}\right\},
}
\tag{830.5}
\]

with `c_A>0` sufficiently small. The two caps have different origins:

- `eta \ll ell/d \ll Delta_DH` keeps the regularized reciprocal inside the actual-conductor Deuring--Heilbronn zero-free corridor and ensures `eta*d=O_A(ell)`, so convexity/Harnack losses stay at most a fixed power of `L`;
- `eta \ll 1/ell` keeps the target-coprime finite Euler product `G_C(s)` at most a fixed power of `L`, despite `C` being macroscopic (`C\asymp N^{1-o(1)}`).

Then the contour shift from `Re s>1` to `Re s=beta_*-eta` crosses only the simple exceptional pole, and

\[
\boxed{
S_J
=
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}\,\widetilde J(\beta_*)
+
O_A\!\left(
\mathcal A_J V^{\beta_*}
L^{B_*}\eta^{-1}e^{-\eta\log V}
\right),
}
\tag{830.6}
\]

where

\[
\widetilde J(s):=\int_0^\infty J(v)v^{s-1}dv
\]

and `B_*` is a fixed exponent depending only on the requested accuracy and the legal seminorm/tensor budget, not on the row.

Consequently arbitrary fixed logarithmic precision is obtained whenever

\[
\boxed{
\eta\log V
\ge
(A+B_*+O(1))\ell+\log(1/\eta).
}
\tag{830.7}
\]

Since in the inherited range `eta^{-1}` is polylogarithmic whenever (830.7) can be physically met, the corridor simplifies to

\[
\boxed{
\log V\gg_A \max\{\ell^2,d\}
=\max\{(\log\log N)^2,\ \log(q_*(H+3))\}\cdot C_A.
}
\tag{830.8}
\]

For the polylogarithmic Mellin height `H=L^{J_A}` this is equivalently

\[
\boxed{
\log V\gg_A (\log\log N)^2+\log q_*.
}
\tag{830.9}
\]

Thus the matched-long actual-conductor architecture has two genuine rowwise thresholds:

1. a **low-conductor floor** `log V \gg_A ell^2`, forced by controlling the macroscopic target-coprime Euler factor on a left shift;
2. a **large-conductor slope** `log V \gg_A log q_*`, after Deuring--Heilbronn supplies the extra factor `ell` in zero separation.

Since physical H4 gives only `log V=O_A(ell^4)`, this architecture can at best reach rows with

\[
\boxed{\log q_*=O_A(\ell^4)}
\tag{830.10}
\]

(up to the accuracy-dependent constants and the explicit seminorm hypothesis). Rows with much larger actual conductor remain outside this contour method.

This is a rowwise theorem. It does not by itself prove that every physical long row satisfies (830.1), nor does it authorize replacing the physical row family by a global completed Euler product. The missing uniform post-`x` Mellin-seminorm theorem remains a localization interface. H4 and Goldbach remain OPEN.

---

## 1. Exact inherited matched-long object

On a target-sharing coherent row use

\[
u=hv,\qquad
g_h=(Bh,C)=h t_h,\qquad
t_h=(B,C/h),
\]

\[
a_h=B/t_h,\qquad
c_h=C/(h t_h),
\qquad
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.
\tag{830.11}
\]

The physical squarefree signs have already collapsed to

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{830.12}
\]

No independent `mu(h)` sign survives to be spent after positivity.

For fixed `(h,v,lambda,tau)` the hostile-certified post-projector/post-`n` residue coefficient has the form

\[
\begin{aligned}
\mathfrak D_{h,v,\lambda}^*(\tau)
={}&-\frac{q_*}{\varphi(q_*)}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\mu(v)\chi_*(v)\\
&\times
\frac{L'(\beta_*-2i\tau,\chi_*)}
     {L'(\beta_*,\chi_*)^2}
\Gamma_{h,*}(\beta_*)\\
&\times
\int_{I_{h,v}}
 x^{\beta_*-1}
(c_h-a_hvx)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)\,dx.
\end{aligned}
\tag{830.13}
\]

Define `J_{h,lambda,tau}(v)` to be the complete final line of (830.13), together with every remaining smooth/logarithmic row factor that depends on `v`. The target-sharing split gives `(v,C)=1` exactly. Therefore the only arithmetic coefficient left for the third contour is `mu(v)chi_*(v)`.

This preserves the exact physical sign chronology and does not invoke target averaging.

---

## 2. Actual-conductor Deuring--Heilbronn gap

BGTZ Corollary 1.1 is applied with modulus exactly the primitive conductor `q_*`, not the synchronized global cutoff. For `T=H+3`, write

\[
D_*=10\log q_*+\log T+107.
\]

The synchronized zero is eventually within the theorem's exceptional hypothesis because

\[
\delta_*\log q_*
\ll_A L^{-73/100+1/2}=L^{-23/100}\to0.
\]

Every other zero of `L(s,chi_*)` is also a zero of the complete product over characters modulo `q_*`; hence for `|Im rho|\le H+3` and `Re rho>1/2`,

\[
1-\Re\rho\ge\Delta_{\rm DH}
\]

with (830.3).

Furthermore

\[
\log\frac1{16\delta_*D_*}
\ge
\frac{73}{100}\ell-\log D_*-O_A(1).
\]

Because globally `D_*\ll_A L^{1/2}`, the right side is at least `(23/100+o(1))ell`; and in the smaller actual-conductor corridor it is larger. Since `D_*\asymp d` up to harmless fixed constants,

\[
\Delta_{\rm DH}\gg_A\ell/d.
\]

This is the decisive gain over an ordinary `1/log(q_*H)` Landau--Page-width contour.

---

## 3. Why one must not spend the full DH width blindly

Zero avoidance alone is insufficient. The contour must also keep every analytic multiplier within a fixed power of `L`.

Let `Q_t:=q_*(|t|+3)` and `d_t:=log Q_t\le d+O(1)` on `|t|\le H`.

A standard convexity estimate, obtained from the Dirichlet functional equation, the Euler-product bound just to the right of `1`, and Phragmen--Lindelof, gives near `sigma=1`

\[
|L(\sigma+it,\chi_*)|
\ll
Q_t^{(1-\sigma)/2+O(1/d_t)}d_t^{O(1)}.
\tag{830.14}
\]

Cauchy's formula gives the corresponding derivative bound. Therefore a displacement `eta` with

\[
\eta d=O_A(\ell)
\tag{830.15}
\]

costs at most `exp(O_A(ell))=L^{O_A(1)}`. This is why the analytic shift is capped by `ell/d`, even if an extraordinarily deep exceptional zero makes the formal DH gap much wider.

---

## 4. Regularized reciprocal is fixed-log on the shifted line

Set

\[
R(s):=\frac{L(s,\chi_*)}{s-\beta_*},
\]

with the removable value at `s=beta_*`. In the region

\[
\Re s>1-\tfrac12\Delta_{\rm DH},
\qquad |\Im s|\le H+2,
\]

`R` is zero-free.

For a point `s=beta_*-eta+it`, choose

\[
a:=1/d,\qquad s_0:=1+a+it.
\]

Because `Delta_DH \gg ell/d`, while `a\asymp1/d`, `delta_*d=o(1)`, and `eta\le c_A ell/d`, a sufficiently small fixed `c_A` permits a disk centered at `s_0`, of radius a fixed multiple of `a+delta_*+eta`, which contains `s` but remains inside the zero-free region for `R`.

At the center, the Euler product gives

\[
\frac1{|L(s_0,\chi_*)|}
\le\zeta(1+a)\ll d,
\]

hence

\[
|R(s_0)|^{-1}\ll (H+2)d.
\tag{830.16}
\]

On the disk, (830.14) and Cauchy's formula bound `R` above by `L^{O_A(1)}` under (830.15). Applying Harnack to a positive harmonic majorant of `-log|R|` transfers the lower bound from the center to the target point. Thus

\[
\boxed{|R(\beta_*-\eta+it)|^{-1}\ll_A L^{B_R}}
\tag{830.17}
\]

for one fixed exponent `B_R`, uniformly on `|t|\le H`. Since

\[
L(s,\chi_*)=(s-\beta_*)R(s),
\]

we obtain

\[
\boxed{
\frac1{|L(\beta_*-\eta+it,\chi_*)|}
\ll_A \eta^{-1}L^{B_R}.
}
\tag{830.18}
\]

The `eta^{-1}` loss is explicit in (830.6)--(830.7), rather than hidden inside an undefined `N^{o(1)}` factor.

---

## 5. Macroscopic target-coprime Euler factor forces `eta <= c/ell`

Because `C=N/(gFH)` in the certified H4 geometry, `1\le C\le N`. Put

\[
\varepsilon:=1-\Re s=\delta_*+\eta.
\]

On the shifted contour,

\[
|G_C(s)|
\le
\prod_{p\mid C}(1-p^{-1+\varepsilon})^{-1}.
\tag{830.19}
\]

Assume `epsilon<=c/ell` with a sufficiently small fixed `c`. Split prime divisors of `C` at `p=L^2`.

For `p\le L^2`, crudely enlarging from primes to all integers gives

\[
\sum_{p\mid C,\ p\le L^2}p^{-1+\varepsilon}
\le
\sum_{2\le n\le L^2}n^{-1+\varepsilon}
=O_c(\ell).
\tag{830.20}
\]

For `p>L^2`, the number of distinct such prime divisors is at most

\[
\frac{\log C}{2\log L}\le\frac{L}{2\ell},
\]

while each contributes at most `L^{-2+o(1)}`. Hence the large-prime contribution is `o(1)`. Expanding `-log(1-x)` with `x\le2^{-1+o(1)}` yields

\[
\boxed{|G_C(s)|\le e^{O_c(\ell)}=L^{O_c(1)}.}
\tag{830.21}
\]

The same argument gives `G_C(beta_*)=L^{O(1)}`. This proof uses only `C\le N` and elementary estimates; it does not require target averaging or a prime number theorem.

This establishes a genuine **Euler-factor cap**

\[
\boxed{\eta\ll1/\ell.}
\tag{830.22}
\]

Without it, the target-coprime finite Euler product can grow faster than every fixed power of `L`, even if the L-function itself has a wider zero-free corridor.

---

## 6. Shifted numerator derivative is fixed-log in the feasible corridor

The matched double residue carries

\[
L'(\beta_*-2i\tau,\chi_*).
\]

This factor cannot be omitted from the loss ledger.

The inherited physical punctured `tau` band has `|tau|\le L^{D(A)}` after the complete-aggregate tail theorem. Let

\[
Q_\tau:=q_*(|\tau|+3),\qquad d_\tau:=\log Q_\tau.
\]

In every row that can satisfy (830.8) under the physical bound `log V=O_A(ell^4)`, one necessarily has

\[
d_\tau=O_A(\ell^4).
\]

The synchronized exceptional depth gives

\[
\delta_*d_\tau\ll_A L^{-73/100}\ell^4=o(1).
\]

Apply (830.14) on a Cauchy circle of radius `1/d_tau` around `beta_*-2i tau`. The entire circle remains at real part `1-o(1)`, and the convexity factor is bounded by a fixed power of `L`. Hence

\[
\boxed{
|L'(\beta_*-2i\tau,\chi_*)|
\ll_A d_\tau^{O(1)}L^{O_A(1)}
=L^{O_A(1)}.
}
\tag{830.23}
\]

Tao--Teräväinen's directly read exceptional-zero argument gives independently

\[
\boxed{1/L'(\beta_*,\chi_*)\ll1.}
\tag{830.24}
\]

Therefore both the pre-third-contour ratio

\[
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^2}
\]

and the post-third-residue ratio

\[
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^3}
\]

cost only a fixed power of `L` throughout the feasible corridor.

---

## 7. Mellin seminorm and independent contour height

For `J` satisfying (830.1), repeated integration by parts gives, uniformly for `sigma` in a fixed small neighborhood of `1`,

\[
\boxed{
|\widetilde J(\sigma+it)|
\ll_K
\mathcal A_JV^\sigma L^{B_{\rm loc}}(1+|t|)^{-K}.
}
\tag{830.25}
\]

This is the only legitimate reason to choose the new contour height `H=L^{J_A}`. The physical ratio frequency `tau` is a different variable and does not supply this truncation.

Choosing fixed `K` and then `J_A` large enough in terms of `A` and all fixed restoration exponents makes the initial-line tails and horizontal pieces `O_A(\mathcal A_JV^{\beta_*}L^{-A})`.

The inherited G609 theorem does prove fixed-polylog mixed seminorms for the smooth physical factor/ratio kernel in product/ratio coordinates and their transport under primitive collapse. It does **not by itself** prove (830.1) after the complete `x` integration while `v` moves simultaneously through `u=hv` and the affine factor `c_h-a_hvx`. Therefore (830.1) is stated as an explicit row interface, not silently imported.

A future closure of this interface must differentiate the literal row before any positivity that would erase physical signs, and must show that the moving positive endpoint/factor support creates no boundary distribution larger than the fixed-polylog budget.

---

## 8. Contour extraction and error

Start Mellin inversion on `Re s=1+1/ell`. There the Dirichlet series for `F_C(s)` converges absolutely and both `G_C(s)` and `1/L(s,chi_*)` have polylogarithmic Euler-product bounds.

Truncate at `|Im s|\le H` using (830.25), then shift the rectangle to

\[
\Re s=\beta_*-\eta.
\]

Sections 2--4 show that the only crossed pole is `beta_*` and that on the new vertical edge

\[
|F_C(s)|
\ll_A
L^{B_F}\eta^{-1}.
\tag{830.26}
\]

The residue is exactly

\[
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}\widetilde J(\beta_*).
\]

Using (830.25) on the new line gives

\[
\int_{-H}^{H}
|F_C(\beta_*-\eta+it)\widetilde J(\beta_*-\eta+it)|dt
\ll_A
\mathcal A_JV^{\beta_*}
L^{B_*}\eta^{-1}V^{-\eta}.
\]

This is (830.6).

For a target error `L^{-A}` relative to the natural row scale, it is sufficient that

\[
V^{-\eta}L^{A+B_*}\eta^{-1}\ll1,
\]

which is exactly (830.7).

---

## 9. Corridor simplification

From (830.4), choose the constant in (830.5) so that `eta <= Delta_DH/10`. Then

\[
\eta\asymp_A
\min\left\{\frac1\ell,\frac\ell d\right\}.
\]

If `d\le\ell^2`, then `eta\asymp1/ell`, and (830.7) requires

\[
\log V\gg_A\ell^2.
\]

If `d\ge\ell^2`, then `eta\asymp\ell/d`, and (830.7) requires

\[
\log V\gg_A d.
\]

Therefore

\[
\boxed{\log V\gg_A\max\{\ell^2,d\}.}
\]

Because `H=L^{J_A}`,

\[
d=\log q_*+O_A(\ell),
\]

so the coarse physical statement is (830.9).

At the maximal H4 long scale `log V=O_A(ell^4)`, the contour can therefore only hope to cover

\[
\log q_*=O_A(\ell^4).
\]

For `log q_*\gg_A ell^4`, even the DH-enhanced actual-conductor shift cannot pay a requested fixed logarithm at the available physical `V` length. This is a quantitative no-go for this contour architecture, not a statement that the corresponding arithmetic row is intrinsically large.

---

## 10. Reconstruction of the corrected third residue

Substituting the residue of `F_C` into (830.13), the mandatory third-pole term for a row is

\[
\begin{aligned}
\mathfrak T_{h,\lambda}^{*}
={}&-\frac{q_*}{\varphi(q_*)}
\int
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^3}
G_C(\beta_*)\\
&\times\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)
\widetilde J_{h,\lambda,\tau}(\beta_*)
\,\frac{d\tau}{2\pi},
\end{aligned}
\tag{830.27}
\]

with the complete physical row weight still represented by its literal Mellin moment. No sign is reintroduced after being consumed in (830.12), and `G_C(beta_*)` is not conflated with the separate gcd-mask factor `Gamma_{h,*}(beta_*)`.

Equation (830.27) is controlled with arbitrary fixed logarithmic error **only for rows satisfying the explicit corridor and seminorm hypotheses above**.

---

## 11. Primary-source / certified-input ledger before comparison

Directly read positive primary source:

1. Kübra Benli, Shivani Goel, Henry Twiss, Asif Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3, current revision 8 Jan 2026. Cached source `outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html`, SHA-256 `679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f`. Corollary 1.1 was read directly with constants `c1=10,c2=1,c3=107,c4=1/16`. Current arXiv status was rechecked on 2026-09-01; v3 is the latest listed revision and a related Proc. AMS DOI is present.
2. Terence Tao, Joni Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, arXiv:2107.02158. Cached primary TeX `outputs/G290/sources/tt_2107.02158/sieve.tex`, SHA-256 `c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`. Read directly for the local exceptional-zero argument yielding `1/L'(beta_*,chi_*) << 1`. Current arXiv title/record was rechecked on 2026-09-01.

Hostile-certified project inputs read before freeze:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G830.md`, SHA-256 `63c12c7b3be3f6cc9605d5ad7d5c8aa214a8610bd7f1e9e03d74e5300281274e`;
- `outputs/G732/RESULT.md`, SHA-256 `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`;
- `outputs/G756/RESULT.md`, SHA-256 `c64054ca37afeb3b356aaaaf23dfd89ee5ca4aa27e46dbb2a1d23c026bfe1565`;
- `outputs/G716/RESULT.md`, SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- `outputs/G609/RESULT.md`, SHA-256 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`;
- `outputs/G586/RESULT.md`, SHA-256 `ef0ca489b67e89cd057f4a2b559acfae4fe5aae5627fa53bc0c2a42c84df58b6`;
- `outputs/G630/RESULT.md`, SHA-256 `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`.

No target averaging was introduced. No Lean/lake command was run. No push was performed.

---

## 12. Frozen claim ledger

| Claim | Blind-freeze status |
|---|---|
| exact matched row and physical sign chronology | hostile-certified inherited input |
| completed target-coprime series `G_C/L` | proved exact / inherited and rechecked |
| actual-conductor BGTZ other-zero gap `Delta_DH` | primary-source application / proved |
| `Delta_DH >> ell/log(q_*H)` on synchronized H4 scale | proved consequence |
| full DH width can always be spent with fixed-log loss | NO |
| fixed-log analytic cap `eta << ell/log(q_*H)` | proved theorem-design constraint |
| fixed-log target-coprime Euler cap `eta << 1/ell` | proved elementary lemma |
| shifted numerator derivative fixed-log in feasible corridor | proved from standard functional-equation convexity + Cauchy |
| `1/L'(beta_*) << 1` | direct primary-source dependent input |
| regularized reciprocal fixed-log on chosen shifted line | proved zero-free-disk/Harnack lemma |
| post-`x` row Mellin seminorm automatically follows from G609 | NO / not certified |
| row theorem under explicit seminorm (830.1) | proved conditional interface theorem |
| exact fixed-log condition | (830.7) |
| simplified corridor | `log V >>_A max{ell^2, log(q_*H)}` |
| maximal reachable conductor at physical `log V=O(ell^4)` | `log q_*=O_A(ell^4)` for this architecture |
| all matched-long rows deleted | NO |
| H4 | OPEN |
| binary Goldbach | OPEN |

## Bottom line before sibling comparison

The actual-conductor improvement is real, but its usable width is the minimum of three scales: Deuring--Heilbronn zero repulsion, fixed-log analytic growth, and the macroscopic target-coprime Euler factor. On the synchronized H4 exceptional scale those reduce to

\[
\boxed{
\eta\asymp_A\min\left\{\frac1{\log\log N},
\frac{\log\log N}{\log(q_*H)}\right\},
}
\]

and hence the rowwise fixed-log corridor is

\[
\boxed{
\log V\gg_A
\max\left\{(\log\log N)^2,\log(q_*H)\right\}.
}
\]

This substantially improves the ordinary-width candidate `log V >> ell log(q_*H)` when the exceptional zero is available to repel the other zeros, but it still does not close the physical matched-long branch without a uniform post-`x` Mellin-seminorm theorem and coverage of the larger-conductor rows.

\[
\boxed{\text{H4 remains OPEN. Goldbach remains OPEN.}}
\]
