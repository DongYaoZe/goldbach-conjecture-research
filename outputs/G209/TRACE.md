# G209 TRACE — hostile audit of the prime-times-dense additive convolution

Date: 2026-08-30

## Session / write fence

- Durable child: `goldbach-g209-260830`.
- New logical session: `s_924baec09fec0c261a40044d`.
- Active LWS run: `r_6fa560ae264dfa2a9da2efaf`.
- Bound from the LWS repository by
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g209-260830 --session-id s_924baec09fec0c261a40044d`.
- Goal mode plan active.
- Project writes confined to `outputs/G209/`.
- No Lean/lake invocation. No push/reset/rebase/clean.

## Task read

`tasks/G209.md` asks for an independent hostile audit of

\[
F_t(x)=\sum_{pb=x}\log b,
\]

where `p` is prime in the long-factor box, and of

\[
(F_t*F_t)(N)=\sum_xF_t(x)F_t(N-x).
\]

The requested checks are: physical scale, L1/L2 norms, major arcs, elementary/sieve upper bounds, current shifted-convolution/circle-method interfaces, whether the remaining minor is genuinely binary-Goldbach-like, and Route086/Route093 legality.

The relevant post-BC prime-complement range is

\[
\frac{17}{33}<t<\frac9{17},
\qquad P=N^t,
\qquad B=N^{1-t},
\qquad PB\asymp N.
\tag{T.1}
\]

I use smooth fixed dyadic weights when discussing Fourier/Poisson statements. Sharp dyadic boxes give the same power and logarithmic scales. Product-share constants can be inserted throughout and do not affect the exponent audit.

## Protocol and parent context read

Read independently before importing conclusions:

1. `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G209.md`, SHA-256 `eb65be2e6ea51909741beed9cc6cdf59c886b653b58367da48d6730bf2c459ba`.
3. `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`, SHA-256 `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`.
4. `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`, SHA-256 `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
5. `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`, SHA-256 `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`.
6. `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`, SHA-256 `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`.
7. `synthesis/PARENT_ROUTE_096_minimal_post_BC_double_Mobius_theorem_target.md`, SHA-256 `9d0c1a824ac1671c05d500b6622066cafc3e24a21cf3c1082b59d38b8ef7dadf`.
8. `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`, SHA-256 `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`.
9. `outputs/G196/RESULT.md` and `TRACE.md` as project context for the factorable-complement anatomy, not as a substitute for primary theorem reading.
10. `outputs/G178/RESULT.md` and `outputs/G164/RESULT.md` only as later cross-checks after the independent source/theorem analysis below.

Parent bookkeeping constraints retained throughout:

- Route086 is the exact identity
  \[
  T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d).
  \]
- A prime-prime restriction `a=p`, `c=q` has `mu(p)mu(q)=+1` and is only one arithmetic anatomy of a complete two-Mobius shell.
- Route093 forbids deleting its zero mode / major term separately. Only after all arithmetic anatomies are recombined into a complete shell may the complete-shell zero mode be declared small.

## Primary-source theorem checks

### Assing–Blomer–Li

Primary TeX: `literature/assing_blomer_li_2005.13915.tex`.
SHA-256: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.

Directly inspected:

- Theorem `thm1`: a smooth ternary product against a fixed Hecke coefficient `lambda(rklm+f)`. It does not permit replacing the shifted Hecke slot by the G209 prime-times-dense coefficient.
- Proposition `lem9` / Corollary `cor10`: arbitrary bounded coefficient slots occur on the product side, but the shifted side is still a fixed Hecke eigenvalue; the proof begins with Cauchy–Schwarz.
- Proposition `TypeII`: divisor-bounded `alpha_m,beta_n` and a signed smooth `q`-average of the centered residue kernel `u_R(...)`, in the range `N_short <= x^(1/4+eta)` and `Q <= x^(1/2+delta)`. The theorem is not an L1 absolute discrepancy over arbitrary selected moduli and does not allow inserting a prime-indicator coefficient in the outer modulus slot.

Conclusion: no direct G209 fixed-target prime-prime convolution theorem.

### Bettin–Chandee

Primary TeX copy: `outputs/G55/bettin_chandee_primary.tex`.
SHA-256: `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.

Theorem `thm:boundTri` gives, for arbitrary coefficient sequences,

\[
\mathcal B(M,N,A)
\ll \|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\tag{T.2}
\]

The proof outline explicitly Cauchy-squares one coefficient variable. This is the right published baseline after the G209 dense variables are Poisson transformed.

### Maynard III

Primary TeX: `outputs/G127/sources/maynard_III/Uniform.tex`.
SHA-256: `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.

