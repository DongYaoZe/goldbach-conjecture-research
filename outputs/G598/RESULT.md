# G598 RESULT — cheaper explicit U1 central-transition log normalization

Date: 2026-08-31
Durable child: `goldbach-g598-260831`

## Verdict

**POSITIVE REPAIR / STRICT IMPROVEMENT OF G583 ON THE SAME CENTRAL TRANSITION PACKET.**

Starting from G583 only as a candidate and rebuilding the two dominant bookkeeping losses, G598 certifies the central Route125/216 transition estimate

\[
\boxed{
\mathcal T_{\rm trans}^{\rm central}(Z)
\ll
N Z^{-1/4}(\log N)^{9/2}+N^{1-c_\beta}
}
\tag{598.1}
\]

uniformly on every transition `Z`-dyad and on every fixed compact strip

\[
\frac9{16}<\beta<\frac7{12}.
\]

Thus the explicit central-transition exponent can be reduced from G583's `8` to

\[
\boxed{C_{0,\rm central}=9/2.}
\tag{598.2}
\]

If an integer budget is required by a parent bookkeeping interface, `5` is a valid rounded-up integer value, but the proved logarithmic power is `9/2`.

For a transition residual made of exactly `J` prescribed macroscopic primes, the same implementation gives

\[
\boxed{
\mathcal T_J^{\rm central}(Z)
\ll_J
N Z^{-1/4}(\log N)^{7/2-J}+N^{1-c_\beta}.
}
\tag{598.3}
\]

Consequently

\[
J=5\Longrightarrow
\mathcal T_5^{\rm central}(Z)
\ll N Z^{-1/4}L^{-3/2}+N^{1-c_\beta}
=o(N/L),
\tag{598.4}
\]

while the direct `J=4` bound is only `O(NL^{-1/2})` on the power-exact branch and does not prove `o(N/L)`. Hence

\[
\boxed{J_{\min,\rm central}=5.}
\tag{598.5}
\]

For one already-fixed arithmetic-scale cell `(A,M)`, before restoring the two global arithmetic dyadic families, the corresponding numbers are

\[
\boxed{C_{0,\rm cell}=5/2,\qquad J_{\min,\rm cell}=3.}
\tag{598.6}
\]

These are **central-transition** statements, not a whole-U1 theorem and not a Goldbach proof. Equality, noncentral shares, the other survivor faces, and all previously open global issues remain open.

---

## 1. First repair: only two global arithmetic dyads are needed

G583 inserted independent multiplicative dyadic partitions in all four Route125 lifted variables `a,b,m,f`, paying `L^4` after restoration. That is legal but not necessary.

The exact lifted equation is

\[
ab+mf=N.
\tag{598.7}
\]

Write the additive share

\[
u=ab/N,\qquad 1-u=mf/N.
\]

Choose one fixed `C^12` function `rho_b:[0,1]\to[0,1]` with

- `rho_b(u)=0` for `u<=1/3`,
- `rho_b(u)=1` for `u>=2/3`,

and put `rho_f=1-rho_b`. This is a two-term partition of unity with absolute derivative/variation constants independent of `N`.

On the `rho_b` branch, `ab>=N/3`; Poisson is taken in the smooth `b` variable. On the `rho_f` branch, `mf>=N/3`; Poisson is taken in the smooth `f` variable. Therefore the Poisson variable is always attached to a genuinely long additive share. Its natural length is, up to fixed constants,

\[
B\asymp N/A\quad\text{or}\quad F\asymp N/M,
\]

and in either orientation the material-frequency scale is

\[
H\asymp AM/(gN).
\tag{598.8}
\]

No polylogarithmically short Poisson support is created at the central-share boundary.

It is therefore enough to dyadically localize the two arithmetic variables `a~A` and `m~M`. With the same exact multiplicative partition as G583, each index family has at most `2L` relevant indices for large `N`, so the complete restoration count is at most

\[
4L^2.
\tag{598.9}
\]

Thus

\[
\boxed{B_{\rm dyad}=2.}
\tag{598.10}
\]

The quotient variables `b,f` are not ignored: their dependence is retained in the fixed share partition and by direct Abel/Stieltjes variation. Since the Poisson variable is always on a fixed positive additive share, the normalized `C^12` derivative moments are absolute constants. The weighted material-frequency identity used in G583 still gives

\[
B_{\rm sep}=B_{\rm freq}=0.
\tag{598.11}
\]

