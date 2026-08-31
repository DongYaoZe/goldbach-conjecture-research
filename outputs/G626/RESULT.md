# G626 RESULT — blind duplicate audit of the U1 equality residual-density / ratio hierarchy

Date: 2026-08-31  
Durable child: `goldbach-g626-260831`  
Logical session: `s_228a312506f1fd86d06924f7`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND DUPLICATE PASS, WITH THE SAME ZERO-SHIFT REPAIR}}
\]

G626 independently reproduces the substantive G617 hierarchy **without reading G617, Route280, Route286, or their derived syntheses until after a frozen blind provisional was written, hashed, and made read-only**.

At exact U1 equality
\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\]
fix one adversarial even target `N`, one normalized compact equality cell, one prime `n\asymp P`, and (for the nonzero statement) one fixed bounded `k\ne0`. Put `L=\log N`.

The independent conclusions are:

1. For any deterministic physical residual family whose **actual weighted one-count absolute mass** satisfies
   \[
   W_R\le R L^{-\delta+o(1)},
   \]
   the nonzero equality shifts obey the raw/local support bound
   \[
   \boxed{
   \mathcal I_{n,k}^{\ne0}
   \ll_k
   P\left(\frac{W_R}{R}\right)^2L^{-2+o(1)}
   \ll_k P L^{-2-2\delta+o(1)}.
   }
   \tag{626.1}
   \]
   Thus the residual one-count density appears **twice** at energy level, on top of Route262's two-prime `L^{-2}` sieve factor.

2. For an exact/bounded-representation residual made from exactly `J` primes in **fixed prescribed positive-power windows**, the one-count mass has
   \[
   W_R\ll_J R L^{-J+o(1)},
   \]
   hence
   \[
   \boxed{
   \mathcal I_{n,k}^{J,\ne0}
   \ll_k P L^{-2J-2+o(1)}.
   }
   \tag{626.2}
   \]
   This does **not** imply that unrestricted `\Omega(r)=J` has density `L^{-J}`. G626 makes no such inference.

3. The zero shift is not controlled by `W_R` alone. It is governed by the residual family's **multiplicative ratio energy**. Route253's certified zero-shift parameterization is exactly
   \[
   p_1=p_2=p,
   \qquad
   r_1=as,\ r_2=bs,
   \qquad
   h_1=\sigma ad,\ h_2=\sigma bd,
   \qquad (a,b)=1.
   \tag{626.3}
   \]
   A nonliteral ratio face requires the reduced quotients to fit the frequency scale:
   \[
   \boxed{\max(a,b)\ll H=R^{1/2}}
   \tag{626.4}
   \]
   up to the fixed compact cell constants.

4. For pairwise-disjoint labeled prescribed prime windows
   \[
   r=\prod_{j=1}^J q_j,
   \qquad q_j\asymp X_j=R^{\alpha_j+o(1)},
   \qquad \sum_j\alpha_j=1,
   \]
   let `D` be the set of windows where the two residual copies use different primes. Then
   \[
   a=\prod_{j\in D}q_{1,j},
   \qquad
   b=\prod_{j\in D}q_{2,j}.
   \tag{626.5}
   \]
   Writing
   \[
   X_D:=\prod_{j\in D}X_j,
   \qquad d:=|D|,
   \]
   the `D`-face is structurally possible only when
   \[
   \boxed{X_D\ll H}
   \tag{626.6}
   \]
   (equivalently, away from constant-factor endpoints, `\sum_{j\in D}\alpha_j\le1/2`). Its raw coefficient-blind **upper/support scale** is
   \[
   \boxed{
   \mathcal I_{n,0,D}
   \ll P L^{-1-J-d+o(1)}.
   }
   \tag{626.7}
   \]
   This is an upper/support hierarchy, not an asserted asymptotic for the signed physical packet.

