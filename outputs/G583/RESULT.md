# G583 RESULT — explicit numerical Route125/216 U1 transition log normalization

Date: 2026-08-31  
Durable child: `goldbach-g583-260831`

## Verdict

**POSITIVE NUMERICAL FREEZE for one concrete legal implementation.**

G583 rebuilds the logarithmic localization/restoration layer that G557 intentionally left symbolic.  On the residual-free later-U1 transition packet of Route216, with the Route125 central lift retained exactly and with fixed adversarial target `N`, one may choose a concrete `C^12` dyadic/Poisson implementation for which the binding critical branch satisfies

\[
\boxed{\mathcal T_{\rm trans}(Z)\ll N Z^{-1/4}L^8+N^{1-c_\beta}}
\tag{G583.1}
\]

uniformly on each transition `Z`-dyad, where `L=log N`, `c_beta>0` on every fixed compact beta strip inside

\[
\frac9{16}<\beta<\frac7{12}.
\]

The `Z`-dyads sum geometrically because of `Z^{-1/4}`, so they add no logarithmic exponent.  Consequently the previously symbolic transition constant can be frozen at

\[
\boxed{C_{0,\mathrm{explicit}}=8.}
\tag{G583.2}
\]

For a residual family in which the physical transition cofactor is a product of exactly `J` prescribed macroscopic primes, the same implementation can be reoptimized before taking the unrestricted residual first moment.  The critical branch is then

\[
\boxed{\mathcal T_J(Z)\ll_J N Z^{-1/4}L^{7-J}+N^{1-c_\beta}.}
\tag{G583.3}
\]

Hence

\[
J=9\quad\Longrightarrow\quad
\mathcal T_9\ll N L^{-2}+N^{1-c_\beta}=o(N/L),
\tag{G583.4}
\]

whereas the resulting `J=8` upper bound is only `O(N/L)` and does **not** by itself imply `o(N/L)`.  Thus the smallest integer guaranteed by the rebuilt bound is

\[
\boxed{J_{\min}=9.}
\tag{G583.5}
\]

If a parent uses only the older black-box rule `J>C_0+1` without importing the prescribed-`J` source reoptimization, (G583.2) gives the conservative legacy threshold `J>=10`.  Equation (G583.3) is stronger and is part of the G583 result.

Goldbach remains open.

---

## 1. Concrete implementation fixed by G583

Put `L=log N` and work for sufficiently large `N`; for definiteness the elementary inequalities below may be started once `L>=128`.

### 1.1 Exact `C^12` multiplicative dyadic partition

Let

\[
F(t)=
\frac{\int_0^t u^{12}(1-u)^{12}\,du}
     {\int_0^1 u^{12}(1-u)^{12}\,du}
\qquad(0\le t\le1),
\]

extend it by `F(t)=0` for `t<=0` and `F(t)=1` for `t>=1`, and define

\[
\chi(x)=1-F(x-1),\qquad
w(x)=\chi(x)-\chi(2x).
\tag{G583.6}
\]

Then, exactly:

- `w in C^12((0,infty))`;
- `0<=w<=1`;
- `supp(w) subset [1/2,2]`;
- for every `x>0`,
  \[
  \sum_{j\in\mathbb Z} w(x/2^j)=1.
  \tag{G583.7}
  \]

All derivative `L^1` norms through order 12 are fixed numerical constants determined by the displayed polynomial; none depends on `N`.

For `1<=x<=N`, at most

\[
D_N:=\lceil\log_2 N\rceil+3
\tag{G583.8}
\]

indices can occur globally.  When `L>=128`, `D_N<=2L`.

For the concrete Route125 lift G583 inserts (G583.7) in the four lifted variables `a,b,m,f`.  Thus the complete restoration count is at most

\[
D_N^4\le16L^4.
\tag{G583.9}
\]

This fixes

\[
\boxed{B_{\rm dyad}=4.}
\tag{G583.10}
\]

The asymmetric Vaughan `B` piece is grouped **before** any internal `d,m,k` subdivision, so no additional Type-II/III dyadic family is restored.  The transition `Z`-dyads cost no logarithm because

\[
\sum_{j\ge0}2^{-j/4}<\infty.
\tag{G583.11}
\]

### 1.2 Concrete central-share convention

To remove the old phrase `N L^{-O(1)} << AB,MF`, G583 takes the Route125 central transition packet to mean

\[
AB\ge N/L^8,
\qquad
MF\ge N/L^8.
\tag{G583.12}
\]

This is one legal concrete specialization of the already-central Route125 packet; boundary/noncentral packets are not silently reassigned to this result.

For `L>=128`,

\[
\log(mf)\ge L-8\log L\ge L/2.
\tag{G583.13}
\]

Consequently the exact lift satisfies

