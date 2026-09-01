# G860 RESULT — unrestricted squarefree Ω(r)=7 after a legal Irving hard-modulus repair

Date: 2026-09-01

## Executive verdict

Assume the task's stated hypothesis: a **genuinely certified G815-type equality-specific hard-modulus interface** is available before Irving, meaning that after retaining the reciprocal phase

\[
e_n(-Nh\overline{\ell m})
\]

as Irving's kernel, every remaining nonexceptional dependence on the running hard modulus `n` is either independent of `n` or admits an exact bounded-variation Abel/Stieltjes separation whose theorem-facing `(ell,m)` coefficient array is independent of `n`, with only fixed-polylogarithmic projective/restoration cost; Type I leaves the long variable in source-admissible constant/interval form.

Under that assumption, the G818/G775 unrestricted squarefree seven-prime extension **does go through on the full strict interior**:

\[
\boxed{
K\Subset\left(\frac9{16},\frac47\right)
\quad\Longrightarrow\quad
|\mathcal U^{\rm eq}_{\Omega(r)=7,K}(N)|
\ll_K N^{1-c_K}(\log N)^{C_K}
=o(N/\log N)
}
\]

for some fixed `c_K>0,C_K`, uniformly for one fixed adversarial even target `N`.

This includes **all** squarefree residuals

\[
r\asymp R,\qquad \Omega(r)=7,
\]

with no prescribed positive-power windows on the seven prime factors. In particular, cells with one or several residual primes of size `N^{o(1)}` are included. The exact ordered scale partition has only

\[
\boxed{O((\log N)^6)}
\]

cells, and this entropy is swallowed by the interior fixed-power Irving/Vaughan margin.

The exact upper frontier remains

\[
\boxed{\beta=\frac47.}
\]

For every fixed `beta>4/7`, the inherited Type-I branch is fixed-power supercritical even in the formal `U\to1` limit.

At the exact endpoint `beta=4/7`, however, the **full unrestricted** `Omega(r)=7` statement does **not** survive merely from installing the legal hard-modulus interface. The prescribed-window endpoint theorem G817 uses seven separate prime-density factors, giving a residual mass `R L^{-7+o(1)}` (`L=log N`). Once all seven-prime scale choices are admitted, the six-dimensional scale freedom consumes those six extra logarithms: the whole family has only the elementary sparsity bound

\[
\#\{r\asymp R:\mu^2(r)=1,\Omega(r)=7\}
\ll \frac{R(\log\log R)^6}{\log R}
=R L^{-1+o(1)}.
\]

Even granting the **optimistic** G817 endpoint normalization in every other respect, the worst logarithmic branches become

\[
E_I^{\log}(u)=u+3,
\qquad
E_{II}^{\log}(u)=5-\frac u4,
\qquad U=V=L^u.
\]

Their best balance is still `u=8/5`, but now

\[
\boxed{E_I^{\log}=E_{II}^{\log}=\frac{23}{5}},
\]

rather than G817's `-7/5`. This is nowhere near `o(N/L)`.

Therefore

\[
\boxed{
\beta=4/7\text{ remains OPEN for the full unrestricted squarefree }\Omega(r)=7\text{ component.}
}
\]

A fixed prescribed positive-power scale cell may retain the repaired G817 endpoint statement, but the **unrestricted union** does not follow by the current positive Vaughan–Irving architecture. A future endpoint proof must treat the scale family coherently or recover substantial new logarithmic cancellation; the hard-modulus repair alone is insufficient.

The lower boundary `beta=9/16` remains the inherited strict U1 equality boundary; G860 makes no endpoint claim there.

Actual frozen G815 is hash-valid but explicitly asks for a fresh hostile integration replay before global promotion. Accordingly, G860 does **not** silently relabel G815 as hostile-certified: the positive theorem above is conditional on the stronger certification assumption written into `tasks/G860.md`.

**Goldbach remains OPEN.**

---

## 1. Dependency and source gate

### Frozen/hash-valid project inputs

The following were rechecked before positive use:

- G775 RESULT SHA-256
  `4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`;
- G815 RESULT SHA-256
  `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`;
- G817 RESULT SHA-256
  `ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`;
