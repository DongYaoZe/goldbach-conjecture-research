# G605 RESULT — hostile full-normalization audit of G597 prime-residual equality component

Date: 2026-08-31  
Durable child: `goldbach-g605-260831`  
Logical session: `s_f0933dbdc3adcb2c536352e6`

## Verdict

\[
\boxed{\textbf{G597 RAW SUPPORT PASS; G597 DELETION FAILS UNDER THE STATED NORMALIZATION.}}
\]

More precisely, this is a **REPAIR of G597 as a mathematical artifact**: its prime-residual geometry, its two extra residual-prime density logarithms, and its raw centered nonzero-shift support bound survive hostile audit, but the claim that these facts already delete the physical prime-residual equality component does not.

On the hostile-certified U1 equality geometry

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=N^{\beta-1/2},
\]
\[
R=N^{2\beta-1}=H^2,\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,\qquad HRG=P,
\]
with `beta` in a compact strict subinterval of

\[
\frac9{16}<\beta<\frac7{12},
\]
G597 correctly proves for the physical component `r~R` prime that, for fixed prime `n~P`, fixed nonzero bounded shift `k`, and one normalized equality cell,

\[
\boxed{
\mathcal I_{n,k}^{r\text{-prime},\ne0}
\ll_k
\frac{P\,\ell(N)}{(\log N)^4},
\qquad \ell(N)\ll \log\log N,
}
\tag{605.1}
\]

where the two giant-prime conditions provide the classical dimension-two sieve factor `L^-2` and the two residual copies provide a further `L^-2`; here and below `L=log N`. G590's sharper singular-factor audit permits the explicit choice `ell(N)<<loglog N` at the sieve stage.

G597 also correctly proves that on this component the complete `k=0` proportional family of Route253 collapses to the literal diagonal:

\[
\boxed{h_1=h_2,\qquad r_1=r_2,\qquad p_1=p_2.}
\tag{605.2}
\]

The normalization failure occurs after (605.1), not in these structural lemmas.

The Route253 energy-to-linear interface is

\[
|\mathcal U|
\ll
\frac{Q_0}{\sqrt H}\,\mathcal E^{1/2}\times
(\text{fixed linear restoration mass}),
\tag{605.3}
\]

and the power identity is exact:

\[
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N.
\tag{605.4}
\]

The exact Route125 macroscopic lift

\[
\frac{\log b\,\log f}{\log(mf)}
\]

costs one **positive linear factor `L`** on the equality cells. Equivalently it costs `L^2` when the target is expressed at energy level. Therefore even if every other fixed logarithmic cost is optimistically set equal to `1`, the raw G597 energy scale

\[
\mathcal E_{\rm raw}^{r\text{-prime},\rm cent}
\ll Q_0P\,L^{-4}\ell(N)
\tag{605.5}
\]

gives only

\[
\boxed{
|\mathcal U_{r\text{-prime}}|
\ll
\frac NL\,\ell(N)^{1/2},
}
\tag{605.6}
\]

not `o(N/L)`. If one suppresses the local factor completely, the best possible conclusion from this chain is merely `O(N/L)`.

This is the exact bookkeeping point missed by G597. The two additional residual-prime logarithms occur **at energy level**. After the square root they become only one linear logarithm; that logarithm is exactly what remains after the giant-prime density is spent against the Route125 lift. There is no strict logarithmic reserve.

Any global dyadic/material/smooth restoration, polylogarithmic shift union, or other positive fixed logarithmic cost only worsens (605.6). Hence the G597 physical deletion does not follow even before those extra costs are debated.

Goldbach remains **OPEN**.

---

## 1. Starting certified equality interface

The audit uses the hostile-certified Route253/Route262 equality geometry. The exact power identities are

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P.
\tag{1.1}
\]

After prime-modulus character expansion and the required centering, the nonzero bounded-shift support is

\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad k\ne0,
\qquad n\asymp P\text{ prime},
\tag{1.2}
\]

with

- `p_i~G` prime;
- `r_i~R` squarefree physical residuals;
- `0<|h_i|<<H` on a normalized physical cell.

