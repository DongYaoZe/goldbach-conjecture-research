# G647 TRACE — direct H4 integrated four-Mobius affine mean-square attack

Date: 2026-08-31
Durable child: `goldbach-g647-260831`
Logical session: `s_a48326dd738907b584a64ebe`

## 0. Scope / protocol

Task: independently verify candidate Route294 before using it, retain hostile-certified Route287's repaired target-gcd states, remove only the genuinely integrated `h_tau(1)` face, derive the exact tau-Plancherel four-Mobius affine mean square, and test current Mobius-correlation / dispersion / large-sieve theorem interfaces for an arbitrary-log saving at fixed adversarial Goldbach target.

Constraints observed:

- fixed even target `N`; no target averaging used positively;
- only writes under `outputs/G647/`;
- no Lean/lake;
- no push;
- no physical sign reused after a positive norm erases it;
- finite checks are diagnostics, not infinite proofs.

Fresh Local Shell logical session was started in Goal mode and successfully bound to the current-wave durable child id `goldbach-g647-260831`.

## 1. Sources read

Project sources read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G647.md`, SHA-256 `9161d3ddbfba11e919729499ff7258177da8d129a515c2b74ea00be312cf855a`;
- `synthesis/PARENT_ROUTE_287_hostile_certified_repaired_H4_target_gcd_descent.md`, SHA-256 `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`;
- `synthesis/PARENT_ROUTE_294_candidate_H4_integrated_h1_face_deletion.md`, SHA-256 `fd1b7d3dc8c66d5f5657c53649af486be6a3328f9da36aef144b442e0ef2f893`;
- `synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md`, SHA-256 `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`;
- Routes 282, 284, 288 for surrounding H4 exceptional/punctured context;
- `outputs/G619/RESULT.md`, SHA-256 `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`;
- `outputs/G612/RESULT.md`, SHA-256 `6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe`;
- `outputs/G629/RESULT.md`, SHA-256 `e7a0124c961d643b118e3a750a19b4ffc16b3ec90331c7e2f80b480ff243dafe`;
- `outputs/G629/TRACE.md`, SHA-256 `e64cdade5ba0e9acd7e6f1f9d3e2e56e3d483ee1a191be74a9c43d456e0735ad`;
- Route096 and `outputs/G169/RESULT.md` for the older four-Mobius normalization/theorem-interface comparison.

Primary theorem sources read directly:

1. Matomaki--Radziwill--Tao, *An averaged form of Chowla's conjecture*, author TeX `outputs/G112/sources/mrt_chowla/Chowla.tex`, SHA-256 `b2149e24446e3dc653bb646b25d44e2c7c955fd8b3ba1a9b720fa9166ca95c6e`; especially Theorem `main` and Theorem `elliott-thm`.
2. Tao--Teravainen, *Quantitative bounds for Gowers uniformity of the Mobius and von Mangoldt functions*, arXiv:2107.02158 source archive `outputs/G595/sources/tao_teravainen_2107.02158.tar`, SHA-256 `21ac9bdeb8785f61e4911d3c2156ab804d30bf39f08c043773e7945b67a93199`; theorem statements and `orthogonality.tex` were inspected directly.
3. Tao--Teravainen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2 source archive `outputs/G520/sources/tt_2512.01739v2.tar`, SHA-256 `d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`; precise two-point correlation theorem inspected in `main2.tex`.
4. Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3 source archive `outputs/G610/sources/guo_2608.23500v3.tar`, SHA-256 `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`; current v3 introduction/theorem statements inspected directly.

No external theorem is used positively to prove the missing mean-square saving. These sources are used only for precise theorem-interface exclusion.

## 2. Independent verification of Route294

I did not accept the G629 numerical checker as proof. I rederived the integrated projector directly.

Use

\[
\widehat F_m(\tau)=\frac1{2\pi}\int F_m(z)e^{-i\tau z}\,dz,
\qquad
F_m(z)=\int\widehat F_m(\tau)e^{i\tau z}\,d\tau.
\]

With

\[
\Lambda_\tau(a)=\Lambda(a)a^{i\tau},
\]

\[
h_\tau(b)=b^{i\tau}\sum_{r|b}\mu(r)r^{-2i\tau},
\]

one has

\[
(\Lambda_\tau*h_\tau)(m)
=\sum_{ab=m}\Lambda(a)\sum_{r|b}\mu(r)(m/r^2)^{i\tau}.
\]

Integrating termwise against the actual physical Fourier kernel and applying Fourier inversion gives

\[
\sum_{ab=m}\Lambda(a)\sum_{r|b}\mu(r)F_m(\log(m/r^2)).
\]

For fixed `r|m`, the possible `a` are exactly divisors of `m/r`; hence

\[
\sum_{a|m/r}\Lambda(a)=\log(m/r).
\]

Therefore

\[
\boxed{
\int\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)d\tau
=\sum_{r|m}\mu(r)\log(m/r)F_m(\log(m/r^2)).
}
\]

This exactly recovers the original physical divisor `E=r`.

### h_tau(1) face

The pointwise `r=1` face of `h_tau` gives

\[
\Lambda(m)m^{i\tau}.
\]

Its full-line integral is

\[
\Lambda(m)F_m(\log m).
\]

With physical coordinates `m=kE`, `z=log(k/E)`, solving `z=log m` gives `E=1`, `k=m`. The hard balanced Type-II cell has compact `E~E0` support with `E0>Y^(1/2)L^{-B}->infinity`; hence the full-line face is exactly zero for large targets.

The punctured middle band is the negative of the central plus tail pieces. The central width is `L^-J`; the far tail is controlled by repeated Fourier integration by parts and the hostile-certified Route278 mixed-seminorm budget. Both can be made `O_A(XY L^-A)` with fixed `J,D` chosen for the requested `A`.

Conclusion: Route294's component claim receives an independent PASS. No Mobius theorem is involved in this deletion.

## 3. Correction inherited from hostile Route287

G629/G612 had used a bare-Mobius BV theorem to claim an extra `d/e` deletion. G619/Route287 repairs this.

Exact descent:

\[
d=(E,c),\qquad e=(k,c/d),
\]

\[
E=dE_1,\quad k=ek_2,\quad n=de n_2,\quad c=de c_2,
\]

\[
k_2E_1+an_2=c_2.
\]

Exact sign/phase:

\[
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
\]

The true arithmetic masks include

\[
(n_2,c)=1,\quad(E_1,c)=1,\quad(a,E_1)=1,
\]

in addition to the other primitive masks. The printed Murty--Vatwani/Siebert--Wolke theorem does not state uniform BV for `mu(n)1_(n,c)=1` with growing fixed target `c`. Therefore G647 uses only the unconditional one-count deletion `de>=Y^eta`, for every fixed `eta>0`, and writes the residual nested frontier as `de=Y^o(1)`.

This correction does not affect the Route294 h=1 support argument.

## 4. Exact tau-Plancherel packet

Fix `(d,e)` and set `k=k_2`. On a smooth descended row

\[
kE_1+an_2=c_2,
\]

all solutions are

\[
E_t=E_*+at,
\qquad
n_t=n_*-kt.
\]

Balance gives fiber length

\[
T\asymp Y/(dK).
\]

The original product is

\[
m_t=de\,kE_t,
\]

and after removing the fixed `(e/d)^{i tau}` phase, the variable ratio frequency is

\[
z_t=\log(k/E_t).
\]

Define the exact theorem-facing fiber schematically by

\[
A_{d,e,k}(\tau)
=\sum_t\mu(E_t)\mu(n_t)
\widehat F_{m_t}(\tau)e^{i\tau z_t}W_t,
\]

where `W_t` includes all source-legal smooth/log localizers and the indicator of every exact arithmetic mask at that endpoint.

The outer `mu(e)` is a fixed sign. In the positive mean square it becomes `mu(e)^2=1`; this sign is thereby spent and is never reused.

For the punctured tau interval `I`,

\[
\mathcal M_{d,e}=\sum_{k\asymp K/e}\int_I|A_{d,e,k}(\tau)|^2d\tau.
\]

Expansion with second endpoint `t+r` gives exactly

\[
\mathcal M_{d,e}
=\sum_{k,t,r}
\mu(E_t)\mu(E_{t+r})
\mu(n_t)\mu(n_{t+r})
\mathcal K_{k,t,r}^{d,e},
\]

where

\[
\mathcal K_{k,t,r}^{d,e}
=W_t\overline{W_{t+r}}
\int_I\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t+r}}(\tau)}
 e^{i\tau(z_t-z_{t+r})}d\tau.
\]

Full-line Parseval yields the physical overlap kernel

\[
\frac1{2\pi}\int F_{m_t}(x)
\overline{F_{m_{t+r}}(x-(z_t-z_{t+r}))}\,dx.
\]

The omitted central/tail tau ranges are arbitrary-log small at the trivial mean-square scale after paying fixed mixed seminorms. Therefore the puncture itself does not create the desired mean-square saving.

## 5. Exact linked determinant

Both endpoints solve the same fixed-target equation:

\[
kE_t+an_t=c_2,
\qquad
kE_{t+r}+an_{t+r}=c_2.
\]

Thus

\[
E_{t+r}-E_t=ar,
\qquad
n_{t+r}-n_t=-kr.
\]

A direct elimination gives

\[
E_tn_{t+r}-E_{t+r}n_t
=E_t(n_t-kr)-(E_t+ar)n_t
=-r(kE_t+an_t)
=-c_2r.
\]

So

\[
\boxed{E_tn_{t+r}-E_{t+r}n_t=-c_2r.}
\]

The four Mobius arguments are linked by one scalar `r`; this is not an independent four-shift box.

## 6. Normalization and state restoration

Counts:

\[
K'=K/e,
\qquad
T=Y/(dK).
\]

Therefore

\[
K'T^2=Y^2/(d^2eK)
\]

is the trivial mean square, whereas the diagonal is

\[
K'T=Y/(de).
\]

Their ratio is `T`, macroscopic on the hard Type-II core.

The sufficient theorem is not diagonal-order. It is enough to prove, uniformly in hard states,

\[
\mathcal M_{d,e}
\ll_A
\frac{Y^2}{d^2eK}L^{-2A-C}.
\]

Then Cauchy over k gives state contribution

\[
\ll Y/(de)L^{-A-C/2}.
\]

The state restoration uses

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le(\sum_{r|c}1/r)^2
\ll(1+\log c)^2.
\]

Thus the state family costs fixed logarithms, not an uncontrolled `tau(c)=N^o(1)` factor. This makes arbitrary-log relative saving genuinely sufficient.

This normalization is different from Route090/G169, where one needed essentially a full lattice-length factor rather than merely logs.

## 7. New reversal: exact two-point affine correlation

Fix an endpoint `E` and nonzero `r`; write

\[
E'=E+ar.
\]

Route287 gives `(a,E)=1`. Hence

\[
kE\equiv c_2\pmod a
\]

forces one unique residue

\[
\kappa\equiv c_2\bar E\pmod a.
\]

Since `E'=E mod a`, the same residue is compatible with the shifted endpoint. Write