- G818 RESULT SHA-256
  `2ae7f5193d800badd6132d4a39e58b899e73d06c9f0031e0d19a399215e1c709`;
- G721 RESULT SHA-256
  `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- G747 RESULT SHA-256
  `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`;
- G816 RESULT SHA-256
  `2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06`.

All listed `RESULT.md` files were read-only and matched their sidecars at the G860 dependency gate.

### Dispatch-time sibling guardrail

`tasks/G860.md` says G824 and G830 were unfinished at dispatch and cannot be used positively unless they later become frozen/hash-valid.

At G860's dependency gate:

- G824 had become read-only with matching SHA-256
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`;
  it concerns the M2 Bettin–Chandee/Wright branch and is irrelevant here, so it is not used.
- G830 still had no final `RESULT.sha256`; it is not used positively.

### Primary external source

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, was read directly from the cached primary TeX

`outputs/G483/sources/irving-src/kloost_paper2.tex`,

SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

The source was checked at:

1. the Type-II setup with arbitrary bounded coefficients `alpha_l,beta_m` independent of the running modulus `q`;
2. Lemma 3.2, where Cauchy in `q` leaves the fixed product `beta_{m1} overline{beta_{m2}}` outside the reciprocal `q`-sum;
3. the Type-I lemma, where the long coefficient is `beta_m=1`;
4. the Vaughan reduction, including `U=V<=x^{1/3}`, divisor-function coefficient growth, and the Type-I/II ranges.

A current arXiv check on 2026-09-01 found the Irving record live; no withdrawal or correction affecting these statements surfaced.

No other external theorem is imported positively in G860. The elementary `Omega=7` counting lemma in Section 8 is proved below rather than imported.

---

## 2. Equality geometry

Fix one adversarial even integer `N` and put

\[
L=\log N,
\qquad Q_0=N^{1/2},
\qquad P=N^\beta,
\]

\[
H=P/Q_0=N^{\beta-1/2},
\qquad R=H^2=N^\lambda,
\qquad \lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,
\qquad \nu=\frac32-2\beta,
\qquad \lambda+\nu=\frac12.
\tag{2.1}
\]

The maintained strict U1 equality geometry inherited by G721/G747/G815 is

\[
\frac9{16}<\beta<\frac7{12}.
\tag{2.2}
\]

The physical reciprocal product is

\[
r p\asymp Q_0,
\]

where `r~R` is the seven-prime residual, `p~G` is the unique giant-prime coordinate to which Vaughan is applied, and the hard prime/von-Mangoldt modulus is `n~P`.

The task is to replace the prescribed residual windows by

\[
\mathcal R_7(R)
=
\{r\asymp R:\mu^2(r)=1,\ \Omega(r)=7\}.
\tag{2.3}
\]

No averaging over `N` occurs anywhere.

---

## 3. Exact canonical one-count partition

Every `r in R_7(R)` has one unique strictly increasing factorization

\[
r=\pi_1\pi_2\cdots\pi_7,
\qquad
\pi_1<\pi_2<\cdots<\pi_7.
\tag{3.1}
\]

Define

\[
k_j=\lfloor\log_2\pi_j\rfloor.
\tag{3.2}
\]

For a vector `k=(k_1,...,k_7)`, let `C_k` be the residuals satisfying

\[
2^{k_j}\le \pi_j<2^{k_j+1}
\qquad(1\le j\le7),
\tag{3.3}
\]

with the actual primes still strictly ordered. Then

\[
1_{\mathcal R_7(R)}(r)
=
\sum_{\mathbf k}1_{r\in C_{\mathbf k}}
\tag{3.4}
\]

is an exact disjoint decomposition.

There is no `7!` loss. Even if several factors lie in the same dyadic interval, the factorization of the integer `r` and the ordered prime tuple are unique.

If `R<=r<2R`, then

\[
\log_2R-7
<k_1+\cdots+k_7
<\log_2R+1.
\tag{3.5}
\]

Thus the sum of the seven integer indices has only `O(1)` possible values. Once six indices and the sum are fixed, the seventh is fixed. Hence

\[
\boxed{
\#\{\text{nonempty canonical cells}\}
\ll (\log R)^6
\ll L^6.
}
\tag{3.6}
\]

This is a one-count decomposition of the physical residual family, not seven new arithmetic representations.

