# G191 TRACE — Yang 2026 convolution-BV source audit against Route094

Date: 2026-08-30  
Durable child: `goldbach-g191-260830`  
Logical session: `s_2f1d82c6d1cfeaa7f82dc210`  
Active run: `r_610596107a19008f00b2b03c`

## T00 — session / isolation

Started a NEW Local Shell MCP logical session in Goal mode and bound it from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g191-260830 --session-id s_2f1d82c6d1cfeaa7f82dc210
```

Binding succeeded.

All project writes in this child are confined to `outputs/G191/`. No Lean/lake command was used. No push was performed.

## T01 — governing packet and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6...` (full file read);
- `tasks/G191.md`, SHA-256 `fdc1eb...` (full file read).

The task is to test Zhiyuan Yang's 2026 convolution-type Bombieri–Vinogradov theorem against the exact strict-high-high Route094 shell, starting from a largest-prime/smoothness decomposition and tracking:

- the exact `l p ≡ a (mod q d)` variable map;
- modulus lengths;
- fixed versus growing residue;
- coefficient signs;
- well-factorability level and order;
- prime/cofactor support;
- whether the natural Möbius/least-prime modulus coefficient is genuinely well-factorable or a bounded sum of legal well-factorable pieces;
- all factor-family restoration;
- Route093's complete-shell zero-mode rule.

## T02 — parent routes and prior audits read

Read in full:

- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`, SHA-256 `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`;
- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`, SHA-256 `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`;
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`, SHA-256 `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`;
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`, SHA-256 `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`;
- `synthesis/PARENT_ROUTE_096_minimal_post_BC_double_Mobius_theorem_target.md`, SHA-256 `ba64e0b3454b0199fab3f6ff20b1c97c1f74fce81b406e1aff35cf1e665b35ce`.

Read `RESULT.md` and `TRACE.md` for:

- G131 — exact least-prime coefficient, SW/Type-I/II positive structure but exact failure of classical well-factorability and of bounded sums of full-level well-factorable weights;
- G176 — restricted SSW-smooth off-zero collar only, not a complete shell;
- G178 — no complete-shell post-BC gain from direct Möbius reciprocal-sum literature after restoring outer families;
- G187 — no completion of the first post-BC shell by current arithmetic-anatomy patching; balanced semiprimes remain.

Important G131 fact independently reused and rechecked against Yang's own definition: a coefficient which is nonzero on a prime `r > Q^(1/2)` (or on `p0 r` with `r > Q^(1/2)` and no balanced factorization) cannot be well-factorable of level `Q`, because the balanced split `Q_1=Q_2=Q^(1/2)` forces every convolution representation to vanish there. A bounded finite sum of such well-factorable sequences also vanishes there.

## T03 — Yang primary source acquisition and provenance

Current primary source:

Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, arXiv:2608.13299 (2026).

Downloaded the arXiv source archive directly into the child-owned source cache:

- `outputs/G191/sources/yang_2608.13299.tar`
- SHA-256 `89ca9cf5a72933b1f5d48fd42eae39284fdd86fdf0c9992af592c64923fb83c6`.

Extracted the main TeX:

- `outputs/G191/sources/recent2.tex`
- SHA-256 `9bb792063f09f3537455c657e1d8bbdf909d3b1dac479ecd71be6acd09b5c86a`.

The TeX identifies the author as Zhiyuan Yang and states the title above. The abstract says the work uses Pascadi's triply-well-factorable convolution estimate and incomplete Kloosterman estimates to obtain a convolution-form BFI theorem.

## T04 — exact Yang theorem interface

### T04a — the theorem's `lambda_q` is standard two-way well-factorable

Yang's definition at source lines 122–126 is the classical one:

for **every** factorization `Q=Q_1 Q_2`, there must be 1-bounded sequences supported on `q_i<=Q_i` such that

```text
lambda_q = sum_{q_1 q_2=q} alpha_{q_1} beta_{q_2}.
```

Thus a single convenient Buchstab / largest-prime factorization is not enough. The main theorem hypothesis is ordinary well-factorability, even though the proof invokes Pascadi's triply-well-factorable machinery internally.

### T04b — Theorem 1.2

Yang's displayed (1.2), lines 136–142, is

```text
sum_d sum_q gamma_d lambda_q
  ( sum_{l~L} sum_{p<x/l, lp=a (mod qd)} 1
    - 1/phi(dq) sum_{l~L} sum_{p<x/l,(lp,dq)=1}1 )
  <<_{epsilon,A,a} x/log^A x,
```

