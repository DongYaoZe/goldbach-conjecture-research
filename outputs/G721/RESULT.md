# G721 RESULT — Vaughan–Irving bridge deletes a prescribed-J=7 equality substrip

Date: 2026-09-01  
Durable child: `goldbach-g721-260831`  
Logical session: `s_da091e45c1c25449de1ce173`

## Verdict

\[
\boxed{\textbf{NEW PROVED COMPONENT DELETION: prescribed }J=7\textbf{ U1 equality is }o(N/\log N)\textbf{ for }9/16<\beta<4/7.}
\]

More precisely, for every compact

\[
K\Subset\left(\frac9{16},\frac47\right),
\]

there exist fixed constants `c_K>0` and `C_K` such that the complete deterministic prescribed-seven-window equality component on `K` satisfies

\[
\boxed{
|\mathcal U^{\rm eq}_{J=7,K}(N)|
\ll
N^{1-c_K}(\log N)^{C_K}
=o(N/\log N).
}
\tag{721.1}
\]

The mechanism is a genuine pre-positivity Vaughan–Irving bridge. Keep the hard prime `n~P` as Irving's averaged modulus, apply Vaughan's identity to the unique giant-prime factor `p~G`, and group the physical residual `r` with the smaller synthetic Vaughan factor. Every genuine Type-II block is moved strictly inside Irving's fixed-numerator safe factor window. The remaining Type-I blocks are fixed-power small exactly up to the new frontier

\[
\boxed{\beta<4/7.}
\tag{721.2}
\]

Thus the previous prescribed-J=7 strict equality strip

\[
9/16<\beta<7/12
\]

is reduced by G721 to the explicit survivor

\[
\boxed{
4/7\le\beta<7/12.
}
\tag{721.3}
\]

The exact line `beta=4/7` is **not** promoted: there the new Type-I power margin vanishes and a separate numerical fixed-log restoration audit would be required. For every fixed `beta>4/7`, the Type-I branch is supercritical by a genuine positive power and the finite J=7 prime-density logarithms cannot repair it.

This theorem is only for the deterministic prescribed-window J=7 component. It is not a theorem for unrestricted `Omega(r)=7`, not a whole-U1 theorem, and not a proof of Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Exact equality packet and the J=7 target

Work at one fixed adversarial even target `N`. Put

\[
L=\log N,
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\]

\[
H=P/Q_0=N^{\beta-1/2},
\qquad
R=H^2=N^\lambda,
\qquad
\lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,
\qquad
\nu=\frac32-2\beta,
\qquad
\lambda+\nu=\frac12,
\tag{721.4}
\]

with

\[
\frac9{16}<\beta<\frac7{12}.
\]

On the deterministic prescribed-J=7 component,

\[
r=t_1\cdots t_7,
\]

where the `t_j` are primes in seven fixed prescribed positive-power windows whose product scale is `R`. Each residual integer is counted once by the deterministic convention. The physical modulus is

\[
q=rp\asymp Q_0,
\]

where `p~G` is the unique giant prime.

The hostile-certified linear packet keeps a hard prime modulus

\[
n\asymp P
\]

and, after exact principal/root-number reassembly, sees the centered reciprocal kernel

\[
\boxed{
K_n(x)=e_n(-Nx)+\frac1{n-1}.
}
\tag{721.5}
\]

Route335/G673 shows that generic positivity gives only

\[
|\mathcal U_7^{\rm eq}|
\ll N L^{-1+o(1)},
\]

so any genuine fixed negative logarithm in the fully restored original linear packet would suffice. G721 obtains a stronger fixed-power saving on the substrip (721.2).

No target average is introduced anywhere below.

---

## 2. Primary Irving interfaces used positively

The primary source was read directly from the cached arXiv source

`outputs/G483/sources/irving-src/kloost_paper2.tex`,

SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

For a reciprocal bilinear form

\[
W_{a,q}
=
\sum_{l\sim L_1}
\sum_{m\sim M_1}
\alpha_l\beta_m
e_q(a\overline{lm}),
\]

Irving's fixed-numerator Type-II lemma gives

