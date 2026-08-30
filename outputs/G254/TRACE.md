# G254 TRACE — selector small-radical structure inside Route117 tiny-m survivor

Date: 2026-08-30
Durable child: `goldbach-g254-260830`
Logical session: `s_8b82e6e78da4c37545d25c0b`
Session run: `r_819ce41a4faad8c6605a473a`

User write scope is strictly `outputs/G254`, so no shared synthesis/audit file is modified. This TRACE is the durable exploration log.

## Initialization and required source reading

- Started a new durable Local Shell logical session in Goal mode and bound it with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g254-260830 --session-id s_8b82e6e78da4c37545d25c0b`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G254.md` directly.
- Read the cited parent routes directly:
  - `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`
  - `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`
  - `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
  - `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
  - `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
- Read cited child results directly:
  - `outputs/G236/RESULT.md`
  - `outputs/G242/RESULT.md`
  - `outputs/G243/RESULT.md`
  - `outputs/G247/RESULT.md`
- Also read `outputs/G116/RESULT.md`, `outputs/G117/RESULT.md`, `outputs/G118/RESULT.md`, `outputs/G121/RESULT.md` while resolving route/result numbering and inherited constraints.

### First structural observation

The selector-conditioned object must be derived from the common pre-transformation master face, not by intersecting Route117's already-transformed survivor with Route121 support by fiat. The legal starting point is the selector face after `Lambda=mu*log`,

\[
\mathcal P_R(N)=\sum_{ab+y=N}\mu(a)\nu_R(y)\log b,
\qquad \nu_R(y)=\mu(y)1_{s_R(y)\le R},
\]

followed by the same high-`a`/endpoint localization and proper-divisor identity used in Route117. This will yield the exact fixed-`m` coordinate to be analyzed.

## Independent primary-source checks

### Murty--Vatwani / Siebert--Wolke Möbius BV

Read the cached primary PDF `literature/murty_vatwani_chowla.pdf` directly, converting a text copy only under `outputs/G254`. Proposition 3 explicitly states a Bombieri--Vinogradov theorem for Möbius with

- moduli through `x^{1/2}/(log x)^B`,
- `max_{a (mod q)}` over **all** residue classes (not only primitive ones), and
- `max_{y<=x}` over endpoints.

This is the exact feature needed in Routes116/117/118. The extracted child-owned text has SHA-256 `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

### Grimmelt--Teräväinen beta-sieve fundamental lemma

Located the cached arXiv source `outputs/G155/sources/2508.16400.eprint` for Grimmelt--Teräväinen, arXiv:2508.16400, and extracted it only under `outputs/G254/gt2508`. In `main.tex`, Lemma `lem_fundlem` states for the beta pre-sieves a pointwise defect

\[
|f(n)-r_{P_1}(n)|
\le \prod_{p<P_1}(1-1/p)^{-1}\tau(n)^2
\sum_{r>(s-\beta-1)/2}4^{-r}1_{(n,\mathcal P_r)=1},
\]

with `s=log D_1/log P_1`. This directly confirms the geometric `4^{-r}` fundamental-lemma mechanism used in G236: when the sieve level is very deep relative to the roughness cutoff, the unsigned rough indicator can be approximated with a tiny **absolute** error. It does not cancel an additional Möbius sign in the main term.

## Legal common coordinate

Starting from Route121's exact selector face after `Lambda=mu*log`, rename the divisor variable to `a`:

\[
\mathcal P_R(N)=\sum_{ab+y=N}\mu(a)\nu_R(y)\log b.
\]

For any high-`a` threshold `Q>1`, define the corresponding exact projected packet

\[
\mathcal H_R(Q;N)
:=\sum_{\substack{ab+y=N\\a>Q\\b\ge2}}
\mu(a)\nu_R(y)\log b.
\]

Insert the selector **before** the Route117 proper-divisor transform. Since for `a>1`

\[
\mu(a)=-\sum_{dm=a,\ m\ge2}\mu(d),
\]

one gets exactly