The source explicitly notes that `1`, `mu`, and the prime indicator satisfy its Siegel–Walfisz condition. Proposition `prpstn:Zhang` is an L1 absolute discrepancy theorem for moduli factored as

\[
q_1q_2=x^{1/2+\delta}
\]

under the displayed inequalities

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\qquad
x^{2\delta+\varepsilon}Q_1<N_{SW}<x^{1-\varepsilon}/Q_1.
\]

This is the genuine source behind the Route097 factorable corridor. A prime modulus in the G209 prime-coordinate has no nontrivial divisor in the required factor window; taking one factor to be 1 removes the post-BV factorable gain. Therefore the theorem does not absorb the prime arithmetic anatomy.

### Wright 2026

Primary TeX: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.
SHA-256: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.

The abstract and Theorem `BCimprovement` explicitly improve Bettin–Chandee when the reciprocal denominator has a fixed factor `R`. The source states that `R=1` recovers the Bettin–Chandee bound used there. In the G209 prime-prime reciprocal family there is no common power-sized fixed denominator factor to exploit; promoting the varying prime itself to `R` would require restoring a full prime family outside a fixed-`R` theorem. Hence no certified post-17/33 gain follows.

## Exact support uniqueness and coefficient norms

Write a smoothed version

\[
F_t(x)=\sum_{p b=x} U(p/P)V(b/B)\log b,
\tag{T.3}
\]

with fixed compact supports bounded away from zero. Since `t>1/2`,

\[
P^2=N^{2t}\gg N.
\]

For sufficiently large `N`, an `x` in the fixed product box cannot have two distinct prime divisors both in the `P`-box: if `p!=p'` both divided `x`, then `pp'|x` but `pp'>>x`. Thus the representation `x=pb` in (T.3) is unique.

Consequently there are no hidden representation multiplicities in the norms.

By the PNT and elementary summation over `b`,

\[
\sum_xF_t(x)
 =\sum_{p\asymp P}\sum_{b\asymp B}U(p/P)V(b/B)\log b
 \asymp \frac{P}{\log P}\,B\log B
 \asymp N.
\tag{T.4}
\]

For sharp unit dyadic weights and `PB=N`, the leading ratio is

\[
\frac{\log B}{\log P}=\frac{1-t}{t}.
\]

Uniqueness also gives

\[
\sum_xF_t(x)^2
 =\sum_{p\asymp P}\sum_{b\asymp B}U(p/P)^2V(b/B)^2(\log b)^2
 \asymp \frac{P}{\log P}\,B(\log B)^2
 \asymp N\log N.
\tag{T.5}
\]

Hence

\[
\boxed{\|F_t\|_1\asymp N,\qquad
       \|F_t\|_2\asymp (N\log N)^{1/2},\qquad
       \|F_t\|_\infty\ll\log N.}
\tag{T.6}
\]

The support cardinality is `asymp N/log N`, exactly prime-like in density; the logarithmic `b` weight restores a constant average mass.

## Physical convolution and its natural scale

The restricted convolution is exactly

\[
C_t(N):=(F_t*F_t)(N)
=\sum_{\substack{p,q\asymp P\ \mathrm{prime}\\ b,d\asymp B\\ pb+qd=N}}
 (\log b)(\log d)\,W(p,q,b,d),
\tag{T.7}
\]

for the relevant product-share weight `W`.

Because `mu(p)mu(q)=+1`, this is a positive arithmetic anatomy of Route086.

A dimension count gives the candidate scale without any random-prime assumption. There are about `P/log P` choices for each prime, and for a fixed prime pair the one-dimensional `b,d` lattice has expected density `1/P` across a box of length `B`. Therefore the zero-frequency / archimedean scale is

\[
\left(\frac{P}{\log P}\right)^2\frac{B}{P}(\log B)^2
\asymp PB\left(\frac{\log B}{\log P}\right)^2
\asymp N.
\tag{T.8}
\]

This is made rigorous as the `h=0` Poisson term below, and equivalently as the `q=1` circle major. Thus the physical main scale of this sector is `N`, not `N/log N`.

## Circle major arcs: only the denominator-1 main survives

Let

\[
S_t(\alpha)=\sum_xF_t(x)e(\alpha x)
 =\sum_{p\asymp P}U(p/P)
  \sum_{b\asymp B}(\log b)V(b/B)e(\alpha p b).
\tag{T.9}
\]

