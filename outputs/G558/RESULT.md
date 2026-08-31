# G558 RESULT — blind duplicate PASS for fixed-small-m top-dual-frequency localization

Date: 2026-08-31
Durable child: `goldbach-g558-260831`
Logical session: `s_3f8ffae8c9556f7892bee2bd`

## Verdict

**BLIND DUPLICATE PASS / EXACT STRUCTURAL LOCALIZATION. No whole fixed-`m` deletion. M2 OPEN. Goldbach remains OPEN.**

G558 independently replayed G551's fixed-small-proper-quotient argument **without reading G551 or Route239/240 before freezing `PROVISIONAL.md`**. The blind provisional SHA-256 is

```text
f7526be741b3402795cc87664b95ba9d80acafb11d005099ce3a45afe9a3854a
```

and remained unchanged after unblinding.

Starting only from hostile-certified G517/G535/Route237 algebra, G558 fixes one literal squarefree proper quotient `m=m0>1`, especially `m0=3`, and proves the exact material-frequency Poisson/gcd transform

\[
\boxed{d'\mid N-m_0kp_1p_2}
\]

with dual length

\[
\boxed{K\asymp D/H\asymp Q/H},
\qquad D=Q/m_0.
\]

The gcd layer is especially clean: after expanding `1_(h,d)=1` and writing `d=g d'`, squarefreeness gives

\[
\boxed{\mu(d)\mu(g)=\mu(d')},
\]

so the surviving signed modulus coefficient is exactly `mu(d')`; and

\[
\frac{H/g}{d'}=\frac Hd,
\]

so the dual scale is independent of the gcd branch.

For every fixed `eta>0`, the complete nonresonant band

\[
|k|\le K N^{-\eta}
\]

is fixed-power negligible:

\[
\boxed{
\mathcal C_{m_0}(|k|\le K N^{-\eta})
\ll_{m_0}Q^2H N^{-\eta+o(1)}.
}
\]

The zero mode and exact equality resonance are also harmless. The only fixed-power-critical part of this architecture is therefore

\[
\boxed{
|k|\asymp Q/H,
\qquad
d'\mid N-m_0k p_1p_2,
\qquad
\mu(d')\text{ retained}.
}

At that top frequency, the absolute divisor-incidence ledger returns exactly `Q^2H N^o(1)` and provides no fixed positive power. Thus G558 confirms G551's structural localization but does **not** delete even the hostile fixed component `m0=3`.

---

## 1. Blindness protocol and accepted input

The task required G558 not to open G551 or Routes239/240 before a provisional freeze. Before that freeze G558 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G558.md`;
- G517 RESULT/TRACE;
- G535 RESULT/TRACE;
- hostile-certified Route237.

No G551-derived synthesis was opened. The complete blind derivation was written to `outputs/G558/PROVISIONAL.md`, set read-only, and hashed before the fence was lifted.

The accepted fixed proper-projector component is, up to the fixed coefficient `mu(m0)/phi(m0)` and inherited localizers,

\[
\mathcal C_{m_0}
=
\sum_{d\asymp D}^{sf}\mu(d)
\sum_{u=p_1p_2\asymp U}
\sum_h 1_{(h,d)=1}W_{d,u}(h)
 e_d(Nh\overline{m_0u}),
\tag{1}
\]

where

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2+o(1)},\qquad
U=P^2=QH=N^{\beta+o(1)},
\qquad
D=Q/m_0,
\]

and

\[
\frac47<\beta<\frac7{12}.
\tag{2}
\]

The theorem-facing critical scale before the original Route125 `H^{-1}` prefactor is `Q^2H`.

---

## 2. Exact gcd descent and sign

Expand

\[
1_{(h,d)=1}=\sum_{g\mid(h,d)}\mu(g).
\]

For a populated branch write

\[
d=g d',\qquad h=g\ell.
\]

Because `d` is squarefree,

\[
(g,d')=1,
\]

and the phase descends exactly:

\[
e_{gd'}(Ng\ell\overline{m_0u})
=e_{d'}(N\ell\overline{m_0u}).
\tag{3}
\]

The original modulus sign and gcd-inclusion sign combine as

\[
\boxed{
\mu(d)\mu(g)=\mu(d').
}
\tag{4}
\]

Thus no unsigned divisor multiplicity is created by this descent. Since the physical `h` packet is supported away from zero, populated branches have `g\ll H`.

---

## 3. Exact Poisson survivor and dual length

Let `L_g=H/g`. For one separated smooth `h` localizer, ordinary Poisson gives

\[
\sum_{\ell}w(\ell/L_g)
 e_{d'}(N\ell\overline{m_0u})
=
L_g
\sum_{\substack{k\in\mathbb Z\\
k\equiv N\overline{m_0u}\pmod{d'}}}
\widehat w\!\left(-\frac{L_gk}{d'}\right).
\tag{5}
\]

The congruence is equivalent to

\[
\boxed{d'\mid N-m_0ku},
\qquad u=p_1p_2.
\tag{6}
\]

Also

\[
\boxed{
\frac{L_g}{d'}=
rac{H/g}{d/g}=
rac Hd,
}
\tag{7}
\]

so all gcd branches have the same dual scale

\[
K_g\asymp\frac{d'}{L_g}=
rac dH\asymp\frac{D}{H}.
\tag{8}
\]

Since `m0` is fixed,

\[
\boxed{K_g\asymp Q/H=N^{1-\beta+o(1)}}.
\tag{9}
\]

Rapid decay of the transformed smooth localizer makes frequencies beyond `K N^epsilon` arbitrarily small.

---

## 4. Independent divisor-count proof of the low-frequency gain

G558's blind proof uses a counting orientation different from G551's.

Put

\[
F=N-m_0ku.
\]

For `F\ne0` and all material dual frequencies, `|F|\le N^{1+o(1)}` after a harmless `N^epsilon` truncation, so

\[
\tau(|F|)=N^{o(1)}.
\tag{10}
\]

Fix `(u,k,g)`. The incidence (6) allows only `N^{o(1)}` possible `d'`. The Poisson amplitude is `H/g`, hence

\[
\sum_{g\ll H}\frac Hg\,N^{o(1)}
\ll HN^{o(1)}.
\tag{11}
\]

The semiprime family has size at most `UN^{o(1)}`. Thus a set of `K_*` dual frequencies contributes

\[
\boxed{
\ll HUK_*N^{o(1)}.
}
\tag{12}
\]

Using

\[
U=QH,\qquad K=Q/H,
\]

one has

\[
\boxed{HUK=Q^2H}.
\tag{13}
\]

Therefore

\[
K_*\le K N^{-\eta}
\quad\Longrightarrow\quad
\boxed{
\mathcal C_{m_0}(K_*)
\ll Q^2H N^{-\eta+o(1)}.
}
\tag{14}
\]

This proves independently that every fixed-power lower dual band is negligible.

After unblinding, G551 was found to prove the same formula by the opposite counting orientation: fix `(d',k)` and count `u` in one residue class modulo `d'`, obtaining `U/d'+1`. The agreement of these two distinct counts is a useful robustness check.

---

## 5. Zero mode

Blind G558 used a stronger-than-needed uniform bound rather than primitive-layer exclusion. At `k=0`,

\[
F=N,
\]

so the divisor-count argument gives

\[
\mathcal C_{m_0}(k=0)
\ll HUN^{o(1)}
=QH^2N^{o(1)}.
\tag{15}
\]

Relative to the critical scale,

\[
\frac{QH^2}{Q^2H}=
rac HQ
=N^{\beta-1+o(1)}
\le N^{-5/12+o(1)}.
\tag{16}
\]

So the zero frequency is fixed-power negligible without any delicate cancellation.

Post-unblinding, G551 gives the sharper primitive-numerator statement: `(N,d')=1` together with `d'|N` excludes every critical `d'>1` zero mode. The two conclusions are compatible; G558's blind proof simply used less structure.

---

## 6. Exact resonance

The exceptional equality is

\[
N=m_0ku.
\tag{17}
\]

Then `u` is a semiprime divisor of the fixed target `N/m0`, so there are only `N^{o(1)}` possible `(u,k)` pairs. Since the divisor condition on `d'` is now automatic, sum the full gcd/modulus family trivially:

\[
\sum_{g\ll H}\frac Hg\#\{d'\asymp D/g\}
\ll HD.
\tag{18}
\]

Thus

\[
\boxed{
\mathcal C_{m_0}(N=m_0ku)
\ll HD N^{o(1)}
\asymp QH N^{o(1)},
}
\tag{19}
\]

which gains `Q^{-1}=N^{-1/2}` relative to `Q^2H`.

After unblinding, G551 additionally notes that for the mandatory hostile family `m0=3`, `N=2^j`, this resonance is exactly empty.

---

## 7. Principal mode after multiplicative detection

This is not needed for the blind additive localization, but G558 checked the point after unblinding because the task requires principal/zero bookkeeping.

If (6) is detected by multiplicative characters modulo `d'`, the principal character carries the complete `k`-coefficient

\[
\sum_{k\in\mathbb Z}\widehat W(ak),
\qquad a=H/d'\asymp1/K.
\]

Poisson inversion gives

\[
\sum_k\widehat W(ak)
=a^{-1}\sum_n W(n/a).
\tag{20}
\]

The physical `h` localizer is dyadic and supported away from zero, while `1/a\asymp K\to\infty`. Hence the exact complete principal sum vanishes for the ideal compact packet; any finite dual truncation leaves only rapid-decay tails. Thus no hidden principal main term occupies the top band.

This matches G551.

---

## 8. Top band: exact criticality of the architecture

When

\[
|k|\asymp K,
\]

(12)--(13) give only

\[
\boxed{
\mathcal C_{m_0}(k\asymp K)
\ll Q^2H N^{o(1)}.
}
\tag{21}
\]

No fixed positive power remains. This is a saturation statement for the exact Poisson/gcd/divisor-incidence architecture, **not a lower bound for the signed sum**.

The live fixed-small-quotient theorem is therefore a signed product-sensitive incidence of the form

\[
\boxed{
\sum_{k\asymp Q/H}
\sum_{p_1,p_2\asymp P}
\alpha_{k,p_1,p_2}
\sum_{\substack{d'\asymp Q\\d'\mid N-m_0kp_1p_2}}^{sf}
\mu(d')W_{d',k,p_1,p_2}
}
\tag{22}
\]

with the exact finite gcd layers restored. An arbitrary-log saving over its `Q^2` scale, or any fixed positive power saving, is sufficient after multiplying back the Poisson amplitude `H`.

Generic divisor counting cannot provide that saving. G558 makes no claim that no deeper phase-sensitive theorem can.

---

## 9. Nonunit, squarefree, and prime-diagonal guardrails

- `m0` and `d` are squarefree in the Route237 coordinate; hence the sign identity (4) is exact.
- `(m0u,d)=1` is inherited from the reciprocal unit layer. Nonunit/numerator-gcd descendants are already contained in the hostile-certified Route237 reduction and are not silently promoted into (5).
- The M2 balanced atom uses two prime factors. The physical squarefree semiprime selector excludes `p1=p2`; if the square diagonal is inserted temporarily, its family size is `P` rather than `U=P^2`, so even the top-dual count gains a fixed factor `P^{-1}`.
- The resonance `F=0` is separated before applying the divisor bound `tau(F)`.
- The `m=1` primitive physical M2 face is outside this fixed proper-quotient task and remains open.

---

## 10. Finite verification

Before unblinding, `checker.py` performed:

- 17,184 exact squarefree sign/congruence checks;
- four Gaussian Poisson orientation checks;
- maximum Poisson numerical discrepancy `3.517e-13`.

The checker verifies

\[
\mu(d)\mu(g)=\mu(d'),
\]

and

\[
k\equiv N\overline{m_0u}\pmod{d'}
\iff
d'\mid N-m_0ku.
\]

It is only a finite sanity check; the displayed identities are proved algebraically.

---

## 11. Post-unblinding comparison with G551 / Routes239--240

G551 independently states the same localization:

\[
d'\mid N-m_0kp_1p_2,
\qquad K\asymp Q/H,
\]

with zero/resonance harmless, all `K0<=KN^-eta` power-small, and only `k\asymp K` critical. Route239 and Route240 integrate precisely this statement into the maintained frontier.

The comparison therefore returns

\[
\boxed{\textbf{PASS}.}
\]

There is no substantive contradiction or repair. The only differences are proof-strength/details:

1. G558's blind zero-mode estimate is weaker but more assumption-light; G551 has exact primitive-layer exclusion.
2. G558 uses divisor counting after fixing `(u,k)`; G551 uses residue-class counting after fixing `(d',k)`.
3. G551 additionally audits contemporary analytic theorems. G558's assigned role is structural replay, so it does not duplicate that literature survey.

---

## 12. Final classification

| Claim | G558 verdict |
|---|---|
| blind fence preserved before provisional freeze | **PASS** |
| fixed-small-`m` gcd descent | **proved independently** |
| surviving sign is `mu(d')` | **proved independently** |
| exact incidence `d'|N-m0 k p1 p2` | **proved independently** |
| dual length `K~Q/H` | **proved independently** |
| zero mode critical | **NO; power-small blind, absent on strict primitive layer** |
| equality resonance critical | **NO; `Q^-1` relative saving; empty for `m0=3,N=2^j`** |
| all `|k|<=K N^-eta` bands | **fixed-power negligible** |
| `k~K` absolute incidence | **critical at `Q^2H N^o(1)`** |
| G551 structural theorem | **BLIND DUPLICATE PASS** |
| Route239/240 summary of G551 | **PASS** |
| fixed `m0=3` completely deleted | **NO / OPEN** |
| whole proper projector | **OPEN** |
| primitive `m=1` M2 | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G558 independently confirms that the hostile fixed-small proper-projector obstruction is not spread across the whole material-frequency dual range. Exact Möbius gcd descent plus Poisson localizes it to

\[
\boxed{
 k\asymp Q/H,
\qquad d'\mid N-m_0k p_1p_2,
\qquad \mu(d')\text{ retained}.
}

Every fixed-power lower dual-frequency band, the zero mode, and the exact resonance are already power-small. At the top dual frequency, however, the absolute incidence ledger is exactly critical. A genuinely signed/product-sensitive theorem is still required.

**Goldbach remains OPEN.**