**Classification:** `proved_lemma`.

---

## 4. Subpower prime factors are genuinely included

No lower bound of the form

\[
\pi_j\ge N^{\delta_j}
\]

is imposed in (3.1)--(3.4). Therefore the partition includes cells such as

\[
\pi_1,\ldots,\pi_t=N^{o(1)}
\]

for any fixed `t<=6`, with the remaining factors carrying the required total scale `R`.

For one canonical cell define the residual coefficient schematically by

\[
a_{\mathbf k}(r)
=
\mu(r)
1_{\mu^2(r)=1}
1_{\Omega(r)=7}
1_{r\in C_{\mathbf k}}
\times(\text{inherited legal residual selectors}).
\tag{4.1}
\]

The Irving/Vaughan power geometry sees the aggregate length

\[
r\asymp R=N^\lambda,
\]

not the seven internal prime lengths. The internal cell selector is simply part of an arbitrary modulus-independent arithmetic coefficient.

Since `Omega(r)=7` and `r` is squarefree,

\[
\mu(r)=(-1)^7=-1.
\tag{4.2}
\]

This physical sign is retained in the exact one-copy coefficient until the positive Irving/Cauchy/absolute-value step. It is never reused afterward. In particular, G860 claims no cross-cell Möbius cancellation.

**Classification:** `proved_lemma / chronology check`.

---

## 5. Why the G815-type hard-modulus repair extends to every canonical cell

The issue isolated by G747/G818 was not the residual internal factorization. It was dependence of the theorem-facing pair coefficient on Irving's running hard modulus `n`.

The G815-type assumption separates precisely that variable. After Vaughan writes the giant coordinate as `p=sm` in Type II, put

\[
\ell=rs.
\tag{5.1}
\]

A canonical residual selector contributes only to the discrete arithmetic array

\[
D_{h,\mathbf k}(r,s,m),
\tag{5.2}
\]

which is independent of `n`. Multiplying the already-separated G815-type packet by `1_{r in C_k}` therefore cannot recreate hard-modulus dependence.

After rectangle/Stieltjes truncation and grouping `rs=ell`, one obtains

\[
\gamma^{(\mathbf k)}_{\ell,m}
=
\sum_{rs=\ell}
D_{h,\mathbf k}(r,s,m),
\tag{5.3}
\]

still independent of `n`. Because the residual is one-counted and the Vaughan depth is fixed, the representation growth in (5.3) is divisor-bounded; Irving's source reduction absorbs such fixed-depth divisor growth into the usual harmless source epsilon on the interior.

In Type I, with synthetic factor `d<=U`, group

\[
\ell=rd.
\tag{5.4}
\]

The canonical selector remains on the grouped short side. The complementary long variable is unchanged and, under the assumed G815-type repair, is reduced by Abel summation to the constant/interval form required by Irving Type I.

Thus the legal hard-modulus repair and the unrestricted canonical scale partition commute.

Subpower prime factors do not alter this argument because they are never reopened as separate theorem lengths after compression to `r`.

**Classification:** `proved reduction conditional on the stated certified G815-type interface`.

---

## 6. Uniform Type-II interior margin

Choose a fixed Vaughan width

\[
U=N^\eta,
\qquad 0<\eta\le\nu/3.
\tag{6.1}
\]

For a Type-II piece let the smaller synthetic factor have scale

\[
s=N^\delta,
\qquad
\eta\le\delta\le\nu/2.
\tag{6.2}
\]

Group `ell=rs` and write

\[
\theta=\lambda+\delta,
\qquad
L_1=N^\theta,
\qquad
M_1=N^{1/2-\theta}.
\tag{6.3}
\]

Thus `L_1 M_1=N^{1/2}`. The two restored Irving Type-II powers are

\[
E_1
=\beta+\frac14+\frac\theta2,
\qquad
E_2
=\frac\beta2+\frac34-\frac\theta4.
\tag{6.4}
\]

Using (2.1),

\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}=\frac\delta4.
\tag{6.5}
\]

For a compact

\[
K\Subset(9/16,4/7)
\]

put

\[
\mu_K
=
\min_{\beta\in K}\left(\frac\nu2-\lambda\right)
=
\min_{\beta\in K}\left(\frac74-3\beta\right)>0.
\tag{6.6}
\]

