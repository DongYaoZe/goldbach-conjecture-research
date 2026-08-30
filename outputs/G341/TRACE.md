# G341 TRACE — constructive use of the Route137 polylog common-gcd family

Date: 2026-08-30
Durable child: `goldbach-g341-260830`
Logical session: `s_2a10a6331d0468763dbc24c2`
Active run: `r_436fad33be08438dd7c6cdf0`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write boundary: **only `outputs/G341/`**.

No Lean/lake command is used. No push is performed. Goldbach remains OPEN.

## T00 — protocol, binding, and independence discipline

Started a NEW Local Shell MCP durable logical session in Goal mode, then bound

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g341-260830 --session-id s_2a10a6331d0468763dbc24c2
```

which returned

```text
goldbach-g341-260830 session=s_2a10a6331d0468763dbc24c2
```

Read independently before research:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G341.md`;
- Route137 and its explicit source G331 (`tasks/G331.md`, `outputs/G331/RESULT.md`, `outputs/G331/TRACE.md`);
- Routes131, 134, 136, 138;
- Route125 only for the task's zero-mode guardrail.

G341 is not designated as an independent duplicate of G331; rather, its task explicitly says to exploit the G331 reduction, so reading G331 is required and legal. No unrelated sibling RESULT/TRACE was used.

## T01 — exact starting point

Put `L=log N`, let

\[
R=\exp((\log\log(3N))^3),\qquad H=L^K,
\]

with fixed `K`, and start from the exact Route137/G331 decomposition

\[
C_h(N)=\sum_{g\mid h}\sum_{ga,gb\le R}^{*}
\mu(a)\mu(b)T_{g,a,b,h/g}(N),
\tag{341.1}
\]

where, writing `h=g ell`,

\[
\begin{aligned}
T_{g,a,b,\ell}(N)=
\sum_{\substack{u\ge1\\b\mid au+\ell\\gau+g\ell<N}}
&\mu(u)\mu\!\left(\frac{au+\ell}{b}\right)
1_{P^-(u(au+\ell)/b)>R}\\
&\times\Lambda(N-gau)\Lambda(N-gau-g\ell).
\end{aligned}
\tag{341.2}
\]

The star includes the exact squarefree/pairwise-coprime conditions on `g,a,b` and `(ab,ell)=1`. Put

\[
v=(au+\ell)/b,
\qquad bv-au=\ell.
\tag{341.3}
\]

For `0<h<R`, one also has `(u,v)=1`, `(u,b)=(v,a)=1`.

G331 proves, for every fixed `A>0`, with

\[
G=L^{A+3},\qquad K>A+4,
\]

that

\[
\sum_{h<H}|C_h^{g>G}(N)|\ll_A NH L^{-A}.
\tag{341.4}
\]

Thus G341 works only with `g<=G`, as requested.

## T02 — exact reassembly of one fixed g-layer

This diagnostic identity is useful because it shows precisely what the `a,b` anatomy does and does not buy.

For squarefree `r`, define its `R`-small radical

\[
\rho_R(r):=\prod_{p\le R,\ p\mid r}p.
\]

For every live term of (341.2), set

\[
r=au,\qquad r+\ell=bv.
\]

Because all primes of `a,b` are at most `R` and `u,v` are `R`-rough, the decomposition is unique:

\[
a=\rho_R(r),\quad u=r/a,
\qquad b=\rho_R(r+\ell),\quad v=(r+\ell)/b.
\tag{341.5}
\]

Moreover

\[
\mu(a)\mu(u)=\mu(r),\qquad
\mu(b)\mu(v)=\mu(r+\ell).
\tag{341.6}
\]

Thus, after summing the exact outer `a,b` signs for fixed `(g,ell)`, the g-layer is exactly

\[
\boxed{
A_{g,\ell}(N)=
\sum_r \mu(r)\mu(r+\ell)\,E_{g,\ell,R}(r)
\Lambda(N-gr)\Lambda(N-g(r+\ell)),
}
\tag{341.7}
\]

where `E` is the 0-1 condition encoding

\[
\rho_R(r),\rho_R(r+\ell)\le R/g,
\quad (g,r(r+\ell))=1,
\quad (r,r+\ell)=1,
\tag{341.8}
\]

