# G551 RESULT — fixed-small proper-projector M2 reduces to a top-dual-frequency signed divisor/semiprime incidence; no current theorem deletes even m=3

Date: 2026-08-31  
Logical session: `s_7f10855e870fab6b5e00eddd`

## Verdict

**PARTIAL POSITIVE STRUCTURAL REDUCTION / CURRENT-THEOREM NO-GO FOR WHOLE FIXED m. Goldbach remains OPEN.**

G551 attacks the hostile-certified nonprimitive M2 proper-projector coordinate directly at one genuinely fixed squarefree quotient `m0>1`, especially `m0=3`, without assuming the unconfirmed G536 large-`m` tail compression.

The starting component is

\[
\mathfrak C_{m_0}
=
\sum_{d\asymp D}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{d,h}(u)
 e_d\!\left(Nh\overline{m_0u}\right),
\qquad D=Q/m_0,
\tag{1}
\]

up to the exact fixed coefficient `mu(m0)/phi(m0)` and inherited local conditions, with balanced M2 scales

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P=N^{\beta/2},\qquad
U=P^2=QH,
\qquad \frac47<\beta<\frac7{12}.
\tag{2}
\]

The theorem-facing target is

\[
\mathfrak C_{m_0}\ll_{A,m_0}Q^2H(\log N)^{-A}.
\tag{3}
\]

G551 does **not** prove (3). It proves a sharper exact localization of the obstruction.

After retaining `(h,d)=1`, expanding that coprimality exactly, and Poisson summing the smooth material-frequency variable `h`, every gcd layer reduces to the divisor incidence

\[
\boxed{d'\mid N-m_0ku,\qquad u=p_1p_2,}
\tag{4}
\]

with dual length

\[
\boxed{K\asymp D/H\asymp Q/H.}
\tag{5}
\]

The zero dual frequency is absent on the primitive-numerator layer, and the exact resonance `N=m0ku` is power-smaller; for the mandatory hostile family `m0=3`, `N=2^j`, the resonance is empty exactly.

A direct absolute count of (4), even after enlarging the semiprime variable to all integers, gives precisely the critical scale

\[
\boxed{\mathfrak C_{m_0}\ll_{m_0}Q^2H(\log N)^{O(1)}.}
\tag{6}
\]

More sharply, restricting the dual variable to `|k|<=K0<=K` gives

\[
\boxed{
\mathfrak C_{m_0}(|k|\le K_0)
\ll_{m_0}
Q^2H\frac{K_0}{K}(\log N)^{O(1)}.
}
\tag{7}
\]

Hence every fixed-power lower-frequency region

\[
K_0\le K N^{-\eta}
\]

is already fixed-power negligible. The genuine fixed-small-quotient obstruction can therefore be localized to

\[
\boxed{k\asymp K=Q/H.}
\tag{8}
\]

This is the main positive G551 reduction.

No audited current theorem then deletes the complete top-`k` family. Fixed `m0` changes theorem normalizations only by constants and does not repair any fixed-power M2 deficit. The cleanest successor theorem is a signed product-sensitive divisor-incidence estimate at (4), stated in Section 7.

A theorem for fixed `m0` would delete only that proper-projector component; it would not delete the primitive `m=1` M2 face.

---

## 1. Hostile-certified fixed-m starting point

G517, independently blind-certified by G535, proves

\[
\boxed{
\text{all nonprimitive conductor lifts}
=-\text{ proper primitive-projector correction}.
}
\tag{9}
\]

The nonprimitive target contains no physical `m=1` face. Its proper-projector aggregate is

\[
\sum_{\substack{dm\asymp Q\\m>1}}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h,u}W_{dm,h}(u)e_d(Nh\overline{mu}).
\tag{10}
\]

Fixing `m=m0` gives (1). Since `m0` is a literal fixed integer,

\[
D\asymp Q,
\qquad
|\mu(m_0)/\phi(m_0)|\asymp_{m_0}1.
\tag{11}
\]

Thus fixing a proper quotient cannot by itself improve an `N` exponent.

### Mandatory m0=3 test

On `q=3p`, `p>3` prime, G535/G517 gives the exact selected kernel

\[
-\frac12 e_p(B\overline{3A})-\frac1{2(p-1)}.
\tag{12}
\]