\[
\left|\frac{\log b\log f}{\log(mf)}\right|\le2L.
\tag{G583.14}
\]

The factor `L` in (G583.14) is the single Route125 lift logarithm already present in the G527/G528/G557 source ledger.

---

## 2. Direct Abel normalization: no Mellin/Fourier mass loss

G583 does **not** use the previous generic `N^{o(1)}` Mellin/tensor separation convention.

After extracting the single `L` from (G583.14), normalize

\[
G(a,b,m,f)=
\frac{\log b\log f}{L\log(mf)}
\prod w(\text{scaled variable}).
\tag{G583.15}
\]

On every factor-two cell satisfying (G583.12), all first mixed derivatives of `G` in logarithmic/scaled coordinates have bounded total variation by an absolute constant.  This follows directly from

\[
\frac1{\log(mf)}\le\frac2L,
\qquad
m\partial_m\frac1{\log(mf)}
=-\frac1{\log(mf)^2},
\tag{G583.16}
\]

and the analogous `f` derivative, together with the fixed derivative norms of `w`.  Repeated one-dimensional Abel summation therefore expresses the weighted cell as a Stieltjes integral of rectangle-restricted theorem sums with **absolute `L^1` mass `O(1)`**.

The Irving proof is uniform under these interval cutoffs, and the Route205 bounded-pair extension permits the resulting bounded physical pair mask.  Hence no logarithmic tensor/separation mass is paid:

\[
\boxed{B_{\rm sep}=0.}
\tag{G583.17}
\]

This also avoids making the illegal replacement `1/log(mf)=constant`; the varying factor is retained through Abel variation.

---

## 3. Explicit material-frequency range and derivative budget

Let

\[
Q=N^{1/2},\qquad P=N^\beta,
\qquad H=QP/N=N^{\beta-1/2}.
\tag{G583.18}
\]

Poisson summation with the `C^12` cutoff above gives, after extracting the usual `H^{-1}` prefactor, coefficients satisfying

\[
|c_h|\le C_w(1+|h|/H)^{-12}
\tag{G583.19}
\]

for an explicit absolute constant `C_w` determined by (G583.6).

G583 chooses the displayed material core

\[
\boxed{|h|\le H L^4}
\tag{G583.20}
\]

and uses **12 derivatives**.  The reciprocity correction is

\[
e\!\left(\frac{Nh}{rpn}\right),
\tag{G583.21}
\]

with `RG=Q`.  In scaled coordinates `r/R,p/G,n/P`, every mixed derivative needed for three-variable Abel summation is bounded by

\[
C(1+|h|/H)^3.
\tag{G583.22}
\]

Therefore the complete weighted material family obeys

\[
H^{-1}\sum_h |c_h|(1+|h|/H)^3\ll1.
\tag{G583.23}
\]

Moreover the tail outside (G583.20) is explicitly

\[
H^{-1}\sum_{|h|>HL^4}|c_h|(1+|h|/H)^3
\ll L^{-32},
\tag{G583.24}
\]

because `12-3-1=8` and `(L^4)^{-8}=L^{-32}`.  This dominates all restored logarithmic factors in the packet.

Thus the `H^{-1}` Poisson normalization and the **weighted**, not cardinality-only, material-frequency family cancel without any leftover logarithm:

\[
\boxed{B_{\rm freq}=0.}
\tag{G583.25}
\]

The same weighted derivative moment is why the Archimedean factor (G583.21) contributes no additional `B_sep`.

---

## 4. Complete grouped `eta_n`: pointwise and `L^2`

The residual-free later-U1 atom must be distinguished from the physical Route205 cofactor.  In the inherited U1 notation,

\[
r_{U1}=1,
\]

so the signed `kappa=mu*mu` residual coefficient is exactly

\[
\kappa(r_{U1})=\kappa(1)=1.
\tag{G583.26}
\]

G583 does **not** replace a nontrivial kappa coefficient by its absolute value.  The physical squarefree `mu(q)` sign remains in the deterministic one-count pair mask until the same Cauchy/Irving step used by Route205.

With

\[
U=P^{2/5},\qquad V=P^{5/8},
\]

the only live asymmetric Vaughan piece is

\[
B(n)=\sum_{d\ell k=n\atop d\le U,\ \ell\le V}\mu(d)\Lambda(\ell).
\tag{G583.27}
\]

In the G583 normalization every remaining unary smooth factor has absolute value at most an absolute constant; coupled smooth/lift/reciprocity factors have already been transferred by direct Abel.  Hence the complete per-cell grouped coefficient `eta_n` satisfies the same divisor shape:

\[
|\eta_n|
\le C\sum_{\ell\mid n}\Lambda(\ell)\tau(n/\ell)
\le C\tau(n)\log n.
\tag{G583.28}
\]

