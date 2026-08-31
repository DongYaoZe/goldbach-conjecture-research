# G650 RESULT — strict-blind hostile duplicate of exact U1 proportional Gram and positive-projector no-go

Date: 2026-08-31  
Durable child: `goldbach-g650-260831`  
Logical session: `s_4887ce058c21d3b5e49f4098`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND PASS}}
\]

G650 independently reconstructs the complete exact U1 equality `k=0` proportional Gram before reading G645/Route306/Route310, freezes that derivation, and then finds substantive agreement with G645.

The blind duplicate proves three parent-facing facts.

1. For fixed hard prime `n\asymp P`, if all physical one-count, smooth/localizer, prescribed-window, Möbius/`\kappa`, root-number and fixed-target weights are retained in one complex tuple coefficient `\alpha_n(h,r,p)`, then the **entire** proportional zero shift is exactly the rational-slope Gram
   \[
   \boxed{
   \mathfrak G_n
   =\sum_{\rho\in\mathbb Q^\times}|A_n(\rho)|^2,
   \qquad
   A_n(\rho):=
   \sum_{h/(rp)=\rho}\alpha_n(h,r,p).
   }
   \tag{650.1}
   \]
   No triangle over ratio families is required and no fixed logarithm is lost by this regrouping.
2. There is **no nontrivial positive-semidefinite pair kernel/projector** that kills every exact-ratio diagonal while retaining any off-ratio information. If a PSD kernel has zero diagonal on every ratio coordinate, it is identically zero. Equivalently, if a physical linear projector `P` kills every slope-fibre amplitude, then the whole ratio-indexed character packet vanishes, including all nonzero-shift information.
3. Under hostile-certified
   \[
   \boxed{B_{eq}=6},
   \]
   if the proof remains completely positive and performs **no zero-shift compensation at all**, the prescribed-window fallback threshold is
   \[
   \boxed{J_{\min}=8},
   \]
   with `J=7` exactly at the `N/L` boundary.

Thus G650 promotes the mathematical content of Route306/G645 from a one-child candidate to a strict-blind duplicate **PASS** at the child level. It does not close U1 equality. Goldbach remains **OPEN**.

---

## 1. Blindness certification

The task required a strict blind phase before comparison.

Before freezing the provisional derivation, G650 did **not** read:

- `outputs/G645`;
- Route306;
- Route310;
- any synthesis derived from those items.

