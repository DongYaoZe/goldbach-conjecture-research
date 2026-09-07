# G995 RESULT — character/moment form of the M2 inverse-prime sampling matrix

Date: 2026-09-01  
Durable child: `goldbach-g995-260901`  
Logical session: `s_7327c419e465a6805b929f15`

## Verdict

\[
\boxed{\textbf{EXACT SHIFTED-CHARACTER MATRIX REDUCTION + DIAGONAL 4TH/6TH-MOMENT NO-GO FOR THE SECOND LOG}}
\]

G995 translates the frozen G933 centered inverse-prime sampling discrepancy into multiplicative-character coordinates without throwing away the physical second-prime density. The translation reveals an important distinction:

> the missing G933 logarithm is **not** a standard same-character positive fourth or sixth moment at its natural diagonal scale. It is a **nonprincipal shifted-character covariance matrix**.

On one hard near-top level let

\[
A_d(x)=\sum_{h\asymp H}a_h\sum_{p_1\asymp P}b_1(p_1)
 e_d(C_dh\overline{p_1}x),
\qquad
E_d=\sum_{h,p_1}|a_hb_1(p_1)|^2,
\]

and let the physical inverse-prime sample set be

\[
S_2=\{\overline{p_2}\bmod d:p_2\in\mathcal P_2\},
\qquad n_2=|S_2|.
\]

G933 proves

\[
\mathcal M_d:=\sum_{p_2\in\mathcal P_2}|A_d(\overline{p_2})|^2
=n_2E_d+\mathcal D_d.
\tag{995.1}
\]

G995 first recenters on the unit group

\[
G_d=(\mathbb Z/d\mathbb Z)^\times,
\qquad q=\phi(d),
\]

by setting

\[
U_d=\sum_{x\in G_d}|A_d(x)|^2,
\qquad
\nu_d(x)=1_{S_2}(x)-\frac{n_2}{q},
\]

\[
\boxed{
\mathcal M_d=\frac{n_2}{q}U_d+\mathcal D_d^\times,
\qquad
\mathcal D_d^\times=\sum_{x\in G_d}\nu_d(x)|A_d(x)|^2.
}
\tag{995.2}
\]

This change of centering is harmless at the requested logarithmic precision. Since complete additive Parseval gives

\[
\sum_{x\bmod d}|A_d(x)|^2=dE_d,
\]

we have `0<=U_d<=dE_d`, hence

\[
\boxed{
|\mathcal D_d-\mathcal D_d^\times|
\le n_2\left(1+\frac d{\phi(d)}\right)E_d.
}
\tag{995.3}
\]

For prime-indicator normalization `n_2\asymp P/\log P`. Relative to G933's full-second-log target

\[
\frac{dE_d}{(\log P)^2},
\]

the right side of (995.3) has ratio

\[
\ll \frac{P\log P}{d}\,d^{o(1)}
=d^{\beta-1+o(1)},
\tag{995.4}
\]

a fixed negative power throughout `4/7<\beta<7/12`. Thus the unit-group formulation retains the exact theorem target up to a power-small error.

The multiplicative Fourier transform of `A_d|_{G_d}` is

\[
B_d(\chi):=\sum_{x\in G_d}A_d(x)\overline{\chi(x)},
\qquad
A_d(x)=\frac1q\sum_{\chi\bmod d}B_d(\chi)\chi(x).
\tag{995.5}
\]

For a multiplicative character `\rho`, define

\[
\widehat\nu_d(\rho)
:=\sum_{x\in G_d}\nu_d(x)\overline{\rho(x)}.
\]

Then `\widehat\nu_d(1)=0`, while for every nonprincipal `\rho`

\[
\boxed{
\widehat\nu_d(\rho)=\sum_{p_2\in\mathcal P_2}\rho(p_2)=:P_2(\rho).
}
\tag{995.6}
\]

Define the shifted character autocorrelation