where

```text
L=x^nu,
D=x^theta,
0<theta<nu-epsilon,
(a,dq)=1,
gamma_d divisor-bounded,
lambda_q well-factorable of level x^{L(theta,nu)-epsilon}.
```

For `nu>=3/8`, Theorem 1.2 gives

```text
L(theta,nu)=L(nu)-theta.
```

### T04c — relevant Theorem 1.1 level

For

```text
3/8 <= nu <= 1/2,
```

Theorem 1.1 has

```text
mathcal L(nu)=1/4+nu.
```

For `1/2<=nu<=1`, it has

```text
mathcal L(nu)=1/2+nu/2.
```

### T04d — residue is fixed in the stated theorem

The theorem is written with the error constant

```text
<<_{epsilon,A,a}
```

and the imported Pascadi convolution lemma quoted at Yang lines 364–370 likewise assumes a fixed `a in Z\{0}` and concludes with `<<_{epsilon,A,a}`.

Some of Yang's internal Kloosterman lemmas track `|a|` explicitly, but this does not provide a published uniform growing-residue version of Theorem 1.1/1.2. Therefore replacing the fixed integer residue by the Goldbach target `a=N` is not a legal direct theorem invocation.

## T05 — exact largest-prime map from Route094

Start with a fixed-share `d>1` Route086/094 shell

```text
a~A=N^alpha,
b~B=N^(1-alpha),
c~C=N^gamma,
d~D=N^(1-gamma),
ab+cd=N,
```

with both Möbius variables in the strict-high-high residual.

Factor one Möbius variable by its largest prime:

```text
c=p r,
p=P^+(c),
mu(c)=-mu(r)
```

on squarefree support. Write `p~N^kappa`. Then

```text
r~N^(gamma-kappa).
```

To keep a residue independent of the cofactor `r`, the only natural Yang product variable is

```text
l = r d.
```

Then exactly

```text
l p = c d ≡ N (mod a),
```

so the direct variable map is

```text
Yang x            <- N (up to fixed-share constants),
Yang prime p      <- P^+(c),
Yang l            <- r*d_Route,
Yang residue a_Y  <- N,
Yang total modulus q_Y d_Y <- a_Route.
```

The `l` exponent is

```text
nu = (gamma-kappa)+(1-gamma)=1-kappa.
```

The symmetric orientation obtained by factoring `a` is identical with the two sides interchanged.

This minimal-modulus map is stronger than using the entire opposite product `ab` or `cd` as modulus; the latter is product-macroscopic and only makes Yang harder to apply. I therefore grant the favorable minimal modulus above for the hostile audit.

## T06 — exact coefficient produced on the `l` side

For a general largest-prime block, setting `l=rd` does not produce Yang's unweighted `l` sum. Schematically, after suppressing smooth factors,

```text
F_p(l) = sum_{r d=l, P^+(r)<p} mu(r) log d * [shell weights].
```

The remaining `log b` is

```text
log((N-pl)/a)
```

on the congruence solutions. Smooth fixed-share logarithmic amplitudes can plausibly be tensor-separated / partially summed at polylogarithmic cost, and I grant that bookkeeping in the negative test.

The signed, `p`-dependent truncated divisor coefficient `F_p(l)` is different: Yang's Theorems 1.1/1.2 have no arbitrary coefficient sequence on `l`. Their proof splits the *unweighted* `l` into special smooth/rough factors. It does not state a corollary for a `p`-dependent Möbius divisor coefficient.

Trying to keep `r` outside `l` changes

```text
r d p ≡ N (mod a)
```

to

```text
d p ≡ N * r^{-1} (mod a),
```

when the inverse exists; that residue depends on the varying modulus `a` and on `r`. Thus one cannot simultaneously keep a fixed residue and move the Möbius cofactor out of the `l` coefficient by a relabelling.

This is an independent theorem-interface mismatch. The prime-prime witness below is chosen so that even this mismatch disappears, making the no-match certificate stronger.

## T07 — clean prime-prime witness on every symmetric post-BC shell

Take the symmetric strict-high-high shell

```text
A=C=N^t,
B=D=N^(1-t),
17/33 < t < 8/15.
```

Restrict to the arithmetic anatomy

