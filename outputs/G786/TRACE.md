# G786 TRACE

Date: 2026-09-01
Durable logical session: `s_dfdf9fd0683790351179fbeb`

## 0. Task and protocol

Read `tasks/G786.md` and `00_RESEARCH_PROTOCOL.md` before analysis. Respected the fixed-target rule, no target averaging, no Lean/lake, no push, and wrote only under `outputs/G786`.

Task target: attack the small Ramanujan modes left by G738 using affine Möbius Fourier cancellation / small-mode large sieve / bilinear or Matomäki--Radziwiłł style input while retaining both centered semiprime structures.

## 1. Frozen inputs

Read and hash-checked:

- G738 frozen `RESULT.md`, SHA-256 `21D599EC4CFD706E3FC5E9E79F8F9111F3F0A5C0AAF2AD074B4DE365C611B334`.
- G757 hostile audit `RESULT.md`, SHA-256 `7A8A09179D8DC6272E8E522C18A0BCFD94F138A3CD06DCBE02067426C147FDD9`.
- G563 frozen `RESULT.md`, SHA-256 `584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36`.

Important correction imported from G757: G738's `small main + R_L + tail` wording double-counts the candidate tail because `R_L` was defined as `physical-C_L`. G786 therefore uses only the exact two-piece identity `physical=C_L+R_L`, and treats its new mode deletions as bounds internal to `C_L`.

## 2. Exact algebra developed in G786

Starting from G738's Gram mode, write `r_0=(r,N_0)` and `s=r/r_0` and

`F_s(h)=sum_j a_j 1_{(s,q_j)=1} e_s(-h j)`.

Group by `j=v mod s`:

`T_v=sum_{j=v mod s} a_j 1_{(s,q_j)=1}`.

Then exact finite Fourier Parseval gives

`sum_{h mod s}|F_s(h)|^2 = s sum_v |T_v|^2`.

Since `j=v+s t`, the affine row satisfies exactly

`q_j=q_0+a v+a s t`.

This identifies the additive Fourier mode with refinement from modulus `a` to modulus `a s`. No coprimality assumption `(a,s)=1` is needed for this identity; the inherited unit mask is retained.

For prime `ell` not dividing `N_0`, remove the zero Fourier frequency from complete Parseval to obtain

`sum_{h=1}^{ell-1}|F_ell(h)|^2 = ell sum_v|T_v|^2-|sum_vT_v|^2`.

After multiplying by the G738 Ramanujan weight `(ell-1)^{-2}`, this is an exact nonnegative variance of the refined rows. If `ell|N_0`, then `s=1` and the mode is the untwisted energy `|sum_j A_j|^2/(ell-1)`.

These fixed-mode identities show that inter-mode averaging cannot alone erase the fixed primes after the PSD reorganization.

## 3. Growing-denominator deletion

Assume the inherited one-point row energy `sum|A_j|^2 << K^{1+o(1)}`. For each residue class `v mod s`, Cauchy gives

`|T_v|^2 <= (# row points in v) sum_{j=v}|A_j|^2`, with `#<=1+CK/s`.

Hence

`sum_{h mod s}|F_s(h)|^2 <= (K+s)K^{1+o(1)}`.

Insert the G738 mode weight `1/[phi(r_0)phi(s)^2]`. Use

`sum_{d|rad(N_0)}1/phi(d)=rad(N_0)/phi(rad(N_0))=N^{o(1)}`,

`sum_{s>=Y}1/phi(s)^2 << Y^{-1+o(1)}`,

and

`sum_{s<=L}s/phi(s)^2 << L^{o(1)}`.

This gives per outer state

`E_{s>=Y} << K^{2+o(1)}/Y + K^{1+o(1)}`.

Restoring the inherited `AR` outer scale and taking `Y=K^eta` yields a fixed-power deletion `AR K^{2-eta+o(1)}+AR K^{1+o(1)}`.

For `r_0`, use for fixed `0<theta<1`

`sum_{d|rad(N_0),d>=Y}1/phi(d) <= Y^{-theta} prod_{p|N_0}(1+p^theta/(p-1)) <= Y^{-theta}N^{o(1)}`.