and positivity. Conversely (341.8) reconstructs the unique admissible `(a,b,u,v)` in (341.5). This is an **exact identity**, not an estimate.

Interpretation: reassembly exposes the old matched rough-Chowla/prime-pair geometry again. Therefore any gain from the `a,b` variables must exploit their small-prime anatomy *before* blindly reassembling or Cauchy-compressing them.

## T03 — new positive lemma: strip all non-prime-bulk Lambda outputs with arbitrary logarithmic saving

For one term put

\[
P_1=N-gau=N-gr,
\qquad
P_2=N-gbv=N-g(r+\ell)=P_1-h.
\tag{341.9}
\]

A nonzero von Mangoldt value means a prime power. Define the exceptional value set

\[
\mathcal E_R(N)
=\{p\le R:p\text{ prime}\}
\cup\{p^j\le N:j\ge2\}.
\tag{341.10}
\]

Crude counting gives

\[
|\mathcal E_R(N)|\ll R+N^{1/2}L.
\tag{341.11}
\]

The number of potential `(g,a,b,ell)` cells in the small-g family is bounded by

\[
\sum_{g\le G}\frac Hg\left(\frac Rg\right)^2
\ll HR^2\sum_{g\ge1}g^{-3}
\ll HR^2.
\tag{341.12}
\]

For a fixed cell and a fixed value of `P_1`, equation `P_1=N-gau` determines at most one `u`; similarly a fixed `P_2` determines at most one `v`, hence at most one term. Using `|Lambda|<=L`, the total absolute contribution from all terms with `P_1` or `P_2` in (341.10) is therefore

\[
\ll HR^2L^2(R+N^{1/2}L).
\tag{341.13}
\]

Since

\[
R=\exp((\log\log(3N))^3)=N^{o(1)},
\]

for **every fixed `A>0`**,

\[
\boxed{
HR^2L^2(R+N^{1/2}L)=O_A(NH L^{-A}).
}
\tag{341.14}
\]

Hence, at arbitrary logarithmic cost, the entire small-g matched family may be restricted to the **prime bulk**

\[
\boxed{P_1,P_2\text{ are genuine primes }>R.}
\tag{341.15}
\]

This removal is performed only after the exact signed family has been specified; no positive majorant is used to infer cancellation in the surviving family.

### Reusable lemma 341.A — prime-bulk stripping
For every fixed `A>0`, uniformly in fixed even `N`, the Route137 small-g contribution differs by `O_A(NH/L^A)` from the same signed contribution with both Lambda arguments restricted to genuine primes greater than `R`.

This is elementary but materially useful because `ga,gb<=R` then lie strictly below both prime outputs.

## T04 — new positive lemma: target-coprime coefficient cells

Assume now (341.15). Since `ga<P_1,P_2`, congruences from (341.9) give

\[
P_1\equiv N\pmod{ga},
\qquad
P_2\equiv N-h\pmod{ga}.
\]

Neither prime can divide `ga`, hence

\[
(ga,N(N-h))=1.
\tag{341.16}
\]

Similarly, using `P_2=N-gbv` and `P_1=P_2+h`,

\[
P_2\equiv N\pmod{gb},
\qquad
P_1\equiv N+h\pmod{gb},
\]

so

\[
(gb,N(N+h))=1.
\tag{341.17}
\]

Because `g|h`, coprimality of `g` with `N-h`, `N`, and `N+h` is equivalent. Thus (341.16)--(341.17) may be written

\[
\boxed{
(g,N)=1,
\qquad (a,N(N-h))=1,
\qquad (b,N(N+h))=1.
}
\tag{341.18}
\]

Every cell violating (341.18) can only survive through the exceptional prime-power/small-prime outputs already bounded by (341.14). Therefore:

### Reusable lemma 341.B — target-coprime bulk
For every fixed `A>0`, the small-g family may, at cost `O_A(NH/L^A)`, be restricted to (341.18), while preserving the exact `mu(a)mu(b)mu(u)mu(v)` signs and both prime weights.

This is a genuine family deletion beyond G331's large-g truncation. In particular, because `N` is even, all prime-bulk cells have

\[
\boxed{g,a,b\text{ odd}.}
\tag{341.19}
\]

The two primes in (341.15) are odd, so their difference `h` is even. With `g` odd this forces