Route253's hostile-certified successor target is not a raw support statement. It is the **fully charged centered energy** target

\[
\boxed{
\mathcal E_h^{\rm cent}
\ll Q_0P L^{-2-2\eta}
}
\tag{1.3}
\]

for some fixed `eta>0`, after

1. the principal/uniform character mode is separated;
2. the whole proportional `k=0` Gram is separated or compensated;
3. every fixed Route125/Vaughan/smooth/material/gcd normalization cost is charged.

G597 starts from this interface but its raw support calculation occurs **before item 3 has been paid**. Its own TRACE explicitly says that exact parent restoration logs remain a separate inherited normalization issue.

---

## 2. Hostile replay of the prime-residual nonzero geometry

Restrict both physical residual copies to primes

\[
r_1,r_2\asymp R,\qquad r_i\text{ prime}.
\]

Put

\[
g=(h_2r_1,h_1r_2).
\]

Route262 gives `g|k`. In particular `(r_1,r_2)|k`. Since `r_i~R` is a fixed positive power and the normalized shift `k` is bounded,

\[
r_i>|k|.
\]

Thus for `k!=0`,

\[
\boxed{r_1\ne r_2,\qquad (r_1,r_2)=1.}
\tag{2.1}
\]

Also `R=H^2`, hence `r_i> |h_j|` by a fixed power on the normalized material support. Therefore neither residual prime can divide either `h_j`, and

\[
\boxed{
(h_2r_1,h_1r_2)=(h_1,h_2)=:e,
\qquad e|k.
}
\tag{2.2}
\]

This removes all macroscopic residual gcd layers from the nonzero prime-residual component.

After dividing by `e`, the giant primes satisfy two coprime linear forms. G590/G591 hostile-audit the exact local root count and show the corresponding dimension-two Selberg upper sieve is source-legal.

**Classification:** `proved_lemma / PASS`.

---

## 3. Direct primary-source sieve audit

The positive external theorem used in the support bound was reread directly from the cached primary notes:

Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve*, 13 January 2025.

Cached extracted text:

`outputs/G597/sources/vaughan_selberg_sieve.txt`

SHA-256:

`b418ecb3c0908e2cd0f69e096177b7dab2af75403fcf0a03fe9cd72bdfae87cd`.

The legal source chain is the one identified by G591:

- Vaughan's **Theorem 1 (Selberg)** for a sequence with local densities `f(d)` and remainder `R_d`;
- the dimension-two/twin-prime denominator calculation;
- the actual linear forms' local root count proved separately.

Vaughan's Goldbach example alone is not a general arbitrary-slope theorem. This is a source precision repair to the original G597 exposition, not a change in the resulting support scale.

For the actual coprime two-linear forms, G590 proves the exact singular product

\[
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell|ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}
\ll\log\log N.
\tag{3.1}
\]

Hence one may take

\[
\boxed{\ell(N)\ll\log\log N}
\tag{3.2}
\]

in (605.1), rather than an unspecified `(loglog N)^{O(1)}`.

**Classification:** `literature-dependent upper sieve + internally proved local geometry`.

---

## 4. The full raw `L^-4` support count is correct

For one fixed `n,k`, the Selberg prime-pair bound contributes

\[
L^{-2}.
\]

Each residual prime family satisfies the standard dyadic upper bound

\[
\#\{r\asymp R:r\text{ prime}\}\ll R/L,
\tag{4.1}
\]

uniformly because `R` is a fixed positive power on compact beta cells. Thus the two energy copies provide

\[
L^{-2}
\]

more.

Using (2.2), the exact harmonic `h` sum has the same `H` power as in Route262. Consequently

\[
\begin{aligned}
\mathcal I_{n,k}^{r\text{-prime},\ne0}
&\ll
\frac{\ell(N)}{L^2}
\frac GR
\left(\frac RL\right)^2 H\\
&=
\boxed{
\frac{P\ell(N)}{L^4}
}
\end{aligned}
\tag{4.2}
\]

because `GHR=P`.

No representation multiplicity is hidden here. The residual variable is the physical integer `r`, selected once; the two copies arise only because an energy is being opened.