\[
\boxed{
K_d(\rho):=
\sum_{\chi\bmod d}B_d(\chi)\overline{B_d(\rho\chi)}.
}
\tag{995.7}
\]

Then finite-group Fourier inversion gives the central exact identity

\[
\boxed{
\mathcal D_d^\times
=\frac1{q^2}\sum_{\rho\ne1}P_2(\rho)K_d(\rho).
}
\tag{995.8}
\]

This is the character/moment form of the G933 sampling matrix. It preserves the physical `p_2` packet linearly. The constant sampling mode is absent **before** positivity.

There is also an exact Hilbert--Schmidt identity. Put

\[
W_d^\times
:=\sum_{x\in G_d}
\left(|A_d(x)|^2-\frac{U_d}{q}\right)^2.
\]

Direct character orthogonality gives

\[
K_d(\rho)=q\sum_{x\in G_d}|A_d(x)|^2\rho(x),
\]

and therefore

\[
\boxed{
\sum_{\rho\ne1}|K_d(\rho)|^2=q^3W_d^\times.
}
\tag{995.9}
\]

Distinct physical prime samples give exactly

\[
\boxed{
\sum_{\rho\ne1}|P_2(\rho)|^2=qn_2-n_2^2.
}
\tag{995.10}
\]

Consequently Cauchy in the **already centered shift variable** yields

\[
\boxed{
|\mathcal D_d^\times|^2
\le
\left(n_2-\frac{n_2^2}{q}\right)W_d^\times.
}
\tag{995.11}
\]

A sufficient full-second-log theorem is therefore

\[
\boxed{
W_d^\times
\ll
\frac{d^2E_d^2}
{(n_2-n_2^2/q)(\log P)^4}.
}
\tag{995.HS}
\]

Equivalently,

\[
\boxed{
\sum_{\rho\ne1}|K_d(\rho)|^2
\ll
\frac{q^3d^2E_d^2}
{(n_2-n_2^2/q)(\log P)^4}.
}
\tag{995.12}
\]

This is the multiplicative-character Hilbert--Schmidt form of G933's centered fourth/additive-energy theorem. It is not a marginal prime fourth moment.

---

## 1. Dependency and chronology gate

The following project inputs were checked read-only and hash-valid before positive use:

- G828 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G867 `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G869 `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`;
- G871 `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`;
- G878 `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`;
- G933 `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G935 `36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2`;
- G936 `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`.

G934 had a matching sidecar but its `RESULT.md` remained writable at the G995 dependency gate. It is therefore comparison evidence only and is not used positively.

The target `N` remains one fixed adversarial sufficiently large even integer. G995 begins inside the already-positive sampled second moment isolated by G933; no physical Möbius, kappa, or root-number sign erased earlier is reconstructed or reused.

No external theorem is used positively for the new G995 identities or no-go statements. Thus the task's primary-source requirement is vacuous for the newly proved lemmas. Frozen G936 is cited only as project-level literature context, not as a new source theorem proved or re-audited by G995.

---

## 2. Exact unit-group recentering

G933's additive centering uses

\[
\mu_d(x)=1_{S_2}(x)-\frac{n_2}{d}
\]

on all `x mod d`. Multiplicative characters naturally live only on `G_d`. Equation (995.2) is therefore the correct bridge.

Subtracting (995.1) and (995.2) gives exactly

\[
\boxed{
\mathcal D_d-\mathcal D_d^\times
=n_2\left(\frac{U_d}{q}-E_d\right).
}
\tag{995.13}
\]

No assertion that the nonunit part is itself small is required. The crude inequality `U_d<=dE_d` already makes the **change of centering** power-small relative to the desired logarithmic improvement by (995.4).

This is useful because it avoids silently assuming that every additive sample state is a unit while still allowing an exact multiplicative Fourier expansion of the theorem-facing discrepancy.

**Classification:** new proved exact identity + proved scale consequence.

---

## 3. Exact shifted-character sampling matrix

Expanding (995.5),