This yields `AR K^{2-eta theta+o(1)}` for `r_0>=K^eta`.

Conclusion: inside the arithmetic main, the unresolved small-mode spectrum can be compressed to `r_0,s<K^eta` for arbitrarily small fixed positive `eta`, but no argument obtained here passes to `eta=0`.

## 4. Primary-source interface audit

### 4.1 Klurman--Mangerel--Teräväinen

Directly checked the primary article / arXiv metadata and theorem text:

O. Klurman, A. P. Mangerel, J. Teräväinen, *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), 366--446. DOI `10.1112/plms.12546`; arXiv:1909.12280v5.

Relevant theorem parameter: `epsilon >= (log(h/Q))^{-1/200}`. Their remarks explicitly say the Möbius specialization can be adapted to savings `(log(h/Q))^{-2+o(1)}`. Under the G786 identification `h/Q` (or ambient length/modulus depth) corresponds to `K` up to fixed small-mode factors, so this is logarithmic strength, not `K^{-delta}`.

Also checked the exceptional-set tradeoff. At smallest legal `epsilon`, `epsilon^200≈1/log K`; when `K=x^{kappa+o(1)}`, the factor `x^{-epsilon^200}` is only `exp(-1/kappa+o(1))`, not a new fixed power of `K`. Fixed `epsilon` improves the exceptional set but gives only a fixed variance factor. `epsilon=K^{-delta}` is outside the legal range.

No positive theorem from this source is imported into G786; this is a no-match audit.

### 4.2 Matomäki--Radziwiłł--Shao--Tao--Teräväinen 2026

Directly checked the primary open-access article:

K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. 244 (2026), 967--1091. DOI `10.1007/s00222-026-01408-6`.

Theorem 1.1(i) gives Möbius/nilsequence discorrelation `H/log^A X` for almost all consecutive intervals with `H>=X^{1/3+epsilon}`. Linear phases are included as nilsequences.

This does not directly apply to `mu(q_0+a j)` because the Möbius argument is sampled on a sparse progression of spacing `a≈Q/K` whose full `K`-point row spans `asymp Q`. In the strict top M1 geometry from G563, `a=A>Q^{5/6+eta_0}` and therefore `K<Q^{1/6-eta_0}`. The theorem's minimum consecutive interval scale is much larger than the row point count and does not create a power-saving estimate normalized to the `K` points of one affine row. Its displayed saving is logarithmic in any event.

No positive theorem from this source is imported into G786; this is a no-match audit.

## 5. Bilinear/semiprime check

G563 proves on compact strict M1 cells that both physical primes in the semiprime coefficient satisfy

`P/K^2 >= N^{1/6+eta_P}` and `T/K^2 >= N^{1/12+eta_T}`.

Therefore opening one physical prime does not leave a long one-dimensional `j` or `k` progression. It produces a sparse modular-hyperbola incidence with at most one row point on a fiber. This blocks the naive plan of attaching a standard short-interval/short-AP Möbius theorem after opening one semiprime factor.

The exact G757 remainder must retain `mu(q_1),mu(q_2),beta^o(b_1),overline{beta^o(b_2)}` and both physical equations. No Cauchy step was used to erase a centered semiprime structure and then reuse its sign later.

## 6. Final result status

New proved components:

- exact Fourier/CRT refinement;
- exact fixed-prime variance formulas;
- fixed-power deletion of growing effective Fourier denominator `s>=K^eta` inside the arithmetic-main gate;
- fixed-power deletion of large `r_0>=K^eta` inside the arithmetic-main gate.

Unresolved:

- bounded/very-small Fourier modes;
- fixed-power affine Möbius BDH/Fourier theorem at depth `K`;
- centered four-structure remainder;
- whole M1 and Goldbach.

The recommended successor is a bounded-mode power-strength affine Möbius theorem or a joint four-structure spectral/covariance theorem before separate norms.

## 7. Validation plan

Task-owned diagnostic `checker.py` verifies the finite identities. Final validation records command output in `final_tests.txt`, hashes `RESULT.md`, marks it read-only, checks task scope and scans `outputs/G786` for common secrets.
