# G933 RESULT — inverse-prime restricted Parseval: the density main is harmless; the sampling discrepancy is the missing second log

Date: 2026-09-01
Logical session: `s_b042db4547d7a7c8efce4a74`

## Verdict

\[
\boxed{\textbf{EXACT RESTRICTED-PARSEVAL DISCREPANCY REDUCTION; NO SECOND PRIME-DENSITY LOG PROVED.}}
\]

G867/G868 recover the full missing M2 material factor `H` by one Cauchy step in the second prime and then enlarging the inverse-prime samples to the complete additive Fourier group.  The remaining logarithmic loss can be localized more sharply than the statement “complete Parseval loses prime density.”

For one hard large-divisor cell write

\[
A_d(x)
:=\sum_{h\asymp H}a_h\sum_{p_1\asymp P}b_1(p_1)
 e_d(C_dh\overline{p_1}x),
\qquad
E_d:=\sum_{h,p_1}|a_hb_1(p_1)|^2,
\tag{933.1}
\]

and let

\[
\mathcal P_2
:=\{p_2\asymp P:\ p_2\text{ is in the physical prime support}\},
\qquad n_2:=|\mathcal P_2|.
\]

On the G867 large-divisor range the inverse samples are distinct, so

\[
\mathcal M_d(C_d)
:=\sum_{p_2\in\mathcal P_2}|A_d(\overline{p_2})|^2
\tag{933.2}
\]

is a genuine restriction of complete Parseval.  Introduce the centered inverse-prime sampling measure

\[
\mu_d(x)
:=1_{\{\overline{p_2}:p_2\in\mathcal P_2\}}(x)-\frac{n_2}{d}.
\tag{933.3}
\]

Then **exactly**

\[
\boxed{
\mathcal M_d(C_d)=n_2E_d+\mathcal D_d(C_d),
}
\tag{933.4}
\]

where

\[
\mathcal D_d(C_d)
:=\sum_{x\bmod d}\mu_d(x)|A_d(x)|^2.
\tag{933.5}
\]

The first term is the true prime-density main.  In prime-indicator normalization,

\[
n_2\asymp \frac P{\log P},
\qquad E_d\asymp \frac{HP}{\log P},
\tag{933.6}
\]

so

\[
n_2E_d\asymp \frac{HP^2}{(\log P)^2}.
\tag{933.7}
\]

This is already much smaller than the sampled-moment bound needed to recover a full second logarithm.  Indeed, a sufficient full-second-log target is

\[
\mathcal M_d(C_d)
\ll \frac{dE_d}{(\log P)^2},
\tag{933.8}
\]

and

\[
\frac{n_2E_d}{dE_d/(\log P)^2}
\asymp \frac{P\log P}{d}
=d^{\beta-1+o(1)}\to0
\tag{933.9}
\]

uniformly on the M2 hard strip.  Thus the natural prime density is not the obstruction.  The whole missing logarithm is concentrated in the centered sampling discrepancy `\mathcal D_d`.

Expanding (933.5), using complete additive orthogonality and G867 injectivity of `(h,p_1)\mapsto h\overline{p_1}\pmod d`, gives the exact off-diagonal formula

\[
\boxed{
\begin{aligned}
\mathcal D_d(C_d)
={}&\sum_{(h,p_1)\ne(h',p_1')}
 a_h\overline{a_{h'}}b_1(p_1)\overline{b_1(p_1')}\\
&\times
\sum_{p_2\in\mathcal P_2}
 e_d\!\left(
 (h\overline{p_1}-h'\overline{p_1'})\overline{p_2}
 \right).
\end{aligned}}
\tag{933.10}
\]

(up to the harmless fixed unit `C_d`, which may be absorbed into the nonzero numerator).  Hence the requested “second prime-density log” is precisely a **matrix-average theorem for homogeneous reciprocal-prime sums over the whole correlation family**, not a missing diagonal density factor.

A current pointwise theorem does reach the numerical M2 prime length.  Korolev--Changa (2020), Theorem 1, for arbitrary modulus `q`, proves for