\[
\boxed{
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{L_1M_1Q}\right)^{1/2}
\left(
Q L_1 M_1^{1/2}
+Q^{1/2}L_1^{5/4}M_1^{3/2}
\right)(aQ)^\epsilon.
}
\tag{721.6}
\]

The corresponding averaged Type-I lemma, when the `m` coefficient is constant (or smooth/logarithmic and removed by partial summation), is

\[
\boxed{
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(L_1M_1+Q^{3/2}L_1\right)(aQ)^\epsilon.
}
\tag{721.7}
\]

Irving's own proof of the prime theorem decomposes `Lambda` by Vaughan's identity and reduces all dyadic pieces to Type I or Type II, with the overlap Type-I range promoted to Type II. G721 uses exactly that source-level decomposition pattern.

The positive theorem is on a compact fixed-power substrip. Therefore every `epsilon` in (721.6)–(721.7) is chosen once and for all as a fixed small number below the final fixed-power margin. There is no illegal choice `epsilon=epsilon(N)`.

---

## 3. Why ordinary physical factorization is critical

Before the new decomposition, use the physical reciprocal factors

\[
l=r\asymp N^\lambda,
\qquad
m=p\asymp N^\nu,
\qquad
lm=Q_0.
\]

Write generally

\[
L_1=N^\theta,
\qquad
M_1=N^{1/2-\theta}.
\]

In (721.6), with Irving modulus `Q=P=N^beta`, the two physical exponents are

\[
\boxed{
E_1(\theta)
=
\beta+\frac14+\frac\theta2,
}
\tag{721.8}
\]

and

\[
\boxed{
E_2(\theta)
=
\frac\beta2+\frac34-\frac\theta4.
}
\tag{721.9}
\]

Using (721.4),

\[
1-E_1(\theta)=\frac{\nu-\theta}{2},
\qquad
1-E_2(\theta)=\frac{\theta-\lambda}{4}.
\tag{721.10}
\]

Thus the fixed-numerator Irving safe window is exactly

\[
\boxed{
\lambda<\theta<\nu.
}
\tag{721.11}
\]

At the physical equality endpoint `theta=lambda`,

\[
E_2(\lambda)=1
\]

exactly. This is the old equality criticality.

Splitting the prescribed residual itself gives `theta<lambda` and makes `E_2>1`; placing the giant prime together with positive residual mass gives `theta>nu` and makes `E_1>1`. So ordinary refactorization of the physical prime factors cannot solve J=7.

---

## 4. New bridge: Vaughan the giant prime while retaining the hard prime modulus

Replace the unique giant-prime indicator on its dyadic `G` box by `Lambda/log` using partial summation. Concretely, extend the non-primality part of the physical coefficient from prime `p` to every integer `m` in the same dyadic box by the same product/smooth formula with the deterministic residual representation held fixed. This extension is harmless because the `Lambda`-weighted left side only sees prime powers; after proper prime powers are separated, it equals the original prime sum. Vaughan's identity may then be applied pointwise to `Lambda(m)` on that fixed extension. Proper prime powers are treated in Section 8.

Choose a small fixed Vaughan parameter

\[
U=N^\eta,
\qquad
U\le G^{1/3}.
\tag{721.12}
\]

Apply Vaughan's identity to the **giant-prime variable** only. The hard prime `n~P` stays the reciprocal modulus, and the fixed material numerator remains

\[
a=Nh.
\]

As in Irving's source reduction, every dyadic term may be arranged as either:

1. **Type I:** one synthetic factor `d<=U`, with the complementary variable carrying only constant/log/smooth weight;
2. **Type II:** both synthetic factors are at least `U`. Rename the smaller one `s`, so
   \[
   U\le s\le G^{1/2}.
   \tag{721.13}
   \]

For Type II, write

\[
p=sm
\]

inside the Vaughan identity term and group

\[
\boxed{
\ell=rs.
}
\tag{721.14}
\]

Then the reciprocal denominator remains exactly

\[
\ell m=rsm=rp,
\]

inside that identity piece. This changes no Goldbach target and no hard modulus; it merely exposes a synthetic divisor before positivity.

---

## 5. One-count / coefficient legality

This point is essential.

