# G602 RESULT — blind hostile duplicate certifies cheaper U1 central-transition log normalization

## Classification

\[
\boxed{\textbf{HOSTILE PASS WITH LOCAL PROOF-WORDING REPAIR}}
\]

G602 independently reproduced the numerical content of G598 under a strict pre-provisional blindness fence and then source-checked the unblinded implementation. The cheaper normalization is valid on the same **central Route125/216 transition component**:

\[
\boxed{
\mathcal T_{\rm trans}^{\rm central}(Z)
\ll
N Z^{-1/4}(\log N)^{9/2}+N^{1-c_\beta}
}
\tag{602.1}
\]

uniformly on every transition `Z` dyad and every fixed compact strip

\[
\frac9{16}<\beta<\frac7{12}.
\]

Thus

\[
\boxed{C_{0,\rm central}=9/2.}
\tag{602.2}
\]

For a deterministic one-count transition residual consisting of exactly `J` primes in prescribed fixed-positive-power windows,

\[
\boxed{
\mathcal T_J^{\rm central}(Z)
\ll_J
N Z^{-1/4}(\log N)^{7/2-J}+N^{1-c_\beta}.
}
\tag{602.3}
\]

At `Z=1`,

\[
J=5\quad\Longrightarrow\quad
\mathcal T_5^{\rm central}
\ll N(\log N)^{-3/2}+N^{1-c_\beta}
=o(N/\log N),
\tag{602.4}
\]

while `J=4` yields only the direct power-exact bound `O(N (log N)^(-1/2))`. Therefore

\[
\boxed{J_{\min,\rm central}=5.}
\tag{602.5}
\]

For one already-fixed arithmetic-scale cell `(A,M)`, before restoring the two global arithmetic dyadic families,

\[
\boxed{C_{0,\rm cell}=5/2,\qquad J_{\min,\rm cell}=3.}
\tag{602.6}
\]

This is a component theorem. It is not a whole-U1 closure and not a proof of Goldbach.

---

## 1. Blindness certificate and comparison result

G602 did not open `outputs/G598`, Route266, Route274, or syntheses derived from them until after the independent numerical provisional had been written, hashed, and frozen read-only.

Frozen provisional SHA-256:

`8a8660d7a424caaaa6ff9c71a0d532325fd7e7e1bdb5c9cecde2c24030b172b7`.

Before unblinding, G602 independently obtained

\[
C_0=9/2,\qquad
\mathcal T_J\text{ exponent }=7/2-J,\qquad
J_{\min}=5.
\]

After unblinding, these agree exactly with G598 and Route266. The only change adopted from G598 is a cleaner proof implementation for the two-dyad step: use a fixed two-term additive-share partition that always Poisson-sums in the genuinely long `b` or `f` variable. This repairs wording, not mathematics or numerical exponents.

---

## 2. Only two global arithmetic dyads are required

The lifted equation is

\[
ab+mf=N.
\tag{602.7}
\]

Put

\[
u=ab/N,\qquad 1-u=mf/N.
\]

Choose a fixed `C^12` function `rho_b` on `[0,1]`, equal to `0` for `u<=1/3` and `1` for `u>=2/3`, and set `rho_f=1-rho_b`.

- On the `rho_b` branch, `ab>N/3`; Poisson is taken in `b`.
- On the `rho_f` branch, `mf>N/3`; Poisson is taken in `f`.

Thus the Poisson variable always belongs to a fixed-positive additive share, with natural length comparable to `N/A` or `N/M`. In either orientation the Route125 material scale is

\[
H\asymp AM/(gN).
\tag{602.8}
\]

It is therefore enough to apply the fixed multiplicative dyadic partition only to

\[
a\asymp A,\qquad m\asymp M.
\]

Each index family has `O(L)` choices (`L=log N`), so the complete arithmetic restoration is `O(L^2)`:

\[
\boxed{B_{\rm dyad}=2.}
\tag{602.9}
\]

The complementary `b,f` dependence is retained by the fixed share partition and direct Abel/Stieltjes transfer. On every maintained central share `mf>=N/L^{C_sh}` with fixed `C_sh`,

\[
\log(mf)=L+O(\log L)\asymp L,
\]

so after extracting the single Route125 lift logarithm the normalized quotient

\[
\frac{\log b\log f}{L\log(mf)}
\]

