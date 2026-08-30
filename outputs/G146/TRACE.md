# G146 TRACE — pre-Cauchy recombination across rough `c`-bands

Date: 2026-08-29  
Durable child: `goldbach-g146-260829`  
Logical session: `s_cfb6cf150bc55a84d223d955`  
Active run: `r_3310f20dca7115873791d876`

## Scope and write discipline

Task: test whether G132's sign-frozen prime-only `c` box is an artifact of over-localization. Recombine adjacent rough `c` ranges before the first large Cauchy, retaining

- the exact prime-divisor Möbius peel;
- the canonical least-prime condition `p=P^-(q)` / `p<P^-(c)`;
- prime `d` and the equality `ab+pcd=N`;
- the complete major-arc main rather than declaring local mains to be errors;
- the original Route064 full centering rather than a factor-restricted recentering.

The requested question is sharper than “does `mu(c)` change sign?”: determine whether a legal recombination actually creates a shorter pre-Cauchy coefficient or an asymptotically vanishing signed main before one has merely reconstructed the original rough Möbius packet.

All project writes made by this child are under `outputs/G146`. No Lean/lake command was run and no push was performed.

## T01 — durable session and LWS binding

Started a new Local Shell MCP logical session in Goal mode:

- session `s_cfb6cf150bc55a84d223d955`;
- run `r_3310f20dca7115873791d876`.

From `D:\Documents\tools\localshell-web-supervisor` executed

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g146-260829 --session-id s_cfb6cf150bc55a84d223d955
```

and obtained

`goldbach-g146-260829 session=s_cfb6cf150bc55a84d223d955`.

## T02 — project inputs and primary source reopened

Directly read and used:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G146.md`;
- `tasks/G126.md` and `outputs/G126/RESULT.md`;
- `outputs/G132/RESULT.md`, `TRACE.md`;
- `outputs/G131/RESULT.md`;
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`;
- `synthesis/PARENT_ROUTE_065_alpha_tradeoff_parity_density.md`;
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`;
- `synthesis/PARENT_ROUTE_073_semiprime_least_prime_Stieltjes_objective.md`;
- `synthesis/PARENT_ROUTE_074_signed_cumulative_Buchstab_LP_target.md`;
- G133 and G140 hostile audits where they bear on whole-packet versus factor-restricted cancellation.

Primary source independently reopened:

