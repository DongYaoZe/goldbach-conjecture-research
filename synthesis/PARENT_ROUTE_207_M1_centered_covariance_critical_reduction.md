# Parent Route207 — repaired M1 centered-covariance / low-conductor reduction

Date: 2026-08-30
Status: **HOSTILE REPAIR AFTER G496 BLIND AUDIT; STRUCTURAL REDUCTION, NOT CRITICAL-SCALE THEOREM. Goldbach OPEN.**

Inputs: G461 and blind hostile G496. G496 froze a REPAIR provisional before reading G461/Route207.

After Route197 deletes the exact resonance `t_2|h`, the nonresonant map
\[
(h,t_2)\mapsto h\bar t_2\pmod q
\]
is injective on every strict M1 cell. Put
\[
X=PT_1=QK,\qquad Y=HT_2,\qquad K=H/T_2.
\]
Center the `pt_1` residue distribution modulo `q`:
\[
\Delta_q(a)=A_q(a)-\overline A_q.
\]
The principal/Ramanujan packet is fixed-power small, and the live packet is the signed covariance
\[
\boxed{
\mathcal D_{nr}=\sum_{q\asymp Q}\mu(q)
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}\Delta_q(a)B_q(a).
}
\]
The frequency-side energy is hostile-confirmed:
\[
\boxed{
V_B:=\sum_{q,a}|B_q(a)|^2
\ll Q^2Y N^{o(1)}.
}
\]

## G496 repair: low induced conductors survive principal centering

The earlier Route207 claim
\[
V_A:=\sum_{q,a}|\Delta_q(a)|^2\ll QX N^{o(1)}
\]
does **not** follow from the ordinary primitive multiplicative large sieve. Principal centering removes only the principal character modulo `q`; nonprincipal characters induced from primitive conductors `d|q` remain.

Grouping by primitive conductor gives the corrected bound
\[
\boxed{
V_A\ll QX N^{o(1)}+\mathcal E_{<K},
}
\]
where
\[
\boxed{
\mathcal E_{<K}
=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
}
\]
The primitive large sieve controls every conductor block `d>=K=X/Q` at the desired `QX` scale. The complete obstruction is therefore localized to the low primitive-conductor spectrum `d<K`.

Consequently the valid covariance estimate is
\[
\boxed{
|\mathcal D_{nr}|
\ll
(QX+\mathcal E_{<K})^{1/2}
(Q^2HT_2)^{1/2}N^{o(1)}.
}
\]
If a new theorem proves
\[
\mathcal E_{<K}\ll QX N^{o(1)},
\]
then the desired critical reduction
\[
|\mathcal D_{nr}|\ll Q^2H N^{o(1)}
\]
follows. With only generic positive control `E_<K<<X^2`, one recovers the old Route197 scale `Q^2H sqrt(K)`.

Thus centering has **localized**, but not unconditionally eliminated, the `sqrt(K)` occupancy defect.

## G497 signed-theorem audit

G497 finds no current theorem that gives a subcritical signed covariance. Its useful structural findings remain compatible with the G496 repair:
- reciprocity produces a legal composite-modulus Möbius inverse sum, but pointwise Korolev-style logarithmic cancellation loses a full factor `H` when `(m,h)` are restored;
- complete Kloosterman completion has natural dual loss `sqrt(H)`;
- current fixed-factor/Kloosterman theorems do not match the varying-q full dual array;
- exact conductor decomposition of imprimitive Gauss sums cancels the outer Möbius factor on imprimitive lifts, while the primitive full-conductor sector retains the hard signed `mu(q) tau_q(psi)` factor.

The next M1 targets are therefore two-layered:
1. **low-conductor repair theorem:** control `E_<K` at `QX` scale or better;
2. after that repair, **signed subcritical covariance / primitive-Gauss theorem:** gain `K^{-eta}` on fixed-power `K`, or arbitrary-log saving on subpower `K`, before positive Hölder/Cauchy erases the usable signs.

The Route125 logarithmic lift still requires enough logarithmic room; a merely critical power bound is an intermediate reduction, not by itself `o(N/log N)`.

Goldbach remains OPEN.