\[
\boxed{\ell\text{ even}.}
\tag{341.20}
\]

Then `P_1=N-gau` odd implies `au` odd, and hence `u` is odd; similarly `v` is odd. Consequently the entire subfamily with odd `h`, or with `2|gab`, is arbitrary-log negligible. This is a concrete nonempty deletion not present in Route137.

## T05 — finite exact checker

Created `outputs/G341/checker.py`. For toy cutoffs `R=5,7`, even `N=40,...,120`, and all admissible small `(g,ell,r)` in its finite box, it verifies:

- unique reassembly (341.5);
- `bv-au=ell`;
- exact sign reconstruction (341.6);
- pairwise coprimality of `g,a,b`;
- whenever both prime forms are genuine primes `>R`, the exact conditions (341.16)--(341.18);
- when a target gcd fails but a relevant Lambda value is still nonzero, every prime in that gcd is forced to be the base prime of the corresponding prime power.

Live output:

```text
checked_reassembled=9769
checked_prime_bulk=966
checked_bad_gcd_primepower_support=2045
```

All assertions passed. This is finite evidence for the algebra; the proofs above establish the infinite statements.

## T06 — shifted-prime theorem retry

Primary source independently fetched and read:

J. D. Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969v2, Q. J. Math. 73 (2022).

- Theorem 1.1, printed p.1: averages `sum_{p<=X} mu(p+h)` over `h<=H`; qualitative cancellation requires `log H/log_2 X -> infinity`.
- Theorem 1.3, printed p.2: if `(log X)^300<H<X`, it averages Möbius shifts against an arbitrary **fixed** prime tuple `A={a_1,...,a_k}`.
- The full technical theorem is Theorem 6.2; the key reduction used there includes a fixed coefficient `G(n)` independent of the averaged shifts (source Lemma in Section 6 has the same fixed-G interface).

The G341 bulk still has, for each `ell`,

\[
\mu(u)\mu(v)\Lambda(N-gau)\Lambda(N-gau-g\ell),
\quad v=(au+\ell)/b.
\]

The same `ell` moves a Möbius form **and** the second prime form. There is no way to regard the prime tuple or the auxiliary `G(n)` as fixed while averaging `ell`. The new target-coprime restrictions remove local zero obstructions but do not change this theorem-interface mismatch.

## T07 — prime-pair / circle-method retry

Primary source independently fetched and read:

K. Matomäki, M. Radziwiłł, T. Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315v3.

Theorem 1.3(i), printed p.8, gives the expected asymptotic for

\[
\sum_{X<n\le2X}\Lambda(n)\Lambda(n+h)
\]

for all but `O_A(H log^{-A}X)` shifts in a window of length

\[
H\ge X^{8/33+\varepsilon}.
\tag{341.21}
\]

Part (iv) on the same page averages the Goldbach target `N` itself, which has the wrong quantifier for G341.

Here the available shift length satisfies

\[
H=L^K<R=N^{o(1)},
\]

so it cannot satisfy (341.21) for any fixed positive `epsilon`. Even ignoring the range failure, Theorem 1.3(i) has no coefficient carrying the matched two-Möbius signs. The target-coprime reduction therefore does not make the prime-pair circle theorem attach.

## T08 — pure averaged Chowla retry

Primary source independently fetched and read:

K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121v3, Theorem 1.1, printed p.2.

For `10<=H<=X`, it proves

\[
\sum_{h_1,\dots,h_k\le H}
\left|\sum_{n\le X}\lambda(n+h_1)\cdots\lambda(n+h_k)\right|
\ll k\left(\frac{\log\log H}{\log H}+\log^{-1/3000}X\right)H^kX.
\tag{341.22}
\]

Thus the polylogarithmic `ell` range is not itself too short for **pure** Chowla averaging. The obstruction is instead the matched prime-pair coefficient. The paper explicitly notes on printed p.2 that its methods cannot generate the much stronger saving needed to localize to primes in such short shift averages. Hence (341.22) does not control G341 after multiplication by the moving reflected prime pair.

## T09 — current Gowers/nilsequence retry and an exact linear-dependence obstruction

Primary source independently fetched and read:

K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, arXiv:2411.05770 (current source fetched 2026-08-30).

Theorem 1.1, printed pp.3--4, begins with the global requirement