has bounded total variation. No extra dyadic share family is needed.

With a fixed `C^12` Poisson cutoff the weighted material family obeys

\[
H^{-1}\sum_h |c_h|(1+|h|/H)^3\ll1.
\tag{602.10}
\]

Hence direct Abel and material-frequency restoration cost no logarithmic exponent:

\[
\boxed{B_{\rm sep}=B_{\rm freq}=0.}
\tag{602.11}
\]

The transition `Z` dyads sum geometrically because of `Z^{-1/4}`.

---

## 3. Exact grouped Vaughan coefficient and the BDT improvement

Use the literal asymmetric Vaughan parameters

\[
U=P^{2/5},\qquad V=P^{5/8}.
\]

On `n\asymp P`, the high-high and short-prime pieces are empty in the inherited Route216 geometry; the only difficult packet is

\[
B(n)=
\sum_{d\ell k=n\atop d\le U,\ \ell\le V}
\mu(d)\Lambda(\ell).
\tag{602.12}
\]

Group this packet at fixed product `n` before any internal `d,ell,k` localization. Define

\[
M(r,U)=\sum_{d\mid r,\ d\le U}\mu(d).
\]

Then exactly

\[
\boxed{
B(n)=
\sum_{\ell\mid n,\ \ell\le V}
\Lambda(\ell)M(n/\ell,U).
}
\tag{602.13}
\]

The primary de la Bretèche--Dress--Tenenbaum paper defines this same truncated Möbius sum and gives the uniform mean square

\[
\boxed{
\sum_{r\le X}M(r,z)^2\ll X
\qquad(X,z\ge1).
}
\tag{602.14}
\]

The task-owned primary TeX `outputs/G602/sources/bdt_Sxz.tex` has SHA-256

`f64c5c1fc21ec9281dc7cdd38ab41e5b3cd40fb2bc33e2a119b311c77f0d4e3a`.

Since `Lambda>=0` and

\[
\sum_{\ell\mid n}\Lambda(\ell)=\log n,
\]
weighted Cauchy gives

\[
|B(n)|^2
\le
L\sum_{\ell\mid n,\ell\le V}
\Lambda(\ell)M(n/\ell,U)^2.
\tag{602.15}
\]

Summing over `n\asymp P` and applying (602.14),

\[
\sum_{n\asymp P}|B(n)|^2
\ll
PL\sum_{\ell\le V}\frac{\Lambda(\ell)}\ell.
\tag{602.16}
\]

The last sum has an elementary `O(log V)` bound without invoking the prime number theorem. Indeed,

\[
\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor
=
\sum_{n\le x}\log n
\le x\log x,
\]

while `floor(x/d)>=x/(2d)`. Hence

\[
\sum_{d\le x}\frac{\Lambda(d)}d\le2\log x.
\tag{602.17}
\]

Therefore

\[
\boxed{
\|B\|_2\ll P^{1/2}L.
}
\tag{602.18}
\]

All representation-dependent lift/share/reciprocity weights are transferred before the theorem step. The theorem-facing coefficient is therefore of the form

\[
\eta_n=w_n B(n),\qquad |w_n|\le C,
\]

so (602.18) remains valid. It would be invalid to insert an arbitrary factorization-dependent weight inside `M(n/ell,U)` and then quote BDT; G602 does not do so.

This lowers the grouped-coefficient logarithmic cost from `+5/2` to exactly `+1`.

---

## 4. Exact primary-source logarithm

Irving's Type-II proof applies Cauchy before the incomplete reciprocal sum is bounded. Fouvry--Shparlinski's literal short-Kloosterman square-root term is

\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
\tag{602.19}
\]

Therefore the explicit completion logarithm contributes

\[
L^{1/2}
\]

after Irving's final square root.

On the transition factorization, away from the separately sparse giant primes dividing the fixed material numerator, the divisor factors reduce to a fixed multiple of `tau(r)`. For unrestricted squarefree residuals,

\[
\sum_{r\asymp R}\tau(r)\ll RL,
\tag{602.20}
\]

so the source contribution is `L^(3/2)`: `+1/2` from completion and `+1` from the unrestricted residual first moment.

For an exactly-`J`-prime prescribed residual, `tau(r)=2^J` is a constant depending only on fixed `J`, so the unrestricted `+1` disappears.

---