Since `theta<=lambda+nu/2`,

\[
1-E_1\ge\frac{\mu_K}{2},
\qquad
1-E_2\ge\frac\eta4.
\tag{6.7}
\]

These margins contain no internal residual scale `k_j`.

**Classification:** `proved exponent lemma under the legal interface`.

---

## 7. Uniform Type-I margin and the exact 4/7 frontier

For Type I, with `d<=U=N^eta`, group `ell=rd`. Then

\[
L_1\ll RU=N^{\lambda+\eta}.
\]

The dangerous Irving source term has restored exponent

\[
E_I
\le
\frac{3\beta}{2}+\lambda+\eta
=
\frac{7\beta}{2}-1+\eta.
\tag{7.1}
\]

For compact `K` as above define

\[
\Delta_K
=
\min_{\beta\in K}
\left(2-\frac{7\beta}{2}\right)>0,
\tag{7.2}
\]

and let

\[
\nu_{\min}=\min_{\beta\in K}\nu>0.
\]

Choose once and for all

\[
0<\eta<
\min\left(\frac{\nu_{\min}}3,\frac{\Delta_K}{2}\right).
\tag{7.3}
\]

Then

\[
1-E_I\ge\frac{\Delta_K}{2}>0.
\tag{7.4}
\]

Together with (6.7), every canonical cell has a uniform fixed power saving

\[
\ll N^{1-c_0(K)}L^{C_0}
\tag{7.5}
\]

for some fixed `c_0(K)>0`.

Summing (7.5) over (3.6) gives

\[
\sum_{\mathbf k}|\mathcal U_{\mathbf k}|
\ll
N^{1-c_0(K)}L^{C_0+6}
\ll_K N^{1-c_K}
\tag{7.6}
\]

for a smaller fixed `c_K>0` and sufficiently large `N`.

Hence the complete unrestricted squarefree `Omega(r)=7` component is deleted on every compact subset of

\[
\boxed{9/16<\beta<4/7.}
\tag{7.7}
\]

The limiting Type-I exponent at `eta=0` is

\[
\frac{7\beta}{2}-1.
\tag{7.8}
\]

It equals `1` exactly at `beta=4/7`; for fixed `beta>4/7` it exceeds `1` by

\[
\boxed{\frac{7\beta-4}{2}>0.}
\tag{7.9}
\]

No logarithmic saving can repair that fixed-power excess.

The lower boundary `9/16` is inherited from the strict U1 equality geometry and is not closed by G860.

---

## 8. Endpoint residual-density lemma for the unrestricted family

At `beta=4/7`,

\[
P=N^{4/7},
\qquad
R=N^{1/7},
\qquad
G=N^{5/14}.
\tag{8.1}
\]

The prescribed-window endpoint G817 has the crucial residual first moment

\[
\sum_{r\in\mathcal R_{7,\mathrm{prescribed}}}|a_r|
\ll R L^{-7+o(1)}.
\tag{8.2}
\]

There is no corresponding `L^{-7}` bound for the unrestricted union. The relevant elementary whole-family bound is as follows.

### Lemma G860.A — fixed-seven-prime shell mass

For `R` sufficiently large,

\[
A_7(R)
:=
\#\{R\le r<2R:\mu^2(r)=1,\Omega(r)=7\}
\ll
\frac{R(\log\log R)^6}{\log R}.
\tag{8.3}
\]

### Proof

For each such `r`, let `p=P^+(r)` be its largest prime factor and put `m=r/p`. Since `r` is squarefree with seven prime factors,

\[
\mu^2(m)=1,
\qquad
\Omega(m)=6,
\qquad
m\le 2R^{6/7}.
\tag{8.4}
\]

For a fixed `m`, the prime `p` lies in

\[
R/m\le p<2R/m.
\tag{8.5}
\]

Because `m<=2R^{6/7}`, the lower endpoint in (8.5) is `\gg R^{1/7}`, so the elementary Chebyshev prime upper bound gives

\[
\#\{p:\text{(8.5)}\}
\ll \frac{R}{m\log R}.
\tag{8.6}
\]

Dropping the condition that `p` be larger than every prime of `m` only enlarges the count. Therefore