In particular

\[
\boxed{|\eta_n|\le C\tau_3(n)L,\qquad B_\eta=1.}
\tag{G583.29}
\]

But for the weighted-modulus Cauchy step one should use the **sharper** bound (G583.28), rather than throw it back to `tau_3`.

An elementary fixed-log second moment is enough.  Prime-power by prime-power,

\[
\tau(n)^2\le d_4(n),
\tag{G583.30}
\]

because for `e>=0`,

\[
(e+1)^2\le {e+3\choose3}.
\]

Repeated hyperbola summation gives

\[
\sum_{n\le x}d_4(n)\le x(1+\log x)^3.
\tag{G583.31}
\]

Therefore, uniformly for `P<=N`,

\[
\boxed{
\left(\sum_{n\asymp P}|\eta_n|^2\right)^{1/2}
\ll P^{1/2}L^{5/2}.
}
\tag{G583.32}
\]

Thus the complete grouped averaged-modulus coefficient contributes exactly `+5/2` to the binding log ledger.  This is the same sharp exponent that G557 obtained for the naked `B(n)`, now certified for the concrete restored G583 cell.

---

## 5. All gcd/divisor families outside Irving

There are two different gcd mechanisms and neither costs a logarithmic family exponent.

### 5.1 Original Route125 gcd `g=(a,m)`

The corrected Route125 calculation retains geometric factors

\[
g^{-9/5}\quad\text{or}\quad g^{-15/8}.
\]

Its coefficient norm costs `tau(g)`, so

\[
\sum_{g\mid N\atop g\ \mathrm{squarefree}}
\frac{\tau(g)}{g^{9/5}}
\le\prod_p(1+2p^{-9/5})<\infty,
\tag{G583.33}
\]

and similarly at `15/8`.  This is an absolute aggregation, not a `tau(N)` or `N^{o(1)}` restoration.

### 5.2 Irving numerator gcds

For giant primes not dividing the material numerator, the critical support-removal states carry the already-audited reciprocal weights

\[
u^{-5/4}v^{-3/2}.
\tag{G583.34}
\]

Their divisor sums are bounded by the corresponding convergent zeta sums.  Giant physical primes dividing `Nh` form the separate fixed-target exceptional family and are fixed-power negligible, as in G527/G528.

The deterministic physical factor selector is one-count and introduces no divisor multiplicity.

Hence

\[
\boxed{B_{\rm gcd}=0.}
\tag{G583.35}
\]

---

## 6. Primary-source logarithms with no printed `Q^epsilon`

G583 directly reread:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 3.2 and proof;
- E. Fouvry and I. E. Shparlinski, 2011, Lemma 2.1 as quoted/used in Irving's proof.

The printed Irving shorthand `(aQ)^epsilon` is **not** used to infer a fixed log power.  As in G557, keep the literal Fouvry--Shparlinski square-root term

\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}
\tag{G583.36}
\]

through the Cauchy calculation.

On the transition factorization `c=r p_1 p_2`, away from the separately sparse giant primes dividing the fixed material numerator,

\[
\tau(c)\le4\tau(r),
\qquad
\tau((b,c))\le\tau(r).
\tag{G583.37}
\]

After Irving's square root this contributes

\[
\tau(r)L^{1/2}.
\]

For unrestricted squarefree residuals,

\[
\sum_{r\asymp R}\tau(r)\ll R L,
\tag{G583.38}
\]

so the complete binding source cost is

\[
\boxed{L^{3/2}.}
\tag{G583.39}
\]

The giant-prime pair has cardinality `O(G^2/L^2)` on the fixed positive-power prime window; after the same square root this supplies exactly `L^{-1}`.  The Route125 lift (G583.14) supplies exactly `L^{+1}`.  These cancel at the binding level.

For a prescribed exactly-`J`-prime residual, `tau(r)=2^J` is a constant depending only on `J`, so the unrestricted `+1` in (G583.39) disappears.  The residual family itself has density `L^{-J}`.  Thus its source contribution is `L^{1/2-J}` before the common grouped/dyadic costs.

No `N^epsilon` is converted into a guessed power of `L` anywhere in this binding calculation.

---

## 7. Numerical ledger

The requested budgets for the concrete implementation are

| item | numerical budget | reason |
|---|---:|---|
| `B_eta` | `1` | `|eta_n| <= C tau_3(n)L`; sharper `L^2` cost is `+5/2` |
| `B_sep` | `0` | direct Abel has absolute variation mass |
| `B_dyad` | `4` | at most `16L^4` Route125 `a,b,m,f` cells |
| `B_freq` | `0` | `C^12`, `HL^4`, weighted moment; tail `L^-32` |
| `B_gcd` | `0` | Route125 and Irving gcd states absolutely summable |