```text
a is prime, a~N^t,
c is prime, c~N^t,
(a,N)=1,
```

with the product shares kept in the Route094 interior. This anatomy has only logarithmic sparsity; it is not absent by a fixed power. More importantly, it is enough to test whether Yang can cover the *complete* shell.

Now the largest-prime decomposition of `c` is trivial:

```text
p=c,
r=1,
l=d.
```

Hence

```text
l~N^(1-t),
nu=1-t,
lp=cd≡N (mod a).
```

There is no Möbius cofactor left on the `l` side: `mu(c)=-1` is constant. Thus the general `F_p(l)` objection is absent on this cell.

Because

```text
17/33<t<8/15,
```

we have

```text
7/15 < nu=1-t < 16/33,
```

so `3/8<nu<1/2` and Yang's level is exactly

```text
mathcal L(nu)=1/4+nu=5/4-t.
```

### T07a — put the entire prime modulus into Yang's arbitrary `gamma_d` slot

This would mean

```text
d_Y=a_Route,
theta=t,
q_Y=1.
```

Yang Theorem 1.2 requires

```text
theta<nu-epsilon.
```

But here

```text
theta=t>1/2>1-t=nu.
```

Therefore this map is forbidden before any exponential-sum estimate is reached.

### T07b — put the prime modulus into Yang's well-factorable `lambda_q` slot

Because `a` is prime, the only other exact modulus split is

```text
d_Y=1,
q_Y=a_Route.
```

Then Theorem 1.1 would need a `lambda_q` agreeing with the prime-shell Möbius coefficient (`-1` on these primes) at level

```text
Q=N^(5/4-t-epsilon).
```

The modulus size itself fits, since `t<5/8` in the target interval. But well-factorability fails exactly.

Take the required balanced split

```text
Q_1=Q_2=Q^(1/2).
```

Every prime

```text
q~N^t
```

satisfies `q>Q^(1/2)` because

```text
t > (5/4-t)/2
<=> t>5/12,
```

and every post-BC `t` is larger than `1/2`.

A prime has only the factorizations `1*q` and `q*1`. In the balanced well-factorable representation both factors are required to be at most `Q^(1/2)`, so every legal well-factorable sequence must have

```text
lambda_q=0
```

at such a prime. The required Möbius coefficient is nonzero. Contradiction.

The same argument shows that **any bounded finite sum** of level-`Q` well-factorable sequences vanishes on this prime shell, so a bounded-sum repair is impossible.

Exact endpoint checks:

```text
t=17/33: nu=16/33, L=97/132, L/2=97/264,
             t-L/2=13/88>0.

t=8/15:   nu=7/15,   L=43/60,  L/2=43/120,
             t-L/2=7/40>0.
```

Thus the obstruction has a large fixed exponent margin throughout the first post-BC collar.

### T07c — there is no third factorization for a prime modulus

Since `a` itself is prime, the two choices above exhaust exact factorizations of the modulus into Yang's `q_Y d_Y` variables. Therefore this is an exact no-match anatomy, not merely a failure of one preferred split.

## T08 — relation to the natural least-prime/Möbius coefficient

For composite modulus states one might try to place a short factor into Yang's arbitrary `gamma_d` slot and leave a canonical least-prime / Möbius cofactor in `lambda_q`.

Yang's own definition makes the G131 support obstruction immediately applicable:

- Buchstab / Type-I/II decomposability is not the same as well-factorability;
- a natural coefficient nonzero on a large prime `r>Q^(1/2)` cannot be well-factorable at level `Q`;
- similarly, a coefficient nonzero on `p_0 r` where no factorization puts both factors below `Q^(1/2)` cannot be well-factorable;
- every bounded finite sum of legal well-factorable sequences has the same forced zero on such support.

Thus the exact negative result of G131 is not an artifact of a different route: it applies directly to the attempted Yang modulus coefficient. The Yang paper's use of special Iwaniec upper-bound sieve weights does not help, because replacing the signed Möbius shell coefficient by a positive/sieve weight changes the arithmetic object; the difference is not a bounded sum of legal well-factorable pieces on the obstructing support.

## T09 — fixed/growing residue audit

Even if the well-factorability obstruction were absent, the exact map has

```text
Yang residue a_Y=N.
```

This grows with the asymptotic parameter. The stated Yang theorem is a fixed-residue theorem: its implied constant depends on `a_Y`, and its key imported Lemma 3.1 is also stated with `<<_{epsilon,A,a}`.