5. The literal diagonal is `D=\varnothing`, of support scale `P L^{-J-1+o(1)}`. A one-window swap `D={j}` survives whenever `X_j\ll H` and then has scale
   \[
   \boxed{P L^{-J-2+o(1)}}.
   \tag{626.8}
   \]
   Higher swap faces survive exactly according to the product-scale test (626.6).

6. The prime-residual case `J=1` is exceptional and ratio-rigid. Since `r\asymp R=H^2` is prime, any off-diagonal pair has reduced quotients `a,b\asymp R\gg H`, contradicting (626.4). Hence
   \[
   \boxed{J=1:\quad k=0\text{ proportional support is exactly the literal diagonal}.}
   \tag{626.9}
   \]
   Its raw diagonal scale is `P L^{-2+o(1)}`, while the nonzero support is `P L^{-4+o(1)}`.

7. For `J\ge3`, at least one window has `\alpha_j\le1/3<1/2`, so a one-window ratio scale is available with fixed-power room (subject to the actual compact cell). For `J=2`, at least one window has exponent `\le1/2`; strict inequality gives a one-window face, while the exactly balanced `X_1,X_2\asymp H` case is a constant-factor/localizer boundary issue and cannot be deleted from exponent data alone.

8. **Full proportional centering** removes the entire `k=0` Gram: literal diagonal plus every admissible nonliteral ratio/swap/permutation face. **Literal-diagonal compensation only** removes `(a,b)=(1,1)` and leaves every nonliteral face satisfying (626.4). Therefore literal-diagonal compensation is equivalent to full proportional centering only for an `H`-ratio-rigid family, in particular the prime-residual `J=1` family; it is false in general for multiwindow residuals.

9. On squarefree residual support,
   \[
   \mu(r_1)\mu(r_2)=\mu(a)\mu(b).
   \]
   The common factor `s` has had its Möbius sign squared away. For exact fixed-`J` prime residuals, `\mu(r_1)\mu(r_2)=+1`. G626 therefore obtains no extra Möbius cancellation from the two energy copies. Physical `\kappa`/root-number signs are retained until a legal centering/cancellation step; after the positive support norm is taken they are **not reused**.

10. After comparison with G617, the fully-restored bookkeeping agrees as well. If `B_eq` denotes the fixed but currently numerically unfrozen **positive** equality-restoration logarithmic exponent outside the explicit sieve/density factors, then:
    - with the full proportional Gram legally centered, the symbolic sufficient ledger condition is
      \[
      \boxed{2J>B_{eq};}
      \tag{626.10}
      \]
    - if only the literal diagonal is removed and the smallest surviving ratio face has cardinality `d_0`, the corresponding condition is
      \[
      \boxed{J+d_0-1>B_{eq}.}
      \tag{626.11}
      \]
      For the generic `J\ge3` one-window case `d_0=1`, this becomes `J>B_eq`.

Because `B_eq` is not numerically frozen in the maintained normalization, **no numerical smallest fully-restored `J` is certified** by this child.

The whole U1 equality nucleus remains open. Goldbach remains **OPEN**.

---

## 1. Strict blind protocol and provenance

