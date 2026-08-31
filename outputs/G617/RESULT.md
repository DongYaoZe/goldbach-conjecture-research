# G617 RESULT — U1 equality residual-density hierarchy beyond the prime-residual candidate

Date: 2026-08-31
Durable child: `goldbach-g617-260831`
Logical session: `s_89e2f398089ca9284f4b1ef2`

## Verdict

**POSITIVE HIERARCHY / COMPONENT THEOREM INTERFACE, WITH A ZERO-SHIFT REPAIR TO THE NAIVE “MORE PRIME FACTORS ONLY HELP” PICTURE.**

G617 does **not** close the whole U1 equality nucleus and does not prove Goldbach. It does prove an equality-specific residual-density hierarchy from the hostile-certified Route262 geometry and independently checks the raw prime-residual mechanism proposed in G597/Route265.

The main conclusions are:

1. If a physical residual subfamily has actual one-count absolute mass
   \[
   \boxed{
   W_{\mathcal R}:=\sum_{r\in\mathcal R}|w(r)|
   \ll R L^{-\delta+o(1)},\qquad L=\log N,
   }
   \tag{617.1}
   \]
   then the **nonzero centered shifts** gain that density twice. Route262's dimension-two prime-pair sieve gives
   \[
   \boxed{
   \mathcal I_{n,k}^{\mathcal R,\ne0}
   \ll_k P L^{-2-2\delta+o(1)}
   }
   \tag{617.2}
   \]
   for fixed prime `n~P` and fixed nonzero bounded shift `k`. This is a proved support-transfer lemma. No residual Möbius/`kappa` sign is reused after the positive support bound.
2. For an exact or bounded-representation residual component made from `J` primes in **deterministically prescribed macroscopic windows**, each window contributes one genuine prime-density logarithm, so
   \[
   W_{\mathcal R_J}\ll_J R L^{-J+o(1)}
   \tag{617.3}
   \]
   and therefore
   \[
   \boxed{
   \mathcal I_{n,k}^{J,\ne0}
   \ll_k P L^{-2-2J+o(1)}.
   }
   \tag{617.4}
   \]
   The one-dimensional prime-window input was checked directly from Vaughan's Selberg-sieve notes; Route262's two-prime sieve is already hostile-certified.
3. The zero shift is **not controlled by one-count density alone**. Route253 gives the exact proportional family
   \[
   p_1=p_2,
   \qquad h_1=\sigma ad,\ h_2=\sigma bd,
   \qquad r_1=as,\ r_2=bs,
   \qquad (a,b)=1.
   \tag{617.5}
   \]
   Thus what matters is the residual family's multiplicative **ratio geometry**, not merely `#Rcal`.
4. For the prime-residual component `J=1`, `r~R=H^2` prime, (617.5) forces `a=b=1`; hence the full proportional zero shift is the literal diagonal. This independently confirms the key raw geometric claim in G597/Route265.
5. For several prescribed prime windows, the prime-residual simplification does **not** iterate naively. If
   \[
   r=\prod_{j=1}^J t_j,\qquad t_j\in I_j\text{ prime},\qquad |I_j|\asymp X_j,
   \tag{617.6}
   \]
   with labeled/disjoint windows, a zero-shift pair is classified by the set `D` of windows in which the two residual copies use different primes. Then
   \[
   a=\prod_{j\in D}t_{1,j},\qquad
   b=\prod_{j\in D}t_{2,j},
   \tag{617.7}
   \]
   and such a face is possible only when
   \[
   X_D:=\prod_{j\in D}X_j\ll H.
   \tag{617.8}
   \]
   Its raw coefficient-blind scale is
   \[
   \boxed{
   \mathcal I_{n,0,D}
   \ll P L^{-1-J-|D|+o(1)}.
   }
   \tag{617.9}
   \]
   This is an exact log-counting hierarchy at fixed prescribed windows.
