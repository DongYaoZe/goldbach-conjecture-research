# G146 RESULT — adjacent `c`-band recombination gives only fixed Dickman cancellation; it does not shorten the pre-Cauchy parity coefficient

Date: 2026-08-29  
Durable child: `goldbach-g146-260829`  
Logical session: `s_cfb6cf150bc55a84d223d955`

## Executive verdict

**Negative for the proposed fixed-power repair, with one useful structural gain.** G132's prime-only `c` box is not an artificial obstruction that disappears after legally adjoining composite-`c` bands before Cauchy.

There are two different cancellation questions, and separating them is decisive.

1. **At a fixed physical frequency `m=pr=pcd`, there is no Möbius cancellation at all among different prime-divisor representations.** On squarefree support,
   \[
   -\mu(c)\frac{\log d}{\log r}
   =\mu(r)\frac{\log d}{\log r}.
   \]
   Hence every `d|r` term has the same original `mu(r)` sign. If a union `U` of `c` ranges is recombined before Cauchy, its exact coefficient is
   \[
   \boxed{
   \mu(r)W_U(r),\qquad
   W_U(r)=\sum_{d\mid r\atop d\ {m prime},\ r/d\in U}
   \frac{\log d}{\log r},\qquad 0\le W_U(r)\le1.
   }
   \tag{1}
   \]
   Enlarging `U` makes `|W_U(r)|` monotonically larger. Thus there is **no shorter pointwise or Parseval coefficient** to be extracted from adjacent `c` bands. At the full range `W_U=1`, one has simply reconstructed `mu(r)`.

2. **Across different rough integers `r`, the major main does exhibit real parity cancellation.** After hyperbolically recombining the corresponding `D` bands while keeping `pcd` in a macroscopic shell, the relevant `c` main is the rough harmonic Möbius sum
   \[
   H_p(p^u)
   :=\sum_{c\le p^u\atop P^-(c)>p}\frac{\mu(c)}c.
   \]
   For every fixed `u`,
   \[
   \boxed{H_p(p^u)=\rho_D(u)+o(1),}
   \tag{2}
   \]
   where `rho_D` is Dickman's function. Since
   \[
   u\rho_D'(u)=-\rho_D(u-1)<0\qquad(u>1),
   \tag{3}
   \]
   every finite positive rough shell has **negative net Möbius harmonic mass**. Composite `c` states partly cancel the prime states, but the net shell never changes sign.

For the G132 least-prime scale

\[
p\asymp P=N^{1/10},
\]

the condition `d>p` and `pcd\ll N` gives

\[
\boxed{c\ll N/p^2=P^8=N^{4/5}.}
\tag{4}
\]

This is also exactly the endpoint at which all prime-divisor peel terms for a macroscopic `r\asymp P^9` have been restored. Hence `u=8` reconstructs the original parity packet. For every fixed `u<8`, the major cancellation is only a fixed Dickman constant, not an `h(N)^{-1}` saving with `h(N)->infinity`.

Numerically,

\[
\rho_D(8)\approx3.2317\times10^{-8},
\tag{5}
\]

which is strikingly small but still a fixed positive constant. Moreover, if the boundary `c=1` is excluded, then

\[
\sum_{1<c\le p^u\atop P^-(c)>p}\frac{\mu(c)}c
=\rho_D(u)-1+o(1),
\tag{6}
\]

so at `u=8` the positive-`c` tail is approximately `-0.9999999677`, not near zero. The only opposite-sign normalization term is `c=1`. Restoring it is not free: the full Route064 centered state must also restore its physical boundary term (in the clean unique-small-prime sector, the full coefficient is `S(N)-log p+o(1)` for `m=pd`).

Therefore:

\[
\boxed{
\textbf{there is no fixed-power `c` range that recovers genuine asymptotic Möbius cancellation before reconstructing the original parity packet.}
}
\tag{7}
\]

Goldbach remains open.

---

## 1. Exact same-frequency recombination: the signs cannot cancel

The G126 peel is

\[
\mu(r)
=-\frac1{\log r}\sum_{cd=r}\mu(c)\Lambda(d).
\tag{8}
\]

On squarefree `r`, `d` is a prime divisor and `c=r/d`. Therefore

\[
\mu(c)=-\mu(r),
\qquad
-\mu(c)\frac{\Lambda(d)}{\log r}
=\mu(r)\frac{\log d}{\log r}.
\tag{9}
\]

The normalized weights form a probability partition:

\[
\sum_{d\mid r\atop d\ {m prime}}
\frac{\log d}{\log r}=1.
\tag{10}
\]

Now let `U` be any union of adjacent rough `c` bands and group all terms with the same `r`. Then (1) follows exactly. Two consequences are immediate.

### 1.1 No coefficient shortening

If `U_1\subseteq U_2`,