**Classification:** `proved component support bound / PASS`.

---

## 5. Zero shift: structural collapse PASS, physical compensation still a prerequisite

Route253's complete `k=0` family is

\[
p_1=p_2,
\qquad h_1=ad,\quad h_2=bd,
\qquad r_1=as,\quad r_2=bs,
\qquad(a,b)=1.
\tag{5.1}
\]

For `r_i~R` prime and `a,b<=H polylog(N)`, one still has `a,b<r_i` by a fixed power.

If `s=1`, then `r_i=a,b<=H polylog(N)`, impossible. If `s>1`, primality of both residuals forces

\[
a=b=1.
\]

Therefore

\[
\boxed{
k=0\Longrightarrow
h_1=h_2,\ r_1=r_2,\ p_1=p_2.}
\tag{5.2}
\]

So G597 is correct that the proportional Gram collapses to the literal diagonal on this component.

However, a positive second moment does not become smaller merely because its zero shift is diagonal. Route253/G575 explicitly require the deterministic Gram to be **separated or compensated inside a legal physical centering/dispersion identity** before a centered subdiagonal theorem is used. G597 proves (5.2), not such a compensating identity.

If the diagonal is not legally removed, its raw support has one copy of each prime family:

\[
H\cdot\frac RL\cdot\frac GL
=\frac P{L^2},
\tag{5.3}
\]

so it sits at the ordinary diagonal energy scale with two prime-density logs. After the Route125 lift this gives no strict physical logarithmic saving. Thus legal geometric centering is an independent prerequisite for any deletion.

For the rest of this audit the best possible case is granted: assume the diagonal is exactly compensated and only the nonzero centered energy remains.

**Classification:** zero-shift anatomy `PASS`; automatic physical deletion of the diagonal `NOT PROVED BY G597`.

---

## 6. Gauss/root-number normalization: no hidden gain, no fixed logarithmic loss

On the reassembled hard prime-modulus family `n~P`, every nonprincipal character modulo prime `n` is primitive. Its Gauss sum has exact magnitude

\[
|\tau(\chi)|=n^{1/2}.
\]

After the usual Fourier normalization the root-number multiplier has modulus one. Therefore multiplying character modes by this normalized phase does not change a positive `L^2` moment.

The principal character is exceptional but explicit and is separated by the Route253 centering. It must not be assigned the nonprincipal `sqrt n` normalization.

Hence

\[
\boxed{\text{Gauss/root-number critical log budget}=0}
\tag{6.1}
\]

and there is no free root-number saving.

This agrees with G562/G579/G597's exact reassembly guardrail.

**Classification:** `exact algebra / PASS`.

---

## 7. `n`-family restoration does not rescue or kill the component

The equality character coordinate uses the exact hard-prime reassembly rather than paying a pointwise grouped-Vaughan representation count. On the live hard box the asymmetric Vaughan identity may be rearranged as

\[
B=A-\Lambda,
\]

where the `A` term is already fixed-power small and the difficult term is a genuine von Mangoldt family in `n`.

Proper prime powers are fixed-power smaller at these scales. For the prime part one may perform weighted Cauchy with the positive measure `Lambda(n)` and use the elementary Chebyshev bound

\[
\sum_{n\asymp P}\Lambda(n)\ll P.
\tag{7.1}
\]

Thus the prime-`n` family does not intrinsically spend an extra factor `L` relative to its natural power scale. Conversely, it supplies no negative logarithm beyond those already counted in (4.2).

If one instead works through the complete grouped `eta_n` packet, its fixed `L^2` norm costs a nonnegative logarithmic factor (G583, and the sharper candidate G598). That only worsens the G597 conclusion. Therefore the most favorable legal `n`-family choice is the reassembled `Lambda` coordinate above.

\[
\boxed{\text{best-case critical }n\text{-family log budget}=0.}
\tag{7.2}
\]

**Classification:** `proved normalization comparison`.

---

## 8. Bounded/polylogarithmic `k` and `h/r` gcd layers

### 8.1 Actual bounded shift

On one normalized factor-two physical equality cell, Route253/G575 gives