Its magnitude can stay asymptotic to `1/2`; the corresponding conductor-`p` subspace has rank density tending to `1/2`. On the target family `N=2^j`, `m0=3` is admissible. On the prime-conductor slice `d=p`, the remaining modulus sign is moreover

\[
\mu(d)=-1.
\]

Therefore neither the fixed projector coefficient, low-rank intuition, nor a random-sign heuristic for `mu(d)` can prove the desired deletion. This is a kernel obstruction, not a lower bound for the complete physical sum.

---

## 2. Exact h-Poisson reduction

On the critical primitive-numerator layer `(Nh,dm0)=1`. In particular `(N,d)=1` and the reciprocal phase requires `(m0u,d)=1`.

Expand the retained h-coprimality exactly:

\[
1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c).
\]

Write

\[
d=cd',\qquad h=ct.
\]

Then

\[
e_{cd'}\!\left(Nct\overline{m_0u}\right)
=e_{d'}\!\left(Nt\overline{m_0u}\right),
\tag{13}
\]

while the smooth `t` interval has length `H/c` and `d'~D/c`. Poisson summation gives a dual integer `k` with effective length

\[
\frac{d'}{H/c}=\frac DH=K,
\tag{14}
\]

independent of the gcd layer, and the exact congruence

\[
k\equiv N\overline{m_0u}\pmod{d'}.
\]

This is equivalent to the divisor incidence (4).

No Cauchy inequality and no semiprime compression has been used: both primes remain explicit in `u=p1p2`.

---

## 3. Zero, resonance, and principal modes

### Zero dual frequency

If `k=0`, then `d'|N`. The primitive-numerator condition gives `(d',N)=1`, so there is no critical `d'>1` zero mode. The deep `d'=1` residue is lower-dimensional.

### Exact resonance

If

\[
N-m_0ku=0,
\]

then `u|N/m0` and `k` is determined. Thus there are only `N^{o(1)}` possible `(k,u)` before physical restrictions, and the restored contribution is

\[
O_{m_0}(QH N^{o(1)}),
\]

power-smaller than `Q^2H`. For `m0=3`, `N=2^j`, it is exactly empty.

### Principal character after detecting (4)

The full smooth Poisson coefficient in `k` has zero mean on the dyadic `h` packet. Poisson inversion shows that the complete principal `k` sum vanishes in the idealized compactly supported packet; standard dual truncation introduces only arbitrary-power tails. Thus the critical top-`k` family is nonprincipal.

These facts prevent a hidden zero/principal main term from explaining the obstruction.

---

## 4. Critical absolute count and top-frequency localization

For one gcd layer `c`, fix `|k|<=K0`. Since `(m0k,d')=1` on a soluble critical tuple, (4) places `u` in one residue class modulo `d'`. Therefore

\[
\#\{u\asymp U:u\equiv b\pmod{d'}\}
\ll U/d'+1
\ll_{m_0} cH+1.
\tag{15}
\]

Restoring the Poisson amplitude and the `d',k` families gives

\[
\frac Hc\cdot\frac Dc\cdot K_0\cdot(cH+1).
\tag{16}
\]

At `K0=K=D/H`, the main term is

\[
\ll_{m_0}\frac{Q^2H}{c},
\]

while the `+1` term is power-smaller. Summing all exact gcd layers costs only fixed divisor/polylogarithmic factors. This proves (6).

Keeping `K0` symbolic proves (7). Thus G551 deletes all dual frequencies separated from the top by a fixed power. No analogous deletion of `k~K` follows from counting alone.

---

## 5. Character / large-sieve meaning of the surviving wall

On the main `c=1` layer, multiplicative detection of (4) produces schematically

\[
H\sum_{d\sim D}\frac{\mu(d)}{\phi(d)}
\sum_{\chi\ne\chi_0}
\overline{\chi(N)}
K_\chi P_{1,\chi}P_{2,\chi},
\tag{17}
\]

with lengths

\[
K=D/H,\qquad P_1\asymp P_2\asymp P.
\]

Their product obeys

\[
\boxed{KP^2=DQ\asymp_{m_0}D^2.}
\tag{18}
\]

Thus the main layer sits exactly at conductor-square total product length. Standard multiplicative large sieve plus generic Cauchy is critical. The `c>1` gcd layers retain the reciprocal `1/c` counting ledger and must be restored jointly rather than treated as independent conductor-square copies.

Equation (18) explains why fixing `m0` does not open a large-sieve power gap.

---

## 6. Published/current theorem audit

### Direct Fouvry--Shparlinski / Baker

The fixed cofactor changes constants only. On the balanced residual-free semiprime cell the hostile-certified best direct FS exponent remains

\[
1+\frac{7\beta-4}{8}.
\]

Hence the power miss is

\[
\boxed{N^{(7\beta-4)/8}},
\tag{19}
\]

positive at every strict M2 point and tending to `N^{1/96}` at the hostile upper endpoint. Prime-specific Baker/FS variants remain outside the required exponent region as well.

### Bettin--Chandee

The inherited exponents

\[
\frac12+\frac{19}{20}\beta,
\qquad
\frac7{16}+\beta
\]

remain above `1` throughout M2. A fixed multiplier does not change this.

### Wright 2026 fixed complementary factor

Wright's improved Bettin--Chandee theorem explicitly includes a denominator factor `R`. In the fixed-m packet the natural substitution is

\[
M\asymp Q,\qquad N_1\asymp U=QH,\qquad A\asymp H,\qquad R=m_0=O(1),
\qquad |\vartheta|\asymp Q^2.
\]

Its theorem gives

\[
\mathcal B\ll Q^2H^2 Q^{-1/20+o(1)}.
\]

Relative to `Q^2H`, the miss is

\[
\boxed{H Q^{-1/20}=Q^{2\beta-21/20}},
\tag{20}
\]

which ranges from `Q^{13/140}` to `Q^{7/60}` across the M2 endpoints. Wright's new `R`-sensitive gain is useful when `R` grows; at `R=m0` fixed it supplies only a constant.

### Dong--Robles--Zeindler 2026 bilinear Kloosterman fractions

If one compresses `u` only for theorem testing and freezes `h`, the combined bilinear theorem with

\[
M\asymp Q,\qquad N_1\asymp U=QH,\qquad b=m_0,\qquad a=Nh\asymp Q^2H
\]

gives per `h`

\[
Q^{23/12}H^{5/6+o(1)}.
\]

Restoring all `h` absolutely yields

\[
Q^{23/12}H^{11/6+o(1)},
\]

whose ratio to the target is

\[
\boxed{Q^{-1/12}H^{5/6}}.
\tag{21}
\]

This is `Q^{1/28}` at `beta=4/7` and `Q^{1/18}` at `beta=7/12`. Thus the new balanced bilinear saving is insufficient once the material-frequency family is fully charged.

### Current complete-Kloosterman technology

Reciprocity moves the inverse to the `d` variable modulo

\[
c=m_0u\asymp U=QH.
\]

Completing `d~D` creates dual length

\[
c/D\asymp H.
\]

The resulting complete-Kloosterman family has short `H x H` geometry, with `H` only about `c^{1/8--1/7}` on M2. The strongest current Blomer--Pascadi 2026 and Pascadi 2025 power savings attach to substantially longer complete bilinear ranges; moreover completing the full `mu(d)` coefficient recreates the nonseparable Fourier array already identified in the hostile-certified M2 ancestry. Vaughan-before-completion yields real Type-I component gains but leaves the rough Type-II corridor.

Therefore no audited 2025--26 Kloosterman theorem closes the whole fixed-m packet.

### Unequal prime splitting

The fixed-m family contains the balanced cell `p1~p2~P`. Winning only after forcing an unequal split can delete a component but cannot delete fixed `m0` as a whole. Compressing `u` loses the factorization; retaining both primes returns the product-sensitive critical geometry above.

---

## 7. Weakest exact fixed-m theorem left by G551

Because lower dual frequencies are already power-small, it suffices to control the top band.

Let

\[
D=Q/m_0,\qquad K=D/H,\qquad P^2=QH.
\]

A sufficient new theorem is: for every fixed `A>0`, uniformly for fixed admissible squarefree `m0>1` and fixed adversarial even `N`,

\[
\boxed{
\begin{aligned}
\mathcal I_{m_0}(N):={}&
\sum_{k\asymp K}
\sum_{p_1,p_2\asymp P}
\alpha_{k,p_1,p_2}
\sum_{\substack{d\asymp D\\d\mid N-m_0kp_1p_2}}^{sf}
\mu(d)W_{d,k,p_1,p_2}\\
&\ll_{A,m_0}Q^2(\log N)^{-A}.
\end{aligned}}
\tag{22}
\]

All exact inherited gcd and smooth localizer conditions are part of the statement. Multiplying by the Poisson amplitude `H` then proves (3). A fixed-power estimate `Q^{2-eta}` is stronger and also sufficient.

Equivalent main-layer character form: obtain a fixed-power or arbitrary-log improvement in the nonprincipal same-character `K x P x P` moment at total product length `~D^2`, preserving the signed modulus family rather than separating it into positive independent moments.

This is the genuine remaining fixed-small proper-projector theorem interface.

---

## 8. Classification

| Claim | G551 verdict |
|---|---|
| nonprimitive lifts = negative proper projector | **hostile-certified input G517/G535** |
| fixed `m0` coefficient tends to zero | **NO** |
| `m0=3, N=2^j` removed by gcd/exceptional layer | **NO** |
| prime-conductor `mu(d)` supplies random signs | **NO; constant `-1` on that slice** |
| legal h-Poisson at fixed `m0` | **proved_lemma** |
| exact incidence `d'|N-m0 k p1 p2` | **proved_lemma** |
| critical zero dual mode | **NO on primitive-numerator layer** |
| exact resonance is critical | **NO; power-small; empty for `m0=3,N=2^j`** |
| absolute post-Poisson count | **critical `Q^2H log^O(1)`** |
| lower dual frequencies `K0<=K N^-eta` | **fixed-power negligible** |
| only top `k~Q/H` remains critical | **proved structural localization** |
| standard character large sieve closes main layer | **NO; conductor-square saturation** |
| direct FS/Baker closes fixed `m0` | **NO; deficit (19)** |
| BC closes fixed `m0` | **NO** |
| Wright 2026 fixed-factor theorem closes fixed `m0` | **NO; miss (20)** |
| DRZ 2026 bilinear theorem closes after h restoration | **NO; miss (21)** |
| current BP/Pascadi complete-Kloosterman technology closes whole fixed `m0` | **NO verified attachment** |
| whole fixed `m0=3` deleted | **NO / OPEN** |
| primitive `m=1` M2 deleted | **NO / OPEN** |
| Goldbach | **OPEN** |

---

## 9. Provenance

Project/source hashes used in the audit:

- G551 task: `a984afa278cc556b7f79c88d7631cfa421a1759feaa35d51c8b92bca47a299ba`;
- G535 RESULT: `2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8`;
- G517 RESULT: `7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331`;
- Route234: `64ae8bd059f1db1c45c4201f7bf74b02d9d90dd29c1a4d66e75ba32dce522ca7`;
- G493 RESULT: `190070563f96a7a44c7508088fe54b576e0339bfdae746d64ec697e37aeefa20`;
- G537 RESULT: `ec91c1aa00df19d89bb9bdafa767b660e1517b9710c354b2da78618cb88314c3`;
- Wright 2026 cached TeX: `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`;
- Dong--Robles--Zeindler 2026 cached source: `614cfbc06261ce6ee27d40aa3090ec8ad9b03e4a36438e83c1d7af98795843a8`;
- Pascadi 2025 cached source: `22386753c9e4f43ddaa49b2e43cc97e33dbc4f5bf923a63600ca545bc54ec503`.

No unconfirmed G536 tail estimate is used in the proof or verdict.

## Bottom line

Fixing the proper quotient, even at `m0=3`, does not itself break the M2 exponent wall. But it permits a clean direct material-frequency Poisson transform that was not yet recorded for this proper-projector coordinate. That transform removes all fixed-power lower dual frequencies and isolates the entire live fixed-m difficulty in the single top-frequency divisor incidence

\[
\boxed{
d\mid N-m_0k p_1p_2,\qquad k\asymp Q/H.}
\]

The absolute count of this incidence is exactly critical, and all currently audited reciprocal/Kloosterman/character theorems miss after the complete family ledger is restored. The next theorem should attack this signed product-sensitive incidence (or its equivalent nonprincipal same-character covariance) directly.

**Goldbach remains OPEN.**