\[
k=\kappa+aj.
\]

Define

\[
q_E=(c_2-\kappa E)/a,
\qquad
q_{E'}=(c_2-\kappa E')/a.
\]

Then

\[
n=q_E-Ej,
\qquad
n'=q_{E'}-E'j,
\]

and

\[
E'q_E-Eq_{E'}
=\frac{c_2(E'-E)}a
=c_2r.
\]

Thus the inner two n-side signs are exactly

\[
\mu(q_E-Ej)\mu(q_{E'}-E'j),
\]

with fixed determinant `c_2 r`. The physical j-length is about `K/(ae)`.

This creates a genuinely sharper successor interface: average growing-coefficient two-point Mobius affine correlations over the physical `(E,r)` family while retaining `mu(E)mu(E')` and the Fourier-overlap kernel.

## 8. MRT theorem audit

MRT's author TeX Theorem `elliott-thm` states for `a_j<=A`, `b_j<=AX`:

\[
\sum_{h_1,...,h_k\le H}|\sum_{n\le X}\prod_jg_j(a_jn+b_j+h_j)|
\ll A^2 k\,\varepsilon(X,H)H^kX,
\]

with only one `g_j` required to be multiplicative and with logarithmic relative gain.

Quantitatively, logarithmic relative gain would be enough for G647 if geometry matched. It does not.

- Original `(t,r)` form: one `r` moves two pairs at linked speeds `a,-k`; MRT averages independent additive shifts. Restricting a positive full-box bound to a linked line gives no density saving.
- The physical additive shifts `ar,kr` can exceed the t-length, conflicting with the short-shift `H<=X` geometry.
- Two-point reparametrization: coefficients become `E,E'`, so one must take `A` at least their macroscopic size. The explicit `A^2` loss is polynomial and swamps any log saving.
- Pair compression `F_k(t)=mu(E_t)mu(n_t)` makes the coefficient sequence nonmultiplicative.

No positive MRT attachment.

## 9. Tao--Teravainen higher-Gowers audit

The primary 2107.02158 source gives higher Mobius uniformity only at doubly-logarithmic rate and its quantitative linear-equations theorem assumes pairwise linearly independent linear parts with fixed complexity.

For variables `(t,r)`, the G647 four forms have linear parts

\[
(a,0),(a,a),(-k,0),(-k,-k).
\]

The first and third are proportional; the second and fourth are proportional. Thus the printed finite-complexity hypothesis fails. Coefficients also grow with the physical cell. No arbitrary-log theorem is available from this source.

## 10. Current Tao--Teravainen 2026 audit

The primary v2 theorem treats two 1-bounded multiplicative functions with progression modulus and additive shifts only `O(L^c)`, on natural dyadic scales outside a common exceptional scale set.

Its displayed affine Liouville consequence likewise only reaches coefficients/intercepts bounded by small powers of log. G647's `E,E'` are physical growing coefficients, and the prescribed Goldbach target cannot be assumed to avoid an exceptional scale. Also the theorem is two-point; the outer endpoint product must still be kept.

No positive attachment.

## 11. Guo v3 audit

Current v3 was read directly rather than relying on an old summary. It proves substantially stronger two-point logarithmic results than a simple polylog-shift theorem: stretched-log almost-all shifts, long-window fixed moments, arbitrary bounded second sequence, and polynomial-window L1/L2 estimates.

However the theorems remain harmonic two-point shift theorems. Pair compression in G647 produces a nonmultiplicative first sequence. If one instead keeps one individual Mobius as the distinguished multiplicative slot, the other three factors depend on the same physical shift `r`, so the purported arbitrary second sequence would change with `r`; this is not the printed theorem. Growing dilations and the ordinary physical Fourier-overlap weight also remain.

Thus Guo has enough *logarithmic size* in a fictitious perfect match, but not the needed theorem interface.

## 12. Generic Fourier / large-sieve audit

On one cell

\[
z_t=\log(k/E_t),
\]

and

\[
|z_{t+r}-z_t|\asymp |r|/T.
\]

Therefore a continuous large sieve has scale

\[
(T+L^D)\sum|b_t|^2\asymp T\sum|b_t|^2,
\]

since `T>>L^D`. For unit coefficients this is `T^2`, the unsaved square scale. The `m`-dependent kernel does not increase the frequency spacing.

Any further positive Cauchy that removes one Mobius endpoint pair spends that sign and leaves a critical norm unless a new arithmetic theorem is inserted.

## 13. Checker

`outputs/G647/checker.py` validates:

- the integrated projector reindex identity for 399 physical test values `m`, maximum floating discrepancy `1.776e-15`;
- 21,051 exact linked affine/determinant endpoint cases;
- 21,051 exact unique-residue two-point reparametrizations and determinant `c r`;
- 126 exact rational mean-square scale identities;
- 698 finite harmonic state-restoration inequalities.

Current output:

```text
G647 integrated projector cases: 399, maxerr=1.776e-15
G647 linked affine/determinant cases: 21051
G647 unique-residue two-point reparametrizations: 21051
G647 exact mean-square scale cases: 126
G647 harmonic state-restoration cases: 698
G647 exact algebra/scale checks: PASS
```

## 14. Final status

Positive component independently verified:

\[
\text{integrated }h_\tau(1)\text{ face disappears on the balanced hard cell.}
\]

New exact structural reduction:

\[
\text{tau-Plancherel}
\to
\text{linked four-Mobius affine determinant}
\to
\text{growing-coefficient two-point affine near-match}.
\]

No current audited theorem supplies the arbitrary-log saving after exact state/localizer restoration. No whole-H4 deletion is claimed.

**H4 remains OPEN. Binary Goldbach remains OPEN.**