\[
|k|=O(1).
\]

Then `e=(h_1,h_2)|k` has only `O_k(1)` possible states and introduces no fixed `L` power.

### 8.2 Explicitly enlarged material support

If a concrete Poisson localizer enlarges the material range to

\[
|h|\le H L^{B_h},
\]
then only

\[
|k|\ll L^{B_h}
\]

is automatic. G591 proves that one fixed polylogarithmic `k` still has only iterated-log gcd overhead, but an absolute union over a family of `K` shifts costs the cardinality `K` unless one proves a weighted summation or cancellation theorem.

Therefore define

\[
M_k(N)\ge1
\]

to be the actual linear restoration mass used for the shift family. On the literal bounded cell, `M_k=1`. Under a positive union over `L^{B_k}` shifts, one must charge the corresponding energy/linear factor rather than call it harmless.

The prime-residual simplification (2.2) means the gcd states themselves cost only `L^{o(1)}`; the possible fixed-log cost comes from the **number/weight of shifts**, not a macroscopic residual gcd family.

**Classification:** bounded `k` `PASS`; polylog family must be explicitly charged.

---

## 9. Smooth/material frequency normalization

The Route125 Poisson step carries its `H^{-1}` normalization. A legal smooth implementation can arrange a rapidly decaying coefficient family `c_h`; G583/hostile-certified Route271 exhibit a concrete `C^12` implementation for the same central transition ancestry in which the weighted material moment costs no fixed logarithmic power. Direct Abel can likewise transfer normalized smooth weights with bounded variation on one cell.

Thus to make the G597 claim as strong as possible, G605 grants

\[
\boxed{\text{per-cell smooth/Abel/material log budget}=0}
\tag{9.1}
\]

apart from any separate `k`-family mass described above.

This favorable choice still does not save the deletion because the Route125 lift itself is unavoidable.

For the **globally restored** packet, arithmetic dyadic cells do have a positive fixed-log family count in known concrete implementations:

- hostile-certified Route271 has a legal `L^4` restoration convention;
- G598 proposes a cheaper `L^2` arithmetic restoration, but was still a one-child candidate in the maintained Route274 snapshot when G605 was assigned.

G605 does not need to adjudicate the G598 candidate: any such positive global restoration only worsens the already-failed per-cell ledger.

---

## 10. The decisive Route125 lift ledger

On every maintained macroscopic central cell,

\[
\left|
\frac{\log b\log f}{\log(mf)}
\right|
\asymp L
\tag{10.1}
\]

at logarithmic scale; direct Abel may normalize its variation but cannot erase this scalar size.

Hence the linear equality estimate necessarily contains one factor

\[
\boxed{L^{+1}.}
\tag{10.2}
\]

In an energy target this is exactly

\[
\boxed{L^{+2}.}
\tag{10.3}
\]

because the energy enters through a square root.

Now insert the G597 raw energy:

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P L^{-4}\ell(N).
\]

After charging only (10.3), before **any** other restoration,

\[
\boxed{
L^2\mathcal E_{\rm raw}^{pr,cent}
\ll
Q_0P L^{-2}\ell(N).
}
\tag{10.4}
\]

Route253 instead requires

\[
Q_0P L^{-2-2\eta}
\]

for some fixed `eta>0`. There is no positive `eta` left.

At linear level, (10.4) is exactly

\[
|\mathcal U_{pr}|
\ll
N L^{-1}\ell(N)^{1/2}.
\tag{10.5}
\]

This proves the normalization failure.

---

## 11. Why the four raw density logs become only one physical logarithm

The log ledger is especially transparent if written copy-by-copy.

At energy level:

- giant-prime pair sieve: `-2`;
- residual-prime pair density: `-2`.

Total raw energy exponent:

\[
-4.
\]

The energy square root converts this to the linear exponent

\[
-2.
\]

The Route125 lift restores

\[
+1.
\]

Hence the physical linear exponent is only

\[
\boxed{-1.}
\tag{11.1}
\]

This is the target boundary, not a strict saving.

Conceptually:

- the two giant-prime copies contribute one linear prime-density logarithm;
- the two residual-prime copies contribute one further linear prime-density logarithm;
- Route125 spends one of these two linear logarithms;
- exactly one logarithm survives.

That is why the old G550 one-copy prime-residual intuition and the G597 two-copy energy calculation are compatible once the square root and lift are both restored.

---

## 12. Exact weakest condition for this proof architecture

Let

- `ell(N)>=1` denote the coefficient-blind local/singular loss in the G597 raw support; currently `ell(N)<<loglog N`;
- `M_eq(N)>=1` denote the total **linear** restoration mass other than the compulsory Route125 lift `L`. This includes whatever global arithmetic dyads, polylogarithmic shift union, smooth/material family mass, or other fixed linear costs are actually used. On an optimistically normalized fixed cell, take `M_eq=1`;
- `S(N)>=1` denote any genuinely new extra **energy-level saving** beyond G597, so that
  \[
  \mathcal E_{\rm raw}^{pr,cent}
  \ll
  Q_0P\frac{\ell(N)}{L^4S(N)}.
  \tag{12.1}
  \]

Then the inherited energy-to-linear conversion gives

\[
\boxed{
|\mathcal U_{pr}|
\ll
\frac NL\,
M_{eq}(N)
\sqrt{\frac{\ell(N)}{S(N)}}.
}
\tag{12.2}
\]

Therefore, **within this exact upper-bound architecture**, the weakest asymptotic condition making the prime-residual component `o(N/L)` is

\[
\boxed{
\frac{S(N)}{\ell(N)M_{eq}(N)^2}\longrightarrow\infty.
}
\tag{12.3}
\]

This is the requested sharp condition. It is not an impossibility theorem for a different architecture; it is the exact condition obtained by restoring all factors in the Route253/G597 energy chain.

### Fixed logarithmic version

If

\[
M_{eq}(N)\ll L^B
\]

for a fixed `B>=0`, then any theorem giving

\[
S(N)\gg L^{2B+\delta}
\tag{12.4}
\]

for some fixed `delta>0` beats the iterated-log factor and yields `o(N/L)`.

On one optimally normalized fixed cell (`B=0`), any extra fixed energy saving

\[
\boxed{L^{-\delta},\quad \delta>0,}
\tag{12.5}
\]

beyond G597 is sufficient. G597 itself has `delta=0`.

For the stronger named physical target

\[
N L^{-1-\eta},
\]

one needs, on such a fixed cell,

\[
\boxed{
\mathcal E_{\rm raw}^{pr,cent}
\ll
Q_0P L^{-4-2\eta-o(1)},
}
\tag{12.6}
\]

or the corresponding version with `M_eq^2` inserted. This is precisely the fact that a linear `L^{-eta}` gain must be squared at energy level.

---

## 13. Centering error must also satisfy its own target

Condition (12.3) governs only the nonzero centered energy after the zero-shift Gram is removed.

If geometric centering is not exact, let

\[
\mathcal E_{0,err}
\]

be the residual zero-shift/diagonal compensation error at energy level. The same conversion shows that the physical component can be deleted only if

\[
\boxed{
\mathcal E_{0,err}
=o\!\left(
\frac{Q_0P}{L^4M_{eq}(N)^2}
\right)
}
\tag{13.1}
\]

when the Route125 lift is paid separately.

G597 proves the zero-shift **classification** (5.2), but it does not prove (13.1) or an exact compensating physical dispersion identity. If a parent already supplies exact geometric centering, then `E_{0,err}=0` and this condition is automatic. Otherwise it is a genuine missing interface.

---

## 14. Full task-requested budget table