Then

\[
C_t(N)=\int_0^1 S_t(\alpha)^2e(-N\alpha)\,d\alpha.
\tag{T.10}
\]

### Denominator 1

On `alpha=beta` with `|beta|<=log^A N/N`, PNT plus smooth summation gives the usual continuous approximation

\[
S_t(\beta)
 =\frac{PB\log B}{\log P}\,\mathcal I(\beta PB)
 +o_A(N),
\tag{T.11}
\]

for a fixed archimedean transform `I` determined by the smooth box. After `z=beta PB`, its contribution to (T.10) is

\[
\boxed{\mathcal M_{t,1}(N)=\kappa_t(W)N+o(N),}
\tag{T.12}
\]

where `kappa_t(W)>0` whenever the two product-share supports meet the hyperplane `x+y=N` in positive measure.

### Every fixed/polylog denominator r>1

Take `alpha=a/r+beta`, `(a,r)=1`, `2<=r<=log^A N`. Since `p~P>>r`, `(p,r)=1`. The leading complete-residue contribution of the dense `b` variable contains

\[
\sum_{u\bmod r}e(apu/r)=0.
\tag{T.13}
\]

For smooth `b` weights, Poisson/summation by parts makes the residual arbitrary-power small because `B/r` is polynomially large and the perturbation `beta p` is much smaller than `1/r` on the standard polylog major width. For a sharp box the boundary error is still polynomially below the `N` main because `r/B` is polynomially small.

Therefore the ordinary small-denominator singular series of this arithmetic anatomy is trivial:

\[
\boxed{\text{the only N-scale standard major is }r=1.}
\tag{T.14}
\]

This is a genuine simplification relative to `Lambda*Lambda`: locally the dense factor has already washed out parity and every nontrivial fixed congruence obstruction.

It does **not** authorize deleting (T.12). Route093 says partial arithmetic-anatomy zero modes must be retained until all Möbius anatomies of the complete shell have been recombined.

## Elementary and sieve upper bounds

For fixed `b,d`, put

\[
g=(b,d).
\]

There are no solutions unless `g|N`. Write

\[
b=gb_0,\qquad d=gd_0,\qquad N=gN_0,\qquad (b_0,d_0)=1.
\]

Then solutions of

\[
bp+dq=N
\]

are parametrized by two affine linear forms

\[
p=p_0+d_0k,\qquad q=q_0-b_0k,
\tag{T.15}
\]

on an interval of length

\[
K_{b,d}\asymp \frac{P}{d_0}\asymp \frac{gP}{B}
\tag{T.16}
\]

in the generic box.

This gives the following hierarchy.

1. **Lattice bound, no primality used.** `O(K_{b,d}+1)` solutions. After summing `b,d` and restoring `log b log d`,
   \[
   C_t(N)\ll N(\log N)^2\,\sigma_{-1}(N)
   \ll N(\log N)^2(\log\log N)^{O(1)}.
   \tag{T.17}
   \]
2. **One-prime / Brun–Titchmarsh scale.** Sieving one affine form gives one logarithm and hence
   \[
   C_t(N)\ll_t N\log N\,(\log\log N)^{O(1)}.
   \tag{T.18}
   \]
3. **Two-dimensional upper-bound sieve.** The standard Selberg/Brun upper-bound sieve for the two primitive linear forms in (T.15) gives
   \[
   \#\{k:p(k),q(k)\text{ prime}\}
   \ll_t \mathfrak S_{b,d,N}\frac{K_{b,d}}{(\log N)^2},
   \tag{T.19}
   \]
   since throughout the fixed `t` corridor `log K_{b,d}\asymp_t log N`. The local upper-sieve factor is at worst polylogarithmic in the exceptional prime divisors of `bdN`. Summing the gcd layers uses `sum_{g|N}1/g << log log N`. Thus uniformly
   \[
   \boxed{C_t(N)\ll_t N(\log\log N)^{O(1)}.}
   \tag{T.20}
   \]
   On generic primitive layers / after standard averaging of the local factors this is the correct `O_t(N)` power scale.

The upper sieve therefore reaches the correct power `N` but supplies no asymptotic and no `o(N)` saving. That is the parity barrier in precisely the form relevant here.

## Why a black-box circle minor estimate is not enough

Parseval gives exactly