Irving's Type-II proof tolerates arbitrary bounded pair coefficients after Cauchy, but his Type-I lemma does **not** permit an arbitrary nonseparable pair mask: its inner long variable must have constant/smooth coefficient. Therefore G721 does not invoke a generic “bounded pair Type I” statement.

The deterministic prescribed-J=7 component has enough extra structure to attach legally:

- the residual representation `r=t_1...t_7` is deterministic one-count;
- the off-prime extension used for the Vaughan identity is chosen by the same product/smooth coefficient formula, so no hidden primality mask remains inside a synthetic Type-I block;
- `p` is the canonical unique giant prime on this component, so there is no generic divisor-selector ambiguity in the physical factorization `q=rp`;
- the compact physical-modulus localizer and Archimedean reciprocity factors are smooth product weights and can be separated by the already-audited Mellin/Fourier/Abel machinery;
- the inherited Route205/G482/G484 modulus-separation audit is applied before Irving: after separation, the theorem-facing Vaughan coefficient arrays are independent of the varying hard modulus `n`; because Irving sums absolute values over that modulus family, the physical prime `n` subfamily may be enlarged to the complete dyadic integer family `n\asymp P` with no fixed-power cost;
- Irving's own numerator-gcd decomposition treats nonprimitive `a=Nh` layers;
- after smooth separation and grouping `r` with `d` or `s`, the new coefficient has the fixed-depth convolution form
  \[
  A_\ell
  =
  \sum_{rs=\ell} a_r c_s,
  \tag{721.15}
  \]
  and hence fixed-order divisor/log growth;
- in Type I the complementary `m` variable has only a smooth/log weight, so ordinary partial summation reduces it to the literal Type-I source interface.

Since the theorem below has a fixed power margin, fixed-order divisor growth and the finite smooth/dyadic restoration may be absorbed by a fixed sufficiently small source `epsilon`. No shrinking logarithmic collar is claimed.

This is why the promoted result is restricted to deterministic prescribed-window J=7 cells. G721 does **not** claim that an arbitrary nonseparable one-count pair mask can be passed through (721.7).

---

## 6. Every genuine Type-II piece gets a fixed power

Write the smaller synthetic Vaughan factor as

\[
s=N^\delta,
\qquad
\eta\le\delta\le\frac\nu2.
\tag{721.16}
\]

Then

\[
L_1=Rs=N^\theta,
\qquad
\theta=\lambda+\delta,
\]

\[
M_1=G/s=N^{1/2-\theta},
\qquad
L_1M_1=Q_0.
\tag{721.17}
\]

On the material frequency range,

\[
|h|\ll H(\log N)^B,
\]

so

\[
\frac{|a|}{L_1M_1P}
=
\frac{|Nh|}{Q_0P}
\ll (\log N)^B.
\]

Thus the conductor factor in (721.6) costs only a fixed polylogarithm.

For a compact

\[
K\Subset(9/16,7/12),
\]

put

\[
\mu_K
:=
\min_{\beta\in K}
\left(\frac\nu2-\lambda\right)>0.
\tag{721.18}
\]

Since `delta<=nu/2`,

\[
\theta
\le
\lambda+\frac\nu2
=
\nu-\left(\frac\nu2-\lambda\right),
\]

so (721.10) gives

\[
1-E_1(\theta)
\ge
\frac{\mu_K}{2}.
\tag{721.19}
\]

And since `delta>=eta`,

\[
1-E_2(\theta)
=
\frac\delta4
\ge
\frac\eta4.
\tag{721.20}
\]

Hence every genuine Type-II cell satisfies

\[
\boxed{
|\mathcal T_{II}|
\ll
N^{1-c_{II}}L^{O(1)},
\qquad
c_{II}:=\min(\mu_K/2,\eta/4)>0.
}
\tag{721.21}
\]

This fixed-power saving is far stronger than the extra `L^{-sigma}` requested for J=7.

---

## 7. Type I creates the new frontier beta=4/7

For a Type-I cell, let the synthetic factor satisfy

\[
d\le U=N^\eta
\]

and group

\[
\ell=rd.
\]

Then