6. Consequently, if only the literal diagonal is removed, generic `J>=3` prescribed-window components have a one-window swap face (`|D|=1`) with fixed-power room and therefore a zero-shift floor
   \[
   \boxed{
   P L^{-J-2+o(1)},
   }
   \tag{617.10}
   \]
   which is much larger than the nonzero support `P L^{-2-2J}`. For `J=2`, a one-window face is also allowed whenever one prescribed window is below `H`; the exactly balanced `X_1,X_2\asymp H` case is a boundary/localizer issue and cannot be declared ratio-rigid from exponent data alone.
7. At the **already-normalized Route253 centered-energy interface**, where the entire proportional zero-shift Gram has been legally projected/compensated, every prescribed-window component with `J>=1` is strictly subcritical: (617.4) beats the target `L^{-2-2eta}` for any fixed `0<eta<J`.
8. For the **fully restored physical equality packet**, the project still has numerically unfrozen fixed logarithmic restoration budgets (G557/G591). Let `B_eq` denote a conservative total positive restoration exponent outside the explicit sieve/density factors in (617.2). Then the certified threshold is symbolic:
   \[
   \boxed{
   2J>B_{eq}
   }
   \tag{617.11}
   \]
   if the full proportional zero-shift Gram is legally centered. If only the literal diagonal is removed and the smallest surviving ratio face has size `d_0`, the corresponding condition is
   \[
   \boxed{
   J+d_0-1>B_{eq}.
   }
   \tag{617.12}
   \]
   For the generic `J>=3` prescribed-window case `d_0=1`, this becomes `J>B_eq`.

Because `B_eq` is not numerically frozen in the current promoted normalization, **G617 cannot certify a numerical smallest J after complete physical restoration**. It does certify the exact normalized hierarchy and the symbolic fully-restored thresholds.

Most importantly, `J` in (617.3)--(617.4) means a **proved one-count density exponent from prescribed deterministic windows**, not the unrestricted condition `Omega(r)=J`. G617 makes no claim that unrestricted fixed-`Omega` or arbitrary squarefree residuals have density `L^{-J}`.

**Goldbach remains OPEN.**

---

## 1. Hostile-certified starting point

Work at exact U1 equality on a fixed compact strict cell
\[
\frac9{16}<\beta<\frac7{12},
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\qquad
H=N^{\beta-1/2}.
\]
Put
\[
R=H^2=N^{2\beta-1},
\qquad
G=N^{3/2-2\beta}.
\]
Then
\[
\boxed{R=H^2},
\qquad
\boxed{RG=Q_0},
\qquad
\boxed{HRG=P}.
\tag{617.13}
\]

Route262 hostile-certifies that the nonzero bounded-shift incidence
\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad k\ne0,\quad n\asymp P\text{ prime},
\tag{617.14}
\]
satisfies, with
\[
g=(h_2r_1,h_1r_2),
\]
\[
\boxed{g\mid k},
\qquad
\boxed{p_1\ne p_2},
\tag{617.15}
\]
and after division by `g` the prime pair is a pair of admissible coprime linear forms. The source-legal dimension-two Selberg sieve gives the raw support factor `L^{-2}`.

G617 takes this as certified input. It does not reopen the Route262 sieve proof as a new theorem.

---

## 2. Abstract two-copy density-transfer lemma

Let a physical residual component `Rcal` carry coefficient `w(r)` equal to the inherited residual Möbius/`kappa` coefficient times bounded one-count/localizer factors. Assume the **absolute one-count mass** satisfies (617.1).

For fixed `n` and nonzero bounded `k`, Route262's prime-pair parameter bound has the form
\[
\ll
\frac{Gg}{R\max(|h_1|,|h_2|)}L^{-2+o(1)}
\]
for each residual/frequency tuple. Because `g|k`, it is `O_k(1)` on the physical bounded-shift packet. Summing the two residual copies by absolute mass and using
\[
\sum_{|h_1|,|h_2|\ll H}
\frac1{\max(|h_1|,|h_2|)}
\ll H
\tag{617.16}
\]
gives
\[
\begin{aligned}
\mathcal I_{n,k}^{\mathcal R,\ne0}
&\ll_k
L^{-2+o(1)}
\frac GR\,H\,
\big(RL^{-\delta+o(1)}\big)^2\\
&=GHR\,L^{-2-2\delta+o(1)}\\
&=P L^{-2-2\delta+o(1)}.
\end{aligned}
\]
This proves (617.2).

