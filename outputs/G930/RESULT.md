# G930 RESULT — arithmetic cancellation in the G876 cross-modulus Möbius operator

Date: 2026-09-01 (+08:00)  
Logical session: `s_15f2e035677a3e5b308b295e`

## Verdict

\[
\boxed{\textbf{EXACT PRIMITIVE-CONDUCTOR DIAGONALIZATION + SHARP POSITIVE-DISPERSION NO-GO}}
\]

but

\[
\boxed{\textbf{NO UNRESTRICTED NEW NEGATIVE LOGARITHM IS PROVED.}}
\]

G930 starts from the exact common physical matrix produced by frozen G876,

\[
\mathscr A_{N,j}(p_1,p_2)
=
\sum_{d}^{\rm sf}
\mu(d)W_d
\left(
1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}
\right),
\tag{930.1}
\]

with one fixed sufficiently large adversarial even target `N`, the exact physical one-count/descendant state frozen, and the cross-`d` Möbius sign still linear.

The new result is an exact arithmetic diagonalization of the natural CRT-uniform cross-level covariance. It identifies precisely where cross-`d` Möbius cancellation can occur and proves that the hard near-primitive dyadic block is immune to that mechanism after a positive dispersion square.

Let `D` be a finite family of odd squarefree moduli and let

\[
L_{\mathcal D}:=\operatorname{lcm}_{d\in\mathcal D}d.
\]

Assume `(N,L_D)=1`. For `x` uniformly distributed on the reduced residue group `U_{L_D}`, define

\[
\Delta_d(x;N):=1_{x\equiv N\pmod d}-\frac1{\phi(d)},
\qquad
S_W(x):=\sum_{d\in\mathcal D}\mu(d)W_d\Delta_d(x;N).
\tag{930.2}
\]

For odd squarefree `r`, write

\[
\phi^*(r):=\#\{\text{primitive Dirichlet characters mod }r\}
=\prod_{p\mid r}(p-2).
\tag{930.3}
\]

Then G930 proves the exact identity

\[
\boxed{
\frac1{\phi(L_{\mathcal D})}
\sum_{x\in U_{L_{\mathcal D}}}|S_W(x)|^2
=
\sum_{\substack{r>1\\r\mid L_{\mathcal D}}}^{\rm sf}
\frac{\phi^*(r)}{\phi(r)^2}
\left|
\sum_{\substack{b\ge1\ {\rm sf}\\(b,r)=1\\rb\in\mathcal D}}
\frac{\mu(b)}{\phi(b)}W_{rb}
\right|^2.
}
\tag{930.4}
\]

This is the main G930 theorem.

It has four immediate consequences.

### 1. Coprime cross-modulus CRT main terms vanish exactly

For two squarefree moduli `d,e`, put `g=(d,e)`. Exact reduced-residue counting gives

\[
\boxed{
\mathbb E_{x\in U_{[d,e]}}
\Delta_d(x;N)\Delta_e(x;N)
=
\frac1{\phi([d,e])}
-
\frac1{\phi(d)\phi(e)}
=
\frac{\phi(g)-1}{\phi(d)\phi(e)}.
}
\tag{930.5}
\]

Hence

\[
(d,e)=1
\quad\Longrightarrow\quad
\boxed{\mathbb E\,\Delta_d\Delta_e=0.}
\tag{930.6}
\]

Thus centering already kills the entire ideal CRT main covariance on coprime level pairs. Any remaining coprime-pair contribution in the actual prime-product packet is a genuine distribution error, not a missed main term.

### 2. The common-gcd Möbius sign disappears

Write

\[
d=ga,\qquad e=gb,
\qquad (a,b)=(a,g)=(b,g)=1.
\]

Because the moduli are squarefree,

\[
\mu(d)\mu(e)=\mu(a)\mu(b).
\tag{930.7}
\]

Therefore the signed ideal pair kernel is

\[
\boxed{
\mu(d)\mu(e)
\mathbb E(\Delta_d\Delta_e)
=
\mu(a)\mu(b)
\frac{\phi(g)-1}{\phi(g)^2\phi(a)\phi(b)}.
}
\tag{930.8}
\]