\[
\int_0^1|S_t(\alpha)|^2d\alpha
 =\sum_xF_t(x)^2\asymp N\log N.
\tag{T.21}
\]

Thus taking absolute values on the binary circle integral leaves a full extra logarithm above the `N` main. Pointwise Type-I control of `S_t(alpha)` on ordinary minor arcs does not by itself solve a binary coefficient problem: there is no third Fourier factor on which to spend a supremum saving, as in ternary circle problems.

The internal `p*b` structure must be used before destructive absolute values/Cauchy. Doing so leads exactly to the reciprocal family below.

## Exact Poisson form of the hard minor

Fix distinct primes `p,q~P` away from the negligible gcd-with-target exceptions. The equation

\[
pb+qd=N
\]

forces

\[
b\equiv N\bar p\pmod q,
\qquad
 d=(N-pb)/q.
\tag{T.22}
\]

For the smooth `b,d` box, Poisson summation in this residue class gives schematically

\[
\sum_{b\equiv N\bar p\, (q)}f_{p,q}(b)
 =\frac1q\sum_{h\in\mathbb Z}
 \widehat f_{p,q}(h/q)e_q(hN\bar p).
\tag{T.23}
\]

Since `f` has length `B`, relevant nonzero frequencies satisfy

\[
|h|\ll H:=\frac{q}{B}\asymp\frac PB=N^{2t-1}.
\tag{T.24}
\]

The `h=0` term summed over the prime pair is exactly the `N`-scale major (T.12)/(T.8). The unresolved part is therefore a prime-prime reciprocal trilinear form

\[
\boxed{
\frac BP(\log B)^2
\sum_{0<|h|\ll H}\nu_h
\sum_{p\asymp P}^{\mathrm{prime}}
\sum_{q\asymp P}^{\mathrm{prime}}
 e\!\left(Nh\frac{\bar p}{q}\right),
}
\tag{T.25}
\]

up to smooth amplitudes, the reflected orientation, and routine primitive/gcd splittings.

This is the exact location of the missing cancellation. The fact that the small-denominator circle majors vanished did not destroy Fourier mass; it moved the decisive mass into denominator size `~P` and frequency length `H=P/B`.

## Bettin–Chandee specialization and exact exponent failure

Apply (T.2) to (T.25) with

\[
M=N_{BC}=P,\qquad A=H,\qquad \vartheta=N_{Goldbach}.
\]

Because

\[
N_{Goldbach}H/P^2\asymp1,
\]

the conductor factor in (T.2) is constant-scale. Prime support gives

\[
\|\alpha\|_2,\|\beta\|_2\asymp(P/\log P)^{1/2},
\qquad
\|\nu\|_2\ll H^{1/2}.
\tag{T.26}
\]

The prime restriction changes only logarithms, not powers of `N`.

Restoring the Poisson prefactor `B/P`, the first BC term has exponent

\[
E_{BC,1}(t)
 =\frac3{20}+\frac{33}{20}t,
\tag{T.27}
\]

and the second has exponent

\[
E_{BC,2}(t)=\frac{15}{8}t.
\tag{T.28}
\]

The first is binding in the G209 corridor. It satisfies

\[
E_{BC,1}(t)<1\iff t<17/33.
\]

Hence for every fixed

\[
17/33<t<9/17
\]

the best direct BC first term is too large by the fixed power

\[
\boxed{\Delta(t)=E_{BC,1}(t)-1=\frac{33t-17}{20}>0.}
\tag{T.29}
\]

The exact rational sanity check was:

- `t=17/33`: `H=N^(1/33)=P^(1/17)`, `E1=1`, `E2=85/88`;
- `t=21/40`: `H=N^(1/20)=P^(2/21)`, `E1=813/800`, deficit `13/800`, `E2=63/64`;
- `t=9/17`: `H=N^(1/17)=P^(1/9)`, `E1=87/85`, deficit `2/85`, `E2=135/136`.

No logarithmic gain from the prime support can overcome this fixed power loss at any fixed interior `t`.

## Binary-prime interpretation

The same obstruction is visible before Poisson. For a generic fixed pair `b,d~B`, (T.15) asks for simultaneous primality of two affine forms over a `k` interval of length

\[
K\asymp P/B.
\]

In terms of the prime scale `P`,

\[
B=P^{(1-t)/t},
\qquad
K=P^{(2t-1)/t}.
\tag{T.30}
\]

Across the corridor,

\[
P^{1/17}<K<P^{1/9},
\qquad
P^{8/9}<B<P^{16/17}
\tag{T.31}
\]