\[
A_7(R)
\ll
\frac{R}{\log R}
\sum_{\substack{m\le2R^{6/7}\\\mu^2(m)=1,\Omega(m)=6}}
\frac1m.
\tag{8.7}
\]

Expanding each squarefree six-prime `m` by its unordered prime factors gives

\[
\sum_{\mu^2(m)=1,\Omega(m)=6}\frac1m
\le
\frac1{6!}
\left(\sum_{q\le2R}\frac1q\right)^6.
\tag{8.8}
\]

The standard elementary Chebyshev bound `pi(x)<<x/log x`, followed by partial summation, gives

\[
\sum_{q\le x}\frac1q\ll\log\log x.
\tag{8.9}
\]

For completeness, the required Chebyshev upper estimate follows from the usual binomial-coefficient argument for `theta(x)<<x`; no prime number theorem is needed. Equations (8.7)--(8.9) prove (8.3).

\[
\boxed{\text{Lemma G860.A proved.}}
\]

Since `log R=(1/7)L` at the endpoint,

\[
A_7(R)\ll R L^{-1+o(1)}.
\tag{8.10}
\]

The fixed-depth residual coefficients in the maintained packet add at most `L^{o(1)}` after the separately counted restoration factors, so (8.10) is the available unrestricted residual-density ledger.

This agrees with the scale-entropy picture: seven fixed positive-power windows contribute seven inverse logarithms, but allowing six independent scale coordinates and summing them positively consumes six of those logarithms. Subpower-factor cells certainly do not restore the missing six logs.

---

## 9. Endpoint Type-I replay: the obstruction is immediate

Give the legal hard-modulus interface the most favorable possible endpoint bookkeeping: **zero additional fixed-log cost**, as in G817's concrete endpoint separation. Thus any failure below cannot be blamed on an imprecise G815 polylogarithm.

Let

\[
U=V=L^u,
\qquad u>0.
\tag{9.1}
\]

At `beta=4/7`,

\[
P^{3/2}R=N.
\tag{9.2}
\]

The G817 source-normalized Type-I ledger consists of:

- residual density;
- `+1` logarithm from the physical hard `Lambda(n)` modulus against the short-Kloosterman completion;
- the frozen equality linear restoration budget `+3`;
- the synthetic short-factor first moment `U=L^u`.

For prescribed windows this gives `-7+1+3+u=u-3`. Replacing only the residual density by the unrestricted bound (8.10) gives

\[
\boxed{
\mathcal T_I^{\rm unres}
\ll
N L^{-1+1+3+u+o(1)}
=N L^{u+3+o(1)}.
}
\tag{9.3}
\]

For every fixed `u>0`, (9.3) is much larger than the target `N/L`.

Thus the endpoint already fails to be certified on the Type-I side. This is a failure of the current **upper-bound architecture**, not a lower bound for the physical packet and not an impossibility theorem for all future methods.

---

## 10. Endpoint Type-II replay and optimization

For completeness, repeat the worst G817 Type-II `W4` logarithmic branch.

The source-normalized fixed-log contributions are:

- unrestricted residual density: `-1`;
- equality linear restoration: `+3`;
- divisor/completion amplitude replay: `+7/2`;
- hard-`Lambda(n)` weighted Cauchy: `+1/2`;
- physical giant-prime projector on the short `Lambda(s)` factor: `-1`;
- critical Irving power-to-log gain at `S=U=L^u`: `-u/4`.

Hence

\[
\boxed{
\mathcal T_{II}^{\rm unres}
\ll
N L^{5-u/4+o(1)}.
}
\tag{10.1}
\]

The two endpoint exponents are therefore

\[
e_I(u)=u+3,
\qquad
e_{II}(u)=5-u/4.
\tag{10.2}
\]

Balancing them gives

\[
u+3=5-u/4
\quad\Longrightarrow\quad
\boxed{u=8/5},
\tag{10.3}
\]

and then

\[
\boxed{
e_I=e_{II}=23/5.
}
\tag{10.4}
\]

This is exactly six logarithmic powers worse than the prescribed-window G817 optimum

\[
-7/5+6=23/5.
\tag{10.5}
\]

Thus the `O(L^6)` scale freedom is harmless in the fixed-power interior but fatal to the known endpoint logarithmic margin.