- James Maynard, source archive `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.

The exact primary `lmm:Buchstab` was inspected, as were its applications around the rough decomposition in lines 727--741 and 904--908. The lemma decomposes a roughness indicator exactly into bounded short/Type-II pieces. It is a combinatorial identity/range decomposition; it does not assert signed cancellation of the resulting Möbius coefficient. This distinction is essential below.

Selected input SHA-256 values:

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G146.md`: `7AA6CE910D0EC5DBAE38FC4889697CD638490BCA9FB4686ABDC61FCE076931D5`;
- G132 RESULT: `5F780724D30010DACBF0CA87B7D68B74CF9AFE5C3429402ACF5B012A1B1E3B7B`;
- G131 RESULT: `81181DEF0E1930CEE55EBB5F1668B25B1EB733F0D9F33C97AC1C5E8BE477FA42`;
- Route064 centered kernel: `95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106`;
- Route070: `1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86`;
- Route065: `9BFDB069A2AB243E10FC0945BA9B623606EF7B02501C081EE17E83D6E96CF9B3`;
- Maynard source tar: `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.

## T03 — exact starting identity and the first hostile observation

G126 gives the exact squarefree prime-divisor peel

\[
\mu(r)
=-\frac1{\log r}\sum_{cd=r}\mu(c)\Lambda(d).
\tag{3.1}
\]

If `r` is squarefree, every nonzero term has `d|r` prime and `c=r/d`. Hence

\[
-\mu(c)\frac{\log d}{\log r}
=\mu(r)\frac{\log d}{\log r}.
\tag{3.2}
\]

The weights satisfy

\[
\sum_{d\mid r\atop d\ {
m prime}}\frac{\log d}{\log r}=1.
\tag{3.3}
\]

This already answers one possible meaning of “recombine adjacent `c` bands”: **terms which collide at the same physical frequency do not cancel.** They have the same original `mu(r)` sign.

Indeed, for a set `U` of permitted `c` values define, for fixed squarefree `r`,

\[
W_U(r)
:=
\sum_{d\mid r\atop d\ {
m prime},\ r/d\in U}
\frac{\log d}{\log r}.
\tag{3.4}
\]

Then the contribution of all such peel terms at frequency `pr` is exactly

\[
\boxed{
\mu(r)W_U(r),
\qquad 0\le W_U(r)\le1.
}
\tag{3.5}
\]

If `U_1\subseteq U_2`, then

\[
0\le W_{U_1}(r)\le W_{U_2}(r)\le1.
\tag{3.6}
\]

Thus enlarging the `c` union cannot shorten the pointwise coefficient by Möbius cancellation. Its absolute value is monotone nondecreasing. At the full prime-divisor range, `W_U(r)=1` and (3.5) is just the original `mu(r)` coefficient.

This is stronger than the statement that the peel “preserves sign termwise”: it shows that **pre-Cauchy grouping at equal Fourier frequency has nonnegative cross terms in `L^2`**. It can never create an `L^2` gain from cancellation among the `c,d` representations of the same `r`.

## T04 — the literal G132 `D`-block has no composite neighbor

G132's explicit box has

\[
p\asymp P=N^{1/10},\qquad
c\asymp C=N^{3/20}=P^{3/2},\qquad
d\asymp D=N^{3/4}=P^{15/2},
\tag{4.1}
\]

with `pcd` macroscopic.

If `D` is kept in this same dyadic scale, the equality/physical support gives

\[
c\ll \frac{N}{PD}\asymp N^{3/20}=P^{3/2}<P^2.
\tag{4.2}
\]

Under `P^-(c)>p\asymp P`, every admissible `c>1` in this range is prime. Therefore the G132 box is **not** sitting next to a composite-`c` box at fixed `D`: to reach `c\ge P^2`, one must simultaneously move `d` down from exponent `3/4` to at most exponent `7/10`.

So any meaningful G146 recombination is necessarily hyperbolic across both `C` and `D` bands. Merely adjoining neighboring dyadic `C` cells while freezing G132's `D` does nothing.

## T05 — the correct signed main variable after hyperbolic recombination

Now allow `D` to move so that `pcd` remains in one fixed macroscopic physical shell. Take a dyadic top least-prime band

\[
p\asymp P=N^\rho,
\tag{5.1}
\]

and retain a fixed smooth shell `pcd\asymp Y\asymp N`, with the reflected prime side also macroscopic.

On the major arcs, after the ordinary prime-density normalization for the prime `d` and the reflected von Mangoldt factor, the `d` length is `\asymp N/(pc)` and

\[
\frac1{\log(cd)}
=\frac{1+o(1)}{(1-\rho)\log N}
\tag{5.2}
\]

uniformly on a fixed shell because `cd\asymp N/p`.

Hence the signed dependence on `c` in the archimedean major mass is not `sum mu(c)` but

\[
\boxed{
H_p(X):=
\sum_{\substack{c\le X\\P^-(c)>p}}
\frac{\mu(c)}c.
}
\tag{5.3}
\]

The additional `p`-sum has `sum_{p\sim P}1/p\asymp1/log P`, so, suppressing the common singular-series and fixed smooth-shell factor, a cumulative `c` range contributes at scale

\[
\frac{N}{(\log N)(\log P)}H_p(X).
\tag{5.4}
\]

This normalization reproduces G132. In a single prime-only dyadic band `c\asymp C=N^\kappa`,

\[
\sum_{c\asymp C\atop c\ {
m prime}}\frac{\mu(c)}c
=-\frac{\asymp1}{\log C},
\tag{5.5}
\]

so (5.4) is of order `N/(log N)^3` for fixed `rho,kappa`, exactly the local major scale found by G132.

The point of (5.3) is that combining `O(log N)` neighboring dyadic `c` cells creates a fixed-order signed harmonic coefficient. This is where prime/composite parity layers can genuinely cancel in the **major average across distinct `r` values**. It is distinct from the same-frequency coefficient question in T03.

## T06 — fixed-depth rough harmonic Möbius lemma

Let `u>=0` be fixed and define

\[
H_p(u):=
\sum_{\substack{c\le p^u\\P^-(c)>p}}
\frac{\mu(c)}c.
\tag{6.1}
\]

### Lemma

As `p->infinity`, for every fixed `u`,

\[
\boxed{
H_p(u)=\rho_D(u)+o_u(1),
}
\tag{6.2}
\]

where `rho_D` is the Dickman--de Bruijn function characterized by

\[
\rho_D(u)=1\quad(0\le u\le1),
\qquad
u\rho_D'(u)=-\rho_D(u-1)\quad(u>1).
\tag{6.3}
\]

### Direct derivation used here

Because `c` is squarefree and every prime factor of `c` exceeds `p`, a number `c<=p^u` has at most `floor(u)` prime factors. Therefore the sum is a **finite** inclusion-exclusion expansion at fixed `u`:

\[
H_p(u)
=
\sum_{k=0}^{\lfloor u\rfloor}
\frac{(-1)^k}{k!}
\sum_{\substack{\ell_1,\ldots,\ell_k>p\ {
m distinct}\\
\ell_1\cdots\ell_k\le p^u}}
\frac1{\ell_1\cdots\ell_k}.
\tag{6.4}
\]

Mertens/PNT for reciprocal primes gives, for every fixed compact exponent interval,

\[
\sum_{p^a<\ell\le p^b}\frac1\ell
=\log\frac ba+o(1).
\tag{6.5}
\]

Repeated-prime diagonals contribute `o(1)`. Writing `ell_i=p^{v_i}`, the fixed `k` sum converges to

\[
\frac{(-1)^k}{k!}
\int_{\substack{v_i>1\\v_1+\cdots+v_k\le u}}
\frac{dv_1\cdots dv_k}{v_1\cdots v_k}.
\tag{6.6}
\]

Summing the finitely many `k` gives

\[
F(u)=
\sum_{k=0}^{\lfloor u\rfloor}
\frac{(-1)^k}{k!}
\int_{v_i>1,\ \sum v_i\le u}
\frac{d\mathbf v}{v_1\cdots v_k}.
\tag{6.7}
\]

Differentiating the boundary integrals gives

\[
uF'(u)=-F(u-1),
\tag{6.8}
\]

and `F(u)=1` on `[0,1]`; hence `F=rho_D`. This proves (6.2) from classical PNT/Mertens at every fixed depth required here.

No computational experiment is being used as proof of (6.2).

## T07 — every finite rough `c` shell has the prime sign

Dickman's delay equation immediately gives, for every finite `u>1`,

\[
\rho_D'(u)=-\frac{\rho_D(u-1)}u<0,
\tag{7.1}
\]

because `rho_D(v)>0` at every finite `v`.

Consequently, for fixed `1<a<b<infinity`,

\[
\boxed{
\sum_{\substack{p^a<c\le p^b\\P^-(c)>p}}
\frac{\mu(c)}c
=
\rho_D(b)-\rho_D(a)+o(1)<0.
}
\tag{7.2}
\]

This is the decisive hostile sign test.

- On `1<u<2`, only primes occur and the negative sign is obvious; in fact `rho_D(u)=1-log u`.
- Once `u>2`, semiprimes with positive Möbius sign appear and genuinely cancel part of the prime main.
- At larger `u`, all alternating `Omega(c)` layers enter.
- Nevertheless, **the net new shell remains negative for every finite exponent depth**.

Therefore adjacent whole rough `c` bands do not alternate in their total major sign. In the G126 peeled packet there is an outer minus sign, so every positive-`c` shell in (7.2) contributes the same resulting main sign as G132's prime-only box. Composite layers soften that main but never reverse a finite shell.

This is stronger than “the cancellation is incomplete”: no finite logarithmic shell furnishes an opposite-sign net main with which the preceding shell can cancel.

## T08 — `c=1` is the unique opposite-sign boundary

Since there is no `p`-rough integer `1<c<=p`, the positive-`c` cumulative sum is

\[
\sum_{\substack{1<c\le p^u\\P^-(c)>p}}
\frac{\mu(c)}c
=
\rho_D(u)-1+o(1).
\tag{8.1}
\]

As `u->infinity`, `rho_D(u)->0`, so this tends to

\[
-1.
\tag{8.2}
\]

Thus **all positive `c` bands together do not cancel to zero**. Their signed harmonic mass approaches `-1`. The term which cancels that normalization is the omitted boundary

\[
c=1,\qquad \mu(1)=1.
\tag{8.3}
\]

At the Euler-product level this is the familiar limiting statement

\[
\sum_{P^-(c)>p}\frac{\mu(c)}c
=\prod_{\ell>p}\left(1-\frac1\ell\right)=0,
\tag{8.4}
\]

under the natural truncation limit. The cancellation in (8.4) is not a discovery inside the positive `c` bands: it is exactly `c=1` versus the entire positive rough tail.

For the G126 outer sign, positive `c` shells have one sign and `c=1` has the opposite sign. This identifies the only major-main counterterm available from the peel itself.

## T09 — largest fixed-power `c` range for the G132 least-prime scale

Let

\[
p\asymp P=N^\rho,
\qquad pcd\asymp N,
\qquad d>p.
\tag{9.1}
\]

Then necessarily

\[
c\ll\frac{N}{p^2}.
\tag{9.2}
\]

Writing `c<=P^u`, the largest exponent ratio allowed by the geometry is

\[
\boxed{
u_{max}=\frac{1-2\rho}{\rho}=\frac1\rho-2.
}
\tag{9.3}
\]

For the G132 scale `rho=1/10`,

\[
\boxed{
u_{max}=8,
\qquad c\lesssim P^8=N^{4/5}.
}
\tag{9.4}
\]

The endpoint has an exact structural meaning. On a macroscopic `r=cd\asymp N/p\asymp P^9` shell, every prime divisor `d|r` satisfies `d>p`; hence

\[
c=r/d<r/p\asymp P^8.
\tag{9.5}
\]

So once the `c` union reaches the full `P^8` range (with the corresponding `D` bands), **every prime-divisor term in (3.1) has been restored**, and (3.3) reconstructs the original coefficient `mu(r)`.

Therefore:

- the widest proper fixed-power partial peel is `c<=P^{8-delta}` for any fixed `delta>0`, equivalently retaining only prime divisors `d\gtrsim P^{1+delta}`;
- at `u=8` one has reached the original full parity packet on the macroscopic shell;
- there is no fixed `u<8` at which an asymptotically vanishing Möbius coefficient appears.

This directly answers the task's “without reconstructing the original full parity packet” qualification.

## T10 — quantitative size of the largest partial major cancellation

The numerical Dickman values are useful only to show how deceptive the fixed constant can be.

The pure-Python checker `outputs/G146/signed_rough_check.py` solves (6.3) numerically and finite-checks (6.2). It gives

\[
\rho_D(4.5)\approx1.3701177\times10^{-3},
\tag{10.1}
\]

and

\[
\boxed{
\rho_D(8)\approx3.23170795\times10^{-8}.
}
\tag{10.2}
\]

Thus if one includes `c=1` and pushes all the way to the geometric endpoint, the harmonic residual can be numerically tiny. But it is a **fixed positive constant**, independent of `N`, because `u_max=8` is fixed.

For positive `c` alone,

\[
\rho_D(8)-1
\approx -0.999999967683.
\tag{10.3}
\]

So the dramatic cancellation at the full cumulative level is almost entirely `c=1` versus the aggregate positive `c` tail; it is not cancellation among successive positive rough shells.

An `o(1)` harmonic coefficient requires

\[
u=\frac{\log C}{\log P}\to\infty.
\tag{10.4}
\]

That cannot occur for `P=N^{1/10}` under `d>p`. It requires `P=N^{o(1)}` (or a fundamentally different geometry), which is precisely the subpower regime where Route065 shows that the rough-parity density tax becomes much larger.

## T11 — exact coefficient versus major mean: no pre-Cauchy `L^2` saving

The Dickman cancellation in T06--T10 is a cancellation of **major averages over different rough integers**. It must not be misread as a shorter Fourier coefficient.

For a fixed physical frequency

\[
m=pr,
\tag{11.1}
\]

with `p=P^-(m)` and `r` squarefree rough above `p`, a cumulative `c` union gives coefficient

\[
\mu(r)W_U(r)
\tag{11.2}
\]

from (3.5). The sign is fixed. If the Fourier polynomial is grouped by `m`, Parseval contains

\[
\sum_m |W_U(r)|^2\times(\text{positive local weights}).
\tag{11.3}
\]

Enlarging `U` cannot decrease any `|W_U(r)|`. Cross terms between different prime-divisor representations of the same `r` are nonnegative because their signs coincide.

At the full endpoint `u=8`, `W_U(r)=1` and the peel has literally returned to the original rough Möbius coefficient. Therefore the G132 `L^2` endpoint is **not** repaired by this recombination. A phase-sensitive theorem could still exploit cancellation across distinct `m`, but that is exactly the new joint correlation demanded by Route070, not a free gain from Buchstab bookkeeping.

This is the central distinction:

\[
\boxed{
\text{major signed mean can shrink by a fixed Dickman factor;}
\quad
\text{pointwise/Parseval coefficient does not shrink at all.}
}
\tag{11.4}
\]

## T12 — major rational factor is compatible across `Omega(c)` layers

A possible escape would be that prime and composite `c` layers carry different rational local factors and therefore should not be combined by (5.3). This does not occur in the small-denominator major regime.

G131 proves a logarithmic-modulus Siegel--Walfisz property for the rough Möbius sequence with the moving least-prime threshold. Thus, relative to its own signed total, the `c` sequence is equidistributed among reduced residue classes modulo polylogarithmic major denominators.

For a reduced rational `a/q_0`, the prime variables `p,d` and the rough `c` variable are units modulo `q_0` after the standard negligible exceptional local cases. For every unit residue `r`, the number of unit triples `(u,v,w)` with `uvw=r` is `phi(q_0)^2`; hence

\[
\sum_{u,v,w\in(\mathbb Z/q_0\mathbb Z)^\times}
e(auv w/q_0)
=\varphi(q_0)^2c_{q_0}(a).
\tag{12.1}
\]

After the three progression normalizations, the rational factor is

\[
\frac{c_{q_0}(a)}{\varphi(q_0)},
\tag{12.2}
\]

the same Goldbach local factor isolated by G132. Thus the `Omega(c)` layers do share the same singular-series kernel at main order; the signed harmonic cancellation is legitimate as a major-main calculation.

This also makes the negative verdict sharper: no hidden local-factor mismatch is preventing a cancellation which would otherwise occur. The cancellation simply has the Dickman size computed above.

## T13 — Route064 centering forbids using `c=1` as a free counterterm

The peeled Möbius core is only one part of the Route064 centered coefficient. The full centered scalar is

\[
\sum_m\Lambda(N-m)
\left(W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)\right)
+O_A(N/\log^A N),
\tag{13.1}
\]

with the exact small/boundary bookkeeping retained.

On the clean unique-small-prime sector

\[
m=pr,\qquad p\le\alpha<P^-(r),
\tag{13.2}
\]

Route064 gives

\[
C_{N,\alpha}(pr)
=-\log p-\mathfrak S(N)\mu(r)+o(1).
\tag{13.3}
\]

For the boundary `c=1`, the peel has `r=d` prime, so in this clean sector

\[
C_{N,\alpha}(pd)
=\mathfrak S(N)-\log p+o(1).
\tag{13.4}
\]

Therefore the only opposite-sign harmonic counterterm from T08 is **not free**: when it is restored, its physical `-log p` part and the rest of the exact Route064 state must be restored as well. In the more general canonical packet with multiple small factors, one must use the full `W_high+S mu` formula rather than pretending (13.3) holds statewise.

Consequently one may legitimately say that the Möbius-core major main nearly cancels between `c=1` and `1<c<=P^8`; one may **not** infer that the full centered Route064 contribution nearly cancels by the same factor.

No factor-restricted recentering was used in this audit.

## T14 — why full `c,d` recombination is not new progress

If all prime-divisor `d` terms are restored for each `r`, then exactly

\[
\sum_{cd=r}\mu(c)\Lambda(d)
=-\mu(r)\log r.
\tag{14.1}
\]

With the Mellin separation used by G126/G131,

\[
\sum_{cd=r}\mu(c)c^{-t}\Lambda(d)d^{-t}
=-r^{-t}\mu(r)\log r.
\tag{14.2}
\]

Thus at `u=8` the proposed recombination has not broken parity. It has simply inverted the peel and returned to the original shifted rough Möbius-prime packet.

The Mellin parameter does not rescue a partial argument: the exact representation of `1/log(cd)` includes the endpoint `t=0`, and G131 already notes that a fixed positive `t` decay cannot replace a uniform estimate near `t=0`. The Dickman obstruction above is therefore present in an unavoidable part of the integral.

## T15 — primary Buchstab identity versus the desired conclusion

Maynard's primary `lmm:Buchstab` gives an exact roughness decomposition into bounded short and Type-II pieces. This is useful if a later analytic theorem can estimate those pieces.

But applying an exact Buchstab decomposition to (5.3) cannot alter either of the two invariants established here:

1. at fixed physical `r`, the prime-divisor peel coefficient is `mu(r)` times a positive partial weight `W_U(r)`;
2. after summing over different rough `r` at fixed exponent depth, the signed harmonic total is the strictly positive Dickman residual `rho_D(u)` (including `c=1`) or `rho_D(u)-1` (positive `c` only).

So “Buchstab-decomposable” is not synonymous with “Möbius-cancelling”. The missing analytic input remains a joint phase-sensitive estimate before Cauchy.

## T16 — largest range verdict

There are three different senses of “largest `c` range”; keeping them separate prevents a false positive.

### A. Original G132 fixed-`D` box

With `D=N^{3/4}`, the available range ends at `c\asymp P^{3/2}<P^2`; every `c>1` is prime. **No composite recombination exists.**

### B. Hyperbolic partial peel, still genuinely different from the original packet

For `P=N^{1/10}`, one may extend to

\[
p<c\le P^{8-\delta}
\tag{16.1}
\]

for any fixed `delta>0`, while moving `D` accordingly. Composite parity layers occur and do create real major-average cancellation. But:

- every incremental whole rough shell has the same net sign;
- the cumulative signed main has a fixed Dickman coefficient;
- the exact grouped frequency coefficient is `mu(r)` times a positive weight;
- no `h(N)->infinity` saving is recovered.

### C. Endpoint `c\lesssim P^8`

This restores all allowed prime-divisor terms for a macroscopic `r\asymp P^9` and hence reconstructs the original `mu(r)` packet. The cumulative harmonic residual including `c=1` is `rho_D(8)`, numerically tiny but fixed; the exact coefficient is already back to `mu(r)`.

Therefore the answer to the task's literal question is:

\[
\boxed{
\textbf{there is no fixed-power `c` range which recovers genuine asymptotic Möbius cancellation before full parity reconstruction.}
}
\tag{16.2}
\]

One can recover only a fixed constant Dickman cancellation in the major main. True `o(1)` harmonic cancellation requires `log C/log P->infinity`, which forces a subpower least-prime scale and re-enters Route065's much more expensive rough-parity regime.

## T17 — numerical reproducibility (illustration only)

Files written under this child output:

- `signed_rough_check.py`;
- `signed_rough_check.txt`.

The script uses only the Python standard library. It solves the Dickman delay equation on a fine grid and finite-checks

\[
\sum_{c\le p^u,P^-(c)>p}\mu(c)/c
\to\rho_D(u)
\]

for moderate `p=31,101`. The finite values approach the predicted constants. The analytic proof is T06; the script is not used to infer an infinite theorem.

`SIGNED_ROUGH_CHECK.py` SHA as initially written: `ABB7FE2677B296452C859302BB4F06673EC19190EF873259655060FDB7B3330B`.

## T18 — interim classification before final hash

- exact prime-divisor same-sign formula (3.2)--(3.6): **proved algebraically**;
- fixed G132 `D` admits no composite `c`: **proved by exponent geometry**;
- hyperbolic major `c` weight is harmonic `mu(c)/c`: **derived from the exact G126 weights and standard major normalization**;
- fixed-depth rough harmonic limit `H_p(p^u)->rho_D(u)`: **proved lemma from finite inclusion-exclusion + PNT/Mertens**;
- every finite rough shell has negative signed harmonic mass: **proved from the Dickman delay equation**;
- positive `c` ranges alone recover zero Möbius mean: **refuted**; they tend to `-1` in harmonic normalization;
- adjacent positive `c` bands provide an opposite-sign net main: **refuted**;
- same-frequency pre-Cauchy coefficient becomes shorter under band recombination: **refuted exactly**;
- maximal G132-scale exponent ratio before `d>p` fails: **`u_max=8`, proved**;
- endpoint `u=8` remains a partial new packet: **refuted**; it reconstructs the full prime-divisor peel on the macroscopic shell;
- fixed `u<8` yields an unbounded saving over G132: **refuted**; only a fixed Dickman factor occurs in the major mean;
- `u(N)->infinity` could produce harmonic `o(1)`: **true structurally, but requires subpower `P` and does not itself control the fixed-`N` minor correlation**;
- using `c=1` cancellation without restoring Route064 physical centering: **illegal**;
- current Buchstab identities alone close the pre-Cauchy packet: **refuted**;
- Goldbach conjecture: **open**.

Final `RESULT.md` and completion hash are written/recorded after this trace stage.

## T19 — final verification, hash, and durable completion

The task-local checker was rerun successfully after the final RESULT was written. Scoped `git status --short -- outputs/G146` reports only the new untracked `outputs/G146/` directory; no shared synthesis/source path was modified by G146.

Final `RESULT.md` SHA-256:

`7BE92995ED9FA8942FDD14E1D23776412979ED4D94AF95AB8B0A0349660FEF85`

`RESULT.md` was not modified after this hash was computed.

LWS durable completion command returned:

- child task: `goldbach-g146-260829`;
- status: `completed`;
- generation: `1`;
- completion reference: `outputs/G146/RESULT.md#sha256=7BE92995ED9FA8942FDD14E1D23776412979ED4D94AF95AB8B0A0349660FEF85`;
- legacy task state: `COMPLETED`.

No Lean/lake command was run. No push was performed.
