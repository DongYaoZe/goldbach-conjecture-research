# PARENT_ROUTE_125 — logarithmic lift to a fixed-target Bettin–Chandee central off-zero family

Status: **OFF-ZERO LEMMA HOSTILE-CERTIFIED BY INDEPENDENT G273/G301 DERIVATIONS**. Goldbach remains OPEN. G301 independently recovered the same E1/E2 polygon and 10/19 boundary, while correcting the gcd bookkeeping: one must keep `(mu*mu)(g m_0)` intact rather than factor it multiplicatively across `g`.

Starting from the fixed-target two-Möbius core, use
\[
\mu(y)=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f,
\]
so a smooth dyadic block becomes
\[
-\sum_{ab+mf=N}\mu(a)(\mu*\mu)(m)\frac{\log b\log f}{\log(mf)}W.
\]
After smooth separation, gcd extraction and Poisson in the smooth `f` variable, the nonzero phase is
\[
 e\!\left(\frac Ng h\frac{\overline{m_0}}{a_0}\right),
\]
with `a=ga_0`, `m=gm_0`, `(a_0,m_0)=1`, and frequency length `H~AM/(gN)`.

Let `A=N^alpha`, `M=N^beta`. For `alpha+beta>=1`, Bettin–Chandee gives nonzero-frequency exponents
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta).
\]
Whenever both are `<1` with fixed margin, the nonzero Poisson frequencies are `o(N/log N)`. If `alpha+beta<1-delta`, nonzero modes are rapidly negligible by smooth Poisson decay.

In particular:
- at `alpha=beta=1/2`, the bound is `N^{39/40+o(1)}`;
- on `alpha+beta=1`, the full interval `2/5<alpha,beta<3/5` is power-saving;
- at `alpha=1/2`, the off-zero lemma reaches `beta<10/19`, with the first BC failure at `beta=10/19`.

## Current barriers / new zero-mode candidate
1. **Off-zero is certified.** G273/G301 independently prove the displayed E1/E2 region, with the intact coefficient `(mu*mu)(g m_0)` and absolutely summable gcd powers.
2. **Zero mode has a new positive candidate from G302.** G302 derives an exact `u=mf/N` change of variables and claims `Z^(0) <<_J N L^{-J}+N^{31/32+o(1)}` throughout the central/macroscopic post-Route111 geometry. This is not yet promoted here: independent audits G323--G326 were created specifically to attack that lemma.
3. The large-`M` / short-`f` nonzero-frequency region `M>=N^{10/19+o(1)}` at `A~N^{1/2}` remains outside the published BC power-saving range.
4. Direct completion followed by Kuznetsov/DI loses the gain because the completed coefficient array depends on the modulus and has full dual length.

Route124's Wright polygon remains a correct theorem attachment but, after G298, is strategically redundant for its literal displayed endpoint block; Route125 is therefore the currently more substantive reciprocal-fraction mechanism.

Primary child: `outputs/G273/RESULT.md`, SHA256 `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`.