No choice of `u` makes both (9.3) and (10.1) `o(N/L)`.

**Classification:** `proved no-promotion statement for the current endpoint ledger`; not an impossibility theorem for a future coherent cross-scale estimate.

---

## 11. Prime powers, centering and exceptional hard moduli

The unrestricted scale partition creates no new fixed-power cleanup problem.

### Giant-prime proper powers

The inherited proper-power exponent is

\[
\beta+\lambda+\frac\nu2
=2\beta-\frac14.
\tag{11.1}
\]

At the endpoint,

\[
2\cdot\frac47-\frac14
=\frac{25}{28}<1.
\tag{11.2}
\]

Hence proper giant-prime powers remain fixed-power negligible, even after multiplying by `L^6`.

### Principal centering

The `1/(n-1)` correction in the exact centered hard-prime kernel loses a full hard-modulus factor and remains fixed-power negligible after all unrestricted scale restoration.

### Hard primes dividing the fixed target

On the active ranges, `|h|<<H L^B<P`. Thus a hard prime `n~P` dividing `Nh` but not `h` must divide the fixed target `N`. There is at most one such hard prime in a box above `N^{1/2}`; the maintained nonprincipal reassembly treats this as an exceptional lower-dimensional layer.

### Sign chronology

The physical residual `mu(r)=-1` is retained through the exact one-count/Vaughan grouping and is discarded only when the positive Irving norm/absolute estimate is taken. `kappa` and root-number data follow the same inherited chronology. No erased sign is recreated to claim endpoint cancellation.

---

## 12. Precise range statement

Under the task's **certified G815-type interface assumption**:

| Beta regime | G860 status |
|---|---|
| `K compactly contained in (9/16,4/7)` | **CERTIFIED CONDITIONAL COMPONENT DELETION**: unrestricted squarefree `Omega(r)=7`, including subpower factors, is `N^{1-c_K} polylog` |
| `beta=4/7`, one fixed prescribed seven-window cell with G817 hypotheses | repaired endpoint result may apply to that fixed cell |
| `beta=4/7`, full unrestricted squarefree `Omega(r)=7` union | **NOT CERTIFIED / OPEN**; six scale degrees destroy the known endpoint log margin |
| fixed `beta>4/7` | **NO** in this Vaughan–Irving architecture; Type I is fixed-power supercritical |
| `beta=9/16` | no claim; inherited strict lower boundary |

The central positive output is therefore

\[
\boxed{
\text{full unrestricted squarefree }\Omega(r)=7
\text{ is deleted for every }K\Subset(9/16,4/7)
}
\]

provided the hard-modulus interface is genuinely certified.

The central endpoint output is

\[
\boxed{
\text{hard-modulus repair does not by itself upgrade the full unrestricted family to }\beta=4/7.
}
\]

---

## 13. Claim classification

### `proved_lemma` in G860

- unique ordered factorization and exact one-count dyadic partition for squarefree `Omega(r)=7`;
- `O(L^6)` scale entropy;
- inclusion of subpower-factor cells;
- compatibility of a genuinely legal G815-type hard-`n` separation with multiplication by a canonical residual cell selector;
- Type-I/II exponent formulas and the uniform compact interior margins;
- elementary shell bound `A_7(R)<<R(loglog R)^6/log R`;
- endpoint log replay `e_I=u+3`, `e_II=5-u/4`, optimum `u=8/5`, value `23/5`;
- fixed-power supercriticality above `4/7` in the current Type-I architecture.

### `conditional`

- the positive unrestricted interior component theorem, because `tasks/G860.md` explicitly asks G860 to assume a **genuinely certified G815-type interface**. Actual G815 is frozen/hash-valid and supplies the candidate repair, but its own result requests a fresh hostile integration replay before global promotion.

### `literature`

- Irving's primary Type-I/II Kloosterman-fraction estimates and Vaughan reduction, read directly from the primary source and status-checked current.

### `open`

- hostile/global certification of the exact G815 repair if not already supplied elsewhere by the parent;
- the full unrestricted squarefree `Omega(r)=7` endpoint `beta=4/7`;
- any fixed `beta>4/7` improvement by a different method;
- the whole U1 equality packet;
- binary Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