The factor `mu(g)` has been squared away exactly. There is no Möbius cancellation available in the shared divisor itself. Any signed cancellation on the noncoprime main kernel must come from the residual quotients `a,b`.

### 3. Cross-`d` Möbius cancellation survives only in the character-induction lift

In (930.4), the entire freedom to cancel different physical moduli with the same primitive conductor `r` is the inner coefficient

\[
\boxed{
B_r(W):=
\sum_{\substack{b\ge1\ {\rm sf}\\(b,r)=1\\rb\in\mathcal D}}
\frac{\mu(b)}{\phi(b)}W_{rb}.
}
\tag{930.9}
\]

The outer sign `mu(r)` has disappeared from the positive second moment. This is the exact covariance-level version of the primitive-character factorization found in frozen G791.

Thus the statement “sum over `d` before taking a norm so that `mu(d)` cancels” is too coarse. Once the CRT-uniform covariance is diagonalized, cancellation is possible only between **different inducing lifts `b` of one fixed primitive conductor `r`**. There is no cancellation between distinct primitive conductors after the positive orthogonality step.

### 4. The standard odd dyadic top shell has an exact primitive `b=1` floor

Suppose

\[
\mathcal D\subset[Q,2Q]
\]

consists of odd squarefree moduli. If `r=d\in\mathcal D`, then any squarefree `b>1` coprime to `r` is odd and hence `b\ge3`; therefore

\[
rb\ge3Q>2Q.
\]

So the `r=d` term in (930.9) has **only** the lift `b=1`, and

\[
B_d(W)=W_d.
\tag{930.10}
\]

Consequently (930.4) gives the exact positive lower floor

\[
\boxed{
\frac1{\phi(L_{\mathcal D})}
\sum_{x\in U_{L_{\mathcal D}}}|S_W(x)|^2
\ge
\sum_{d\in\mathcal D}
\frac{\phi^*(d)}{\phi(d)^2}|W_d|^2.
}
\tag{930.11}
\]

Moreover, for every odd squarefree `d`,

\[
\frac{d\phi^*(d)}{\phi(d)^2}
=
\prod_{p\mid d}
\frac{p(p-2)}{(p-1)^2}
=
\prod_{p\mid d}
\left(1-\frac1{(p-1)^2}\right).
\tag{930.12}
\]

The infinite product

\[
c_*:=\prod_{p\ge3}
\left(1-\frac1{(p-1)^2}\right)
\tag{930.13}
\]

converges to a positive constant because `sum_p (p-1)^(-2)<infinity`. Hence

\[
\boxed{
\frac{\phi^*(d)}{\phi(d)^2}\ge\frac{c_*}{d}
}
\tag{930.14}
\]

uniformly on odd squarefree `d`. Therefore

\[
\boxed{
\mathbb E_{U_{L_{\mathcal D}}}|S_W|^2
\ge
\frac{c_*}{2Q}
\sum_{d\in\mathcal D}|W_d|^2.
}
\tag{930.15}
\]

This is a genuine structural floor. On a full dyadic family with unit-size shell weights, the CRT-uniform dispersion norm is of constant order; the cross-level Möbius sign does not even give a logarithmic contraction on this primitive top block.

The conclusion is not that the original **linear** fixed-target sum (930.1) cannot cancel. It is sharper and narrower:

> any strategy whose decisive new step is to replace the physical `jp_1p_2` family by its CRT-uniform main and then take a positive second moment / large-sieve / Hilbert norm over the cross-`d` family is already saturated by the isolated primitive `b=1` block.

Accordingly G930 does not obtain the requested new negative logarithm from direct positive dispersion.

The surviving theorem must instead exploit genuinely non-positive cross-primitive-conductor interaction **before** character orthogonality/positive squaring, or exploit arithmetic information in the actual prime-product distribution error which is not present in the CRT-uniform model.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency gate and evidence chronology

G930 is not STRICT BLIND.

At the dependency gate the following controlling project outputs were frozen/read-only and their declared SHA-256 values matched the actual files:

```text
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  outputs/G876/RESULT.md
28299184bf3433bd08ef1ca9f6caacf7791670a7adff25ee997928a14a0b1d76  outputs/G711/RESULT.md
f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453  outputs/G791/RESULT.md
ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b  outputs/G871/RESULT.md
4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1  outputs/G878/RESULT.md
a8d8f6c274473198dc89cb630154fa287135a77167b96083cd8cddf806f73b2f  outputs/G874/RESULT.md
```