(up to endpoint orientation). Thus a pointwise treatment would be a two-linear-form prime-pair problem on a very short progression, with modulus far beyond the classical `P^(1/2)` distribution barrier.

The full G209 sum averages over `b,d`, so it is **not literally equivalent** to solving one fixed twin-prime/Goldbach correlation. That averaging is real and is exactly why Bettin–Chandee can already handle `t<17/33`. But after the published averaging technology is normalized correctly, the first strict post-BC collar still retains a fixed power deficit. Therefore the surviving problem is honestly binary-Goldbach-type: two prime conditions remain coupled at one fixed additive target, and upper-bound sieve/parity methods stop at the main scale.

## Theorem-interface verdicts

- **Classical small-denominator circle method:** genuine simplification of the major arcs, but no binary minor closure; `L2^2~N log N`.
- **Two-dimensional upper sieve:** correct power upper bound only; no asymptotic / no `o(N)`.
- **Bettin–Chandee:** exact reciprocal interface; strict fixed-power coverage ends at `t<17/33`. Prime support gives only logarithmic norm improvement.
- **Assing–Blomer–Li:** structured Hecke shifted slot or signed unweighted modulus average; no direct prime-prime fixed-target theorem.
- **Maynard Zhang-type factorable modulus theorem:** prime indicator is an admissible SW coefficient, but the required nontrivial modulus factorization is absent on the G209 prime-coordinate. This is precisely a Route097 complement anatomy.
- **Wright 2026 fixed-factor refinement:** requires a common fixed denominator factor `R`; `R=1` returns the BC baseline, while a varying prime cannot be treated as a single fixed `R` without an extra family restoration theorem.
- **Target-averaged modern Chowla/correlation inputs:** do not change the fixed-`N` quantifier; project cross-check G164 reaches almost-all reflected targets, not every prescribed target.

## Route093 legality check

The prime-prime anatomy has a genuine positive `N`-scale `h=0` / denominator-1 main. It is therefore especially important **not** to declare the sector negligible just because the complete smooth two-Mobius shell has a small zero mode after arithmetic recombination.

Legal order:

1. keep the prime-prime `h=0` contribution;
2. estimate its `h!=0` part if possible;
3. do the same for every complementary arithmetic anatomy;
4. recombine all arithmetic zero modes into the complete smooth shell;
5. only then apply Route093 complete-shell zero-mode cancellation.

G209 does not reach step 3, because (T.25) is not controlled in the strict post-BC corridor by the audited inputs.

## Research classification

- Norm formulas / representation uniqueness: `proved_lemma`.
- Standard small-denominator `r>1` major cancellation: `proved_lemma` for fixed smooth boxes and polylogarithmic major denominators.
- Denominator-1 archimedean main scale `kappa_t N`: `proved_lemma` at the standard smooth-box/PNT level.
- Elementary/two-dimensional sieve upper bounds: `literature/standard_sieve`, used only as upper bounds.
- Bettin–Chandee exponent specialization: `proved_lemma` from the primary theorem plus algebra.
- Complete minor asymptotic / `o(N)` in `17/33<t<9/17`: `open` under the audited inputs.
- Goldbach closure: `no`.

## Finalization evidence

- `outputs/G209/RESULT.md` SHA-256: `fd9def922f17e394668a270290a3dce61cba40371e3d26e46c95f172e9e7f26f`.
- `outputs/G209/TRACE.md` pre-finalization SHA-256: `4b9171057fdd3109d982605472ce25fbb48c4ef328d46bdf142ea95fba494f30`.
- Scoped `git status --short -- outputs/G209` showed only the new task-owned directory.
- Secret scan on `outputs/G209/*.md`: no findings.
- An old LWS child spawn `spawn_da49f8ddeaa8427e` blocked completion in state `ARMED`; it had no window handle, browser PID, or conversation URL. `child-spawn-reconcile` exposed an implementation mismatch (`ARMED -> RECONCILE_REQUIRED` is disallowed by the registry transition table). The unused spawn was therefore retired through the LWS typed `Registry.update_child_spawn_attempt` transition `ARMED -> FAILED`, with no browser mutation and no raw SQLite edit.
- Official completion command then succeeded:
  `$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g209-260830 --completion-ref sha256:fd9def922f17e394668a270290a3dce61cba40371e3d26e46c95f172e9e7f26f --json`.
- LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation `0`, protocol revision `1`, with the exact RESULT completion reference above.