\[
L_1\le N^{\lambda+\eta},
\qquad
L_1M_1=Q_0.
\]

Applying (721.7), the first term `L_1M_1=Q_0` is only `N^{1/2}`. The dangerous second term has exponent

\[
\frac{3\beta}{2}+\lambda+\eta
=
\boxed{
\frac{7\beta}{2}-1+\eta.
}
\tag{721.22}
\]

Now fix

\[
K\Subset(9/16,4/7)
\]

and define

\[
\Delta_K
:=
\min_{\beta\in K}
\left(2-\frac{7\beta}{2}\right)>0.
\tag{721.23}
\]

Choose once and for all

\[
0<\eta<
\min\left(
\frac{\nu_{\min}}3,
\frac{\Delta_K}{2}
\right).
\tag{721.24}
\]

Then (721.22) yields

\[
\boxed{
E_I\le1-\frac{\Delta_K}{2}.
}
\tag{721.25}
\]

Thus every Type-I cell is also fixed-power negligible on `K`.

The boundary is exact for this architecture:

\[
\left.
\left(\frac{7\beta}{2}-1\right)
\right|_{\beta=4/7}
=1.
\tag{721.26}
\]

For every fixed `beta>4/7`, the Type-I excess is

\[
\boxed{
\frac{7\beta-4}{2}>0,
}
\tag{721.27}
\]

a genuine power of `N`. A finite number of prescribed-prime density logarithms cannot compensate for (721.27).

At the exact line `beta=4/7`, however, only a logarithmic problem remains. G721 deliberately does not promote that endpoint because the printed source `epsilon` and every new Vaughan/divisor/smooth restoration would have to be numerically expanded rather than hidden inside a fixed power margin.

---

## 8. Proper prime powers and principal-centering correction

### 8.1 Giant-prime proper powers

Replacing the giant-prime indicator by `Lambda/log` adds `p^k`, `k>=2`. Bound these absolutely. Their power exponent, including the hard-prime family and the residual scale, is

\[
\beta+\lambda+\frac\nu2
=
\boxed{2\beta-\frac14.}
\tag{721.28}
\]

At the hostile upper endpoint `beta=7/12`,

\[
2\beta-\frac14
=
\frac{11}{12}<1.
\]

Thus proper prime powers are fixed-power negligible on the entire strict U1 equality strip.

### 8.2 The `1/(n-1)` centering mode

The second term in (721.5) loses one full hard-modulus factor `P` compared with the unit reciprocal phase. Bounding all remaining variables absolutely gives at most the `Q_0=N^{1/2}` power scale (up to fixed logs) after the hard-prime family is summed. Therefore

\[
\boxed{
\text{principal-centering correction}
\ll N^{1/2}L^{O(1)}
=o(N/L).
}
\tag{721.29}
\]

If a hard prime `n~P` divides the fixed target `N`, G673's exact Gauss identity makes the nonprincipal reciprocal component vanish; in any case only `O(1)` primes of scale `P` can divide one fixed `N`.

No arithmetic main or root-number sign is reused after this centering chronology.

---

## 9. Full restoration and component theorem

The material `h` family has size `H` and the original Poisson normalization contributes `H^{-1}`. Hence the material count cancels at power scale. The enlarged frequency tail, smooth localizers, dyadic Vaughan cells, fixed gcd states and fixed-order divisor coefficients contribute only fixed polylogarithms on a compact cell.

Choose the fixed source epsilons in (721.6)–(721.7) smaller than the minimum of the Type-I and Type-II power margins. Then Sections 6–8 give some `c_K>0` and `C_K` with

\[
|\mathcal U^{\rm eq}_{J=7,K}(N)|
\ll
N^{1-c_K}L^{C_K}.
\]

This proves (721.1).

The argument remains at the original principal-centered **one-copy** hard-prime reciprocal packet until the absolute Irving estimate is applied. It does not manufacture a proportional Gram subtraction, does not average `N`, and does not reuse Möbius/`kappa`/root-number signs after a positive norm.

The singular-series-centered affine obstruction found in later quadratic Stage-A/Stage-B analyses is not silently discarded: G721 never opens that quadratic incidence. It proves a direct absolute bound for the already-centered linear component on the stated beta substrip.