The new proof below uses G876 only for the exact common-physical operator (930.1), and uses G791/G711 as consistency/provenance checks for the interpretation of the induction lift and the fixed-`Omega` sign guardrail. G871/G878 supply the already-frozen diagonal-saturation context; G874 only records that some composite hard-active shell families are already deleted and need not be re-proved here.

No unfinished sibling result is used positively.

No new external theorem is used positively in G930. The main identities are finite CRT/Dirichlet-character algebra, so no current/correction/withdrawal literature check is required for a new imported theorem.

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`e4433ae24d0bfdc9cd7c7c3906e8de028eee30ebd2b9ffbc1834ac353c17b319`.

---

## 2. Exact G876 object and what G930 is allowed to spend

Freeze one legal physical G876 descendant cell and write

\[
x=jp_1p_2.
\]

The theorem-facing level sum is

\[
S_W(x)
=
\sum_{d\in\mathcal D}
\mu(d)W_d
\left(1_{d\mid N-x}-\frac1{\phi(d)}\right).
\tag{930.16}
\]

The coefficient `W_d` is shorthand only for the exact already-fixed shell/localizer/descendant coefficient. G930 never duplicates the physical `mu(d)` sign inside `W_d`.

At this chronology:

- the common physical prime coordinates have already been identified by G876;
- no separate level norm has yet erased `mu(d)`;
- the centered principal character has already been removed through the `1/phi(d)` subtraction;
- all target/unit/one-count masks remain inherited.

G930 asks whether arithmetic cancellation of the remaining `mu(d)` can be extracted by a direct large-sieve/dispersion/trace estimate.

The first natural object in any such positive dispersion route is the cross-level covariance of the centered projectors. Sections 3--6 compute it exactly.

---

## 3. Exact two-level CRT covariance

Fix odd squarefree `d,e` and put

\[
g=(d,e),\qquad \ell=[d,e].
\]

Because `N` is a unit modulo the legal levels, reduction

\[
U_\ell\longrightarrow U_d
\]

is surjective with constant fiber size. Therefore

\[
\mathbb P_{x\in U_\ell}(x\equiv N\pmod d)=\frac1{\phi(d)}.
\tag{930.17}
\]

Similarly, simultaneous congruence modulo `d` and `e` is exactly congruence modulo `ell`, so

\[
\mathbb P(x\equiv N\pmod d,\ x\equiv N\pmod e)
=\frac1{\phi(\ell)}.
\tag{930.18}
\]

Expanding the centered product gives

\[
K(d,e)
:=\mathbb E\,\Delta_d\Delta_e
=
\frac1{\phi(\ell)}-\frac1{\phi(d)\phi(e)}.
\tag{930.19}
\]

For squarefree `d,e`, Euler multiplicativity gives

\[
\phi(d)\phi(e)=\phi(g)\phi(\ell).
\tag{930.20}
\]

Thus

\[
\boxed{
K(d,e)=\frac{\phi(g)-1}{\phi(d)\phi(e)}.
}
\tag{930.21}
\]

This proves (930.5)--(930.6).

### Interpretation

- If `d,e` are coprime, their centered congruence projectors are exactly orthogonal in the CRT-uniform model.
- All ideal off-diagonal covariance is carried by shared prime factors.
- Thus the `1+P^2/[d,e]` deterministic overlap bound in G876 contains a much sharper centered statement at the main-term level: the coprime main covariance is not merely small; it is zero.

This is useful, but it does not yet give a logarithm, because the shared-factor and diagonal sectors remain.

**Classification:** new `proved_lemma`.

---

## 4. Shared-gcd Möbius arithmetic

Write

\[
d=ga,\qquad e=gb
\]

with pairwise coprime squarefree `g,a,b`. Then

\[
\mu(d)=\mu(g)\mu(a),
\qquad
\mu(e)=\mu(g)\mu(b),
\]

so

\[
\boxed{\mu(d)\mu(e)=\mu(a)\mu(b).}
\tag{930.22}
\]

Substituting (930.21) and

\[
\phi(d)\phi(e)=\phi(g)^2\phi(a)\phi(b)
\]