\[
T_q(X)=\sum_{n\le X}'\Lambda(n)e_q(a\overline n)
\]

and `q^{1/2+\varepsilon}\le X\le q^{\beta_0}` the first branch

\[
T_q(X)\ll Xq^\delta(Xq^{-1/2})^{-\alpha},
\quad
\alpha=\frac{29-5\sqrt{33}}8=0.034648\ldots,
\quad
\beta_0=0.649625\ldots .
\tag{933.11}
\]

Since M2 has `P=d^\beta`, `4/7<\beta<7/12<\beta_0`, this is the relevant branch.  Even granting the most favorable smooth/unweighted transfer and letting the harmless source parameter `\delta\downarrow0`, the pointwise power saving is only

\[
d^{-\sigma_{KC}},
\qquad
\sigma_{KC}=\alpha(\beta-1/2)=\frac\alpha2\eta,
\qquad \eta:=2\beta-1.
\tag{933.12}
\]

A direct insertion of any pointwise bound

\[
\left|\sum_{p\sim P}e_d(t\overline p)\right|
\ll P d^{-\sigma}L^{O(1)}
\qquad(t\ne0)
\tag{933.13}
\]

into (933.10), followed by the legal triangle inequality over all pair correlations, gives at power scale

\[
|\mathcal D_d|
\ll H^2P^3d^{-\sigma}L^{O(1)}.
\tag{933.14}
\]

Against the G869 sampled-moment target `dE_dL^{-2\delta_0}` this requires

\[
H^2d^{-\sigma}L^{O(1)}\ll1,
\tag{933.15}
\]

so even one fixed logarithmic improvement by this `\ell^1`-over-correlations architecture needs

\[
\boxed{\sigma\ge2\eta+o(1).}
\tag{933.16}
\]

Korolev--Changa instead has the best first-branch coefficient `\sigma/\eta=\alpha/2`.  The required coefficient is `2`; their ratio is therefore

\[
\boxed{
\frac{2}{\alpha/2}=\frac4\alpha=115.4456\ldots .
}
\tag{933.17}
\]

Thus the in-range homogeneous pointwise reciprocal-prime theorem is **far too weak after the full correlation family is restored**.  This is not a logarithmic near miss; the `H^2` correlation mass destroys the pointwise power gain.

The correct successor must average the prime reciprocal Fourier coefficients jointly with the physical correlation coefficients before positivity.  One exact sufficient formulation is obtained by writing

\[
C_d(k):=\sum_{u-v\equiv k\,(d)}c_u\overline{c_v},
\qquad c_{h\overline{p_1}}:=a_hb_1(p_1).
\tag{933.18}
\]

Then

\[
\mathcal D_d=\sum_{k\ne0}C_d(k)\widehat\mu_d(k),
\qquad
\widehat\mu_d(k)=\sum_{p_2\in\mathcal P_2}e_d(k\overline{p_2}),
\tag{933.19}
\]

and Parseval gives

\[
\sum_k|\widehat\mu_d(k)|^2=d\,n_2(1-n_2/d).
\tag{933.20}
\]

Therefore a centered additive-energy theorem

\[
\boxed{
\sum_{k\ne0}|C_d(k)|^2
\ll
\frac{dE_d^2}{n_2(\log P)^4}
}
\tag{933.21}
\]

would imply by Cauchy

\[
|\mathcal D_d|\ll \frac{dE_d}{(\log P)^2}
\tag{933.22}
\]

and hence the full second logarithm (933.8).  More generally, replacing `(\log P)^{-4}` by `L^{-4\delta}` yields the G869 `L^{-2\delta}` sampled-moment improvement.  Equation (933.21) is not proved here; it is the sharp restricted-Parseval / dispersion successor target.

If the full second log (933.8) were proved, the one outer `p_2` Cauchy would give

\[
|T_d|
\ll \frac{P\sqrt{dH}}{(\log P)^2}.
\tag{933.23}
\]

G868's divisor/lift restoration then gives, before the Route125 macroscopic weight,

\[
\ll \frac{Q^2}{(\log P)^2}.
\tag{933.24}
\]

