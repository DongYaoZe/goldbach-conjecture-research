# G841 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g841-260901`  
Logical session: `s_7827224e06f182eb4ef960cf`

## 0. Assignment and protocol

Read `tasks/G841.md` and `00_RESEARCH_PROTOCOL.md` before substantive analysis. Started a new durable Goal session and bound it to LWS child id `goldbach-g841-260901`.

Task objective: attack the fixed small Ramanujan modes left by G786. Seek a fixed-depth fixed-`K`-power affine Möbius Fourier/BDH theorem uniformly through the physical row parameters, or prove a sharper obstruction. Log-only almost-all-modulus estimates are explicitly insufficient.

Constraints respected throughout:

- fixed adversarial even target `N`; no target average introduced;
- physical sign chronology respected; no Möbius sign reused after Gram/PSD;
- no Lean/lake;
- no push;
- writes confined to `outputs/G841`;
- finite computation used only diagnostically;
- Goldbach status kept OPEN.

## 1. Frozen inputs read and hash-checked

- `tasks/G841.md`: `1412C4308DD9515A0A5BFCD5D7814CB57CDFA2408B55ED8F248ABCD2FAB3DE6C`.
- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `outputs/G563/RESULT.md`: `584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36`.
- `outputs/G738/RESULT.md`: `21D599EC4CFD706E3FC5E9E79F8F9111F3F0A5C0AAF2AD074B4DE365C611B334`.
- `outputs/G757/RESULT.md`: `7A8A09179D8DC6272E8E522C18A0BCFD94F138A3CD06DCBE02067426C147FDD9`.
- `outputs/G786/RESULT.md`: `C529DE082A7E59211C2E23A0102B2B4A67E414A1CD088D950083EB0F2E30FAF3`.

No unfinished sibling output was used as certified evidence. A search of neighboring Wave34 task packets for `Mertens`, `zero-free`, `bounded-mode`, `Ramanujan`, and `BDH` found no sibling packet independently aimed at the same Mertens reduction; G822 was an unrelated h-Poisson task.

## 2. Starting exact formulas

Frozen G738/G757 gives on the full unmasked factorized row square, for squarefree `r>1`, `r0=(r,N0)`, `s=r/r0`,

`1/[phi(r0)phi(s)^2] * sum_{h mod s}^* |sum_j A_j 1_(s,q_j)=1 e_s(-hj)|^2`.

G786 proved:

- exact affine refinement `q_{v+st}=q0+av+as t`;
- fixed prime variance identities;
- fixed-power deletion of all growing `s>=K^eta` inside the arithmetic main;
- fixed-power deletion of all growing `r0>=K^eta`;
- no source-legal closure for the remaining bounded modes.

Frozen G563 supplies the raw scalar affine Möbius variance on the primitive face:

`V_mu(X,A)=sum_{a~A} sum_{u mod a}^* |sum_{n~X,n=u mod a} mu(n)W(n/X)|^2`,

with `A=X/K`, strict top depth `K=X^{kappa+o(1)}`, `0<kappa<1/6`, and sufficient fixed-power target

`V_mu(X,A) << X^2 K^{-delta}`.

This scalar gate arises exactly after `beta=lambda+beta^circ` as a sufficient component; the true centered semiprime-weighted gate is harder.

## 3. New exact fixed-s Mertens-channel lemma

Let `s` be squarefree and `(a,s)=1`. For `q_j=q0+aj`, define

`F_h=sum_j x_j 1_(s,q_j)=1 e_s(-hj)`.

Because `j=a^{-1}(q_j-q0) mod s`, the primitive `h` family is, up to a unit phase, the same as

`T_t=sum_j x_j 1_(s,q_j)=1 e_s(t q_j)`, `t mod s` primitive.

Summing over primitive `t` gives

`sum_t T_t=sum_j x_j 1_(s,q_j)=1 c_s(q_j)`.

Since `s` is squarefree and `(s,q_j)=1`, `c_s(q_j)=mu(s)`, hence

`sum_t T_t=mu(s) M_s`,

where `M_s=sum_j x_j1_(s,q_j)=1`.