The blind inputs were:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G650.md`;
- hostile-certified Route253;
- hostile-certified Route291;
- hostile-certified Route301;
- their non-forbidden evidence chain G562/G575, G617/G626, G627/G634/G635.

The blind provisional was written to

`outputs/G650/PROVISIONAL.md`

and frozen read-only with SHA-256

`72f0a8e7d3280179e9f1e69d5601fc1342c721bf4d7b784d8475ac6ae7aa01d1`.

Only after that freeze were G645, Route306, and Route310 opened.

**Classification:** protocol satisfied.

---

## 2. Exact physical ratio coordinate

On one fixed hard-prime box `n\asymp P`, write the actual joint character polynomial in the hostile-certified equality architecture as

\[
T_n(\chi)
=
\sum_{x\in\mathcal X_n}
\alpha_n(x)\,\chi(h_x)\overline{\chi(r_xp_x)}.
\tag{650.2}
\]

Here one tuple `x` contains the literal physical variables and all deterministic representation labels needed by the maintained one-count convention. The coefficient `\alpha_n(x)` absorbs, without factorization assumptions:

- the material coefficient `c_h`;
- the residual `\mu(r)` or the inherited physical `\kappa` sign where that is the actual coefficient;
- any prescribed-window prime-product one-count selector;
- smooth/dyadic/profile weights;
- gcd/numerator selectors;
- normalized root-number / character-independent physical phases present at this stage;
- fixed adversarial target `N` dependence.

Define the exact rational slope

\[
\boxed{
\rho(x):=\frac{h_x}{r_xp_x}\in\mathbb Q^\times.
}
\tag{650.3}
\]

Since all reciprocal variables are units modulo the prime `n` on the maintained packet,

\[
\chi(h_x)\overline{\chi(r_xp_x)}=\chi(\rho(x)).
\]

Therefore the physical packet factors exactly through the slope aggregation map

\[
C:\ell^2(\mathcal X_n)\to\mathbb C^{\Theta_n},
\qquad
(C\alpha)_\rho=A_n(\rho),
\]
where

\[
\boxed{
A_n(\rho)
:=
\sum_{x:\rho(x)=\rho}\alpha_n(x).
}
\tag{650.4}
\]

Thus

\[
\boxed{
T_n(\chi)=\sum_{\rho\in\Theta_n}A_n(\rho)\chi(\rho).
}
\tag{650.5}
\]

This is a literal regrouping of the original one-count physical sum. No representation has been compressed into an arbitrary sequence.

**Classification:** `proved_lemma`.

---

## 3. Exact `k=0` proportional Gram

Character orthogonality produces the congruence

\[
h_1r_2p_2\equiv h_2r_1p_1\pmod n.
\]

On the bounded equality support each congruent pair has

\[
h_1r_2p_2-h_2r_1p_1=kn
\]
for bounded integer `k`.

The zero shift is exactly

\[
\begin{aligned}
k=0
&\iff h_1r_2p_2=h_2r_1p_1\\
&\iff \frac{h_1}{r_1p_1}=\frac{h_2}{r_2p_2}\\
&\iff \rho_1=\rho_2\quad\text{in }\mathbb Q.
\end{aligned}
\tag{650.6}
\]

Hence the entire pre-principal-subtraction zero shift is

\[
\begin{aligned}
\mathfrak G_n
&=
\sum_{x,y:\rho(x)=\rho(y)}
\alpha_n(x)\overline{\alpha_n(y)}\\
&=
\boxed{
\sum_{\rho\in\Theta_n}
\left|A_n(\rho)\right|^2.
}
\end{aligned}
\tag{650.7}
\]

This proves that the complete proportional object is a positive Gram, not merely a collection of separately estimated ratio faces.

If the complete equality energy has additional nonnegative outer weights in `n` or fixed cells, summing (650.7) against them remains a positive sum of fibre squares.

**Classification:** `proved_lemma`.

---

## 4. Exact Route253 reduced-ratio expansion

The slope-fibre identity contains Route253's complete proportional parameterization automatically.

For a legal equal-slope pair, equality size geometry forces

\[
p_1=p_2=:p.
\tag{650.8}
\]

The two nonzero frequencies have the same sign. Let

\[
d=(|h_1|,|h_2|),
\quad
h_1=\sigma ad,
\quad
h_2=\sigma bd,
\quad
(a,b)=1.
\tag{650.9}
\]

Then

\[
h_1r_2=h_2r_1
\]
forces

\[
\boxed{r_1=as,\qquad r_2=bs.}
\tag{650.10}
\]

The common exact rational slope is

\[
\boxed{
\rho=\frac{\sigma d}{sp}.
}
\tag{650.11}
\]

Conversely every legal tuple of the form (650.8)--(650.10) lies in one rational-slope fibre. Therefore (650.7) expands exactly to

\[
\boxed{
\begin{aligned}
\mathfrak G_n
={}&
\sum_{p,\sigma}
\sum_{(a,b)=1}
\sum_{d,s}^{\rm legal}
\alpha_n(\sigma ad,as,p)
\overline{\alpha_n(\sigma bd,bs,p)}.
\end{aligned}
}
\tag{650.12}
\]

If the physical coefficient is written explicitly as `c_h\mu(r)w_n(h,r,p)`, this becomes

\[
\boxed{
\begin{aligned}
\mathfrak G_n
={}&
\sum_{p,\sigma}
\sum_{(a,b)=1}
\sum_{d,s}^{\rm legal}
 c_{\sigma ad}\overline{c_{\sigma bd}}
 \mu(as)\mu(bs)\\
&\qquad\qquad\times
 w_n(\sigma ad,as,p)
 \overline{w_n(\sigma bd,bs,p)}.
\end{aligned}
}
\tag{650.13}
\]

Every prescribed-window membership condition remains imposed on the actual residuals `as` and `bs`. Nothing is replaced by unrestricted `\Omega(r)=J`.

On legal squarefree support,

\[
\boxed{
\mu(as)\mu(bs)=\mu(a)\mu(b),
}
\tag{650.14}
\]

because the common `\mu(s)^2` has become positive. In an exact prescribed `J`-prime residual family, each residual sign is `(-1)^J`, so the two-copy residual product is `+1`.

**Classification:** exact identity / sign audit.

---

## 5. Principal-centered exact decomposition

Removing the principal character does not remove the proportional Gram. The centered energy is

\[
\mathfrak E_n^\circ
:=
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2.
\tag{650.15}
\]

In slope coordinates,

\[
\mathfrak E_n^\circ
=
\sum_{\rho,\rho'}
A_n(\rho)\overline{A_n(\rho')}
\left(
1_{\rho\equiv\rho'\pmod n}
-\frac1{n-1}
\right).
\tag{650.16}
\]

Separating the exact rational diagonal gives

\[
\boxed{
\mathfrak E_n^\circ
=
\left(1-\frac1{n-1}\right)\mathfrak G_n
+\mathfrak D_n,
}
\tag{650.17}
\]

where

\[
\boxed{
\mathfrak D_n
=
\sum_{\rho\ne\rho'}
A_n(\rho)\overline{A_n(\rho')}
\left(
1_{\rho\equiv\rho'\pmod n}
-\frac1{n-1}
\right).
}
\tag{650.18}
\]

The subtraction of the complete proportional Gram is therefore algebraically exact and has no enumeration/logarithmic cost.

But `\mathfrak D_n` is generally indefinite. Hence (650.17) is not a new positive energy suitable for direct insertion under the Route253 square root.

**Classification:** exact algebraic dispersion identity; not a positivity theorem.

---

## 6. Positive-semidefinite ratio-kernel no-go

Let `K=(K_{\rho\rho'})` be a Hermitian positive-semidefinite kernel on the finite slope set `\Theta_n`.

Suppose a proposed positive pre-Cauchy operation is required to delete **every exact-ratio diagonal** coefficientwise. Then

\[
K_{\rho\rho}=0
\qquad\forall\rho\in\Theta_n.
\tag{650.19}
\]

For a PSD matrix, every `2\times2` principal minor is nonnegative, equivalently

\[
|K_{\rho\rho'}|^2
\le
K_{\rho\rho}K_{\rho'\rho'}.
\tag{650.20}
\]

Using (650.19),

\[
K_{\rho\rho'}=0
\qquad\forall\rho,\rho'.
\]

Therefore

\[
\boxed{K=0.}
\tag{650.21}
\]

There is no nontrivial PSD pair kernel that vanishes on every ratio diagonal while retaining any off-ratio covariance.

This no-go does not depend on logarithmic sizes; it is exact finite-dimensional linear algebra.

**Classification:** `proved_lemma`.

---

## 7. Stronger physical-projector formulation

The blind provisional explicitly distinguished a possible fibre-internal orthogonal-centering projection from a pairwise zero-diagonal kernel. After unblinding, G645 supplies the stronger statement that closes this possible loophole in the actual character architecture.

Recall the exact aggregation map `C` from physical tuples to slope amplitudes. Let `P` be any linear operation on the physical coefficient vector. If it is required to remove the entire proportional Gram for **every** physical input, then

\[
\|CP\alpha\|_2^2=0
\qquad\forall\alpha,
\]
so

\[
\boxed{CP=0.}
\tag{650.22}
\]

But the transformed character packet is exactly

\[
T_{P\alpha}(\chi)
=
\sum_\rho (CP\alpha)_\rho\chi(\rho).
\]

Hence

\[
\boxed{T_{P\alpha}(\chi)=0\quad\forall\chi,\alpha.}
\tag{650.23}
\]

Thus even an abstract PSD orthogonal projection onto the zero-sum subspace inside every fibre cannot retain the desired nonzero-shift character information: the physical character packet itself factors only through the fibre sums.

This is stronger than saying the projector has an inconvenient norm. The positive exact full-proportional projector is absent from this architecture.

**Classification:** `proved_lemma` / post-unblind strengthening consistent with the blind result.

---

## 8. No finite positive-projector logarithmic tradeoff

Suppose more weakly a PSD kernel satisfies

\[
K_{\rho\rho}\le\varepsilon
\qquad\forall\rho.
\]

Then positivity gives

\[
|K_{\rho\rho'}|
\le\sqrt{K_{\rho\rho}K_{\rho'\rho'}}
\le\varepsilon.
\tag{650.24}
\]

Therefore suppressing all proportional diagonals by `L^{-b}` also suppresses every off-ratio coefficient by at least the same factor. Rescaling to restore the off-diagonal restores the diagonal.

So the obstruction is not a finite additional energy exponent `E_prop`. In the exact positive-projector architecture there is no finite fixed-log price that yields complete proportional deletion with unit-scale live off-diagonal.

A legal route to the Route301 conditional `J=4` branch must instead provide one of:

- an already-present linear compensation identity containing the opposite Gram term;
- a genuinely indefinite dispersion theorem controlling (650.18) before positive Cauchy;
- a different physical transform in which the proportional fibres never enter the positive character norm.

**Classification:** structural no-go; not a general impossibility theorem for every conceivable nonpositive architecture.

---

## 9. All-positive no-zero-compensation threshold under `B_eq=6`

Route291 gives, for a deterministic residual made from exactly `J` primes in fixed prescribed positive-power windows, the zero-shift `D`-face raw energy scale

\[
Q_0P L^{-1-J-|D|+o(1)}.
\tag{650.25}
\]

If **no zero-shift compensation at all** is used, the largest positive proportional face is the literal diagonal

\[
D=\varnothing.
\]

Therefore the raw all-positive zero-shift energy is

\[
\boxed{
\mathcal E_{J,0}^{+}\ll
Q_0P L^{-J-1+o(1)}.
}
\tag{650.26}
\]

The hostile-certified conservative complete-central restoration budget is

\[
\boxed{B_{eq}=6.}
\tag{650.27}
\]

Restoring this positive budget gives

\[
\mathcal E_{J,0}^{+,\rm full}
\ll
Q_0P L^{5-J+o(1)}.
\tag{650.28}
\]

Using the equality energy-to-linear identity

\[
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N,
\]

one obtains

\[
\boxed{
|\mathcal U_{J,0}^{+}|
\ll
N L^{(5-J)/2+o(1)}.
}
\tag{650.29}
\]

To achieve `o(N/L)`, one needs

\[
\frac{5-J}{2}<-1
\iff
J>7.
\]

Hence

\[
\boxed{
J_{\min}^{\rm no\ zero\ compensation}=8.
}
\tag{650.30}
\]

At

\[
J=7,
\]
(650.29) is only

\[
N L^{-1+o(1)},
\]
so the boundary cannot be promoted to little-oh.

For comparison, the already hostile-certified arithmetic ledgers are:

- exact full proportional compensation with zero extra energy-log cost: conditional `J_{\min}=4`, `J=3` boundary;
- legal literal-diagonal compensation only: conditional generic `J_{\min}=7`, `J=6` boundary;
- no zero compensation: `J_{\min}=8`, `J=7` boundary.

All three are theorems only for deterministic prescribed-window one-count residual families, not unrestricted `\Omega(r)=J`.

**Classification:** `proved log ledger` from hostile-certified Routes291/301 plus the no-compensation choice.

---

## 10. Blind comparison with G645 / Route306 / Route310

After the provisional freeze, the comparison sources were opened.

The frozen blind G650 derivation independently reproduced:

1. the exact rational coordinate `h/(rp)`;
2. the all-weight-preserving fibre amplitude `A_n(\rho)`;
3. the exact Gram `\sum_\rho|A_n(\rho)|^2`;
4. the Route253 reduced-ratio parameterization and loss of the common `\mu(s)` sign;
5. the PSD zero-diagonal no-go;
6. the `B_eq=6` no-zero-compensation threshold `J=8`, with `J=7` boundary.

G645 additionally formulates the physical aggregation map `C` and proves the stronger projector statement `CP=0 => T_{P\alpha}=0`; Section 7 incorporates that strengthening. It does not contradict the blind derivation.

Thus the hostile duplicate verdict is

\[
\boxed{\textbf{PASS}.}
\]

Route306's mathematical candidate is independently duplicated. Route310 had correctly kept it as a candidate pending such an audit.

---

## 11. Finite diagnostics

`outputs/G650/check_g650.py` verifies only finite algebra/bookkeeping examples:

- exact equality between a direct `k=0` pair sum and the rational-slope fibre Gram on a toy packet;
- the finite PSD zero-diagonal model;
- the `B_eq=6` threshold arithmetic:
  - full-centering boundary/strict pair `J=3/4`;
  - literal-only boundary/strict pair `J=6/7`;
  - no-compensation boundary/strict pair `J=7/8`.

Current output:

```text
G650 exact toy slope-fibre Gram: PASS
G650 PSD zero-diagonal finite model: PASS
B_eq=6 thresholds: full=4, literal=7, no-comp=8; boundaries=3,6,7
```

The checker is diagnostic only. The main Gram and PSD claims above are exact proofs.

---

## 12. Provenance

Blind core hashes:

- task G650: `67b8fb29593481dbe9bddb4d07c5d9ac114533a7db829ae1847a83a408113029`;
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route253: `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route291: `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301: `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`.

Post-freeze comparison hashes:

- G645 RESULT: `4801a3a8012214ab959b5f4b016ceaac49e4a4db9dd71fe2dd814e4017047395`;
- Route306: `97905144b02f2aaa42454b9abd92c74e5adcd4a49bb4473eab9d4d80c323b9c7`;
- Route310: `cef0c0c1295b84faada2adf6d21911d565c580ea11d3a414e75eea91280c221c`.

No new external theorem is used positively in the G650 Gram or PSD lemmas. They use hostile-certified project geometry, elementary character orthogonality, exact rational arithmetic, and elementary PSD linear algebra. Therefore no new primary-source import is required by this child.

No target averaging. No Lean/lake. No push.

---

## 13. Final classification

| Claim | G650 verdict |
|---|---|
| strict-blind fence before G645/Route306/310 | **PASS** |
| exact rational slope `h/(rp)` | **proved** |
| all physical one-count/smooth/prescribed-window weights preserved in slope aggregation | **proved** |
| complete proportional `k=0` object is `sum_rho |A_n(rho)|^2` | **proved** |
| exact Gram extraction has fixed-log enumeration cost | **0** |
| principal centering removes proportional Gram | **NO** |
| common residual `mu(s)` survives after Gram positivity | **NO; it squares out** |
| exact algebraic Gram subtraction exists | **YES, but indefinite** |
| nontrivial PSD kernel deleting every ratio diagonal | **REFUTED** |
| fibre-zero-sum physical projector retains live character packet | **NO; `CP=0` annihilates packet** |
| finite positive-projector log loss can fix exact deletion | **NO in this architecture** |
| prescribed-window full-centering threshold | **conditional `J=4`** |
| prescribed-window literal-only threshold | **conditional generic `J=7`** |
| prescribed-window all-positive no-compensation threshold | **`J=8`** |
| whole U1 equality | **OPEN** |
| Goldbach | **OPEN** |

## Parent-facing conclusion

The proportional U1 equality floor is not merely analogous to a Gram matrix; it is **exactly** one:

\[
\boxed{
\mathfrak G_n=\sum_\rho|A_n(\rho)|^2,
\qquad \rho=h/(rp).
}
\]

This exact regrouping preserves all physical structure and costs no logarithm. But positivity makes the natural projector idea impossible: a PSD kernel with every ratio diagonal erased is zero, and a physical projector that annihilates all slope amplitudes annihilates the whole character packet.

Therefore Route301's attractive `J=4` arithmetic threshold remains a conditional ledger for a compensation operation that the positive-character architecture cannot supply. A viable `J=4` route must use an indefinite/linear compensation mechanism before positivity.

If no such compensation is used and the complete proportional Gram is simply bounded positively, the hostile-certified `B_eq=6` ledger gives the clean fallback

\[
\boxed{J\ge8},
\]
with `J=7` exactly critical at `N/L`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