### Sign discipline

The lemma is deliberately **coefficient-blind after absolute one-count mass is inserted**. Any physical residual sign surviving Route262 is not invoked again.

- For squarefree `mu(r)` support, `|mu(r)|=1`.
- If the physical coefficient is `kappa=mu*mu`, then on a squarefree exact `J`-prime residual `|kappa(r)|=2^J=O_J(1)`.

Thus fixed `J` changes constants, not the logarithmic exponent. For a more general residual family one must prove (617.1) for the actual absolute coefficient; cardinality alone is not automatically enough.

**Classification:** `proved_lemma`.

---

## 3. Prescribed macroscopic prime windows really give delta=J

Consider a deterministic one-count residual component
\[
r=s\prod_{j=1}^J t_j,
\tag{617.17}
\]
where:

- `t_j` is prime in a prescribed dyadic/fixed-positive-power window `I_j` of scale `X_j`;
- `S\prod_jX_j\asymp R` for the core scale `S`;
- the core family has absolute one-count mass `\ll S L^{o(1)}`;
- representation multiplicity is `L^{o(1)}`.

Vaughan's primary Selberg-sieve notes directly give the classical one-dimensional upper-sieve prime count `#\{p\in I_j\}\ll X_j/\log X_j`. Since every `X_j=N^{\alpha_j+o(1)}` has fixed positive exponent,
\[
\log X_j\asymp L.
\]
Therefore
\[
W_{\mathcal R_J}
\ll
S\prod_{j=1}^J\frac{X_j}{L}\,L^{o(1)}
\ll
R L^{-J+o(1)}.
\tag{617.18}
\]
Applying Section 2 proves (617.4).

This is the robust meaning of the `J`-hierarchy: **J prescribed macroscopic prime windows = J actual one-count density logarithms = 2J energy logarithms.**

**Classification:** `literature` for the one-dimensional Selberg upper sieve + `proved_lemma` multiplication/counting.

---

## 4. Why unrestricted Omega(r)=J is not the same statement

Nothing in the identity
\[
\Omega(r)=J
\]
by itself labels `J` independent prescribed macroscopic windows. Prime factors may move over a continuum of dyadic scales, and summing those scale choices can recover logarithmic mass.

Accordingly G617 uses the symbol `delta` for the **proved one-count density exponent** in (617.1). The transfer theorem is
\[
\boxed{\delta\mapsto 2+2\delta}
\]
on nonzero equality shifts, regardless of how that density was obtained.

G617 does **not** assert:

- unrestricted `Omega(r)=J` has `delta=J`;
- arbitrary squarefree residuals have any positive fixed `delta`;
- an unlabelled `J`-almost-prime decomposition may be charged as `J` independent prime densities without a separate one-count theorem.

This guardrail is essential to avoid converting factor anatomy into nonexistent density.

---

## 5. Exact zero-shift ratio graph

Route253 hostile-certifies that `k=0` is exactly (617.5). Define the residual family's `H`-ratio graph
\[
\mathscr D_H(\mathcal R)
:=
\{(a,b):(a,b)=1,\ a,b\ll H,\ \exists s\text{ with }as,bs\in\mathcal R\}.
\tag{617.19}
\]

Then the proportional zero-shift Gram is exactly the union of the ratio faces indexed by `\mathscr D_H(\mathcal R)` (with the inherited smooth/sign restrictions retained). In particular:

- literal diagonal corresponds to `(a,b)=(1,1)`;
- the entire zero shift is literal diagonal iff the family is **H-ratio-rigid**, meaning no other pair occurs.

A one-count density bound such as (617.1) does not control `\mathscr D_H`. Thus the abstract density-transfer lemma is a theorem for the **nonzero centered shifts**, not a theorem that automatically deletes the proportional Gram.

**Classification:** `proved reformulation` of the hostile-certified Route253 zero-shift geometry.

---

## 6. Prime residual: independent confirmation of G597/Route265's raw geometry