\[
\boxed{
\mathcal H_R(Q;N)=
-\sum_{\substack{b\ge2,d\ge1,m\ge2\\dm>Q\\bdm<N}}
(\log b)\mu(d)\nu_R(N-bdm).
}
\tag{T1}
\]

Endpoint/central cutoffs may be inserted on both sides identically. This is the legal common coordinate. It is **not** legitimate to say that Route117's already-proved naked low-`bd` BV deletion remains valid after multiplying by `1_{s_R(N-bdm)<=R}`: the selector changes the summand. Therefore, when studying the geometric region `bd>Q_*` below, I treat it only as an exact subregion of (T1), not as a proved approximation to the whole selector packet.

Finite checker `selector_tiny_m_check.py` verified the common-coordinate identity on 9 test cases, in addition to the selector convolution identities; output is preserved in `selector_tiny_m_check.txt`.

## Fixed-m layer and forced gcd structure

For a fixed `m>=2`, the Route117-large-`bd` geometric sublayer of the legal packet is

\[
\mathcal T_m(N)
:=-\sum_{\substack{b,d\\dm>Q,\ bd>Q_*\\bdm<N}}
(\log b)\mu(d)\nu_R(N-bdm),
\tag{T2}
\]
with the inherited central condition inserted when desired.

Let `g=(N,m)`. Since `g | N-bdm` for every `(b,d)`, there are two exact annihilators:

1. if `g` is not squarefree, then `mu(N-bdm)=0` identically;
2. if `s_R(g)>R`, then the selector indicator is zero identically.

If `g` is squarefree and `s_R(g)<=R`, writing `N-bdm=gz`, a nonzero term must have `(g,z)=1`, and then

\[
\nu_R(gz)=\mu(g)\mu(z)
1_{(g,z)=1}
1_{s_R(z)\le R/s_R(g)}.
\tag{T3}
\]

This is a real selector gain for special `m` sharing a bad square or too much small radical with `N`, but it is not uniform: `m=2` always has `g=2` for even `N`, hence survives with only a factor-two reduction in selector budget.

## The m=2 layer

Write `N=2M`. Then

\[
y=N-2bd=2(M-bd)=2z.
\]

For every `R>=2`, exactly

\[
\boxed{
\nu_R(2z)
=-\mu(z)
1_{z\text{ odd}}
1_{s_R(z)\le R/2}.
}
\tag{T4}
\]

Indeed, if `z` is even then `mu(2z)=0`; if `z` is odd, squarefreeness gives `mu(2z)=-mu(z)` and `s_R(2z)=2s_R(z)`. Therefore

\[
\boxed{
\mathcal T_2(N)=
\sum_{\substack{b,d\\2d>Q,\ bd>Q_*\\2bd<N}}
(\log b)\mu(d)\mu(M-bd)
1_{M-bd\text{ odd}}
1_{s_R(M-bd)\le R/2},
}
\tag{T5}
\]

again with central endpoints if desired.

The finite checker verified (T4) in 5994 cases.

### Hard rough subcell

If `z=M-bd` is `R`-rough, then `s_R(z)=1<=R/2`, so the selector retains it. Thus (T5) contains the natural subcorrelation

\[
\sum (\log b)\mu(d)\mu(M-bd)1_{P^-(M-bd)>R},
\tag{T6}
\]

with the parity restriction ensuring nonzero squarefree values. This is already a fixed-target affine two-Möbius correlation. Selector sparsity does not annihilate it.

There is in fact a **uniform constant-`b`** hard diagnostic for every even target.

- If `M` is odd (`N=2 mod 4`), take `b=2`. Then `z=M-2d` is odd for every `d`; localize further to `P^-(z)>R`. The resulting slice is
  \[
  (\log2)\sum_{d\in I}\mu(d)\mu(M-2d)1_{P^-(M-2d)>R}.
  \tag{T7a}
  \]
- If `M` is even and `3\nmid M`, take `b=3` and odd `d`. Then `z=M-3d` is odd and never divisible by 3; localizing to `P^-(z)>R` gives
  \[
  (\log3)\sum_{d\in I,\ d\text{ odd}}\mu(d)\mu(M-3d)1_{P^-(M-3d)>R}.
  \tag{T7b}
  \]
