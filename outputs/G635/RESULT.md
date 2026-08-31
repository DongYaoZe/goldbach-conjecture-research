# G635 RESULT — hostile audit of the U1 equality B_eq=6 and J=4/7 thresholds

Date: 2026-08-31
Durable child: `goldbach-g635-260831`
Logical session: `s_0d9d4ca774be6e7ba5f61cc7`

## Verdict

\[
\boxed{\textbf{REPAIR — THE NUMERICAL 6, 4, 7 SURVIVE UNCHANGED}}
\]

G635 hostile-audited G627/Route292 line by line against the hostile-certified equality routes, the transported Route275 normalization ancestry, and the primary sources used in the ledger.

The central numerical conclusion survives:

\[
\boxed{B_{\rm lin,eq}\le3,
\qquad B_{eq}\le6.}
\]

For the maintained proof architecture it is safe to continue using

\[
\boxed{B_{eq}=6}
\]

as the chosen conservative full-restoration budget outside the explicit Route291 sieve/residual-density factors.

Consequently, for deterministic residuals consisting of `J` primes in fixed prescribed positive-power windows:

1. if the **entire proportional zero-shift Gram** is legally centered/compensated with zero additional fixed-log cost, then
   \[
   \boxed{J_{\min}=4};
   \]
2. if only the **literal diagonal** is legally compensated with zero additional fixed-log cost, then for the generic `J>=3` hierarchy
   \[
   \boxed{J_{\min}=7}.
   \]

The boundary cases remain exactly critical:

\[
J=3\quad\text{(full proportional centering)}
\Longrightarrow N L^{-1+o(1)},
\]

and

\[
J=6\quad\text{(literal diagonal only)}
\Longrightarrow N L^{-1+o(1)}.
\]

Neither boundary is sufficient for `o(N/L)`.

The required repair is one of scope and wording, not arithmetic:

- the Route125 `+1` should be stated as a **safe worst-case `O(L)` linear restoration charge** in this concrete implementation, not as a proved architecture-independent lower bound or as a coefficient that is uniformly comparable to `L` on every central cell;
- `bounded-shift cost = 0` is certified for the actual compact equality packet with `k=O(1)` (or under an explicit weighted Poisson restoration), not for an arbitrary positive union over polylogarithmically many shifts.

With those repairs, Route292's numerical candidate can be promoted as a hostile-certified **upper restoration ledger plus conditional J thresholds**. The missing physical proportional projector remains open, so no whole equality closure follows.

Goldbach remains **OPEN**.

---

## 1. Equality geometry and density hierarchy

At exact U1 equality,

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\qquad L=\log N.
\]

Hostile-certified Route253 gives the complete character-energy incidence

\[
h_2r_1p_1-h_1r_2p_2=kn.
\]

For `k=0`, the full geometric zero shift is

\[
p_1=p_2,
\qquad h_1=\sigma ad,\quad h_2=\sigma bd,
\qquad r_1=as,\quad r_2=bs,
\qquad(a,b)=1.
\]

It is generally larger than the literal diagonal. On squarefree residual support the common cofactor `s` contributes `mu(s)^2`; that sign is gone. Therefore the full proportional Gram must be separated or compensated by an actual physical identity before one may use a centered theorem.

For fixed nonzero bounded `k`, hostile-certified Route262 gives

\[
g=(h_2r_1,h_1r_2)\mid k,
\qquad p_1\ne p_2,
\]

and reduces the two giant primes to an admissible coprime two-linear-form problem. The coefficient-blind local support has the genuine dimension-two factor

\[
L^{-2+o(1)}.
\]

Hostile-certified Route291 then gives the residual-density hierarchy. If a deterministic residual family has absolute one-count mass

\[
W_{\mathcal R}\ll R L^{-\delta+o(1)},
\]

then the two energy copies give

\[
\boxed{
\mathcal I_{n,k}^{\mathcal R,\ne0}
\ll P L^{-2-2\delta+o(1)}.
}
\]