gives (930.8).

This exact identity rules out the most naive version of “common factor oscillation”: the shared gcd `g` is precisely the coordinate on which the two level signs agree, and hence its Möbius sign squares to `+1`.

For large shared gcd, any gain must therefore be geometric/sparse or come from residual quotients; there is no free `mu(g)` cancellation.

For small shared gcd, one may hope to exploit `mu(a),mu(b)`, but Section 5 shows that the exact organization of that cancellation is more naturally the primitive-conductor lift `b=d/r`.

**Classification:** new exact sign ledger.

---

## 5. Primitive-conductor diagonalization theorem

The identity (930.4) can be proved either by Dirichlet-character induction or directly from the pair kernel. Both derivations are useful.

### 5.1 Character derivation

On the unit face,

\[
\Delta_d(x;N)
=
\frac1{\phi(d)}
\sum_{\substack{\chi\ (\mathrm{mod}\ d)\\\chi\ne\chi_0}}
\chi(x)\overline{\chi(N)}.
\tag{930.23}
\]

Every character modulo squarefree `d` is induced from a unique primitive character of conductor

\[
r\mid d.
\]

Write

\[
d=rb,
\qquad (r,b)=1.
\]

For units `x,N`, the induced character has the same value as its primitive source, and

\[
\frac{\mu(d)}{\phi(d)}
=
\frac{\mu(r)}{\phi(r)}
\frac{\mu(b)}{\phi(b)}.
\tag{930.24}
\]

Therefore

\[
\boxed{
S_W(x)
=
\sum_{\substack{r>1\\r\mid L_{\mathcal D}}}^{\rm sf}
\frac{\mu(r)}{\phi(r)}B_r(W)
\sum_{\chi^*\ (\mathrm{mod}\ r)}^*
\chi^*(x)\overline{\chi^*(N)}.
}
\tag{930.25}
\]

Distinct primitive characters, including those with different primitive conductors, induce distinct characters on `U_{L_D}`. Character orthogonality therefore gives

\[
\frac1{\phi(L_D)}\sum_{x\in U_{L_D}}|S_W(x)|^2
=
\sum_{r>1}
\frac{|B_r(W)|^2}{\phi(r)^2}
\sum_{\chi^*\ (r)}^*1.
\]

The last count is `phi*(r)`, proving (930.4).

### 5.2 Pair-kernel derivation

All characters modulo `g` are partitioned by primitive conductor. Hence

\[
\phi(g)=\sum_{r\mid g}\phi^*(r)
\tag{930.26}
\]

and therefore

\[
\phi(g)-1
=
\sum_{\substack{r\mid g\\r>1}}\phi^*(r).
\tag{930.27}
\]

Substitute (930.27) in (930.21), expand the signed quadratic form, and reorder by `r`:

\[
\begin{aligned}
&\sum_{d,e}
\mu(d)\mu(e)W_d\overline{W_e}K(d,e)\\
&=
\sum_{r>1}\phi^*(r)
\left|
\sum_{\substack{d\in\mathcal D\\r\mid d}}
\frac{\mu(d)}{\phi(d)}W_d
\right|^2\\
&=
\sum_{r>1}
\frac{\phi^*(r)}{\phi(r)^2}
\left|
\sum_{\substack{b\ge1\ {\rm sf}\\(b,r)=1\\rb\in\mathcal D}}
\frac{\mu(b)}{\phi(b)}W_{rb}
\right|^2,
\end{aligned}
\tag{930.28}
\]

because the outer `mu(r)` has modulus one. This is again (930.4).

### Structural meaning

Equation (930.4) is stronger than saying a positive norm is “sign blind.” It identifies the exact quotient coordinate in which sign survives before positivity:

\[
\boxed{\text{cross-level Möbius cancellation }\Longleftrightarrow
\text{ cancellation among induction lifts }b=d/r\text{ at fixed primitive }r.}
\tag{930.29}
\]

This is precisely the coordinate already exposed linearly by frozen G791. G930 proves that it is also the canonical diagonal coordinate of the CRT-uniform covariance.

**Classification:** main new `proved_lemma`.

---

## 6. Dyadic primitive-conductor floor

The hard G876 top shell is odd and dyadic. For