Take
\[
\mathcal R_1=\{r\asymp R:r\text{ prime}\}.
\]
Since
\[
R=H^2\gg H,
\]
if `r_1=as` and `r_2=bs` are both prime with `a,b\le H`, then either `s=1` or `a=b=1`.

- If `s=1`, then `r_i=a,b\le H`, contradicting `r_i\asymp H^2`.
- Hence `s>1`; primality forces `a=b=1` and `r_1=r_2=s`.

Therefore
\[
\boxed{\mathscr D_H(\mathcal R_1)=\{(1,1)\}.}
\tag{617.20}
\]
The full proportional zero shift is literal diagonal.

The primary one-dimensional sieve gives `delta=1`, so Section 2 yields
\[
\boxed{
\mathcal I_{n,k}^{r\text{-prime},\ne0}
\ll P L^{-4+o(1)}.
}
\tag{617.21}
\]
This independently confirms the **raw support and zero-shift geometry** behind G597/Route265.

What G617 does **not** inherit from that candidate is a numerically certified completely restored physical deletion, because the equality restoration exponent is still not numerically frozen; see Section 9.

**Classification:** `proved component geometry + literature one-count input`; global deletion remains normalization-dependent.

---

## 7. Exact J-window zero-shift subset hierarchy

Now take the clean exact model
\[
r=\prod_{j=1}^Jt_j,
\qquad t_j\in I_j\text{ prime},
\tag{617.22}
\]
with labeled pairwise-disjoint prescribed windows, or more generally bounded representation multiplicity. Put `|I_j|\asymp X_j` and `\prod_jX_j\asymp R`.

For a zero-shift pair, define
\[
D:=\{j:t_{1,j}\ne t_{2,j}\}.
\]
The common prime factors are exactly the windows outside `D`, so after cancelling the common cofactor `s`, (617.5) gives
\[
\boxed{
 a=\prod_{j\in D}t_{1,j},
 \qquad
 b=\prod_{j\in D}t_{2,j}.
}
\tag{617.23}
\]
Thus a nonempty `D`-face can occur only if
\[
\boxed{X_D:=\prod_{j\in D}X_j\ll H.}
\tag{617.24}
\]

### Log count of one D-face

For a fixed admissible `D` of size `d=|D|`:

- the common giant prime contributes `G/L`;
- each of the `J-d` common residual windows is counted once, giving `L^{-(J-d)}`;
- each of the `d` differing residual windows is counted twice, giving `L^{-2d}`;
- the common frequency factor in (617.5) has length `\ll H/X_D`.

At the power level the residual choices contribute `R X_D`, so the factor `H/X_D` cancels the extra `X_D`. Using `GHR=P`,
\[
\boxed{
\mathcal I_{n,0,D}
\ll
P L^{-1-(J-d)-2d+o(1)}
=
P L^{-1-J-d+o(1)}.
}
\tag{617.25}
\]
This proves (617.9).

Let
\[
d_0:=\min\{|D|:D\ne\varnothing,\ X_D\ll H\},
\tag{617.26}
\]
with `d_0=+infinity` if no nonempty face is admissible. After removing only the literal diagonal,
\[
\boxed{
\mathcal I_{n,0}^{off}
\ll
P L^{-1-J-d_0+o(1)}
}
\tag{617.27}
\]
up to finitely many window subsets.

### Consequences

- `J=1`: `X_1=R=H^2`, so `d_0=+infinity`; this is the prime-residual ratio rigidity.
- `J>=3`: write `X_j=N^{\alpha_j+o(1)}`. Since `\sum\alpha_j=2\log_NH`, at least one `\alpha_j<\log_NH` by a fixed positive margin. Hence `d_0=1` robustly and (617.10) follows.
- `J=2`: `\min(\alpha_1,\alpha_2)\le\log_NH`. If one window is strictly below `H` by a fixed power, `d_0=1`. If both windows are balanced at scale `H`, the one-window face sits on the material boundary; its presence depends on the precise dyadic/localizer support and cannot be discarded from exponent data alone.