\[
0\le W_{U_1}(r)\le W_{U_2}(r)\le1.
\tag{11}
\]

Thus the absolute coefficient at frequency `pr` does not decrease when more `c` bands are added. Any cross terms created in Parseval by merging distinct `d` representations of the same `r` are nonnegative.

So the hoped-for mechanism

> prime-only coefficient + composite-`c` coefficient = shorter Fourier coefficient

is **refuted exactly**.

### 1.2 Full recombination is exactly the original parity packet

When `U` contains every `r/d` with `d|r` prime, `W_U(r)=1`; hence the grouped coefficient is exactly `mu(r)`. Equivalently,

\[
\sum_{cd=r}\mu(c)\Lambda(d)
=-\mu(r)\log r.
\tag{12}
\]

With G126's Mellin separation,

\[
\sum_{cd=r}\mu(c)c^{-t}\Lambda(d)d^{-t}
=-r^{-t}\mu(r)\log r.
\tag{13}
\]

Thus summing all `c,d` bands is not a parity-breaking identity. It is the inverse of the peel.

---

## 2. The literal G132 box is isolated at fixed `D`

G132 used

\[
P=N^{1/10},\qquad C=N^{3/20}=P^{3/2},\qquad D=N^{3/4}.
\tag{14}
\]

If `D` remains in this dyadic scale and `pcd` remains macroscopic, then

\[
c\ll\frac{N}{PD}\asymp P^{3/2}<P^2.
\tag{15}
\]

Because `P^-(c)>p\asymp P`, every admissible `c>1` is prime. There is no neighboring composite-`c` cell at the same `D` scale.

The first composite `c` states occur only after moving into `c\gtrsim P^2`, which simultaneously forces `d` down to exponent at most `7/10`. Hence a meaningful test must recombine across the hyperbola in both `(C,D)`, not just widen `C` while keeping the G132 `D` block fixed.

---

## 3. Hyperbolic major recombination produces a harmonic Möbius coefficient

Take

\[
p\asymp P=N^\rho,
\]

and let the `C,D` bands move together inside a fixed positive smooth shell `pcd\asymp N`.

The prime `d` has length `\asymp N/(pc)`. On this shell

\[
\log(cd)=(1-\rho+o(1))\log N.
\tag{16}
\]

Thus the leading archimedean dependence on `c` in the major main is

\[
\frac{\mu(c)}c,
\tag{17}
\]

while

\[
\sum_{p\sim P}\frac1p\asymp\frac1{\log P}.
\tag{18}
\]

Suppressing the common Goldbach singular-series factor and the fixed smooth-shell constant, a cumulative `c` range therefore has main scale

\[
\frac{N}{(\log N)(\log P)}
\sum_{c\in U\atop P^-(c)>p}\frac{\mu(c)}c.
\tag{19}
\]

For a single prime-only dyadic `c\asymp N^\kappa`, the last sum is `\asymp-1/(\kappa\log N)`, yielding the `N/(log N)^3` local main found by G132.

This is the legal place where different `Omega(c)` layers can cancel: **in the signed major average over different physical frequencies**, not in the exact coefficient at one frequency.

G131's logarithmic-modulus Siegel--Walfisz result for the rough Möbius coefficient means that these different `c` layers share the same small-denominator rational Goldbach kernel relative to their signed total. Hence no local-factor mismatch invalidates the recombination.

---

## 4. Fixed-depth rough harmonic Möbius sum is Dickman

Define for fixed `u`

\[
H_p(u)
=\sum_{c\le p^u\atop P^-(c)>p}\frac{\mu(c)}c.
\tag{20}
\]

Because every prime factor exceeds `p`, a squarefree `c<=p^u` contains at most `floor(u)` prime factors. Expanding by the number of factors gives a finite alternating sum. Mertens/PNT for reciprocal primes gives, after writing each prime as `ell=p^v`, the limit

\[
\begin{aligned}
H_p(u)
&=F(u)+o_u(1),\\
F(u)
&=
\sum_{k=0}^{\lfloor u\rfloor}
\frac{(-1)^k}{k!}
\int_{v_i>1,\ \sum v_i\le u}
\frac{dv_1\cdots dv_k}{v_1\cdots v_k}.
\end{aligned}
\tag{21}
\]

Differentiating the boundary integrals gives

\[
uF'(u)=-F(u-1),
\qquad F(u)=1\ (0\le u\le1),
\tag{22}
\]

so `F=rho_D`, the Dickman--de Bruijn function. This proves (2) at every fixed depth needed here.

In particular,

\[
\rho_D'(u)<0\qquad(u>1),
\tag{23}
\]

and therefore for every fixed `1<a<b`,

\[
\boxed{
\sum_{p^a<c\le p^b\atop P^-(c)>p}
\frac{\mu(c)}c
=ho_D(b)-\rho_D(a)+o(1)<0.
}
\tag{24}
\]