\[
X^{\theta+\varepsilon}\le H\le X^{1-\varepsilon}.
\tag{341.23}
\]

Even its `theta=0` Möbius conclusions therefore require `H>=X^epsilon`; Theorem 1.3/Gowers consequences inherit the same power-scale regime. This is incompatible with G341's `H=N^{o(1)}`.

There is also a structural obstruction independent of the range. In variables `(u,ell)`, the four arithmetic forms are

\[
L_1=u,
\qquad
L_2=v=(au+\ell)/b,
\]
\[
P_1=N-gaL_1,
\qquad
P_2=N-gbL_2.
\tag{341.24}
\]

Thus the linear parts of `(L_1,P_1)` are proportional, and likewise the linear parts of `(L_2,P_2)` are proportional. The pseudorandom linear-forms framework used in the current higher-uniformity paper explicitly assumes pairwise linearly independent linear parts for the affine forms in its pseudorandomness condition. Hence adding `ell` as a second variable does **not** convert (341.24) into a non-degenerate finite-complexity four-form system: each prime is an exact fixed-target affine reflection of its Möbius partner.

This gives a precise negative certificate for the naive Gowers attachment.

## T10 — Type-I/II and Fourier retries

A useful exact separable notation is

\[
F_{g,a}(u):=\mu(a)\mu(u)1_{P^-(u)>R}\Lambda(N-gau).
\tag{341.25}
\]

Then the signed cell contribution is

\[
\mu(a)\mu(b)T_{g,a,b,\ell}(N)
=
\sum_{bv-au=\ell}F_{g,a}(u)F_{g,b}(v).
\tag{341.26}
\]

Thus an `ell`-average is a near-diagonal strip `0<bv-au<H/g` in a bilinear product of **fixed-target reflected Möbius-prime sequences**. Fourier inversion of the strip would require nontrivial exponential-sum control of

\[
\sum_u\mu(u)\Lambda(N-gau)e(\alpha au),
\tag{341.27}
\]

uniformly in fixed adversarial `N`. Current shifted-prime theorems do not give this pointwise reflected Fourier bound.

Opening one `Lambda` by a Type-I/II identity still leaves the opposite prime multiplied by both moving Möbius signs. Applying ordinary Cauchy to detach it destroys the signed family and returns the positive short-interval-energy barrier of Route134. Opening both `Lambda` factors produces a near-diagonal multi-divisor/four-sign system rather than an independent average. No theorem attachment was found.

## T11 — sharper theorem interface MC_tc(g)

The new lemmas allow G331's MC(g) target to be sharpened without losing any relevant mass.

Fix `A,delta>0`, `G=L^{A+3}`, `H=L^K`, `K>A+4`. Define `T^{pb}` to be (341.2) restricted to both prime arguments being genuine primes greater than `R`. A sufficient **target-compatible moving-correlation theorem** is:

### MC_tc(g)
Uniformly for every sufficiently large fixed even `N` and every squarefree

\[
1\le g\le G,\qquad (g,N)=1,
\]

one has

\[
\boxed{
\sum_{\substack{1\le\ell<H/g\\2\mid\ell}}
\left|
\sum_{\substack{ga,gb\le R\\
 g,a,b\text{ squarefree pairwise coprime}\\
 (ab,\ell)=1\\
 (a,N(N-g\ell))=1\\
 (b,N(N+g\ell))=1}}
\mu(a)\mu(b)T^{pb}_{g,a,b,\ell}(N)
\right|
\ll_\delta \frac{NH}{g^2L^{2+2\delta}}.
}
\tag{341.MCtc}
\]

By (341.4), (341.14), and the target-coprime lemma, summing (341.MCtc) over `g` would give the Route131 sufficient estimate up to arbitrary-log errors.

Compared with G331 MC(g), (341.MCtc) legitimately removes:

- all large `g`;
- all non-prime-bulk Lambda outputs;
- every `g` sharing a prime with `N`;
- every `a` sharing a prime with `N(N-h)`;
- every `b` sharing a prime with `N(N+h)`;
- all odd `ell` and all even `g,a,b`.

It still contains the essential `g=a=b=1` even-`ell` matched rough atom, so it does not hide the core binary obstruction.

## T12 — classification