The transition `Z`-dyads still sum geometrically through `Z^{-1/4}` and cost no logarithmic exponent.

### Central-share convention

G598 may keep G583's concrete convention

\[
ab,mf\ge N/L^8.
\tag{598.12}
\]

In fact the argument only needs a fixed central exponent: for every fixed `C_sh`, the same proof works on

\[
ab,mf\ge N/L^{C_{sh}},
\]

because

\[
\log(mf)\ge L-C_{sh}\log L\sim L.
\]

After extracting one `L`, the exact lift

\[
\frac{\log b\log f}{\log(mf)}
\]

has bounded normalized variation. No additional dyadic share count is required.

---

## 2. Second repair: exact grouped Vaughan `L^2` norm

Put

\[
U=P^{2/5},\qquad V=P^{5/8}.
\]

On `n\asymp P`, Route216/G506 gives `C=D=0`, so the only difficult asymmetric Vaughan coefficient is

\[
B(n)=
\sum_{d\ell k=n\atop d\le U,\ \ell\le V}
\mu(d)\Lambda(\ell).
\tag{598.13}
\]

Do **not** majorize this pointwise by `tau(n)log n` before the averaged-modulus Cauchy step. Define

\[
M(r,U):=\sum_{d\mid r,\ d\le U}\mu(d).
\]

Grouping first at fixed `n` gives the exact identity

\[
\boxed{
B(n)=
\sum_{\ell\mid n,\ \ell\le V}
\Lambda(\ell)M(n/\ell,U).
}
\tag{598.14}
\]

This identity was also checked exactly in `audit_check.py` for every `n<=5000`; that finite check is diagnostic only.

### Primary mean-square theorem

R. de la Bretèche, F. Dress and G. Tenenbaum, *Remarques sur une somme liée à la fonction de Möbius*, arXiv:1902.09956v6 / Mathematika (2020), define

\[
S(x,z)=\sum_{n\le x}M(n,z)^2
\]

and state in their primary TeX, equation labelled `maj`, the uniform estimate

\[
\boxed{S(x,z)\ll x\qquad(x,z\ge1).}
\tag{598.15}
\]

The local primary TeX is `outputs/G598/sources/Sxz.tex`, SHA-256

`f64c5c1fc21ec9281dc7cdd38ab41e5b3cd40fb2bc33e2a119b311c77f0d4e3a`.

### Consequence for `B`

Since `Lambda>=0` and

\[
\sum_{\ell\mid n}\Lambda(\ell)=\log n,
\]
weighted Cauchy in (598.14) gives

\[
|B(n)|^2
\le
(\log n)
\sum_{\ell\mid n,\ell\le V}
\Lambda(\ell)M(n/\ell,U)^2.
\tag{598.16}
\]

Summing over `n\asymp P` and using (598.15),

\[
\sum_{n\asymp P}|B(n)|^2
\ll
P L
\sum_{\ell\le V}\frac{\Lambda(\ell)}{\ell}.
\tag{598.17}
\]

The elementary Chebyshev bound `psi(x)<<x`, followed by partial summation, yields

\[
\sum_{\ell\le V}\frac{\Lambda(\ell)}{\ell}\ll\log V\ll L.
\tag{598.18}
\]

Hence

\[
\boxed{
\left(\sum_{n\asymp P}|B(n)|^2\right)^{1/2}
\ll P^{1/2}L.
}
\tag{598.19}
\]

This replaces G583's `P^{1/2}L^{5/2}`.

### Why the complete coefficient keeps this cancellation

G598 chooses a representation-blind grouping. The asymmetric Vaughan identity is applied in the original `n` variable and the entire `B` packet is grouped at fixed `n` before any internal `d,ell,k` localization. This is exactly the order allowed by G506: the reciprocal phase and coprimality condition see only `n` and the physical modulus, not an internal representation `d ell k=n`.

All coupled Route125 lift/share/reciprocity weights are moved to direct Abel before the theorem step; remaining cell weights are bounded functions of the grouped variable/external variables, and the already-audited gcd families are restored separately by absolutely convergent sums. Thus the theorem-facing coefficient can be taken as

\[
\eta_n=w_n B(n),\qquad |w_n|\le C,
\]

and (598.19) gives

\[
\boxed{\|\eta\|_2\ll P^{1/2}L.}
\tag{598.20}
\]

No arbitrary factorization-dependent weight is inserted inside `M(n/ell,U)`; doing so would destroy the BDT cancellation and is **not** part of G598.