## 5. Gcd, sign, and one-count restoration

The binding branch does not hide another logarithmic family count.

### Route125 gcd

The corrected Route125 gcd extraction carries powers `g^(-9/5)` or `g^(-15/8)`; even with its fixed divisor coefficient the full squarefree sum is absolutely convergent. No `tau(N)` restoration is paid.

### Irving numerator gcd

Irving removes common factors with the fixed material numerator by transformed lengths. On the critical second branch the weight is

\[
u^{-5/4}v^{-3/2},
\]

hence

\[
\sum_{u,v\ge1}u^{-5/4}v^{-3/2}
=
\zeta(5/4)\zeta(3/2)<\infty.
\tag{602.21}
\]

Thus `B_gcd=0` on the binding branch. Giant primes dividing the material numerator form a separate fixed-power-small exceptional sector and do not determine the equality logarithm.

### Physical signs and one-count structure

The physical squarefree Möbius sign and deterministic factor selector remain in the inherited one-count mask until the same positive Cauchy/norm step at which Irving erases sign information. G602 takes no cancellation credit after that point.

For a prescribed residual

\[
r=t_1\cdots t_J
\]

with one prime in each prescribed positive-power window, the one-count family has the full support density `(log N)^(-J)`. This density is linear because the residual family is already placed outside the opening Irving Cauchy by the certified Route242 architecture; it is not square-rooted later.

---

## 6. Numerical ledger

The Route125 lift contributes `+1`; the giant-prime pair density contributes `-1` after the same Cauchy root. Since `log G\asymp L` on a compact beta strip, these cancel.

The unrestricted critical ledger is therefore

\[
\underbrace{\frac12}_{\text{F--S completion after root}}
+\underbrace{1}_{\tau(r)\text{ first moment}}
+\underbrace{1}_{\|\eta\|_2}
+\underbrace{2}_{a,m\text{ dyads}}
+\underbrace{1}_{\text{Route125 lift}}
-\underbrace{1}_{\text{giant-prime density}}
=
\boxed{\frac92}.
\tag{602.22}
\]

For an exactly-`J`-prime prescribed residual, remove the unrestricted `+1` and insert `-J`:

\[
\frac12+1+2+1-1-J
=
\boxed{\frac72-J}.
\tag{602.23}
\]

Hence

\[
J=4:\ -1/2\quad\text{(insufficient)},
\qquad
J=5:\ -3/2\quad\text{(sufficient)}.
\]

The exact-rational task-local checker `outputs/G602/ledger_check.py` returns `PASS`.

For a fixed `(A,M)` cell, omit the global dyadic `+2`, giving `C0_cell=5/2` and prescribed exponent `3/2-J`; thus the direct fixed-cell threshold is `J=3`.

---

## 7. Final hostile comparison with G598 / Route266 / Route274

After the blind provisional was frozen, G602 opened the comparison packet.

| item | independent G602 provisional | G598 / Route266 | final audit |
|---|---:|---:|---|
| global arithmetic dyads | `2` | `2` | **PASS**; adopt cleaner fixed share partition |
| grouped Vaughan norm | `P^(1/2)L` | `P^(1/2)L` | **PASS**, same BDT primary hash |
| `C0` | `9/2` | `9/2` | **PASS** |
| prescribed exponent | `7/2-J` | `7/2-J` | **PASS** |
| smallest global `J` | `5` | `5` | **PASS** |
| fixed-cell `C0` / `J` | follows as `5/2`, `3` | `5/2`, `3` | **PASS** |
| whole-U1 closure | not claimed | not claimed | **PASS** |

The local proof-wording repair is limited to the two-dyad implementation: G598's two-term additive-share partition is the safest source-facing formulation and replaces the provisional's less explicit complementary-range extension. No exponent changes.

Accordingly G602 supplies the requested independent duplicate for the **central-transition numerical normalization** behind Route266. Parent promotion may treat the `9/2`, `J=5` component as duplicated/hostile-audited, while keeping all Route266/Route274 global scope guardrails.

---

## 8. What remains open

This result does **not** prove that arbitrary squarefree residuals at transition equality are negligible; prescribed prime windows are only a structured component. It does not close noncentral additive shares beyond the already-inherited endpoint treatment, other U1 survivor faces, H4, M1, M2, I30, or the global Goldbach argument. No target average was used.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