\[
|A_d(x)|^2
=\frac1{q^2}\sum_{\chi,\psi}
B_d(\chi)\overline{B_d(\psi)}
\chi(x)\overline{\psi(x)}.
\]

Set `\rho=\overline\chi\psi`. The `x`-sum against `\nu_d` is `\widehat\nu_d(\rho)`. Since the principal coefficient vanishes, only `\rho\ne1` survives and (995.8) follows exactly.

For `x=\overline p`,

\[
\overline{\rho(x)}=\rho(p),
\]

which proves (995.6). Thus the second physical prime appears **once**, as its literal short character polynomial. It has not been replaced by a complete residue family or counted twice.

The matrix `K_d(\rho)` is a cross-correlation under multiplicative translation of the character spectrum `B_d`. The desired cancellation is therefore a statement about how the spectrum changes under the same nontrivial shift `\rho` sampled by the second prime packet.

**Classification:** new proved exact character-matrix identity.

---

## 4. Factorization on the exact unit h-layer

The matrix identity above is valid for `A_d|_{G_d}` without any extra assumption on the internal variables. To expose the usual fourth/sixth moment candidates, restrict to the inherited unit h-layer after the exact gcd descent, where `C_dh\overline{p_1}` is a unit modulo `d`.

Define the finite Gauss transform

\[
\Gamma_d(\chi)
:=\sum_{y\in G_d}e_d(y)\overline{\chi(y)}.
\tag{995.14}
\]

and

\[
H(\chi)=\sum_h a_h\chi(h),
\qquad
P_1^-(\chi)=\sum_{p_1}b_1(p_1)\overline{\chi(p_1)}.
\tag{995.15}
\]

Multiplicative Fourier inversion of `e_d(y)` gives exactly

\[
\boxed{
B_d(\chi)=
\Gamma_d(\chi)\chi(C_d)H(\chi)P_1^-(\chi).
}
\tag{995.16}
\]

Nonunit h descendants are not silently inserted into (995.16); they remain in their exact gcd-descended reduced-modulus layers. The no-go below already occurs on the unit prime-modulus top slice, so no claim of a free descendant restoration is needed.

Substituting (995.16) into (995.7),

\[
\begin{aligned}
K_d(\rho)
={}&\sum_\chi
\Gamma_d(\chi)\overline{\Gamma_d(\rho\chi)}
\overline{\rho(C_d)}\\
&\times
H(\chi)\overline{H(\rho\chi)}
P_1^-(\chi)\overline{P_1^-(\rho\chi)}.
\end{aligned}
\tag{995.17}
\]

Thus the exact theorem-facing object is a **shifted cross-character fourth correlation in the `(h,p_1)` spectrum**, paired linearly with `P_2(\rho)`. If one squares (995.17) to use (995.12), an eighth-order correlation in the `H/P_1` factors appears. That is why a plain same-character positive fourth or sixth moment is not literally the G933 matrix theorem.

**Classification:** new proved factorization on the stated unit layer.

---

## 5. The ordinary mixed sixth moment gives only the already-known one log

Before the `p_2` Cauchy, the same unit-layer linear reciprocal packet has the exact character form

\[
\boxed{
S_d=
\frac1q\sum_\chi
\Gamma_d(\chi)\chi(C_d)
H(\chi)P_1^-(\chi)P_2^-(\chi),
}
\tag{995.18}
\]

where

\[
P_2^-(\chi)=\sum_{p_2}b_2(p_2)\overline{\chi(p_2)}.
\]

Finite Plancherel gives

\[
\boxed{\sum_\chi|\Gamma_d(\chi)|^2=q^2.}
\tag{995.19}
\]

Define the positive mixed sixth moment

\[
M_6(d):=
\frac1q\sum_\chi
|H(\chi)|^2|P_1(\chi)|^2|P_2(\chi)|^2.
\tag{995.20}
\]

Cauchy in `\chi` yields exactly