The physical Route125 factor `\asymp\log N` consumes only one logarithm, and `\log P\asymp\log N`, leaving the clean arithmetic reserve

\[
\boxed{Q^2/\log N.}
\tag{933.25}
\]

This would be a genuine spare log.  It still would not automatically finish the fully restored M2 theorem because the currently certified tensor/Mellin/endpoint interface carries a fixed positive `L^{C_{rest}}` budget.  A complete M2 deletion needs enough extra logarithmic margin to pay that budget, or a direct nonseparable theorem with smaller restoration cost.

The final G933 classification is therefore:

\[
\boxed{\textbf{the second density is present in the sampling main term, but controlling its discrepancy requires a new joint/matrix theorem.}}
\]

No such theorem is supplied by current frozen project inputs or by the current primary literature audit.  G935/G936 independently support the same structural diagnosis in character-spectrum and Kloosterman-interface coordinates.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency gate

Positive project inputs used here were checked frozen/hash-valid before use:

- G867 RESULT SHA-256 `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G868 `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- G869 `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`;
- G828 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G878 `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`;
- G935 `36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2`;
- G936 `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`.

G925 and G932 were present but were writable/no-sidecar at the G933 dependency check and therefore are not used positively.  Their content is only provisional consistency evidence.

The target `N` stays fixed and adversarial throughout.  No target average is introduced.

---

## 2. Frozen G867/G868 packet and chronology

The large-divisor G867 packet is

\[
T_d
=\sum_{p_2}b_2(p_2)A_d(\overline{p_2}),
\]

with `A_d` as in (933.1).  G867 applies Cauchy once in `p_2`, then enlarges the nonnegative inverse-prime samples to all `x mod d`, and only then uses complete Parseval.  The collision relation is diagonal because `d>C_*HP` and `P\gg H`.

No physical Möbius/kappa/root-number sign is used after this positivity.  G933 starts **inside the positive sampled second moment**, so it does not recreate any erased sign.  The exact inverse-sampling orthogonality and one-count are preserved.

In prime-indicator normalization G868 gives

\[
\|a\|_2^2\ll H,
\qquad
\|b_i\|_2^2\ll P/\log P,
\]

hence the existing clean shell bound

\[
|T_d|\ll P\sqrt{dH}/\log P.
\]

G868 also proves that proper divisor and lift restoration does not consume an additional logarithm.  The single clean `1/\log P` is exactly consumed by the Route125 `+\log N` weight.

---

## 3. Exact density/discrepancy decomposition

Complete Parseval gives

\[
\sum_{x\bmod d}|A_d(x)|^2=dE_d.
\tag{933.26}
\]

Because the inverse-prime samples are distinct, (933.3) satisfies

\[
\sum_x\mu_d(x)=0.
\]

Therefore

\[
\begin{aligned}
\mathcal M_d
&=\sum_x\left(\frac{n_2}{d}+\mu_d(x)\right)|A_d(x)|^2\\
&=n_2E_d+\mathcal D_d,
\end{aligned}
\]

which proves (933.4) exactly.

No probabilistic equidistribution assumption is used.  The word “density main” refers only to the exact projection of the sampling indicator onto the constant additive mode.

The ratio (933.9) is power-small because

\[
\beta-1\in\left(-\frac37,-\frac5{12}\right).
\]

Thus even the relatively weak target `dE_d/(\log P)^2` permits the discrepancy to be power-larger than the natural density main.  G933 does not need true random-sampling strength.

---

## 4. Exact reciprocal-prime correlation formula

Write

\[
u(h,p_1)=C_dh\overline{p_1}\pmod d.
\]

G867 proves `u` is injective on the hard cell.  Expanding `|A_d(x)|^2` in (933.5) gives