Cauchy then gives the exact lower bound

`sum_h^* |F_h|^2 >= |M_s|^2/phi(s)`.

After the G738 mode weight this becomes

`>= |M_s|^2/[phi(r0)phi(s)^3]`.

This is the key new source-free result. It shows that fixed `s>1` still contains an untwisted coprime row; primitive Fourier averaging cannot erase it.

Special check: on the primitive descent `N0=N` with even `N`, all `q_j` are odd. The `r=2` mode has `r0=2,s=1` and is exactly `|sum_j A_j|^2` because `phi(2)=1`.

## 4. New outer-family lower bound

To turn the rowwise channel into a global Möbius obstruction, restrict the exact G563 raw scalar modulus family to prime slopes `p~A` with `p` coprime to `Ns`.

### 4.1 Prime supply

Primary source checked directly:

Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442v1.

The primary arXiv HTML displays:

- `pi(x)>=x/(log x-1)` for `x>=5393`;
- `pi(x)<=x/(log x-1.1)` for `x>=60184`.

Therefore `pi(2A)-pi(A) >> A/log A` for large `A`.

The fixed target can remove only `O(log N/log A)=O_cell(1)` primes of size `A`; fixed `s` removes finitely many more. Hence the admissible prime-slope family still has `>>A/log A` members.

The arXiv record was checked on 2026-09-01. It lists only v1 and no withdrawal/correction notice.

### 4.2 Select one legal primitive h for a global additive twist

For a fixed primitive `t mod s` and prime `p` not dividing `s`, choose

`h_p=-tp mod s`.

On `n=u+pj`,

`e_s(-h_p j)=unit_phase(p,u)*e_s(tn)`.

Thus the full primitive-h energy contains one selected h that realizes the same global twist in every row for that prime slope.

Let

`T_{s,t}(X)=sum_(n,s)=1 mu(n)e_s(tn)W(n/X)`.

Summing row sums over reduced `u mod p` removes only terms `p|n`. There are `O(X/p)=O(K)` such terms in a fixed dyadic support, so the omitted contribution is `O_W(K)`.

Cauchy over the `p-1` reduced residues gives

`sum_u^* |S_{p,u,t}|^2 >= (|T_{s,t}|-C_WK)_+^2/(p-1)`.

Summing over `>>A/log A` primes and using `p~A` gives

`E_s >= c_s (|T_{s,t}|-C_WK)_+^2/log A`.

Finally the exact primitive-frequency Ramanujan average gives

`sum_t^* T_{s,t}=mu(s) M_{s,W}`,

where `M_{s,W}=sum_(n,s)=1 mu(n)W(n/X)`. Hence some `t` has `|T_{s,t}|>=|M_{s,W}|/phi(s)` and

`E_s >>_s (|M_{s,W}|-C_{s,W}K)_+^2/log A`.

No target average enters this derivation.

## 5. Consequence for a hypothetical fixed-K power theorem

If the generic raw fixed-s affine Fourier energy satisfies

`E_s <<_s X^2 K^{-delta}`

for fixed `delta>0`, then

`M_{s,W}(X) <<_s K + X K^{-delta/2}(log X)^{1/2}`.

On a compact strict M1 cell, `K=X^{kappa+o(1)}` with `0<kappa<1/6`. After weakening to `0<delta<=1`, the `K` term is smaller by a fixed power, giving

`M_{s,W}(X) << X^{1-kappa delta/2+o(1)}`.

This is a fixed-power smoothed coprime-Mertens estimate.

For `s=1` it applies directly to the frozen G563 scalar variance target. For every fixed squarefree `s>1`, the same obstruction survives because of the coprime-Mertens channel.

## 6. Zero-free-strip implication and guardrail

A bound for one isolated smooth weight does not automatically give the cumulative Mertens function, so G841 explicitly avoids that overclaim.

If the hypothetical theorem is uniform over a standard finite family of dyadic windows/partition weights sufficient to reconstruct cumulative sums, then dyadic reconstruction gives

`M_s(x)=sum_{n<=x,(n,s)=1}mu(n) << x^{1-eta}`