- If `M` is even and `3\mid M`, again take `b=3`, write `z=3w` with `w=M/3-d`, and restrict `d` to odd residue classes for which `3\nmid w`. Localizing to `P^-(w)>R` gives, up to the harmless fixed sign from `mu(6)`,
  \[
  (\log3)\sum_{d\in I'}\mu(d)\mu(M/3-d)1_{P^-(M/3-d)>R}.
  \tag{T7c}
  \]
  Here `s_R(y)=s_R(6w)=6<=R` on the rough cofactor subcell, so these terms are genuinely selector-retained.

The inherited inequalities leave macroscopic `d` intervals `I,I'` in all three cases. Each displayed slice is an unweighted fixed-target affine two-Möbius correlation with only a roughness condition on the reflected factor. No audited one-Möbius BV theorem controls it at the required every-target `o(N/log N)` scale. This is a theorem-interface obstruction, not a lower bound for the slice.

There is also a quantitative sparsity guardrail. By the ordinary dimension-one fundamental lemma (the same deep-sieve regime independently checked above), the number of `R`-rough values in any of these fixed-modulus macroscopic progressions is of order
\[
\frac{|I|}{\log R}
\asymp \frac{N}{(\log\log N)^3},
\]
up to fixed local-density factors. Since `log R=(loglog(3N))^3`, this is much **larger** than `N/log N`. Thus even perfect use of selector/rough-support sparsity followed by triangle inequality cannot reach the target on these constant-`b`, `m=2` layers; genuine cancellation of the two Möbius signs is necessary.

## Tests of the requested mechanisms

### 1. Exact `b_R*h_R*mu` / `c_R*mu`

Using Route109/G236,

\[
\nu_R=b_R*(h_R*\mu),
\]

so (T2) becomes a sum on

\[
bdm+shu=N
\]

with signs `mu(d)mu(s)mu(u)`. Compressing instead gives

\[
\boxed{
\mathcal T_m(N)=
-\sum_q c_R(q)
\sum_{mdb+qu=N}
(\log b)\mu(d)\mu(u)
}
\tag{T8}
\]

with the inherited geometric cutoffs. The selector has not removed the second Möbius sign; it has moved it to `u`.

On a selector-retained share, Route121's support theorem says every nonzero `q>1` term is absent at that same share. In particular, on the `R`-rough hard subcell (T6), the coefficient is literally the isolated `q=1` atom. Therefore the `q>R` band cannot supply same-share cancellation there.

### 2. Beta sieve

The primary-source fundamental lemma confirms that roughness itself can be approximated extremely accurately when `log D/log R` is large. On (T6), however, beta-sieving the unsigned condition `P^-(M-bd)>R` leaves

\[
\mu(d)\mu(M-bd)
\]

in the main term. Opening a sieve divisor merely adds congruence conditions; it does not remove either sign. Thus the beta sieve is not blocked by its own parity endpoint here, but it also does not solve the remaining two-sign fixed-target correlation.

### 3. All-residue maximal Möbius BV

The selector expansion (T8) exposes one genuine additional Type-I deletion. Fix `(m,q,d)`, set `g=(md,q)` and
\[
A=md/g.
\]
After division by `g`, the equation is
\[
A b+(q/g)u=N/g,
\]
so `u` lies in one residue class modulo `A`, and the weight `log b=log((N-qu)/(md))` has total variation `O(L)`. For `q<=Q_sel=N^{o(1)}`, `X_q=N/q` is macroscopic. If
\[
A\le X_q^{1/2}/(\log X_q)^B,
\]
Murty--Vatwani applies after Abel summation. For fixed `(m,q,A)`, `md=Ag` and `g|q`, so at most `tau(q)` values of `d` occur. Therefore the truncated-q Type-I sub-sum is
\[
\ll N L^{1-C}\sum_{q\le Q_{sel}}\frac{|c_R(q)|\tau(q)}q
\ll N L^{1-C}(\log R)^4,
\]
which is arbitrary-log small after choosing spare powers. The same estimate tolerates `m<=L^J` by another fixed spare factor `L^J`.

This is a **partial** deletion only. No high-q fixed-m tail is claimed here, and the complementary large-actual-modulus sector remains. In particular the `q=1`, `m=2`, fixed-small-`b` diagnostic has actual modulus `2d` with `d` extending to a fixed positive proportion of `N`, far beyond the BV range. Thus current all-residue BV removes another Type-I collar but does not close the tiny-`m` sector.

### 4. Reciprocal-zeta cancellation

Route120's exact factorization

\[
C_R(z)=M_R(z)H_R(z)
\]

gives the strong harmonic zero moment

\[
\sum_q c_R(q)/q=O_A(L^{-A}),
\]

but its first logarithmic moment is of size `-e^gamma log R`. More decisively for G254, Route121/G247 shows that the `q>R` coefficients are the exclusion projector: on retained shares there is no nonzero correction divisor at all. Thus a reciprocal zero moment can only help after proving a genuinely smooth/nonlocal `q` kernel. The fixed-`m` kernel is instead the divisor spike from (T8), and the rough retained subcell isolates `q=1` exactly. No reciprocal-zeta gain is available pointwise there.

### 5. Complementary b/d grouping and exact loop

Put `n=bd`. For fixed `m`, define

\[
G_{m,Q}(n)
:=\sum_{\substack{d\mid n\\dm>Q}}
\mu(d)\log(n/d).
\tag{T9}
\]

Then the large-`bd` fixed-m layer is exactly

\[
\boxed{
\mathcal T_m(N)=
-\sum_{\substack{n>Q_*\\mn<N}}
G_{m,Q}(n)\nu_R(N-mn).
}
\tag{T10}
\]

The finite checker verified this complementary grouping in 48 cases.

Completing the divisor sum gives the exact identity

\[
G_{m,Q}(n)
=\Lambda(n)-
\sum_{\substack{d\mid n\\dm\le Q}}
\mu(d)\log(n/d).
\tag{T11}
\]

Therefore the tempting completion returns the dilated reflected prime-selector face

\[
\sum_n\Lambda(n)\nu_R(N-mn),
\tag{T12}
\]

plus the low-divisor correction. For `m=1`, (T12) is exactly the Route116/118 prime-selector face; for `m>=2` it is its fixed-dilation analogue. Expanding `Lambda` again reconstructs the same two-sign divisor geometry. This is the exact loop requested by the task: complementary-divisor completion does not close the tiny-m layer unless one supplies a new estimate for the dilated prime-selector face or proves cancellation with the correction before absolute values.

## Quantitative M verdict

The transformed proper-divisor variable begins at `m=2`. The first nonempty layer already contains (T7)/(T6), for which none of the tested beta-sieve, all-residue BV, reciprocal-zeta, or complementary-divisor mechanisms supplies an every-target `o(N/log N)` estimate.

Therefore **no nonempty uniform range `2<=m<=M` with `M>=2` is certified `o(N/log N)` by the audited machinery in G254**. In particular, no `M=(log N)^C` and no `M=N^delta` is obtained. This is not a proof that cancellation across several `m` layers cannot occur; it is the precise limit of the tested theorem interfaces. Special individual `m` can vanish by the gcd criterion (T3), but `m=2` survives for every even `N`.

## Computation

`selector_tiny_m_check.py` / `.txt` are corroborative only. Current output:

- PASS common-coordinate proper-divisor transform: 9 cases
- PASS selector/c_R identities: 2495 checks
- PASS m=2 selector reduction: 5994 checks
- PASS complementary b/d grouping: 48 cases

No computation is used as proof.

## Working verdict

The selector supplies exact annihilation for some forced-gcd `m` layers and sharpens the `m=2` selector budget from `R` to `R/2`, but it does **not** remove the fundamental tiny-`m` two-sign obstruction. The strongest robust negative certificate is the `m=2` retained rough subcell: it is already a fixed-target affine two-Möbius correlation, and on that subcell the `q>R` selector corrections vanish identically. Complementary divisor completion loops exactly to a dilated prime-selector face.

Goldbach remains open.