\[
\boxed{|S_d|^2\le qM_6(d).}
\tag{995.21}
\]

Let

\[
A_2=\sum_h|a_h|^2,
\qquad B_i=\sum_p|b_i(p)|^2.
\]

At prime-indicator scale

\[
A_2\asymp H,
\qquad B_i\asymp \frac P{\log P}.
\]

A natural **diagonal-strength** sixth-moment theorem is

\[
M_6(d)\ll A_2B_1B_2L^{O(1)}.
\tag{995.22}
\]

Using `q\asymp d` at power scale and `dH=P^2`, (995.21)--(995.22) give only

\[
\boxed{|S_d|\ll \frac{P^2}{\log P}L^{O(1)}.}
\tag{995.23}
\]

This is exactly the one-density-log strength already reached by G867/G868 before the physical Route125 logarithm is restored.

To reach the G933 full-second-log shell target

\[
|S_d|\ll \frac{P^2}{(\log P)^2},
\]

this architecture would need

\[
\boxed{
M_6(d)
\ll
\frac{A_2B_1B_2}{(\log P)^2},
}
\tag{995.24}
\]

an extra `L^{-2}` **below** ordinary diagonal strength. Such an estimate, if true for the actual correlated factors, would be a new subdiagonal covariance theorem; it is not what is usually meant by obtaining a diagonal-strength sixth moment.

G995 does not prove (995.24).

**Classification:** proved scale no-go for diagonal-strength positive sixth-moment closure; subdiagonal sixth covariance OPEN.

---

## 6. Separate prime fourth moments cannot produce the second log

The obstruction is even sharper for a route using ordinary prime fourth moments.

Restrict to the prime-modulus top subfamily, where every nonprincipal Gauss sum has magnitude `\sqrt d`; the principal character is a lower-dimensional term and is not the source of the hard bound. Hölder with exponents `(2,4,4)` gives, up to the harmless principal contribution,

\[
\boxed{
|S_d|
\ll
\sqrt d\,A_2^{1/2}
M_4^\circ(d;b_1)^{1/4}
M_4^\circ(d;b_2)^{1/4},
}
\tag{995.25}
\]

where

\[
M_4^\circ(d;b)
=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}
\left|\sum_p b(p)\chi(p)\right|^4.
\]

At the natural diagonal scale

\[
M_4^\circ(d;b_i)\asymp B_i^2,
\]

(995.25) again gives

\[
|S_d|\ll P^2/\log P.
\]

To obtain `P^2/(\log P)^2`, (995.25) would require

\[
M_4^\circ(d;b_1)M_4^\circ(d;b_2)
\ll
\frac{B_1^2B_2^2}{(\log P)^4}.
\tag{995.26}
\]

For identical symmetric physical prime cells this becomes

\[
M_4^\circ(d;b)
\ll
\frac{B^2}{(\log P)^2}.
\tag{995.27}
\]

But frozen G878 proves the unconditional diagonal lower floor

\[
M_4^\circ(d;b)
\ge (1-o(1))B^2
\asymp \frac{P^2}{(\log P)^2}
\tag{995.28}
\]

for nondegenerate symmetric prime cells. Hence (995.27) is false by a factor `\asymp(\log P)^2` on that legitimate physical subfamily.

Therefore:

\[
\boxed{
\textbf{a separated positive fourth-moment/Hölder route cannot uniformly supply the G933 second density log.}
}
\]

This is an exact no-go for that architecture, not merely a failure to locate a strong enough theorem.

**Classification:** new proved consequence of frozen G878 diagonal saturation.

---

## 7. The joint semiprime cross-fourth moment has the same barrier

Frozen G828/G871 give

\[
V_d(b_1,b_2)
=\frac1q\sum_{\chi\ne\chi_0}|P_1(\chi)|^2|P_2(\chi)|^2.
\tag{995.29}
\]

On the prime-modulus unit layer, Cauchy between the `H` factor and the joint two-prime factor gives