| item | G605 audit on prime-residual equality component |
|---|---|
| two giant-prime conditions | `L^-2` at energy level via dimension-two Selberg sieve; **PASS** |
| two residual-prime copies | additional `L^-2` at energy level; **PASS** |
| local singular factor | `ell(N)<<loglog N`; no negative log, slight positive loss |
| one-count residual support | exact physical `r`; no factorization multiplicity |
| bounded `k` | `O(1)` states; no fixed log |
| polylog `k` | one fixed `k` costs only iterated-log gcd factors; union must be charged unless weighted summation is proved |
| `h/r` gcd | on nonzero prime-residual support reduces to `(h1,h2)|k`; no macroscopic gcd family |
| zero shift | proportional Gram collapses to literal diagonal; **structural PASS**, legal physical compensation still required |
| `n` family | best legal reassembly to `Lambda(n)` has no intrinsic fixed log relative to power scale; no saving either |
| proper prime powers in `n` | fixed-power smaller / inherited |
| Gauss/root-number | normalized nonprincipal multiplier unit modulus; critical log `0`, no free saving |
| principal character | must be separated explicitly; inherited Route253 centering |
| smooth/Abel per cell | may be normalized with bounded variation; optimistically cost `0` |
| weighted material frequency per cell | can be normalized without fixed log in a concrete smooth implementation; polylog shift support still must be handled honestly |
| Route125 lift | **unavoidable `+1` linear = `+2` energy**; decisive failure |
| global arithmetic dyads | nonnegative fixed log family; current certified concrete implementation pays a positive power; only worsens result |
| reuse of residual Möbius sign | none: on prime residual `mu(r)=-1` is fixed, and after positive energy no sign saving is legal |
| root-number covariance after positivity | none |

---

## 15. PASS / REPAIR / FAIL classification of G597

### PASS

1. Equality prime-residual nonzero-shift geometry.
2. `r_1!=r_2`, `(r_1,r_2)=1`, and `g=(h_1,h_2)|k` for bounded nonzero shift.
3. Source-legal dimension-two two-linear-form sieve scale, after the G591 citation precision repair.
4. Raw support
   \[
   \mathcal I_{n,k}^{pr,\ne0}
   \ll P L^{-4}\ell(N).
   \]
5. Zero-shift proportional family collapses to literal diagonal.
6. Two residual-prime density logarithms really occur at energy level.

### REPAIR

G597 equation (1.4) is safe only if it is explicitly labelled a **raw/pre-restoration centered energy scale**. It must not be described as already satisfying the fully normalized Route253 target.

The correct post-G597 theorem target is (12.3), together with legal zero-shift compensation.

### FAIL

The statement

> raw `Q0 P L^-4+o(1)` therefore satisfies the fully normalized Route253 target and deletes the populated prime-residual equality component

is false as a deduction from the current proof. The compulsory Route125 lift alone converts that raw scale to the exact `Q0P L^-2` energy boundary. No positive `eta` remains; the `loglog` singular factor makes the available upper bound slightly worse.

Accordingly the Route265/G597 **deletion candidate should not be promoted** on the basis of G597 alone. The prime-residual component is best reclassified as a **borderline centered component requiring one additional little-oh/fixed-log gain after the lift, plus a legal physical zero-shift compensation**.

---

## 16. Weakest useful successor theorem

On a single optimally normalized equality cell, the sharpest simple fixed-log successor is:

> after exact geometric centering, improve the G597 prime-residual nonzero energy by any fixed logarithmic amount,
> \[
> \boxed{
> \mathcal E_{\rm raw}^{pr,cent}
> \ll
> Q_0P L^{-4-\delta}
> }
> \qquad(\delta>0),
> \tag{16.1}
> \]
> with the exact one-count/root-number/smooth structure retained.

Then

\[
|\mathcal U_{pr}|
\ll N L^{-1-\delta/2+o(1)}
=o(N/L)
\]

on that cell.

For a globally restored implementation with additional linear mass `M_eq`, replace (16.1) by the exact condition (12.3). Candidate mechanisms would have to act before positivity or as a genuinely stronger prime-pair/root-number dispersion theorem; merely recounting the four already-known prime-density logs cannot help.

---

## 17. Provenance