---

## 10. Explicit survivor map

Within the prior strict prescribed-J=7 equality range

\[
\frac9{16}<\beta<\frac7{12},
\]

G721 proves deletion on every compact subset of

\[
\boxed{
\frac9{16}<\beta<\frac47.
}
\]

The remaining G721 survivor is

\[
\boxed{
\frac47\le\beta<\frac7{12}.
}
\tag{721.30}
\]

The nature of the survivor is explicit:

- **all genuine giant-prime Vaughan Type-II pieces remain fixed-power safe** throughout every compact strict `beta<7/12` cell;
- the obstruction is the **giant-prime Vaughan Type-I endpoint**, whose exponent is (721.22);
- at `beta=4/7`, this Type-I branch is exactly power-critical;
- for `beta>4/7`, it is fixed-power supercritical.

Thus any successor which wants to extend G721 must specifically improve the Type-I endpoint while retaining the prescribed one-count/hard-prime structure. Re-running Type II or adding a larger moment does not address the survivor.

---

## 11. Fouvry–Shparlinski / higher-moment / modern comparisons

These checks are comparison/no-go ledgers, not inputs to the positive theorem.

### 11.1 Whole-prime FS after swapping the hard modulus

Using the primary Fouvry–Shparlinski Theorem 3.3 in the natural swapped whole-prime orientation gives a restored bad exponent

\[
\frac{13}{24}+\frac{5\beta}{6}.
\tag{721.31}
\]

Its excess over one is already

\[
\frac1{96}
\]

at `beta=9/16`,

\[
\frac1{56}
\]

at `beta=4/7`, and

\[
\frac1{36}
\]

at `beta=7/12`. Therefore that whole-prime attachment is fixed-power supercritical and cannot furnish the desired J=7 logarithm.

### 11.2 Swapped Irving whole-prime theorem

The analogous fixed-a whole-prime Irving orientation leaves the bad exponent

\[
\frac14+\frac{11\beta}{8},
\tag{721.32}
\]

which exceeds one by `1/28` already at `beta=4/7`.

### 11.3 Higher-moment max-numerator Irving

At the physical endpoint `theta=lambda`, every audited higher moment `k>=2` retains a fixed-power-supercritical branch. The `k=1` companion term is also supercritical. Thus higher moments do not remove the equality endpoint.

### 11.4 Cauchy then global FS completion

The natural global completion family has bad exponent

\[
\frac7{12}+\frac{5\beta}{6},
\tag{721.33}
\]

again fixed-power above one on the whole strip.

### 11.5 Current complete-Kloosterman theorems

Directly inspected current cached 2026 sources:

- Pascadi, SHA-256 `499affddc118c99ebea779a86ebf8ea09ec9996ed881d0898c183a48972bcf02`;
- Blomer–Pascadi, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Their strongest audited statements concern fixed/factorable complete-Kloosterman bilinear forms or exceptional-spectrum large sieves. They do not directly estimate the linked varying reciprocal-denominator/hard-prime family produced here with the exact physical coefficients retained. No positive result from them is imported.

The point of G721 is therefore specific: **Vaughan creates a synthetic smaller factor which can be merged with the physical prescribed residual while leaving the hard prime as Irving's modulus.** The other tested orientations do not create the same interior safe factor.

---

## 12. Reusable statement

> **Theorem G721 — prescribed-J=7 Vaughan–Irving equality deletion below 4/7.**  Fix a compact `K subset (9/16,4/7)`. Consider the hostile-certified exact U1 equality packet at one fixed adversarial even target `N`, restricted to a deterministic residual family consisting of exactly seven primes in fixed prescribed positive-power windows, with deterministic one-count, and retain the unique giant-prime factor, hard-prime modulus, exact principal centering, smooth/gcd localizers and physical chronology. Then there exist fixed `c_K>0`, `C_K` such that
> \[
> |\mathcal U^{eq}_{7,K}(N)|
> \ll
> N^{1-c_K}(\log N)^{C_K}.
> \]
> The proof replaces the giant-prime indicator by `Lambda/log`, applies Vaughan's identity to that variable, groups the prescribed residual with the smaller synthetic Vaughan factor, applies Irving's fixed-numerator Type-II theorem on all genuine Type-II cells and Irving Type I on the remaining small-factor cells, and treats proper prime powers plus the `1/(n-1)` centering correction by fixed-power estimates.
>
> The theorem does not include `beta=4/7`, does not cover `beta>4/7`, does not apply to arbitrary nonseparable Type-I pair masks, and does not cover unrestricted `Omega(r)=7`.