For exactly `J` primes in fixed prescribed positive-power windows,

\[
\delta=J,
\]
so

\[
\boxed{
\mathcal I_{n,k}^{J,\ne0}
\ll P L^{-2-2J+o(1)}.
}
\tag{1.1}
\]

This is not a theorem for unrestricted `Omega(r)=J`.

For zero shift, if `D` is the set of prescribed windows changed between the two residual copies, Route291 gives

\[
\boxed{
\mathcal I_{n,0,D}
\ll P L^{-1-J-|D|+o(1)}
}
\tag{1.2}
\]

when the changed-window product lies below `H`. For every generic prescribed `J>=3`, at least one prescribed window is strictly below `H`, so the smallest surviving off-diagonal proportional face has

\[
\boxed{d_0=1}.
\tag{1.3}
\]

These raw density factors are kept outside `B_eq`. They must not be counted again as restoration credits.

---

## 2. Why Route275's 9/2 is not an equality B_eq

Route275's hostile-certified **linear transition** ledger is

\[
\frac12+1+1+2+1-1=\frac92.
\tag{2.1}
\]

Its six entries are:

| item | transition exponent | equality audit |
|---|---:|---|
| Fouvry--Shparlinski completion logarithm after Irving root | `+1/2` | **exclude** |
| unrestricted residual `tau(r)` first moment | `+1` | **exclude** |
| grouped-Vaughan coefficient norm | `+1` | **exclude** |
| two global arithmetic dyad families `a,m` | `+2` | **transport** |
| Route125 logarithmic coefficient | `+1` | **transport as safe upper charge** |
| giant-prime pair density after root | `-1` | **exclude** |

Thus neither

\[
B_{eq}=9/2
\]

nor

\[
B_{eq}=9
\]

is a legal equality normalization. The first is at the wrong level; the second doubles terms that do not belong to the equality architecture and also doubles a negative density credit.

G627's term-by-term transport is substantively correct.

---

## 3. Direct primary-source audit

### 3.1 Vaughan Selberg sieve — positive equality source

Read directly:

**Robert C. Vaughan, Math 571 Chapter 4: The Selberg Sieve, 13 January 2025**.

Cached extracted source:

`outputs/G597/sources/vaughan_selberg_sieve.txt`

SHA-256:

`b418ecb3c0908e2cd0f69e096177b7dab2af75403fcf0a03fe9cd72bdfae87cd`.

The underlying PDF has SHA-256

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Direct inspection confirms:

- **Theorem 1 (Selberg)**, the general nonnegative upper-bound sieve for `A_d=f(d)X+R_d`;
- the ordinary prime/AP upper-sieve scale, whose `q=1` form is `X/log X`;
- the twin-prime/dimension-two calculation, with one local root at the exceptional determinant/parity primes and two roots generically, producing a `(log X)^2` denominator.

Route262/G590/G591 independently prove the local root count for the actual arbitrary-slope two-linear forms before this theorem is used. Thus no unit-slope example is silently promoted to a theorem for the physical forms.

This source validates the equality one-prime-window density and the two-prime `L^{-2}` raw support mechanism.

### 3.2 de la Bretèche--Dress--Tenenbaum — transition source only

Read directly:

`outputs/G598/sources/Sxz.tex`

SHA-256:

`f64c5c1fc21ec9281dc7cdd38ab41e5b3cd40fb2bc33e2a119b311c77f0d4e3a`.

It defines

\[
M(n,z)=\sum_{d|n,d\le z}\mu(d),
\qquad
S(x,z)=\sum_{n\le x}M(n,z)^2,
\]

and explicitly states

\[
S(x,z)\ll x\qquad(x,z\ge1).
\]

This is a valid source for Route275's grouped-Vaughan improvement. Equality does not need this coefficient norm because the hard modulus is reassembled to the von Mangoldt family. Therefore its `+1` is correctly absent from `B_eq`.