This is the main G617 repair to the naive extension of the prime-residual candidate: **adding prescribed prime factors improves nonzero density, but it can create new proportional zero-shift swap faces.**

**Classification:** `proved_lemma`.

---

## 8. Normalized-interface deletion hierarchy

Route253's already-normalized centered target is
\[
\boxed{
\mathcal E_h^{cent}
\ll Q_0P L^{-2-2\eta}
}
\tag{617.28}
\]
for some fixed `eta>0`, after the entire proportional zero-shift Gram is legally separated and after the fixed source/restoration logarithms have been charged in the definition of the interface.

For the exact prescribed-J family, the nonzero support (617.4) is
\[
P L^{-2-2J+o(1)}.
\]
Therefore for every fixed integer
\[
\boxed{J\ge1}
\]
one may choose any fixed `0<eta<J` and the residual component is strictly subcritical **at this normalized centered-energy interface**.

This statement is stronger than merely saying the prime residual is favorable, but it is also more carefully scoped: it assumes the Route253 proportional projector has been implemented, not merely the literal diagonal removed.

If only the literal diagonal is removed, then the zero-shift hierarchy of Section 7 must be included. For `d_0<infinity`, the effective raw logarithmic exponent is
\[
1+J+d_0,
\]
not `2+2J`. In particular generic `J>=3` is limited by `J+2`.

---

## 9. Complete equality restoration: exact symbolic J thresholds

G591 proves that Route262's `L^{-2}` is a genuine local ledger gain but not, by itself, a naked fully restored `P/L^2` theorem. G557 independently shows that the project's smooth/tensor/frequency/dyadic/gcd normalization is only recorded with finite but numerically unfrozen powers of `L`.

Define `B_eq` to be a conservative total **positive** logarithmic restoration exponent from the normalized raw equality support to the complete physical equality energy, excluding the explicit Route262 `L^{-2}` and the residual-density factors displayed above. The current record certifies that such a fixed finite budget exists in the fixed-polylog/direct-Abel normalization, but it does not certify a numerical value.

### Full proportional Gram centered

Then the prescribed-J nonzero energy has the symbolic restored bound
\[
\mathcal E_{J}^{cent}
\ll
Q_0P L^{-2-2J+B_{eq}+o(1)}.
\tag{617.29}
\]
To obtain (617.28) for some fixed `eta>0`, it is necessary and sufficient at this ledger level to have a strict margin
\[
\boxed{2J>B_{eq}.}
\tag{617.30}
\]
If a future normalization freezes a numerical `B_eq`, the smallest integer guaranteed by this route is
\[
\boxed{\lfloor B_{eq}/2\rfloor+1}
\]
(with the evident strict-inequality interpretation when `B_eq` is not an integer).

### Literal diagonal only

If a nontrivial zero-shift face of minimal size `d_0` survives, (617.27) restores to
\[
Q_0P L^{-1-J-d_0+B_{eq}+o(1)}.
\]
To beat the target exponent `2` by a fixed amount one needs
\[
\boxed{J+d_0-1>B_{eq}.}
\tag{617.31}
\]
For generic `J>=3`, `d_0=1`, so this becomes
\[
\boxed{J>B_{eq}.}
\tag{617.32}
\]
Thus centering the **entire** proportional Gram, rather than only the literal diagonal, effectively doubles the usable residual-density exponent in the generic multiwindow hierarchy.

### No numerical smallest J is currently certified

Because `B_eq` has no certified numerical upper bound, G617 cannot state a numerical smallest `J` for the completely restored physical packet. The honest result is the symbolic threshold (617.30), together with (617.31) if the proportional projector is incomplete.

**Classification:** `proved log ledger conditional only on the numerically unfrozen but project-certified fixed restoration exponent B_eq`; numerical minimum `J` remains `open normalization/provenance`.

---

## 10. General one-count families beyond prescribed prime windows

The hierarchy is not restricted to prime products. If any deterministic physical residual family satisfies the weighted one-count theorem
\[
W_{\mathcal R}\ll R L^{-\delta+o(1)},
\]
then (617.2) applies verbatim to nonzero shifts.