\[
Q\le d\le2Q
\]

and any odd squarefree lift `b>1`, one has `b>=3`. Hence a primitive conductor `r=d` cannot lift to a second modulus of the same shell.

Thus every top primitive conductor contributes an independent square

\[
\frac{\phi^*(d)}{\phi(d)^2}|W_d|^2
\]

to (930.4), proving (930.11).

The uniform lower factor (930.14) follows from (930.12). The positivity of `c_*` is elementary: for `0<u_p<1/4` with `u_p=(p-1)^{-2}`, convergence of `sum_p u_p` implies convergence of `sum_p |\log(1-u_p)|`, so the product has a nonzero positive limit.

Therefore, for any shell coefficient vector,

\[
\boxed{
\|S_W\|_{L^2(U_{L_D})}^2
\ge
\frac{c_*}{2Q}\|W\|_{\ell^2(\mathcal D)}^2.
}
\tag{930.30}
\]

This lower bound is insensitive to the phases of `W_d`. It is a stable primitive-conductor floor, not a diagnostic artifact.

### Relation to the M2 logarithmic ledger

Frozen G871/G878 show that the actual fixed-level centered semiprime fourth moment has a natural diagonal floor of two prime-density logarithms. Frozen G876/G711 show that after the relevant square root only one prime-density logarithm remains, and the Route125 physical coefficient consumes it.

Equation (930.30) locates that saturation more precisely in the cross-level arithmetic: the positive dispersion floor is the **full primitive-conductor `b=1` block**. Cross-level Möbius cancellation in longer induction lifts cannot remove it.

This is why a stronger positive large sieve over all `d` is not the right successor merely because it is “cross-modulus.” If it diagonalizes/orthogonalizes primitive characters first, it hits (930.30).

**Classification:** exact lower-floor theorem + frozen scale interpretation.

---

## 7. What the exact coprime cancellation does and does not buy

Equation (930.6) is genuinely useful. It means that after an exact dispersion expansion, one may write the physical pair covariance schematically as

\[
C_{d,e}^{\rm phys}
=
T\,K(d,e)+E_{d,e},
\tag{930.31}
\]

where `T` is the relevant positive physical mass and `E_{d,e}` is the deviation from CRT-uniform distribution, provided the exact unit/mask weighting has first been normalized appropriately.

Then:

- on `(d,e)=1`, `K(d,e)=0`, so the whole physical covariance is an error term;
- on `(d,e)>1`, the uniform main is explicit and can be organized by primitive conductor using (930.4);
- the near-primitive `r=d` part of that uniform main has the positive floor (930.30).

Therefore a future dispersion theorem can profitably target the **coprime physical error matrix** `E_{d,e}`. But a theorem which proves merely that `E` is small compared with the CRT-uniform main would not solve G930: it would actually confirm the primitive floor rather than cancel it.

To beat the logarithmic wall, one needs either

1. a non-positive linear cancellation between distinct primitive conductors before the covariance is squared; or
2. a very special signed interaction between the physical distribution error and the primitive main block, proved for the actual `jp_1p_2` coefficients.

No such theorem is proved here.

**Classification:** exact reduction / open analytic successor.

---

## 8. Arbitrary-weight gauge no-go, now on the common CRT space

Frozen G876 proves a direct-sum gauge no-go: while levels remain orthogonal, inserting `mu(d)` is a block-unitary phase change.

There is a related common-space statement. Define the CRT covariance matrix

\[
K=(K(d,e))_{d,e\in\mathcal D}.
\]

Let

\[
D_\mu=\operatorname{diag}(\mu(d)).
\]

Then the signed quadratic form is

\[
W^*D_\mu K D_\mu W.
\tag{930.32}
\]

Since `D_mu` is unitary on a squarefree family,

\[
D_\mu K D_\mu
\]

has exactly the same spectrum as `K`. Thus no operator norm theorem uniform over arbitrary coefficient vectors `W` can gain from inserting `mu(d)` even after the levels have been identified through the common CRT probability space.

Equation (930.4) says more: it exhibits the exact spectral decomposition responsible for this invariance and isolates the physical induction-lift coordinate.

This does **not** forbid a theorem for the one special physical coefficient vector supplied by Goldbach. It forbids treating that vector as arbitrary and still claiming a Möbius gain from the operator norm itself.

