# G49 TRACE — hostile audit of Route018

Date: 2026-08-28
Durable child: `goldbach-g49-260828`
Logical session: `s_99d60cbffe3ce2def107f888`

## 0. Scope and workspace hygiene

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G49.md`.
- Shared workspace already contained unrelated modified/untracked parent/sibling material before G49 began. Per task, G49 will write only under `outputs/G49/` and will not reset/clean/edit shared files.
- No Lean/lake invocation. No push.

## 1. Sources read

- `synthesis/PARENT_ROUTE_018_unique_divisor_shell_obstruction.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- repaired `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- `outputs/PARENT/route018_unique_shell_probe.py`

## 2. First-principles rederivation of the shell coefficient

Route011 physical block is

\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk).
\]

For a fixed product `m=dk<N`, the contribution from all factorizations with `k` in the shell is

\[
\Lambda(N-m)\left[-\mu^2(m)
\sum_{\substack{d\mid m\\d>\alpha\\H\le m/d<2H}}
\mu(d)\log d\right].
\]

Thus

\[
A_H(m)=-\mu^2(m)
\sum_{\substack{d\mid m\\d>\alpha\\H\le m/d<2H}}
\mu(d)\log d.
\]

The omitted Route011 upper restriction `d<N/H` is automatic: from `m<N` and `m/d=k\ge H`, one gets `d=m/k<N/H`, strictly. No endpoint is lost.

For squarefree `m` and complementary divisor `k=m/d`, `d` and `k` are coprime and

\[
\mu(d)=\mu(m)\mu(k),\qquad \log d=\log m-\log k,
\]

so

\[
A_H(m)=-\mu(m)
\sum_{\substack{k\mid m\\H\le k<2H\\m/k>\alpha}}
\mu(k)(\log m-\log k).
\]

Sign check for the Route018 model `m=\ell pq` with three distinct primes and unique shell divisor `k=\ell`: `\mu(m)=-1`, `\mu(\ell)=-1`, hence

\[
A_H(m)=-\log(pq)<0.
\]

Equivalently, in the original `(d,k)` form the unique factorization has `d=pq`, `\mu(d)=+1`, so the outer coefficient is `-\mu(d)\log d=-\log(pq)`. Both derivations agree.

## 3. Exact divisor identities

For `m>1`, `\sum_{d\mid m}\mu(d)=0`. Also the standard identity

\[
\Lambda(m)=\sum_{d\mid m}\mu(d)\log(m/d)
\]

together with the previous zero sum gives

\[
\sum_{d\mid m}\mu(d)\log d=-\Lambda(m).
\]

Therefore for squarefree composite `m`, `\Lambda(m)=0` and the unrestricted divisor Möbius-log sum vanishes. This is full-divisor cancellation only; it does not imply cancellation after the dyadic `k`-shell and `d>\alpha` restrictions.

## 4. Unique-shell logic reduced to elementary inequalities

For `m=\ell pq` with distinct primes, a sufficient exact condition for

\[
\{k\mid m:H\le k<2H\}=\{\ell\}
\]

is

- `1,p,q < H`,
- `H\le\ell<2H`,
- `pq\ge 2H`.

Indeed the eight divisors are `1,p,q,pq,ell,ell p,ell q,ell pq`; the first three lie below `H`, `pq` is at or above the excluded upper endpoint `2H`, and `ell p,ell q,ell pq\ge2H` because `p,q\ge2` and `ell\ge H`. Route018's stronger `pq>2H` is safe.

For fixed `1/3<eta<1/2`, set `s=(1-eta)/2`. Then `s<eta` iff `eta>1/3`, and `2s=1-eta>eta` iff `eta<1/2`. Hence with `ell~X^eta`, `p,q~X^s`, asymptotically `p,q=o(ell)` and `pq/ell~X^(1-2eta)->infinity`. Since the dyadic `H` containing `ell` satisfies `ell/2 < H <= ell`, these imply `p,q<H` and `pq>2H` for sufficiently large `X`.

## 5. Reflected-prime/noncircularity check (preliminary)

Choosing an independent prime `n~X` before setting `N=m+n` is not a Goldbach-correlation input: `N` is not prescribed. It constructs a subsequence of even targets for which `N-m=n` is prime by definition. This is enough for a termwise coefficient obstruction. To make the infinitude explicit, take a rapidly increasing sequence of scales `X_j`; since `N_j~X_j`, the resulting targets can be forced distinct.

The construction appears to need less than PNT: Bertrand's postulate in fixed factor-2 intervals already supplies primes at the four required scales (with `p,q` chosen from disjoint comparable intervals if desired). This will be formalized in RESULT if no later obstruction appears.

## 6. Reproduction of parent finite examples

Executed `python outputs/PARENT/route018_unique_shell_probe.py`; all assertions passed. Reported exact diagnostics:

- `N=10^8`, `H=1024`, `(ell,p,q)=(1637,167,227)`, `m=62057033`, reflected prime `37942967`, shell `[1637]`, `A_H=-10.542943829898158`.
- `N=10^8`, `H=4096`, `(ell,p,q)=(4127,107,131)`, reflected prime `42151841`, shell `[4127]`, `A_H=-9.548026157663058`.
- `N=10^10`, `H=4096`, `(ell,p,q)=(6521,821,1091)`, reflected prime `4159068569`, shell `[6521]`, `A_H=-13.705373095285498`.

## 7. Independent coefficient and shell stress test

Created `outputs/G49/independent_audit.py` (dependency-free; deterministic 64-bit Miller–Rabin for finite primality diagnostics).

Results:

- 2500 randomized squarefree cases: the original `(d,k)` coefficient, the `m=dk` reindexed coefficient, and the squarefree complementary-divisor coefficient agreed numerically. The test explicitly retains strict `d>alpha`, strict `dk<N`, `[H,2H)`, and asserts that `d<N/H` is automatic whenever a reindexed term survives.
- All three parent examples independently rechecked for primality, shell uniqueness, `gcd(N,m)=1`, `gcd(N,ell)=gcd(N,pq)=1`, and `A_H(m)=-log(pq)`.
- Additional examples were constructed by selecting `ell,p,q,n` independently at the prescribed scales and then defining `N=ell*p*q+n`, with `X=10^16`. The shell conditions passed for eta labels `0.34,0.35,0.36,0.38,0.40,0.45,0.48,0.49`. In the eta=0.49 case, `pq/(2H)=1.1333...`, so even this fairly near-endpoint finite case already clears the shell.
- A separate diagnostic at the same finite X showed eta `0.495` and `0.499` can fail `pq>=2H` at this scale. This is expected finite-scale behavior, not an asymptotic counterexample: for each fixed eta<1/2, `pq/H ~ X^(1-2eta)->infinity`, but convergence becomes arbitrarily slow as eta approaches 1/2.

## 8. Endpoint and support observations sharpened

- `mu^2(m)` kills every nonsquarefree product. For squarefree `m`, each divisor pair `(d,k)` is automatically coprime, justifying `mu(d)=mu(m)mu(k)`.
- In the constructed term, `m=N-n<N` strictly because `n` is a positive prime. Since `d=pq>alpha`, one also has `k=ell=m/d<m/alpha<(N-1)/alpha=K` exactly (for the odd prime `n>=3`), so the `k<K` endpoint does not need a separate asymptotic argument.
- Since `gcd(N,m)=1`, every divisor of `m` is coprime to `N`; the constructed term survives all Route006/011 noncoprime exclusions.
- The full identity `sum_{d|m} mu(d) log d=0` for squarefree composite `m` does **not** generally cancel merely among the Route011 high-divisor dyadic blocks. The condition `d>alpha` removes part of the divisor lattice. For the model `m=ell p q`, asymptotically `1,p,q,ell<alpha` while `ell p,ell q,pq,m>alpha`; the full zero identity needs both sides. Route018 Section 4's phrase that the complete identity cancels "across different divisor scales / different dyadic H-blocks" should therefore be read as including scales outside the high-divisor family, or corrected to "across the full divisor lattice (and hence generally across shells and possibly across the alpha split)." This wording issue does not weaken the unique-shell obstruction.

## 9. Noncircularity conclusion

No circular Goldbach correlation is used. The construction does **not** start from a prescribed even `N` and ask for a prime `N-m`; it freely chooses an ordinary prime `n` and a squarefree composite `m` independently and defines the target by `N=m+n`. Thus primality of the reflected value is tautological for the constructed subsequence, exactly what a coefficient-level counterexample to termwise nonnegativity requires. It would be circular only if the target `N` were fixed first.

PNT is more than sufficient. A fixed-factor-interval prime existence theorem such as Bertrand's postulate can also supply primes at each of the four scales (choosing `p,q` from disjoint comparable factor intervals), after which exponent separation gives the shell inequalities. PNT is therefore not hiding any Goldbach-strength input.

## 10. Stronger range found during hostile audit

Route018's restriction `1/3<eta<1/2` is **not sharp** for the same three-prime model. The lower inequality was used only to force `p,q<H`. But being above the shell works equally well.

Keep the same symmetric exponents

\[
s=(1-eta)/2,\qquad ell\asymp X^eta,\qquad p,q\asymp X^s,\qquad n\asymp X,
\]

and `m=ell p q`, `N=m+n`.

- If `0<eta<1/3`, then `s>eta`, so `p,q/ell -> infinity`; hence eventually `p,q>2H`. Therefore `1` lies below the shell, `ell` is in it, and every divisor involving `p` or `q` lies above it. The shell is again exactly `{ell}`. Also `d=pq\asymp X^(1-eta)\gg sqrt(N)`, so `d>alpha`.
- If `1/3<eta<1/2`, Route018's original argument applies: `p,q<H` while `pq>2H`.
- At `eta=1/3`, exponent separation disappears but fixed multiplicative intervals can place `p,q` either both below `H` or both above `2H`; an explicit finite example was added to `independent_audit.py`.
- At `eta=1/2`, `pq` and `H` have the same power scale, but fixed constants can enforce `pq>2H`, while `p,q=o(H)` and `d=pq\asymp sqrt(N)>alpha=sqrt(N)/log^L N` for the Route006 fixed positive `L`; again an explicit finite example was added.

Thus the unique-shell negative-summand construction extends, with endpoint interval choices, to every fixed

\[
\boxed{0<eta\le 1/2}.
\]

The upper endpoint is natural for Route006: if `eta>1/2` and `H\asymp N^eta`, then any physical term would have `k\ge H` and `d>alpha`, hence

\[
dk \gg \frac{N^{eta+1/2}}{(\log N)^L}>N
\]

for large `N`, contradicting `dk<N`. So no Route011 physical term exists at such a power-scale shell eventually.

The independent script was extended below `eta=1/3`; at `X=10^16` it produced valid prime-reflected unique-shell examples for eta labels `0.10,0.20,0.30` as well as all previous labels through `0.49`. The final run again passed all 2500 coefficient stress cases and every finite example.

## 11. Finalization

- Wrote self-contained `outputs/G49/RESULT.md`.
- `git diff --check -- outputs/G49` passed.
- Secret scan of `outputs/G49` found no findings.
- Final `RESULT.md` SHA-256:

`c5bd92dc63d71c842b48d93574ad3dd35007ce807e70d8619384437c21ff2643`

- Marked durable child `goldbach-g49-260828` completed with completion reference `sha256:c5bd92dc63d71c842b48d93574ad3dd35007ce807e70d8619384437c21ff2643`.
- No Lean/lake. No push.