### 3.3 Irving / Fouvry--Shparlinski — transition source only

Read Irving's primary TeX directly:

`outputs/G584/sources/irving_1301.6372.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Read the Fouvry--Shparlinski primary extracted source directly:

`outputs/G588/sources/fouvry_shparlinski_2011.txt`

SHA-256:

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Fouvry--Shparlinski Lemma 2.1 literally contains the short-Kloosterman completion term

\[
\tau(q)\tau((a,q))\log(2q)q^{1/2}.
\]

Thus the completion logarithm used by Route275 is real. Irving's route invokes that short-Kloosterman input inside the transition averaged-modulus argument.

The equality Route253/262 argument instead uses exact incidence plus Selberg support. Hence the Fouvry--Shparlinski/Irving `+1/2` is a genuine **transition-only** cost and must not be imported into equality.

No withdrawn or corrected source is used positively.

---

## 4. Hard-prime n costs no fixed logarithm

The equality hard-modulus coordinate does not require the transition grouped-Vaughan norm.

The exact asymmetric Vaughan identity on the hard `n~P` box can be written so that the complementary Type-I piece is fixed-power negligible and the difficult contribution is a genuine von Mangoldt family. Therefore the theorem-facing hard family may be reassembled to `Lambda(n)`.

From the same primary upper-sieve source,

\[
\#\{p\asymp P\}\ll P/L.
\]

Since `log p\asymp L` on the fixed positive-power window,

\[
\sum_{p\asymp P}\log p\ll P.
\]

Proper prime powers contribute at most `O(P^{1/2}L)` and are fixed-power smaller. Therefore

\[
\boxed{B_{n,eq}=0.}
\tag{4.1}
\]

relative to the natural `P` power scale.

This is a zero-cost normalization statement, not a negative logarithmic saving. No prime-density credit is used twice.

---

## 5. Exactly two global arithmetic dyad families in the chosen implementation

G598/G603 provide a legal concrete central-share organization based on

\[
ab+mf=N.
\]

Only

\[
a\asymp A,
\qquad m\asymp M
\]

are globally dyadized. Each has `O(L)` factor-two indices, so restoring the complete family by positive summation costs at most

\[
\boxed{L^2}
\]

linearly.

The quotient variables `b,f` are handled by two-dimensional Abel/Stieltjes summation. After the one Route125 logarithmic factor is extracted, the normalized total variation is `O(1)`. G603's hostile repair correctly uses arbitrary-interval theorem uniformity after rectangle truncation, so no hidden `b` or `f` dyadic family returns.

Hence

\[
\boxed{B_{dyad,linear}=2.}
\tag{5.1}
\]

The word “exactly” refers to the number of global dyadic **index families in this implementation**. The `L^2` is a safe positive restoration cost; it is not a theorem that a future multiscale method could not sum these cells more efficiently.

The prescribed residual windows are fixed before the theorem is applied and therefore are not additional moving dyadic restoration families.

---

## 6. Route125 logarithmic coefficient: safe +1 linear charge

The exact Route125 lift contains

\[
\frac{\log b\log f}{\log(mf)}.
\tag{6.1}
\]

After the certified endpoint deletion, the maintained central cells have

\[
mf>N/L^8,
\]

so

\[
\log(mf)=L+O(\log L)\asymp L.
\]

Since each numerator logarithm is at most `L`,

\[
\left|
\frac{\log b\log f}{\log(mf)}
\right|
\ll L.
\tag{6.2}
\]

Thus the concrete global proof may safely pay

\[
\boxed{B_{lift,linear}=1.}
\tag{6.3}
\]

This is the first wording repair to G627:

> `+1` is a certified **upper restoration budget**. It should not be stated as a uniform lower bound or as proof that every individual central cell necessarily loses one full logarithm.

For example, one of `log b`, `log f` may be smaller on a particular cell. Nothing in G635 needs a lower bound. The conservative upper charge is what is used to prove sufficiency.

Route276's fixed-cell prime-residual boundary is fully consistent with choosing this `+1` upper budget: with no arithmetic dyad restoration, the resulting chosen energy budget is `2`, and `J=1` sits at the `N/L` boundary.

---

## 7. Smooth, Abel, material-frequency, gcd and shift restoration

### Smooth / Abel

The explicit `C^12` implementation in G583 has fixed derivative norms, and the normalized two-variable Abel/Stieltjes transfer has `O(1)` total variation once (6.2) has been extracted. Hence no fixed logarithmic exponent is required.

### Material frequency

The Poisson coefficients can be taken with rapid decay

\[
|c_h|\ll(1+|h|/H)^{-12}.
\]

The weighted moment satisfies

\[
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\]

with a tail beyond `HL^4` far smaller than the fixed logarithmic budgets under discussion. Therefore the material family is restored by its weight, not by counting `HL^4` frequencies.

### Gcd / numerator layers

The Route125 outer gcd restoration carries convergent weights such as

\[
g^{-9/5},\qquad g^{-15/8},
\]

and the inherited numerator descents carry other absolutely summable reciprocal powers. On equality nonzero shifts Route262 also gives `g|k`.

Thus the binding gcd families have fixed-log exponent zero.

### Shift family

On the actual compact Route253 equality packet,

\[
|k|=O(1).
\]

Hence the physical bounded-shift union costs only an absolute constant.

This is the second scope repair:

> `B_k=0` is certified for the actual bounded-shift packet, or for a genuinely weighted Poisson restoration. It is **not** a theorem that one may replace the packet by `L^C` arbitrary shifts and then sum them positively at zero cost.

G591 explicitly shows that one fixed polylogarithmic `k` has only iterated-log gcd overhead, but a positive union over many such `k` costs its cardinality unless additional weighted summation/cancellation is supplied.

At exact equality the transition parameter is simply `Z=1`, so there is no separate transition-`Z` family.

Therefore, for the concrete packet used by G627,

\[
\boxed{
B_{smooth}=B_{Abel}=B_{freq}=B_{gcd}=B_k=0
}
\tag{7.1}
\]

at fixed-log level. Singular factors of size `loglog N` are retained as `L^{o(1)}`; they cannot promote a boundary case, but they do not consume the fixed full-log margin of `J=4` or `J=7`.

---

## 8. No transition-only term or negative density credit is imported

The equality raw energy already contains the two giant-prime conditions as

\[
L^{-2}.
\]

After square root this is one linear prime-density logarithm. Route275's `-1` is the same giant-prime density viewed inside a different Irving/Kloosterman architecture. Importing it again would double count the prime density. G627 correctly excludes it.

For prescribed `J`, Route291 already records the physical residual one-count density

\[
L^{-J}
\]

on each residual copy. On an exact squarefree J-prime product,

\[
\tau(r)=2^J=O_J(1).
\]

Therefore Route275's unrestricted residual first-moment `+1` must also be excluded; adding it would replace the actual prescribed support by a weaker unrelated unrestricted estimate.

Finally, the equality hard-prime reassembly of Section 4 means the transition grouped-Vaughan `+1` is not needed.

Thus the equality budget imports neither a transition-only positive source term nor a transition density credit.

---

## 9. No equality restoration family is omitted

For the concrete full central packet, the complete ledger is:

| family | fixed-log handling |
|---|---|
| global `a` scale | one `O(L)` dyad family |
| global `m` scale | one `O(L)` dyad family |
| `b,f` shares | two-dimensional Abel, `L^0` after lift extraction |
| hard `n` | genuine von-Mangoldt reassembly, `L^0` |
| material `h` | weighted Poisson moment, `L^0` |
| equality shift `k` | actual bounded family, `L^0` |
| outer/numerator gcds | absolutely summable / bounded divisors, `L^0` |
| prescribed residual prime windows | fixed component; explicit density already in Route291 |
| transition `Z` | equality has `Z=1` |
| Route125 logarithmic coefficient | safe `L^{+1}` linear charge |
| proportional zero shift | separate projector/compensation interface; not hidden in `B_eq` |

No additional equality family requiring a positive fixed logarithmic restoration was found.

---

## 10. Energy square root and B_eq=6

The physical equality estimate has the form

\[
|\mathcal U|
\ll
\frac{Q_0}{\sqrt H}\,
\mathcal E^{1/2}
\times(\text{linear restoration}).
\tag{10.1}
\]

The exact power identity is

\[
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N.
\tag{10.2}
\]

Sections 5--7 give the safe linear restoration budget

\[
L^{2+1}=L^3.
\]

Thus

\[
\boxed{B_{\rm lin,eq}\le3.}
\tag{10.3}
\]

If all positive restoration is encoded inside the energy before taking the square root, a linear factor `L^3` becomes an energy factor `L^6`. Therefore

\[
\boxed{B_{eq}\le6.}
\tag{10.4}
\]

This is the exact sense in which the energy square-root conversion “doubles” the positive linear exponent.

The strongest safe promotion language is:

> **For the concrete maintained full central equality implementation, `B_eq=6` is a legal conservative numerical upper budget outside the explicit equality density/sieve factors.**

G635 does not prove that `6` is optimal, minimal, or an unavoidable lower bound for every alternative proof architecture.

---

## 11. Conditional full-proportional threshold, including projector overhead

Suppose the entire proportional zero-shift Gram is legally projected/compensated. Let

\[
E_{prop}\ge0
\]

denote any additional **energy-level fixed-log exponent** incurred by that operation beyond (10.4).

The nonzero raw energy (1.1) becomes

\[
\mathcal E_J^{full}
\ll
Q_0P L^{-2-2J+6+E_{prop}+o(1)}
=
Q_0P L^{4-2J+E_{prop}+o(1)}.
\]

After (10.1)--(10.2),

\[
\boxed{
|\mathcal U_J|
\ll
N L^{2-J+E_{prop}/2+o(1)}.
}
\tag{11.1}
\]

Therefore the exact strict condition for `o(N/L)` is

\[
\boxed{J>3+\frac{E_{prop}}2.}
\tag{11.2}
\]

Under G627/Route292's named **zero-extra-log projector assumption**,

\[
E_{prop}=0,
\]
so

\[
J=3\Rightarrow N L^{-1+o(1)}
\]

is only the boundary, while

\[
J=4\Rightarrow N L^{-2+o(1)}=o(N/L).
\]

Hence

\[
\boxed{J_{\min}^{full\ proportional}=4}
\tag{11.3}
\]

is hostile-certified as a **conditional numerical restoration theorem**, not as a construction of the missing projector.

A stronger parametric statement is visible from (11.2): `J=4` would still survive any independently proved projector overhead satisfying

\[
E_{prop}<2.
\]

No such nonzero-cost physical projector theorem is supplied here.

---

## 12. Conditional literal-diagonal threshold, including compensation overhead

Now suppose only the literal diagonal is legally compensated. For generic prescribed `J>=3`, Route291 has `d_0=1`, so the largest remaining proportional zero-shift face has raw energy

\[
Q_0P L^{-J-2+o(1)}.
\]

Let

\[
E_{diag}\ge0
\]

denote any additional energy-level fixed-log exponent of the physical diagonal compensation. After the standard `L^6` restoration,

\[
\mathcal E_{J,0}^{off}
\ll
Q_0P L^{4-J+E_{diag}+o(1)}.
\]

Hence

\[
\boxed{
|\mathcal U_{J,0}^{off}|
\ll
N L^{(4-J+E_{diag})/2+o(1)}.
}
\tag{12.1}
\]

The exact strict condition is

\[
\boxed{J>6+E_{diag}.}
\tag{12.2}
\]

Under zero extra fixed-log cost,

\[
E_{diag}=0,
\]
so

\[
J=6\Rightarrow N L^{-1+o(1)}
\]

is the boundary and

\[
J=7\Rightarrow N L^{-3/2+o(1)}=o(N/L).
\]

Thus

\[
\boxed{J_{\min}^{literal\ diagonal}=7.}
\tag{12.3}
\]

This threshold is especially sensitive to compensation cost: `J=7` remains sufficient only if

\[
E_{diag}<1.
\]

Accordingly the phrase “zero-extra-log diagonal compensation” is not cosmetic and should remain attached to the promoted statement.

---

## 13. Fixed-cell consistency check

On one already-fixed arithmetic `(A,M)` cell, the two global dyad counts are absent. The chosen linear restoration budget is therefore only the Route125 upper charge

\[
B_{lin,cell}=1,
\]

so

\[
\boxed{B_{eq,cell}=2.}
\]

With full proportional centering and no extra projector log, prescribed `J=1` has raw energy exponent `-4`; adding `2` gives `-2`, whose square root is exactly the physical `N/L` boundary. Thus `J=2` is the smallest strict fixed-cell full-centered threshold.

This reproduces the hostile-repaired Route276 prime-residual boundary and is an independent consistency check on the level conversion.

---

## 14. Final hostile classification

| claim | G635 verdict |
|---|---|
| Route275 `9/2` is equality `B_eq` | **FAIL** |
| `2*(9/2)=9` is equality `B_eq` | **FAIL** |
| F-S/Irving `+1/2` imported to equality | **NO; correctly excluded** |
| unrestricted residual `tau(r)` `+1` imported | **NO; correctly excluded** |
| grouped-Vaughan `+1` imported | **NO; equality hard-prime reassembly is cheaper** |
| transition giant-prime `-1` credited again | **NO; correctly excluded** |
| hard-prime `n` fixed-log cost | **`0`, PASS** |
| global arithmetic dyadic index families | **exactly two in chosen implementation; safe `+2` linear charge** |
| Route125 coefficient | **safe `+1` linear upper charge; wording repair against universal lower-loss language** |
| smooth/Abel/material fixed-log cost | **`0`, PASS in concrete weighted implementation** |
| gcd fixed-log cost | **`0`, PASS** |
| bounded shift fixed-log cost | **`0`, PASS on actual `k=O(1)` packet; scope repair for polylog positive unions** |
| linear restoration upper exponent | **`3`, PASS** |
| energy restoration upper exponent | **`B_eq=6`, PASS as conservative budget** |
| complete proportional centering threshold | **`J=4`, conditional on legal centering with zero extra fixed-log cost** |
| literal-diagonal-only threshold | **`J=7`, conditional on legal compensation with zero extra fixed-log cost** |
| full proportional physical projector exists with zero cost | **OPEN** |
| whole U1 equality nucleus | **OPEN** |
| Goldbach | **OPEN** |

## Strongest safe parent statement

The hostile-safe numerical synthesis is:

\[
\boxed{
B_{eq}=6
}
\]

may be used as a **conservative complete-central equality energy restoration budget** for the concrete Route275/G603-style two-dyad + Abel + weighted-Poisson implementation, with all explicit equality sieve/residual densities excluded from that budget.

Under an exact legal proportional projector with no extra fixed-log cost,

\[
\boxed{J\ge4}
\]

gives a strict `o(N/L)` component bound, while `J=3` is boundary.

If only the literal diagonal is removed with no extra fixed-log cost, generic prescribed-window components require

\[
\boxed{J\ge7},
\]

while `J=6` is boundary.

More generally, if the full proportional projector costs `L^{E_prop}` at energy level, require

\[
\boxed{J>3+E_{prop}/2};
\]

if the literal-diagonal compensation costs `L^{E_diag}`, require

\[
\boxed{J>6+E_{diag}}.
\]

The numerical audit does not construct either compensation mechanism and does not close U1 equality.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