---

## 13. Primary-source ledger and provenance

### Direct primary sources

1. **A. J. Irving**, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2. Cached source SHA-256
   `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.
   Used positively: fixed-numerator Type-II lemma, Type-I lemma, and the source Vaughan Type-I/II reduction.
2. **É. Fouvry and I. E. Shparlinski**, *On a ternary quadratic form over primes*. Cached text SHA-256
   `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.
   Used only for comparison/no-match checks, especially Theorem 3.3.
3. **Alexandru Pascadi**, current cached 2026 source, SHA-256
   `499affddc118c99ebea779a86ebf8ea09ec9996ed881d0898c183a48972bcf02`.
   Interface comparison only.
4. **Valentin Blomer and Alexandru Pascadi**, current cached 2026 source, SHA-256
   `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
   Interface comparison only.

No withdrawn/corrected result is used positively.

### Frozen project inputs

Among the frozen project inputs read directly were:

- Route253 — exact equality incidence/proportional geometry;
- Route291 — prescribed-window density/ratio hierarchy;
- Route301 — full-central restoration ledger;
- Route314 — exact proportional Gram / positive-projector no-go;
- Route315 — hostile-certified positivity-only J=8 deletion and J=7 boundary;
- Route335 — signed-linear J=7 successor target;
- G673 — exact hard-prime/root-number reassembly and linear no-go;
- G706/G707 — later exact centering/affine obstruction context.

G687 had no frozen `RESULT.md`/`TRACE.md` at the initial audit and was not used as certified mathematical evidence. Its cached Fouvry–Shparlinski primary text was independently read directly.

---

## 14. Diagnostics / claim classification

`outputs/G721/CHECKER.py` and `CHECKER.txt` verify the exact rational exponent identities. Current output ends with

`ALL_G721_DIAGNOSTICS_PASSED`.

The checker is diagnostic only; the theorem proof is Sections 4–9.

| Item | G721 status |
|---|---|
| exact equality scales `R=H^2`, `RG=Q0`, hard `n~P` | **hostile-certified input** |
| positivity-only J=7 is critical `N/L` | **hostile-certified Route315/335 input** |
| Irving fixed-a Type-I/II statements | **primary literature, read directly** |
| giant-prime Vaughan decomposition with hard modulus retained | **source-legal construction** |
| arbitrary pair-mask Type I theorem | **NOT claimed** |
| prescribed-J canonical one-count permits Type-I coefficient separation | **proved interface lemma / fixed-depth divisor convolution** |
| Type-II synthetic bridge `theta=lambda+delta` | **new proved scale lemma** |
| all genuine Type-II cells fixed-power small | **proved on compact strict beta cells** |
| Type-I exponent `7beta/2-1+eta` | **proved ledger** |
| new fixed-power frontier `beta<4/7` | **proved** |
| prescribed J=7 equality deletion on compact `(9/16,4/7)` | **PROVED COMPONENT THEOREM** |
| exact `beta=4/7` | **OPEN / log-level endpoint** |
| `4/7<beta<7/12` | **OPEN / Type-I fixed-power survivor** |
| FS / swapped whole-prime route closes survivor | **NO by audited exponent mismatch** |
| modern complete-Kloosterman black box closes survivor | **no literal attachment found** |
| unrestricted `Omega(r)=7` | **NOT covered** |
| whole U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Goldbach

G721 removes a real prescribed-J=7 equality component over the substrip

\[
9/16<\beta<4/7,
\]

but leaves the explicit Type-I survivor

\[
4/7\le\beta<7/12
\]

and all other U1 anatomies outside the task scope.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

No Lean/lake command was used. No push was performed. All G721 writes are under `outputs/G721/`.