Before the blind provisional was frozen, G626 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G626.md`;
- hostile-certified Route253;
- hostile-certified Route262;
- hostile-certified Route275;
- hostile-repaired Route276;
- Robert C. Vaughan's primary Selberg-sieve notes for the one/two-dimensional upper-sieve interface.

It did **not** read `outputs/G617`, Route280, Route286, or syntheses derived from them.

The blind provisional was written to

`outputs/G626/BLIND_PROVISIONAL.md`

and frozen read-only with SHA-256

`EC5D10DDB8E33C6360243F568380BBFBAF32797C4400CCF39F9CF0FE114D30B3`.

Only after that freeze were G617, Route280 and Route286 opened for comparison.

**Classification:** protocol condition satisfied.

---

## 2. Derivation of the abstract nonzero density transfer

Route262 gives, for `k\ne0`,
\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad
g=(h_2r_1,h_1r_2)\mid k.
\tag{626.12}
\]
After division by `g`, the giant primes form two admissible coprime linear forms. On a normalized compact material cell, the one-parameter interval has length bounded by
\[
T_0\ll \frac{Gg}{R\max(|h_1|,|h_2|)}.
\tag{626.13}
\]

Vaughan's general Selberg Theorem 1 together with the dimension-two/twin-prime calculation supplies the local support factor `L^{-2+o(1)}`. For fixed bounded `k`, `g|k` is harmless.

Let `w_R(r)\ge0` denote the actual one-count magnitude after any deterministic duplicate representations have been removed, and set
\[
W_R=\sum_{r\asymp R}w_R(r).
\]
Dropping residual divisibility restrictions enlarges the support, so the two residual copies contribute at most `W_R^2`. Also
\[
\sum_{h_1,h_2\asymp H}
\frac1{\max(|h_1|,|h_2|)}
\ll H.
\tag{626.14}
\]
Therefore
\[
\begin{aligned}
\mathcal I_{n,k}^{\ne0}
&\ll_k
L^{-2+o(1)}\frac GR H W_R^2\\
&=
P\left(\frac{W_R}{R}\right)^2L^{-2+o(1)},
\end{aligned}
\]
because `GHR=P`. This proves (626.1).

No target average is used. The target `N` is fixed throughout.

**Classification:** `proved_lemma`, conditional only on the already hostile-certified Route262 local geometry/sieve interface.

### Scope guardrail

This is a normalized raw/per-cell support statement. If the material-frequency range or allowed shift set is enlarged polylogarithmically, its positive restoration must be charged. The Selberg upper bound provides no cancellation across a family of different `k` after positivity.

---

## 3. Prescribed prime windows and why unrestricted Omega is different

For a deterministic exact model
\[
r=\prod_{j=1}^Jq_j,
\qquad q_j\in I_j,
\qquad |I_j|\asymp X_j=N^{\theta_j+o(1)},\quad \theta_j>0,
\]
ordinary one-dimensional upper-sieve/PNT scale gives
\[
\#\{q_j\in I_j:q_j\text{ prime}\}
\ll \frac{X_j}{L}.
\]
Consequently
\[
W_R\ll_J R L^{-J+o(1)},
\]
under the stipulated one-count/bounded-representation convention. Substitution into (626.1) gives (626.2).

By contrast, `\Omega(r)=J` alone allows the factors to roam through many scale partitions and does not supply `J` independent fixed-window logarithms. G626 never substitutes `J` for `\delta` without a proved one-count theorem.

**Classification:** `literature` for the prime-window upper count; `proved counting` for the product density; unrestricted fixed-`\Omega` inference explicitly rejected.

---

## 4. General zero shift is a ratio-energy problem

At `k=0`, Route253 gives (626.3). For a general residual family define
\[
\mathcal C_R(a,b)
:=\sum_s w_R(as)w_R(bs)
1_{as,bs\in\mathcal R_R},
\qquad (a,b)=1.
\tag{626.15}
\]
Then, at coefficient-blind support level, a fixed ratio face obeys
\[
\boxed{
\mathcal I_{n,0}(a,b)
\ll
\frac G L
\left(\frac{H}{\max(a,b)}+1\right)
\mathcal C_R(a,b),
}
\tag{626.16}
\]
with the actual compact physical intervals retained.

Thus the same total one-count mass `W_R` may be arranged into families with very different `\mathcal C_R(a,b)`. There is no general implication from a small `W_R` to a small proportional Gram.

The useful invariant for equality is therefore **density plus ratio geometry**, not factor count alone.

**Classification:** `proved structural consequence` of Route253.

---

## 5. Exact prescribed-window ratio hierarchy

Assume labeled, pairwise-disjoint windows so that one residual has a unique slot representation. For two residuals define
\[
D:=\{j:q_{1,j}\ne q_{2,j}\}.
\]
The common gcd contains exactly the matched-window primes. Cancelling it gives (626.5).

If
\[
X_D:=\prod_{j\in D}X_j,
\]
then the frequency parameter in (626.3) has length at most
\[
\ll H/X_D
\]
(up to compact constants), hence a nonempty face is impossible when `X_D` exceeds `H` by a fixed power.

For `d=|D|`, the residual-pair one-count support is
\[
\ll
\frac{R X_D}{L^{J+d+o(1)}}.
\tag{626.17}
\]
Indeed the `J-d` matched windows contribute one prime variable each while the `d` differing windows contribute two each. Multiplying by the common giant-prime count `G/L` and by the proportional frequency length `H/X_D` gives
\[
\mathcal I_{n,0,D}
\ll
\frac G L\frac H{X_D}
\frac{RX_D}{L^{J+d+o(1)}}
=
P L^{-J-d-1+o(1)},
\]
which is (626.7).

For overlapping prescribed windows the slot subset `D` is not invariant. One must first impose the deterministic one-count convention, form `s=(r_1,r_2)`, and classify the actual reduced coprime quotient `(a,b)`; otherwise window permutations can double-count the same ratio face.

**Classification:** `proved_lemma` for disjoint labeled prescribed windows; actual reduced-ratio formulation is the safe general version.

---

## 6. Prime residual and multiwindow consequences

For `J=1`, residual primality plus `R=H^2` proves (626.9) exactly: an off-diagonal pair would have `s=1` and `a,b\asymp R`, too large for `h_i\asymp H`.

For `J\ge3`, since `\sum_j\alpha_j=1`, some `\alpha_j\le1/3`, so `X_j=R^{\alpha_j+o(1)}\ll R^{1/2}=H` by a fixed power. Hence a one-window ratio **scale** is available. Existence in a specific compact cell still requires its constant-factor ratio supports to overlap; G626 does not replace that local check by exponent arithmetic.

For `J=2`, the balanced exponent boundary `X_1,X_2\asymp H` is deliberately left as a localizer/constant-factor issue.

**Classification:** `proved exponent geometry`; compact-boundary occupancy must be checked cellwise.

---

## 7. Centering distinction

The full proportional `k=0` object is a Gram indexed by all admissible reduced ratios `(a,b)`. Therefore an exact **full proportional centering/projector** subtracts all of it.

Subtracting only the literal diagonal removes only `(a,b)=(1,1)`. If the smallest surviving mismatch has cardinality `d_0`, the remaining zero-shift support begins at
\[
P L^{-1-J-d_0+o(1)}.
\tag{626.18}
\]
For a surviving one-window face, this is `P L^{-J-2+o(1)}`, while (626.2) is `P L^{-2J-2+o(1)}`. The ratio floor is therefore larger by `L^{J+o(1)}`.

This is the decisive repair to the naive claim that “more residual prime factors can only help.” More prescribed prime factors do improve nonzero density, but they also create new proportional swap faces unless the **entire** proportional Gram is centered.

**Classification:** exact centering distinction; no whole-route closure inferred.

---

## 8. Post-freeze comparison with G617 / Routes280 / 286

Only after the blind provisional hash was frozen did G626 read:

- `outputs/G617/RESULT.md`, SHA-256 `A061116E23E39B0C2F503A5C8EAC560945C699330886778CFB87BA484731D2D8`;
- Route280, SHA-256 `C9553E1A34870AF5DAA99CC1747D94A0F8D449E4483A37FB2E734819DFA3209B`;
- Route286, SHA-256 `7EB6EA1543173EBA55B63534F50C895723DD402667707CF55F8997BF0D57AB2C`.

The comparison is essentially exact:

- both derivations obtain `\delta\mapsto2+2\delta` on nonzero shifts;
- both obtain prescribed-`J` scale `P L^{-2-2J}`;
- both identify zero shift with multiplicative ratio geometry;
- both prove prime-residual `J=1` ratio rigidity;
- both obtain a `D`-face scale `P L^{-1-J-|D|}` with survival controlled by `X_D\lesssim H`;
- both distinguish full proportional centering from literal-diagonal compensation;
- both forbid the unrestricted `\Omega(r)=J\Rightarrow L^{-J}` inference.

G617 additionally packages the unfrozen physical restoration cost as `B_eq`. Adopting that notation after comparison yields (626.10)--(626.11). Since `B_eq` is not numerical, this does not promote a numerical deletion theorem.

**Classification:** independent duplication confirmed; post-comparison bookkeeping consistent.

---

## 9. Primary source audit

Positive external source checked directly:

**Robert C. Vaughan**, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

Local primary PDF:
`outputs/G584/sources/vaughan_selberg_sieve.pdf`

SHA-256:
`8C4FBD674D0FE5DAF8F9B88D8DED5DEC530220B944DAEA10CB271095265B330A`.

Directly checked:

- PDF p.101: general **Theorem 1 (Selberg)**;
- PDF pp.128--151: twin-prime/dimension-two calculation, with denominator of order `(log D)^2` and final upper-bound scale `x/(log x)^2`.

G626 uses no stronger positive sieve theorem. Vaughan's unit-slope Goldbach example is not treated as a theorem for arbitrary slopes by itself.

---

## 10. Independent finite diagnostic

`outputs/G626/blind_ratio_check.py` was written during the strict blind phase. It checks exact gcd/reduced-ratio parameterization on small finite models, exhibits a surviving small-window one-swap face, excludes a large-window swap by the quotient-scale criterion, and verifies that a `J=1` prime residual with residual scale above `H` has diagonal-only zero-shift support.

Final output:

```text
G626 blind ratio checker: PASS
general zero-shift solutions: 180
small-window one-swap solutions: 16
J=1 diagonal-only solutions: 33
subset-pair identities checked: 64
```

This is diagnostic only; the infinite statements above are proved structurally or imported from the stated source/interface.

---

## 11. Classification table

| Claim | G626 status |
|---|---|
| hostile-certified U1 equality incidence / proportional zero shift | project input |
| Route262 local dimension-two nonzero sieve interface | hostile-certified project input + primary source spot-check |
| `W_R/R=L^{-\delta}` transfers to `P L^{-2-2\delta}` | **proved_lemma / raw-local** |
| prescribed `J` positive-power prime windows give `\delta=J` | **literature + proved one-count bookkeeping** |
| unrestricted `\Omega(r)=J` gives `\delta=J` | **NOT CLAIMED / invalid inference** |
| general zero shift depends on ratio energy, not `W_R` alone | **proved structural statement** |
| prescribed-window `D`-face condition `X_D\lesssim H` | **proved structural statement** |
| `D`-face support upper scale `P L^{-1-J-|D|+o(1)}` | **proved support bookkeeping** |
| prime residual `J=1` zero shift is literal diagonal | **proved_lemma** |
| full proportional centering = literal diagonal in general | **FALSE** |
| full proportional centering removes all `k=0` ratio faces | **exact if projector/compensation is legally implemented** |
| fully restored threshold after full proportional centering | **symbolic: `2J>B_eq`** |
| fully restored threshold with smallest surviving face `d_0` | **symbolic: `J+d_0-1>B_eq`** |
| numerical smallest fully-restored `J` | **OPEN: `B_eq` unfrozen** |
| entire U1 equality nucleus | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The blind duplicate succeeds. The correct U1 equality invariant is

\[
\boxed{\text{one-count density }\delta\quad+\quad H\text{-scale multiplicative ratio geometry}.}
\]

Density alone controls the nonzero-shift support and is squared at energy level. It does **not** control the proportional zero-shift Gram. Prime residuals are special because they are `H`-ratio-rigid; multiwindow residuals can acquire swap faces even while their nonzero density improves. Full proportional centering removes those faces; literal-diagonal compensation generally does not.

No complete U1 equality estimate or Goldbach proof follows.

\[
\boxed{\textbf{Goldbach remains OPEN}.}
\]