for some fixed `eta>0`.

Partial summation then makes

`sum_(n,s)=1 mu(n)n^{-z}`

holomorphic for `Re z>1-eta`. Since

`sum_(n,s)=1 mu(n)n^{-z}=1/zeta(z) * prod_{p|s}(1-p^{-z})^{-1}`

and the finite factors are nonzero for `Re z>0`, this implies a fixed zero-free strip for zeta.

This is recorded as a proved implication under the explicit window-uniformity hypothesis, not as an unconditional theorem.

## 7. Current zero-free-region status check

Primary/current publisher source checked:

Michael J. Mossinghoff, Timothy S. Trudgian, Andrew Yang, *Explicit zero-free regions for the Riemann zeta-function*, Research in Number Theory 10 (2024), Article 11, DOI `10.1007/s40993-023-00498-y`.

Publisher version of record gives no zeros in, among other regions,

`sigma >= 1 - 1/[55.241(log|t|)^(2/3)(loglog|t|)^(1/3)]`

for `|t|>=3`, and

`sigma >= 1 - 1/[5.558691 log|t|]`

for `|t|>=2`.

The source is current and no correction/withdrawal notice was observed. A web search through 2026-09-01 also found later 2025/2026 papers on zero-free-region criteria, consequences, and other zeta/L-function contexts, but no verified published unconditional fixed strip for the Riemann zeta-function. This literature comparison is not a positive input to the G841 proof.

## 8. Interpretation for the exact physical Gate A

Critical guardrail: the exact G738/G786 amplitude is `A_j=mu(q_j)Lambda_j`, where `Lambda_j` contains one-point profile/smooth/conductor data. The new lower bound then controls the weighted untwisted row

`sum_j mu(q_j)Lambda_j1_(s,q_j)=1`.

Therefore G841 does not prove the exact special-profile Gate A impossible. A special structural identity in `Lambda_j` could in principle annihilate the Mertens channel.

What is rigorously established:

- any generic theorem broad enough to include the scalar profile inherits the power-Mertens obstruction;
- the frozen G563 scalar sufficient gate inherits it directly;
- fixed `s>1` primitive Fourier averaging does not avoid it;
- mean-subtracted BDH only moves the principal Mertens term and must restore it;
- the Möbius signs cannot be reused after PSD.

No frozen result proves a special fixed-mode centering identity for `Lambda_j`.

## 9. Strategic successor

Highest priority: return to G786 Gate B and retain

`mu(q1), mu(q2), beta_K^circ(b1), conjugate(beta_K^circ(b2))`

jointly before PSD/Cauchy. A joint theorem could cancel the determinant-local candidate main against the true physical centered remainder and need not prove a standalone Mertens power estimate.

Second priority: derive the exact physical one-point profile and test whether its fixed-mode projection has an exact zero-mean/oscillatory identity before any positive norm.

Deprioritize another generic logarithmic almost-all-modulus theorem or a bounded-h large sieve; neither reaches the new obstruction.

## 10. Finite diagnostic

Wrote `checker.py` under the task-owned output directory. It checks randomized fixed-s channel inequalities, affine reparametrization, Ramanujan primitive-frequency averaging, and a finite prime-modulus selected-twist Cauchy lower bound.

Run result:

- PASS fixed-s randomized cases: 400;
- max `rhs/lhs = 1.000000000000` (equality cases include `s=1`);
- finite prime-modulus diagnostic used 73 primes;
- full fixed-s Fourier energy `266632.000000`;
- selected-twist Cauchy lower bound `10.999709`;
- PASS.

These are diagnostics only.

## 11. Final validation plan

Before completion:

1. write `SOURCE_MANIFEST.txt`;
2. run `checker.py` again and save output;
3. validate required OPEN/caveat markers;
4. `git diff --check -- outputs/G841`;
5. task-owned scope/status check;
6. secret-scan `outputs/G841`;
7. hash `RESULT.md` to `RESULT.sha256`;
8. freeze `RESULT.md` read-only;
9. run final secret/scope checks;
10. mark the durable child complete and finish the Goal/session.