For the unrestricted critical branch the actual sharp ledger is

\[
\underbrace{\frac12}_{\text{F-S log after root}}
+\underbrace{1}_{\tau(r)\text{ first moment}}
+\underbrace{\frac52}_{\eta\ L^2}
+\underbrace{4}_{\text{dyads}}
+\underbrace{1}_{\text{Route125 lift}}
-\underbrace{1}_{\text{giant-prime density}}
=8.
\tag{G583.40}
\]

All other requested budgets are zero, so (G583.1)--(G583.2) follow.

For an exactly `J`-prime prescribed residual family, remove the unrestricted `+1` and insert `-J`:

\[
\frac12+\frac52+4+1-1-J=7-J.
\tag{G583.41}
\]

This proves (G583.3) and the minimal direct threshold `J=9`.

### Relation to the G557 template

G557's generic formula used the robust fallback

\[
\|\eta\|_2\ll P^{1/2}L^{4+B_\eta}.
\]

With `B_eta=1` that would cost `L^5`.  G583's concrete reconstruction proves the stronger (G583.32), saving `5/2` logarithmic powers relative to that fallback.  Therefore one must **not** insert `B_eta=1` mechanically into G557.1 and ignore the newly proved second moment; the whole point of G583 is to replace the old robust placeholder by the concrete coefficient.

---

## 8. Per-cell versus restored-family ledger

**Per fixed smooth/dyadic/Z cell:**

- F-S/Irving critical source: `L^{3/2}` unrestricted, `L^{1/2}` in a prescribed-J residual;
- grouped averaged-modulus coefficient: `L^{5/2}`;
- normalized Route125 lift versus giant-prime density: net `L^0`;
- direct Abel / material frequency / gcd states: `L^0`.

Thus one unrestricted cell costs `L^4`.

**Restored outside the theorem cell:**

- four Route125 multiplicative dyadic families: `L^4`;
- transition `Z` cells: geometric `O(1)` because of `Z^{-1/4}`;
- no internal Vaughan representation family (grouped first);
- no extra `h` cardinality (weighted Poisson moment);
- no target-divisor or numerator-gcd cardinality (absolute reciprocal sums).

Hence the restored unrestricted packet is `L^8`.

---

## 9. Fixed-power branches and scope guardrails

The numerical `C_0` is the logarithmic exponent of the **binding power-exact transition branch**.  Type I, proper prime powers, Ramanujan/totient branches, giant primes dividing the material numerator, and other ancestry terms have a fixed positive power margin on compact beta strips.  G583 does not convert their harmless subpower notation into a fake logarithmic exponent; they are kept as `N^{1-c_beta}` after shrinking the fixed margin if necessary and do not enter `C_0`.

Further guardrails:

- fixed adversarial `N` throughout; no target averaging;
- the global `h=0`/principal packet remains the previously deleted Route135 object and is not re-proved sectorwise here;
- `mu(q)` and the inherited sign bookkeeping are preserved until the positive-norm step already present in Irving/Route205; G583 takes no cancellation credit after that step;
- `kappa=mu*mu` is not discarded: on the exact residual-free U1 atom its residual argument is `1`, so `kappa(1)=1`;
- the one-count physical factor selector remains deterministic;
- (G583.1) is a transition-component normalization, not a proof of every later survivor face;
- no claim of Goldbach closure is made.

---

## 10. Reusable parent statement

> **G583 explicit Route125/216 transition normalization.**  
> On the residual-free U1 transition packet, choose the polynomial `C^12` partition (G583.6), the explicit central convention `AB,MF>=N/L^8`, direct Abel rather than Mellin separation, and Poisson material range `|h|<=HL^4` with 12 derivatives.  Then
> \[
> B_\eta=1,\quad B_{\rm sep}=0,\quad B_{\rm dyad}=4,
> \quad B_{\rm freq}=0,\quad B_{\rm gcd}=0,
> \]
> while the concrete grouped coefficient has the sharper moment
> \[
> \|\eta\|_2\ll P^{1/2}L^{5/2}.
> \]
> Keeping the literal Fouvry--Shparlinski divisor/log factors instead of Irving's printed `Q^epsilon` gives the unrestricted binding estimate
> \[
> \mathcal T_{\rm trans}(Z)\ll N Z^{-1/4}L^8+N^{1-c_\beta}.
> \]
> Thus `C0_explicit=8`.  For a residual consisting of exactly `J` prescribed macroscopic primes, the improved source first moment gives
> \[
> \mathcal T_J(Z)\ll_J N Z^{-1/4}L^{7-J}+N^{1-c_\beta},
> \]
> and the smallest integer guaranteed to yield `o(N/L)` is `J=9`.

\[
\boxed{\text{Goldbach remains open.}}
\]