This gives the exact sign verdict requested by G146:

- semiprime and higher-composite `c` layers do provide genuine partial cancellation of the prime layer;
- nevertheless the **net contribution of every finite whole rough shell still has the prime sign**;
- adjacent positive-`c` shells therefore do not cancel one another at main order.

In the G126 packet the outer minus sign flips (24), so all positive-`c` shells have the same final block-main sign as G132's prime-only survivor.

---

## 5. The `c=1` boundary is the only opposite-sign normalization term

Since `c=1` is the only `p`-rough integer up to `p`,

\[
\sum_{1<c\le p^u\atop P^-(c)>p}\frac{\mu(c)}c
=\rho_D(u)-1+o(1).
\tag{25}
\]

As `u->infinity`, `rho_D(u)->0`. Thus the full positive rough tail tends to `-1`, not to zero.

The missing `+1` is exactly `mu(1)`. In other words, the formal full rough Euler-product cancellation

\[
\prod_{\ell>p}\left(1-\frac1\ell\right)=0
\tag{26}
\]

is `c=1` cancelling the aggregate positive tail. It is not cancellation among successive positive rough bands.

This is particularly important for Route064: `c=1` corresponds to a genuine semiprime boundary state, not to an artificial algebraic constant which can be inserted for free.

---

## 6. Largest `c` range at `P=N^{1/10}`

For a general fixed power `P=N^rho`, the constraints

\[
pcd\ll N,\qquad d>p
\]

give

\[
c\ll N/p^2=P^{1/\rho-2}.
\tag{27}
\]

Hence

\[
\boxed{u_{max}=1/\rho-2.}
\tag{28}
\]

At G132's `rho=1/10`,

\[
\boxed{u_{max}=8.}
\tag{29}
\]

A macroscopic quotient has `r=cd\asymp N/p\asymp P^9`. Since every prime divisor of `r` exceeds `p`, every quotient `c=r/d` is at most `\asymp P^8`. Therefore reaching `c\lesssim P^8` restores **all** prime-divisor terms and gives `W_U(r)=1`.

So the largest range which is still a genuinely partial peel is, for example,

\[
\boxed{p<c\le P^{8-\delta}}
\tag{30}
\]

for any fixed `delta>0`. But on every such fixed range the Dickman residual is a fixed nonzero constant and the pointwise coefficient remains `mu(r)` times a positive weight.

At the endpoint,

\[
\rho_D(8)\approx3.23170795\times10^{-8}.
\tag{31}
\]

The number is tiny enough to tempt a false “power saving” interpretation. It is not one: `rho_D(8)` does not tend to zero with `N`.

To obtain

\[
H_p(p^{u(N)})=o(1)
\]

from Dickman one needs `u(N)->infinity`. Fixed-power geometry forbids that. Making `P=N^{o(1)}` can allow it, but then Route065's rough-parity density tax becomes much larger, and no fixed-`N` minor-arc theorem has been gained merely by this reparametrization.

---

## 7. Why this does not repair G132's `L^2` endpoint

G132's endpoint problem was phase-blind:

\[
\|S_\Lambda\|_2\|G\|_2\asymp N/\log N
\]

on the prime-only cell.

The exact grouping (1) shows that adding composite `c` bands cannot lower the coefficient at a fixed frequency. In fact, for nonnegative dyadic partitions, the partial weight `W_U(r)` increases monotonically to one. Consequently there is no free Parseval gain from the recombination; if anything, the grouped coefficient approaches the denser original rough Möbius packet.

The Dickman effect belongs to the signed mean across **different** frequencies. Turning that mean cancellation into a minor-arc saving would require a phase-sensitive theorem for the exact additive correlation, precisely the kind of pre-Cauchy theorem already isolated by Route070. Buchstab identities alone do not provide it.

Thus G146 does not refute G132's main diagnostic. It sharpens it:

\[
\boxed{
\text{the prime-only box is a local witness of a larger same-sign coefficient family; composite bands do not supply an `L^2` antidote.}
}
\tag{32}
\]

---

## 8. Full Route064 centering at the only possible counterterm

Route064's full centered coefficient is

\[
W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)
\tag{33}
\]

up to arbitrary logarithmic error and the audited prime-power/nonprimitive bookkeeping.

In the clean unique-small-prime sector `m=pr`,

\[
C_{N,\alpha}(pr)
=-\log p-\mathfrak S(N)\mu(r)+o(1).
\tag{34}
\]

For `c=1`, `r=d` is prime, so

\[
C_{N,\alpha}(pd)
=\mathfrak S(N)-\log p+o(1).
\tag{35}
\]

Therefore the `c=1` term which cancels the rough Möbius harmonic normalization also carries the physical `-log p` boundary. It cannot be used as a standalone Möbius counterterm.