Project sources read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G605.md`, SHA-256 `78abc7cc7f04eaeeb58ef7cd60e0bd1a7878819573a102175dba4c725ae884b6`;
- G597 RESULT, SHA-256 `8e1d235a6b8aa27aa40972a5338ee6eab21d3745f18f9a0f7f5408060875983e`;
- G597 TRACE, SHA-256 `7ddb2d0c64606999f9838998321e6399276d5e82d9049fe2fa8ee8a4fbeec9eb`;
- Route253, SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route262, SHA-256 `2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e`;
- G575, SHA-256 `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G584, SHA-256 `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- G590, SHA-256 `11d181f22644922f59e59010e1d6b5e0e5f179dfc03c63a18c0d7e1b2fd5007e`;
- G591, SHA-256 `5442ffed8ca0111cd1e8699f32968a9f980e473e4dbaf05897c0886bb8a381d0`;
- G550, SHA-256 `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G562, SHA-256 `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G529, SHA-256 `d43d10e76f39a1ee8682da9e005960b54852c26732f836f9f200284bd52a1f26`;
- Route271, SHA-256 `0a6d4a3e662e794945f9a3be61f56c306ff918d8b9e94ef5dffeb9f48c479f47`;
- G583, SHA-256 `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- G598, SHA-256 `6f5f967c7e185266d62c4d80923eef21f36dfa8112f15e8a988645b925a8b143` (comparison only; not needed for the decisive failure);
- Route265, SHA-256 `b7d7070bb97fbb84d27c4589735a896716bba757f6092ce6b3bd5a101f0ecd70`;
- Route274, SHA-256 `e3af2b4e85b44af08e161d70c5473b6041d1981b812741eb5aba79f58a01f4a5`.

Positive primary external source directly inspected:

- Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve*, 13 January 2025; general Selberg Theorem 1 plus dimension-two/twin-prime calculation. Cached extracted source SHA-256 `b418ecb3c0908e2cd0f69e096177b7dab2af75403fcf0a03fe9cd72bdfae87cd`; source PDF SHA-256 `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

The remaining normalization statements used positively are exact project algebra (Route125 lift, equality scale identities, prime-character Gauss normalization) or elementary inequalities, not imported unverified external theorems.

No target averaging was used. No Lean/lake command was run. No push was performed.

## Goldbach

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 18. Late sibling cross-check — G603/G604 strengthen the G605 verdict

After the first draft/freeze of G605, sibling outputs G603 and G604 became visible in the workspace. They were read before durable completion. Their arrival does not weaken any G605 conclusion; it makes the normalization failure more explicit.

### G604

G604 independently reproduces the prime-residual geometry and raw support

\[
\mathcal I_{n,k}^{r\text{-prime},\ne0}
\ll P L^{-4}\log\log N
\]

and derives the abstract condition that if the complete **energy-level** restoration overhead is `L^{B_rest+o(1)}`, then

\[
|\mathcal U_{pr}|\ll N L^{-2+B_{rest}/2+o(1)},
\]

so deletion requires

\[
\boxed{B_{rest}<2}
\]

by fixed margin (or an equivalent little-oh improvement at the boundary).

G605 resolves exactly the normalization audit that G604 deliberately left pending: the exact Route125 lift is one positive **linear** logarithm, hence it contributes

\[
\boxed{B_{rest}\ge2}
\]

at energy level before any other restoration is charged. Therefore G604's strict condition cannot follow from the G597 density/sieve mechanism alone.

### G603

G603 independently hostile-audits G598 and confirms, in its explicit transition ledger, that the Route125 lift contributes a separate `+1` linear logarithm. That audit is not needed for the algebraic fact used by G605, but it independently corroborates the placement of the lift in the fixed-log ledger.

G603 also confirms the sharper two-dyad transition normalization. Such global improvements cannot rescue G597: the failure already occurs on an ideal fixed equality cell where all restoration costs except the lift are optimistically set to zero.

Thus the late sibling comparison upgrades the final synthesis to

\[
\boxed{
\text{G604 threshold }B_{rest}<2
+\text{ unavoidable lift }B_{rest}\ge2
\Longrightarrow
\text{G597 deletion not proved.}
}
\]

Sibling hashes read in this final cross-check:

- G603 RESULT: `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`;
- G604 RESULT: `07eb8188a77daf797e34bd1be23e517adcb4e2ad422703c8732f0130935b8484`.

G602 had only provisional/source artifacts at the time of final G605 completion and no final RESULT was used.