**Classification:** exact common-space gauge theorem.

---

## 9. Fixed `Omega` and Ramaré/divisor-switching guardrails

Frozen G711 proves that for squarefree `d`,

\[
\mu(d)=(-1)^{\omega(d)},
\]

so on a fixed `omega(d)=k` sector the Möbius sign is constant. G930's primitive floor makes the consequence immediate: a proof which first partitions the top primitive shell by fixed `Omega` and treats each sector positively has no internal Möbius cancellation left.

Frozen G791 also proves two relevant no-free-lunch identities:

- the self-dual hard divisor shell `d~Q`, `|N-jp_1p_2|~Q^2` is not shortened by divisor switching;
- Ramaré's apparent `1/log d` is exactly paid back by the one-count designated-prime partition if the relative prime-divisor pieces are treated positively.

G930 does not repeat those arguments. The new diagonalization explains why they cannot rescue a positive dispersion square: the isolated `b=1` primitive mode has neither a long induction lift nor a second copy of the Möbius sign to average.

**Classification:** frozen guardrails + new compatibility statement.

---

## 10. Sharp successor theorem after G930

The G930 result rules out a large class of “sum over levels, then square, then use a stronger large sieve” approaches as sources of the missing logarithm on the full top shell.

The minimal live arithmetic theorem is now the **near-primitive signed cross-conductor theorem**.

Freeze all exact legal G876/G791 descendant labels and retain the top induction-lift slice

\[
b=1,
\qquad r=d\asymp Q.
\]

For some fixed `delta>0`, prove before any positive primitive-conductor orthogonality that

\[
\boxed{
\left|
\sum_{j\asymp J}
\sum_{p_1,p_2\asymp P}
A_{j,p_1,p_2}
\sum_{\substack{r\asymp Q\\r\ {\rm odd\ sf}}}
\mu(r)W_r
\left(
1_{r\mid N-jp_1p_2}-\frac1{\phi(r)}
\right)
\right|
\ll
Q^2L^{-2-\delta}
}
\tag{930.33}
\]

with the exact G876 normalization/restoration ledger attached. The `L^{-2}` notation records the two natural prime densities in the same convention as G876/G711; only the extra fixed `L^{-delta}` is new.

Equivalent acceptable forms are:

1. a genuinely non-diagonal relative trace coupling distinct primitive conductors `r_1!=r_2` **before** spectral Cauchy;
2. a signed dispersion theorem for the coprime physical error matrix together with a mechanism that controls/cancels the primitive main floor;
3. a direct fixed-target Möbius divisor theorem for the physical triple product `jp_1p_2` which never passes through a positive primitive-character norm;
4. a shifted-product theorem strong enough to evaluate the relevant nonzero physical correlations with the required signed error.

What is no longer a sufficient formulation:

- a better diagonal large sieve for primitive characters at each `r`;
- an `L^2` theorem which first groups by primitive conductor and then sums the positive squares in (930.4);
- cancellation only in long induction lifts `b`; the top `b=1` family is still present;
- a fixed-`Omega` positive estimate;
- scalar Mertens cancellation in a level variable after the modulus-dependent physical coefficient has been replaced by absolute values.

This target is consistent with the neighboring G931/G932 directions: G931 asks for a genuinely non-diagonal relative trace, while G932 attacks the shifted-product coordinate. G930 supplies the exact arithmetic reason one of those stronger mechanisms is necessary.

---

## 11. Diagnostics

`outputs/G930/CHECKER.py` uses exact rational arithmetic and verifies:

1. the pair covariance formula (930.21) by direct enumeration of reduced residue classes;
2. exact vanishing for coprime level pairs;
3. equality of the direct common-space second moment, the pair-kernel quadratic form, and the primitive-conductor formula (930.4);
4. unitary Möbius gauge invariance of the arbitrary-weight covariance matrix;
5. isolation of the `b=1` primitive floor on several odd dyadic shells;
6. cancellation of the shared gcd Möbius sign in (930.22);
7. constancy of `mu(d)` on fixed `Omega(d)` sectors;
8. the finite identity (930.12).

Recorded output:

```text
PASS pair CRT covariance cases=36
PASS primitive-conductor diagonalization families=3
PASS dyadic b=1 primitive floor modulus-cases=183
PASS shared-gcd Mobius cancellation and fixed-Omega sign cases=81
PASS primitive density factor identity cases=810
G930 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)
```

The computation is diagnostic only. The proofs are the exact CRT/character identities above.

---

## 12. Claim ledger

| Claim | G930 status |
|---|---|
| G876 common physical operator (930.1) | **frozen/hash-valid input** |
| pair CRT covariance formula (930.21) | **NEW PROVED LEMMA** |
| coprime centered CRT main covariance | **EXACTLY ZERO** |
| shared gcd retains a `mu(g)` sign | **NO; it squares away exactly** |
| primitive-conductor diagonalization (930.4) | **NEW MAIN PROVED THEOREM** |
| cross-`d` Möbius cancellation in the positive CRT covariance | **ONLY through induction lift `b=d/r`** |
| outer primitive sign `mu(r)` survives after positive orthogonality | **NO** |
| odd dyadic top `b=1` primitive block can cancel with another modulus in same shell | **NO / EXACTLY ISOLATED** |
| primitive dyadic floor (930.11) | **NEW PROVED LEMMA** |
| uniform bound `phi*(d)/phi(d)^2 >= c*/d` | **PROVED** |
| generic CRT-uniform positive dispersion gives a new negative log | **NO / STRUCTURALLY SATURATED** |
| this proves the original linear G930 sum cannot cancel | **NO; not an impossibility theorem** |
| fixed-`Omega` sector can use varying `mu(d)` | **NO; sign constant** |
| long induction-lift cancellation alone closes top shell | **NO; `b=1` survives** |
| unrestricted G930 `L^-delta` theorem | **OPEN** |
| M2 closed | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
e4433ae24d0bfdc9cd7c7c3906e8de028eee30ebd2b9ffbc1834ac353c17b319  tasks/G930.md
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  outputs/G876/RESULT.md
28299184bf3433bd08ef1ca9f6caacf7791670a7adff25ee997928a14a0b1d76  outputs/G711/RESULT.md
f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453  outputs/G791/RESULT.md
ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b  outputs/G871/RESULT.md
4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1  outputs/G878/RESULT.md
a8d8f6c274473198dc89cb630154fa287135a77167b96083cd8cddf806f73b2f  outputs/G874/RESULT.md
```

No new external theorem is used positively. No target averaging is used. No Lean/lake command is run. No push is performed. G930 writes only under `outputs/G930`.

---

## Parent-facing reusable statement

> **G930 arithmetic-cancellation verdict.** Starting from G876's exact common physical shell `sum_d mu(d)W_d(1_{d|N-jp1p2}-1/phi(d))`, the CRT-uniform cross-level covariance can be computed exactly. For squarefree `d,e` with `g=(d,e)`, the centered pair kernel is `(phi(g)-1)/(phi(d)phi(e))`; in particular it vanishes identically for coprime levels. The shared-gcd Möbius sign does not help: writing `d=ga,e=gb` gives `mu(d)mu(e)=mu(a)mu(b)`, so `mu(g)` squares away. More strongly, the entire signed covariance diagonalizes by primitive conductor:
> `E|S_W|^2 = sum_{r>1} phi*(r)/phi(r)^2 | sum_b mu(b)W_{rb}/phi(b) |^2`.
> Thus cross-level Möbius cancellation survives in a positive dispersion norm only along the character-induction lift `b=d/r`. On the standard odd dyadic top shell `[Q,2Q]`, every full primitive conductor `r=d` has only `b=1`, since any nontrivial odd lift is at least 3. Hence there is an exact positive floor `sum_d phi*(d)/phi(d)^2 |W_d|^2 >= (c*/2Q)sum_d|W_d|^2`, with `c*>0` absolute. This identifies the near-primitive `b=1` block as the arithmetic source of the positive large-sieve/dispersion saturation already seen in G711/G871/G878. Therefore merely summing over levels before a positive CRT/character norm cannot supply the missing negative logarithm. A successful successor must couple distinct primitive conductors non-positively before orthogonality, or prove a special fixed-target theorem for the physical prime-product distribution error that cancels the primitive main floor. No such theorem is proved here. M2 and Goldbach remain open.