---

## 3. Primary-source critical logarithm is unchanged

G598 directly reread A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, Lemma 3.2 and proof, local primary TeX SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`,

and the Fouvry--Shparlinski short Kloosterman input, local text SHA-256

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

The binding square-root completion branch contains literally

\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
\]

After Irving's final square root this contributes `L^{1/2}` and one residual `tau(r)`. For unrestricted squarefree residuals,

\[
\sum_{r\asymp R}\tau(r)\ll RL,
\]

so the exact unrestricted source cost remains

\[
L^{3/2}.
\tag{598.21}
\]

For an exactly-`J`-prime prescribed residual, `tau(r)=2^J` is fixed, so the source cost is only `L^{1/2}` and the residual family itself contributes the physical prime density `L^{-J}`.

As in G527/G528/G583:

- the giant-prime pair contributes `L^{-1}` after the same square root;
- the Route125 logarithmic lift contributes `L^{+1}`;
- these two cancel in the binding ledger;
- Ramanujan/totient, prime-power, numerator-exceptional, and other branches have fixed positive power margin and do not determine `C0`.

No printed `Q^epsilon` is converted into a guessed log power.

---

## 4. Exact restored ledgers

### 4.1 Whole inherited central transition packet

The unrestricted critical exponent is

\[
\underbrace{\frac12}_{\text{F--S completion log after root}}
+\underbrace{1}_{\text{unrestricted residual }\tau(r)\text{ moment}}
+\underbrace{1}_{\eta\ L^2}
+\underbrace{2}_{a,m\text{ dyadic restoration}}
+\underbrace{1}_{\text{Route125 lift}}
-\underbrace{1}_{\text{giant-prime density}}
=\boxed{\frac92}.
\tag{598.22}
\]

This proves (598.1)--(598.2).

For prescribed `J`, remove the unrestricted residual `+1` and insert `-J`:

\[
\frac12+1+2+1-1-J
=\boxed{\frac72-J}.
\tag{598.23}
\]

Thus

- `J=4` gives exponent `-1/2`, insufficient for `o(N/L)`;
- `J=5` gives exponent `-3/2`, sufficient.

This proves (598.3)--(598.5).

### 4.2 One fixed `(A,M)` arithmetic-scale cell

Before restoring the `O(L^2)` arithmetic-scale family, delete the `+2` in (598.22):

\[
\boxed{C_{0,\rm cell}=5/2.}
\tag{598.24}
\]

For prescribed `J`, the fixed-cell exponent is

\[
\boxed{3/2-J.}
\tag{598.25}
\]

Therefore `J=2` gives only `L^{-1/2}`, whereas `J=3` gives `L^{-3/2}`. This proves (598.6).

---

## 5. What was and was not optimized

Certified reductions relative to G583:

1. `eta` weighted `L^2` exponent: `5/2 -> 1`, using the BDT primary theorem and the exact grouped identity (598.14).
2. global Route125 dyadic restoration: `4 -> 2`, by dyading only the arithmetic variables and using a fixed long-additive-share Poisson partition for `b/f`.
3. source completion log, residual first moment, lift, giant-prime density, weighted material frequencies and gcd aggregations were reread and **not double-counted**.

No further reduction is certified here. In particular, G598 does not claim that the two arithmetic dyadic families can be globally summed without `L^2`; doing so would require an additional multiscale orthogonality or monotonicity theorem not supplied by the current Route125/216/205 interfaces.

The BDT input applies to the exact truncated Möbius sum. It is not licensed for arbitrary bounded representation-dependent weights. The G598 implementation deliberately avoids such weights inside the Vaughan factorization.

---

## 6. Scope guardrails

- Fixed adversarial even `N` throughout; no target averaging.
- Physical signs and the deterministic one-count factor selector are preserved until the inherited positive-norm/Cauchy step.
- The U1 residual-free atom still has `kappa(1)=1`; the later Route205 physical residual `r` is a distinct variable.
- `h=0`/principal bookkeeping is inherited from the already-separated Route135 layer; it is not re-proved sectorwise here.
- (598.1) is the binding **central transition** estimate. Noncentral additive shares, equality lines, other U1 survivor faces, and global parent gluing are not silently included.
- Fixed-power-smaller branches remain `N^{1-c_beta}` on compact beta strips and do not enter the logarithmic equality ledger.
- No Lean/lake command was run; no push was performed.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