For canonical states containing more than one `alpha`-small factor, one must retain the complete `W_high+S mu` state formula rather than extend (34) illegally. Nothing in G146 factor-recenters the Route064 mean.

So even the very small Möbius-core constant `rho_D(8)` is **not** a statement that the entire centered packet has the same small constant.

---

## 9. Relation to exact Buchstab decompositions

Maynard's primary source confirms that roughness indicators admit exact Buchstab decompositions into bounded short and Type-II pieces. G131 likewise proves that the special least-prime coefficient is Buchstab/Type-I/II decomposable.

That is useful theorem-facing structure, but it does not alter either invariant established here:

\[
\text{same frequency: }\mu(r)W_U(r),\quad W_U(r)\ge0,
\tag{36}
\]

and

\[
\text{fixed-depth signed major mean: }\rho_D(u).
\tag{37}
\]

A Buchstab decomposition can expose variables for a future dispersion theorem. It cannot by itself manufacture the missing signed estimate.

---

## 10. Classification

- G132 prime-only sign freezing at fixed `D=N^{3/4}`: **survives; no composite neighbor exists at that fixed `D`**;
- exact partial `c`-range coefficient `mu(r)W_U(r)`: **proved algebraically**;
- coefficient shortening from recombining adjacent `c,d` representations: **refuted**;
- full `c,d` recombination gives a new coefficient: **refuted; it reconstructs `mu(r)`**;
- hyperbolic major `c` weight is harmonic `mu(c)/c`: **proved at the formal/standard major-main normalization level**;
- fixed-depth rough harmonic limit `H_p(p^u)->rho_D(u)`: **proved lemma from finite inclusion-exclusion and PNT/Mertens**;
- composite `c` states partially cancel prime states in the major mean: **proved**;
- a finite whole rough shell changes the net sign: **refuted; its harmonic mass is negative**;
- positive `c` bands alone have zero limiting harmonic mass: **refuted; they tend to `-1`**;
- `c=1` is the opposite-sign normalization term: **proved**;
- largest fixed-power G132-scale exponent ratio under `d>p`: **`u_max=8`**;
- `u=8` is still a genuinely partial parity packet: **refuted on the macroscopic shell; it restores all prime-divisor terms**;
- any fixed `u<8` supplies an unbounded asymptotic saving: **refuted; only a fixed Dickman factor**;
- true Dickman `o(1)` requires `u(N)->infinity`: **proved structurally; fixed-power geometry excludes it**;
- using the `c=1` cancellation without full Route064 centering: **illegal**;
- current Buchstab/Möbius identities close the pre-Cauchy fixed-`N` correlation: **no**;
- Goldbach conjecture: **open**.

---

## 11. Reproducibility and primary provenance

Task-local numerical files:

- `outputs/G146/signed_rough_check.py`;
- `outputs/G146/signed_rough_check.txt`.

They numerically solve the Dickman delay equation and finite-check the rough harmonic sum for moderate prime thresholds. They are illustrative only; the proof of (2) is the finite-depth inclusion-exclusion argument in Section 4.

Primary source reopened directly:

- James Maynard, `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`, especially `lmm:Buchstab` and its rough Type-II applications. Archive SHA-256: `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.

Core workspace provenance:

- G132 RESULT SHA-256 `5F780724D30010DACBF0CA87B7D68B74CF9AFE5C3429402ACF5B012A1B1E3B7B`;
- G131 RESULT SHA-256 `81181DEF0E1930CEE55EBB5F1668B25B1EB733F0D9F33C97AC1C5E8BE477FA42`;
- Route064 centered kernel SHA-256 `95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106`;
- Route070 SHA-256 `1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86`.

## Bottom line

The G132 prime-only cell is locally sign-frozen, but its real significance is not that composite `c` values never appear. They do appear once one moves down the `D` hyperbola, and their alternating Möbius signs genuinely reduce the **major mean**. The exact reduction is governed by Dickman's function.

However, that cancellation has the wrong strength and the wrong location for the desired proof:

- at every fixed frequency the prime-divisor peel terms remain same-sign and the grouped coefficient only grows toward `mu(r)`;
- every finite positive rough `c` shell retains the prime sign in harmonic mean;
- at `p=N^{1/10}` the geometry stops at fixed depth `u=8`, where the Dickman factor is tiny but constant;
- reaching the endpoint also reconstructs the original parity coefficient;
- the only opposite-sign harmonic boundary is `c=1`, which must be restored with its full Route064 physical centering.

So pre-Cauchy `c`-band recombination does **not** supply a fixed-power parity break. Any actual improvement still needs a new phase-sensitive fixed-`N` correlation theorem before the first large Cauchy, or a different regime in which `log C/log P` genuinely tends to infinity and the resulting Route065 density cost is simultaneously overcome.