- Route137 common-gcd truncation: **PROVED input**.
- Fixed-g exact reassembly (341.7): **PROVED LEMMA**.
- Prime-bulk stripping (341.14): **PROVED LEMMA**, arbitrary-log error.
- Target-coprime reduction (341.18): **PROVED LEMMA**.
- Odd-h / even-`gab` deletion: **PROVED COROLLARY**, arbitrary-log error.
- Finite checker: **PASSED** on 9769 reassembled toy terms.
- Lichtman attachment: **NO**, because its prime tuple / auxiliary coefficient is fixed while `ell` moves the G341 prime pair.
- MRT prime-pair attachment: **NO**, both wrong shift range (`N^{8/33+eps}` versus `N^{o(1)}`) and missing moving Möbius coefficient.
- averaged Chowla attachment: **NO**, pure Möbius average only; matched prime pair survives.
- current Gowers/nilsequence attachment: **NO**, power-scale interval requirement and exact proportional affine-form pairs.
- Type-I/II / circle closure: **NO theorem found** without forbidden sign loss.
- `MC_tc(g)`: **OPEN sharper theorem target**.
- Goldbach conjecture: **OPEN**.

## T13 — provenance hashes

Project/source hashes inspected before writing the result:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
18F8B3BA099D2403BF2CDF7836F6F24B39B00DE1E962FC9FB6E368667788BF69  tasks/G341.md
F7DABEB458C655E23979AA1ECC2E9D024C845FB036FDD37C2E10E00AE32612B0  tasks/G331.md
2C9A7327ACD148F58602D5885EA792E1F52F6CDEE04C757A7281B3537DACE2BF  outputs/G331/RESULT.md
7674FA5C816F684F1073CB49F8804236D576FCB183C936233426185BEAC893BB  Route131
096B00F95FDAEE26328B818440B55AFABD05C20C129C45B182CDF7D1CB9EA1C1  Route134
0579F15EA07F8C6AF1BA8FA8795E763C97BAA0D95D02F37F04F6FFFAF19A501C  Route136
03AC4DF8D366EACD6FED438C228EE7C620206E8E9BCFD3933B5592A24AB5D30D  Route137
500F1C78AFE7E50B626CF43364F5996CAC2C0DA1D51BDCA1CAB81542D2D91842  Route138
277C0A95020947F6A588D70AF2B857ED32A2111C48A82060EDE55948F5391930  arXiv:1503.05121 e-print
0A2E9EA5B9D0015D4B8532FA34FC16C2DDA9BA0E7545437279E9E4AA7D9AFA8E  arXiv:1707.01315 e-print
74074FCDA257ACB08A8F878440884FB2F355F783E50DB51D4E03AF2EAEC1E5B9  arXiv:2009.08969 e-print
2E9C268570A5683B5B78DE9DFB8463BF837DA4DCC57BE3484F218C5B0BAA2A4F  arXiv:2204.03754 e-print
2322C14A4DA95ED766911575DC734DE070E203385A9225594657C85F67D706A5  arXiv:2411.05770 e-print
```

All fetched primary-source material was stored inside `outputs/G341/sources/`, preserving the task write boundary.

## T14 — freeze and pre-completion validation

`RESULT.md` was frozen read-only after finalization. Final SHA-256:

`3A0F346B51638ED0FA87930CB083FD10910A66F52AE5E7E81E874142431D935C`

Recorded in `outputs/G341/RESULT.sha256` and immediately rehashed unchanged.

Pre-freeze/freeze validation:

- exact checker rerun: PASS (`9769 / 966 / 2045` counters);
- `git diff --check -- outputs/G341`: clean;
- owned-path status: only `?? outputs/G341/`;
- no reparse points under `outputs/G341`;
- RESULT explicitly states Goldbach remains OPEN;
- all research/fetched-source writes are inside `outputs/G341`;
- `RESULT.md` `IsReadOnly=True` after freeze;
- no Lean/lake; no push.

## T15 — durable completion

`child-complete goldbach-g341-260830` succeeded with persisted state:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `completion_ref = sha256:3A0F346B51638ED0FA87930CB083FD10910A66F52AE5E7E81E874142431D935C`.

No unresolved child-spawn attempt existed (`child-spawn-status` returned `[]`). The frozen RESULT was not modified after hashing.