\[
\boxed{|S_d|\ll\sqrt{dA_2V_d}.}
\tag{995.30}
\]

The diagonal two-prime scale is

\[
V_d\asymp B_1B_2\asymp\frac{P^2}{(\log P)^2},
\]

which again gives only

\[
|S_d|\ll P^2/\log P.
\]

A full second log would require

\[
\boxed{V_d\ll \frac{B_1B_2}{(\log P)^2}}
\tag{995.31}
\]

at this step. For symmetric overlapping cells, frozen G871 gives

\[
V_d\gg B^2,
\]

so (995.31) is again impossible uniformly by a factor `\asymp(\log P)^2`.

Thus even the **correct fixed-level semiprime diagonal fourth moment**, which is powerful enough to repair the material `H` wall in the G828 spectral route, is not by itself the second-density theorem required by G933 after the Parseval repair. The two reductions ask different uses of the same positive prime density.

**Classification:** new log-ledger/no-double-count consequence of frozen G828/G871.

---

## 8. Why increasing the positive moment order does not fix the density ledger

For one prime packet with squared norm `B_i\asymp P/\log P`, a diagonal-strength positive even moment has normalized `L^{2k}` norm on the order of `B_i^{1/2}` after taking the `2k`-th root. Hölder therefore makes each physical prime contribute only the square root of its counting density. Two prime packets together give one total factor `1/\log P`.

Changing from a fourth moment to a sixth or higher positive marginal moment does not create a second independent physical prime count. The additional copies arise from Hölder/TT* conjugation, not from new one-count prime variables.

Accordingly a successful higher-moment theorem must contain **extra centered/shifted anticorrelation beyond diagonal strength**. It cannot be merely a sharp evaluation of the usual positive diagonal.

This is the moment-coordinate counterpart of frozen G934's comparison warning that the prime-density logarithm cannot be counted twice after TT*.

**Classification:** proved norm/log ledger; G934 used only as non-positive consistency evidence.

---

## 9. Minimal successor theorem in character coordinates

The most literal successor keeps the `\rho\ne1` shift and the physical `P_2(\rho)` linearly:

> **M2 shifted-character sampling covariance.** For the hard top/polylog collar and the exact physical weights/masks, prove for some fixed `\delta>0`
> \[
> \boxed{
> \left|
> \sum_{\rho\ne1}P_2(\rho)K_d(\rho)
> \right|
> \ll
> q^2dE_d(\log P)^{-2\delta}.
> }
> \tag{995.SC}
> \]

By (995.8), this gives

\[
|\mathcal D_d^\times|
\ll dE_d(\log P)^{-2\delta}.
\]

Equation (995.3) transfers the same logarithmic gain back to G933's additive discrepancy, because the recentering error is power-small. The full second prime-density logarithm is `\delta=1`; smaller fixed `\delta` already gives a genuine negative logarithm, subject to the inherited fixed restoration budget.

A stronger positive sufficient theorem is the Hilbert--Schmidt bound (995.HS)/(995.12). Unlike an ordinary fourth/sixth moment, it has **no principal shift `\rho=1`**. This is exactly how it avoids the diagonal floors that block (995.27) and (995.31).

On the unit h-layer, substituting (995.17) shows what the theorem must understand arithmetically: simultaneous correlations of

\[
H(\chi)P_1^-(\chi)
\quad\text{and}\quad
H(\rho\chi)P_1^-(\rho\chi)
\]

weighted by the exact Gauss factors, while the same nontrivial shift `\rho` is tested by the physical second-prime polynomial `P_2(\rho)`.

This is genuinely a **mixed additive--multiplicative matrix moment**. Squaring it produces an eighth-order object; calling it merely a "sixth moment" hides the crucial shifted centering.

No frozen project theorem proves (995.SC) or (995.HS).

---

## 10. Finite diagnostics

`outputs/G995/CHECKER.py` verifies on a small prime modulus:

- complete additive Parseval for the toy `A_d`;
- exact unit-group character reconstruction of `A_d`;
- additive versus unit-group recentering identity;
- exact shifted-character matrix identity (995.8);
- exact autocorrelation/Hilbert--Schmidt identity (995.9);
- exact nonprincipal physical prime-sample spectrum (995.10);
- the Cauchy bound (995.11);
- endpoint power bookkeeping showing both diagonal fourth- and sixth-moment routes have shell log power `-1`, whereas the full G933 second-density target has log power `-2`.

Recorded output ends with

```text
G995_CHARACTER_MATRIX_DIAGNOSTICS_PASS
```

Finite checks are diagnostic only. The promoted identities are proved by finite-group Fourier orthogonality and symbolic scale calculations above.

---

## 11. Claim ledger

| Claim | G995 status |
|---|---|
| G933 restricted-Parseval split and sampled target | frozen/hash-valid input |
| unit-group recentering (995.2)--(995.4) | **NEW PROVED LEMMA** |
| exact character sampling matrix (995.8) | **NEW PROVED LEMMA** |
| exact K Hilbert--Schmidt identity (995.9) | **NEW PROVED LEMMA** |
| physical sample spectrum (995.10) | **NEW PROVED LEMMA** |
| Hilbert--Schmidt theorem (995.HS) is sufficient | **NEW PROVED SUFFICIENT CRITERION** |
| unit-layer Gauss/character factorization (995.16)--(995.18) | **NEW PROVED EXACT FACTORIZATION** |
| diagonal-strength mixed sixth moment yields full second log | **NO; yields only one log** |
| diagonal-strength separate prime fourth moments yield full second log | **NO** |
| fourth-moment route could be strengthened two logs below diagonal uniformly | **REFUTED on symmetric cells by frozen G878 lower floor** |
| diagonal-strength joint semiprime cross-fourth yields second log | **NO; one log only** |
| subdiagonal joint cross-fourth two logs below diagonal uniformly | **REFUTED on symmetric cells by frozen G871 lower floor** |
| higher positive marginal moments automatically restore another physical prime-density log | **NO; proved density-ledger obstruction** |
| shifted-character covariance (995.SC) | **OPEN SUCCESSOR THEOREM** |
| current black-box literature already proves (995.SC) | **NOT CLAIMED; G995 performs no independent exhaustive source raid** |
| M2 closed | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing conclusion

G995 answers the task's moment question sharply.

The G933 sampling discrepancy does have an exact character formulation, but the right character variable is a **shift** `\rho`, not merely the same character `\chi`. After a power-harmless unit-group recentering,

\[
\boxed{
\mathcal D_d^\times
=\phi(d)^{-2}
\sum_{\rho\ne1}
P_2(\rho)
\sum_\chi B_d(\chi)\overline{B_d(\rho\chi)}.
}
\]

Thus the second physical prime tests nonprincipal translations of the full `(h,p_1)` character spectrum. This is the multiplicative counterpart of G933's additive difference matrix.

A standard positive fourth or sixth moment at diagonal strength cannot produce the desired second prime-density logarithm. Such moments give only `P^2/\log P`, the already-known one-log shell scale. For the separate-prime fourth and joint semiprime cross-fourth routes, demanding the additional `1/\log P` would force a moment two logarithms below a diagonal lower floor already proved by frozen G878/G871; that is impossible uniformly on legitimate symmetric physical cells.

The minimal survivor is therefore a **centered shifted-character covariance/restriction theorem**, such as (995.SC), or its Hilbert--Schmidt sufficient form (995.HS). A useful higher-moment theorem must encode that nonprincipal shift structure; an ordinary same-character positive moment, no matter whether fourth, sixth, or higher, does not by itself preserve a second independent prime-density gain.

\[
\boxed{\textbf{G995: exact character-matrix reduction; ordinary diagonal 4th/6th moments do not close the G933 sampling discrepancy.}}
\]

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]