\[
\sum_{h,p_1,h',p_1'}
 a_h\overline{a_{h'}}b_1(p_1)\overline{b_1(p_1')}
 \sum_x\mu_d(x)e_d((u-u')x).
\]

For `u=u'`, the inner sum is zero because `\sum_x\mu_d(x)=0`.  For `u\ne u'`, the constant part of `\mu_d` has zero additive transform, leaving exactly the inverse-prime sum.  This proves (933.10).

This identity is the central structural advance of G933: the second prime-density question is now an explicit covariance between the physical `(h,p_1)` difference spectrum and the reciprocal-prime Fourier spectrum.

---

## 5. Pointwise reciprocal-prime theorem: in range, wrong aggregation

Primary source audited directly:

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Matematicheskie Zametki 108:1 (2020), 94--101; English translation Math. Notes 108:1 (2020), 87--93; DOI `10.4213/mzm12693` / `10.1134/S0001434620070081`.

The current MathNet journal record and the full primary PDF were checked on 2026-09-01.  Theorem 1 states the arbitrary-modulus range `q^{1/2+epsilon}<=X<=q^{3/2}` and the first branch (933.11), with the printed constants `alpha` and `beta_0` above.  No correction or withdrawal affecting this theorem was located in the current journal record.

This resolves a potential literature-label confusion.  Some neighboring Korolev work treats the more general inhomogeneous phase `a\overline p+bp` and has a longer starting range (about `q^{3/4+epsilon}` in the cited comparison).  The G933 discrepancy (933.10) is the **homogeneous** reciprocal-prime phase, so the 2020 Korolev--Changa theorem is the relevant pointwise comparison and does reach M2 lengths.

However G933 does not import (933.11) as a positive physical bound, because the source theorem is written for a von-Mangoldt-weighted prefix and the exact physical localizer class would require a separate Abel/tensor transfer audit.  Instead G933 grants the strongest favorable transfer as a no-go comparison.  Even under that optimistic grant, (933.16)--(933.17) show the pointwise theorem is far too weak after `\ell^1` restoration of all correlations.

Thus the negative conclusion is robust: improving the pointwise theorem modestly cannot solve the requested sampled second moment.  One must average before absolute values.

---

## 6. Joint-energy / matrix successor theorem

Define the weighted difference spectrum by (933.18).  Then (933.19) is exact.  Additive Parseval for the centered sampling measure gives (933.20).

Cauchy therefore gives

\[
|\mathcal D_d|^2
\le d n_2(1-n_2/d)
\sum_{k\ne0}|C_d(k)|^2.
\tag{933.27}
\]

Consequently (933.21) implies (933.22).  Equivalently, since

\[
\sum_x\bigl(|A_d(x)|^2-E_d\bigr)^2
=d\sum_{k\ne0}|C_d(k)|^2,
\]

a sufficient centered fourth-moment form is

\[
\boxed{
\sum_{x\bmod d}\bigl(|A_d(x)|^2-E_d\bigr)^2
\ll
\frac{d^2E_d^2}{n_2(\log P)^4}.
}
\tag{933.28}
\]

This theorem is weaker than demanding random inverse-prime sampling, but stronger than coefficient-blind complete Parseval.  It is exactly the kind of bilinear/dispersion theorem the G933 objective asks for: it preserves the complete Fourier framework but uses the factorable arithmetic structure of the occupied `(h,p_1)` spectrum before positivity.

No frozen theorem proves (933.21) or (933.28).  G935's joint-large-spectrum audit reaches the analogous conclusion in multiplicative-character coordinates: marginal Parseval tails are insufficient; same-character joint incidence/fourth-moment information is required.  G936's current-literature raid likewise finds strong local Kloosterman theorems but no black-box theorem whose exact interface supplies the needed fixed-level matrix covariance.

---

## 7. Log ledger if the theorem existed

Existing G868:

\[
\mathcal M_d\le dE_d
\quad\Longrightarrow\quad
|T_d|\ll \frac{P\sqrt{dH}}{\log P}.
\]

Full second sampled log:

\[
\mathcal M_d\ll \frac{dE_d}{(\log P)^2}
\quad\Longrightarrow\quad
|T_d|\ll \frac{P\sqrt{dH}}{(\log P)^2}.
\]

At `d\lesssim Q` and `P^2=QH`, this is `P^2/(\log P)^2`.  G868's exact divisor/lift sums then give `Q^2/(\log P)^2` before the macroscopic Route125 weight.  Multiplication by `\asymp\log N` leaves `Q^2/\log N` up to constants because `\log P=(\beta/2)\log N`.

Hence **one full second prime-density log is arithmetically sufficient to leave one clean spare log after Route125**.  The only remaining caveat is the fixed legal tensor/localizer restoration budget, which is currently certified only as `L^{O(1)}`.

---

## 8. Diagnostics

`outputs/G933/CHECKER.py` verifies:

- `eta=2 beta-1` gives `1/7` and `1/6` at the M2 endpoints;
- the occupied-frequency density exponent `3 beta-2` is `-2/7` to `-1/4`;
- the density-main/full-second-log ratio exponent `beta-1` is `-3/7` to `-5/12`;
- the pointwise `\ell^1` architecture requires `sigma=2/7` to `1/3` at the endpoints;
- Korolev--Changa's first-branch idealized exponent is only `0.00247488...` to `0.00288736...` when the source `delta` tends to zero;
- the coefficient ratio is `4/alpha=115.445626...`.

Recorded output ends with

```text
G933_EXPONENT_LEDGER_PASS
```

These computations are diagnostics only.  The promoted reductions are the exact identities and symbolic scale arguments above.

---

## 9. Claim ledger

| Claim | G933 status |
|---|---|
| G867 one-sided Cauchy + complete Parseval H-repair | frozen/hash-valid input |
| G868 one net prime-density `1/log P` and exact log ledger | frozen/hash-valid input |
| G869 sampled-moment successor target / top-collar localization | frozen/hash-valid input |
| exact restricted-Parseval split `M_d=n_2E_d+D_d` | **NEW PROVED LEMMA** |
| density main already has two prime-density factors | **NEW exact scale consequence** |
| density main is power-smaller than full-second-log target | **NEW proved exponent consequence** |
| exact off-diagonal reciprocal-prime formula (933.10) | **NEW PROVED LEMMA** |
| Korolev--Changa homogeneous theorem reaches M2 length | **primary-source range audit** |
| KC first-branch printed exponent on M2 | **primary-source + exact substitution** |
| pointwise theorem + `l1` correlation restoration needs `sigma>=2 eta` | **NEW proved no-go for that architecture** |
| KC pointwise exponent closes the discrepancy by this route | **NO; short by factor `4/alpha≈115.45` in exponent coefficient** |
| centered additive-energy theorem (933.21) is sufficient | **NEW proved sufficient criterion** |
| such a matrix/energy theorem is currently proved | **NO / OPEN** |
| full second sampled log would leave clean `Q^2/log N` after Route125 | **proved conditional ledger** |
| current full M2 deletion | **NOT PROVED** |
| binary Goldbach | **OPEN** |

---

## 10. Parent-facing conclusion

The right interpretation of the G867/G868 “lost second prime-density log” is now exact.

Complete Parseval did not lose a mysterious prime count on the diagonal.  Restricted inverse-prime sampling decomposes into a density main plus a centered discrepancy.  The density main already contains the full second prime density and is power-smaller than what G933 needs.  The obstruction is entirely the discrepancy, which is an off-diagonal matrix of homogeneous reciprocal-prime sums indexed by differences of the physical `(h,p_1)` spectrum.

The strongest directly relevant pointwise theorem is not out of range: Korolev--Changa 2020 reaches arbitrary moduli from `q^{1/2+epsilon}`.  But this does not solve G933.  If it is applied frequency by frequency and the `H^2` pair family is then restored absolutely, the required power saving would be `d^{-2 eta}`, whereas the theorem supplies at best `d^{-alpha eta/2}` (ignoring its arbitrarily small `q^delta` loss).  The exponent coefficient misses by a factor about `115.45`.

So the successor is no longer “find a better pointwise prime Kloosterman sum.”  It is a **joint restricted-Parseval / additive-energy / matrix covariance theorem** such as (933.21), or an equivalent signed cross-level theorem before positivity.  A full second sampled logarithm would indeed leave one clean `1/log N` after Route125, but that theorem has not been proved.

\[
\boxed{\textbf{G933: structural reduction and sharp no-go for pointwise restoration; M2 and Goldbach remain OPEN.}}
\]