What must be supplied separately is its zero-shift ratio profile. A useful complete theorem interface is therefore the pair of data
\[
\boxed{
(\delta,\ \mathscr D_H(\mathcal R)).
}
\tag{617.33}
\]
The first determines the two-copy nonzero density gain; the second determines whether proportional zero-shift faces survive and at what density.

This is more robust than classifying residuals only by factor count.

---

## 11. Source ledger

Positive external source inspected directly:

**Robert C. Vaughan**, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

Task-independent cached primary PDF:
`outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`

SHA-256:
`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Direct checks:

- Theorem 1 (Selberg) is printed in the extracted source around the section beginning “Theorem 1 (Selberg)”.
- The notes derive the ordinary prime upper-sieve `x/log x` scale and the dimension-two/twin-prime upper-sieve framework.

G617 uses only the one-dimensional prime-window count positively; the dimension-two nonzero-shift theorem is inherited from hostile-certified Route262.

Project inputs:

- Route262: hostile-certified base;
- Route253: hostile-certified proportional zero-shift geometry and centered target;
- G590/G591: hostile source/interface support for Route262 and its restoration caveat;
- G557: numerical-log-freeze failure / fixed but unfrozen restoration budgets;
- G597 and Route265: **candidate comparison only**, not certification inputs.

No withdrawn/corrected positive theorem is used.

---

## 12. Diagnostic check

`outputs/G617/CHECKER.py` checks only algebraic/log-bookkeeping guardrails:

- equality exponent identities;
- nonzero exponent `2+2J`;
- generic multiwindow zero-shift exponent `J+2` when a one-window face exists;
- prime-residual `J=1` ratio rigidity;
- an explicit two-prime-residual proportional off-diagonal toy example.

Output:

```text
CHECK=PASS
nonzero log exponent: 2+2J
zero offdiag prescribed-J exponent (generic J>=2): J+2
prime residual J=1: proportional zero shift is ratio-rigid/diagonal
```

Finite checks are diagnostic only.

---

## 13. Classification

| Claim | G617 status |
|---|---|
| Route262 nonzero geometry / `L^-2` two-prime sieve | hostile-certified project input |
| abstract `delta -> 2+2delta` nonzero density transfer | **proved_lemma** |
| prescribed J macroscopic prime windows give `delta=J` | **literature + proved counting** |
| unrestricted `Omega(r)=J` gives `delta=J` | **NOT CLAIMED / invalid inference** |
| exact zero-shift ratio graph formulation | **proved_lemma from Route253** |
| prime residual zero shift is literal diagonal | **proved_lemma; independently confirms G597 raw geometry** |
| prescribed-J exact D-face formula `P L^(-1-J-|D|)` | **proved_lemma** |
| generic `J>=3` has a one-window zero-shift face | **proved exponent geometry** |
| normalized centered interface: every `J>=1` prescribed-window component subcritical | **proved component theorem at normalized interface** |
| fully restored threshold with full proportional centering | **`2J>B_eq`** |
| fully restored threshold with surviving minimal ratio face `d0` | **`J+d0-1>B_eq`** |
| numerical smallest fully restored J | **OPEN: normalization exponent unfrozen** |
| arbitrary squarefree residual equality core | **OPEN** |
| whole U1 equality nucleus | **OPEN** |
| Goldbach | **OPEN** |

## Parent-facing conclusion

The correct residual hierarchy is **density plus ratio geometry**, not factor count alone.

Prescribed macroscopic prime windows do give a genuine two-copy gain on the nonzero equality shifts:
\[
L^{-J}\quad\leadsto\quad L^{-2-2J}.
\]
The prime-residual case is special because its proportional zero shift is ratio-rigid. With two or more prescribed windows, new proportional swap faces can survive; for generic `J>=3` they appear already by changing one sub-`H` window and have scale `P L^{-J-2}` unless the full Route253 proportional Gram is centered.

After proper full proportional centering, every `J>=1` component is strictly subcritical at the normalized equality interface. The completely restored physical threshold is symbolically `2J>B_eq`, but no numerical minimum J can be certified until the equality restoration log budget is frozen.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