Restricting to `(N,a_Route)=1` only satisfies the primitive congruence condition. It does not make the residue fixed.

One cannot normalize the residue to `1` uniformly by multiplying by `N^{-1}` modulo `a_Route`: the inverse depends on the varying modulus, so it destroys the product/dyadic structure `l p` required by the theorem.

The introduction quotes an older Pan–Ding–Wang result with a `max` over residues, but only at the classical square-root modulus scale. That does not provide the >root well-factorable range needed here.

Therefore a uniform-in-growing-target extension is a second genuinely new theorem input.

## T10 — factor-family restoration checks

The prime-prime witness deliberately avoids a hidden factor-family loss:

- the largest-prime decomposition has `r=1`, so there is no cofactor family to sum back;
- the prime `c` is exactly Yang's prime variable;
- the prime `a` is exactly the modulus family to which well-factorability would have to apply;
- dyadic/smooth product-share localization costs only logarithmic factors.

For a general `c=pr` anatomy, applying a theorem separately for fixed `r` does not repair the problem: either the residue becomes modulus-dependent (`N r^{-1}`), or one must sum a power-sized family of `r` states. The published Yang theorem supplies no such extra family average with the Möbius sign retained.

Thus the no-match is not created by forgetting a favorable family average.

## T11 — Route093 zero-mode discipline

Yang's theorem is a discrepancy theorem with an explicit progression main term. Even if it controlled one arithmetic anatomy, that would only control the analogue of an off-main/off-zero part.

Route093 permits deletion of a shell zero mode only after **all arithmetic anatomies are recombined into the complete smooth `a,c` shell**. Prime, semiprime, smooth, rough, or sieve-selected subsectors may not discard their local main separately.

G191 does not perform any partial-sector zero-mode deletion. The prime-prime anatomy already fails at the theorem-interface/discrepancy stage, so the complete-shell recombination cannot be reached.

## T12 — no-match certificate and minimal missing extensions

For the current published Yang theorem, no new strict-high-high Route094 complete shell is certified.

A hypothetical Yang-based route would need, at minimum, all of the following repairs:

1. a version uniform for the growing Goldbach residue `N` (or an exact equivalent with modulus-dependent residue handled uniformly);
2. an `l`-weighted convolution extension allowing the signed largest-prime Möbius divisor coefficient `F_p(l)` without erasing the sign;
3. a replacement for standard well-factorability on the modulus coefficient, strong enough to include the natural Möbius/least-prime coefficient or an exact complete arithmetic partition of it;
4. coverage of the prime-prime witness where the arbitrary `gamma_d` modulus slot is too long (`theta>=nu`);
5. after all off-zero anatomies are covered, recombination of their mains into the complete Route093 shell before zero-mode deletion.

The prime-prime witness shows that items 3–4 are needed even in an anatomy where item 2 disappears.

## T13 — final classification

- Exact largest-prime to Yang variable map: **derived**.
- Smooth logarithmic amplitudes: **granted as separable/partial-summation bookkeeping for the negative test**.
- Published Yang theorem uniform for residue `N`: **NO**.
- General largest-prime Möbius cofactor legal as Yang's unweighted `l`: **NO**.
- Natural least-prime/Möbius modulus coefficient well-factorable: **NO**.
- Bounded finite sum of legal full-level well-factorable pieces: **NO**, exact balanced-support obstruction.
- Prime-prime post-BC anatomy with whole modulus in `gamma_d`: **NO**, `theta=t>nu=1-t`.
- Same anatomy with modulus in `lambda_q`: **NO**, prime-shell coefficient forced to vanish by balanced well-factorability.
- Complete post-BC Route094 shell newly covered by Yang 2026: **empty set**.
- Partial-sector zero-mode deletion: **not used**.
- Goldbach closure: **not obtained**.

Final RESULT hash and durable completion metadata are recorded after final validation.

## T14 — final validation

Final `RESULT.md` SHA-256:

`c455e9a1e2dde5bf13b1f89b7b886d4cecfb1a30c950c990e4f090e6a960a67d`

Validation completed:

- `git diff --check -- outputs/G191` — clean;
- `git status --short -- outputs/G191` — only the child-owned `outputs/G191/` tree is untracked/modified for this child;
- Local Shell secret scan on `outputs/G191/**` — no findings;
- no Lean/lake used;
- no push performed.
