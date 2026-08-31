# G590 PROVISIONAL — blind nonzero-shift gcd collapse and two-prime sieve

Date: 2026-08-31  
Durable child: `goldbach-g590-260831`  
Logical session: `s_2810d72bf4941d1f833903c3`

**BLIND STATUS:** frozen before reading `outputs/G584`, Route258, Route259, Route260, or any derived synthesis depending on them. The derivation below uses only the task-permitted Route253/G562–G575 ancestry, elementary algebra, and Robert C. Vaughan's author-hosted *Math 571, Chapter 4: The Selberg Sieve* (2025), read directly.

## Provisional verdict

On the hostile-certified U1 equality geometry

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\]

consider one bounded **nonzero** integer shift in the centered character incidence

\[
\boxed{h_2r_1p_1-h_1r_2p_2=k n},
\qquad k\ne0,
\tag{P.1}
\]

where `n~P` is prime, `p_i~G` are primes, `r_i~R` are squarefree physical residuals, and `0<|h_i|\ll H`. On a fixed compact `9/16<beta<7/12` strip the scale margins include

\[
G/(HR)\ge N^{c_\beta},\qquad n/(HR)\ge N^{c_\beta}
\]

for some fixed `c_beta>0`.

The blind derivation gives the following.

1. If
   \[
   g=(h_2r_1,h_1r_2),
   \]
   then
   \[
   \boxed{g\mid k}.
   \tag{P.2}
   \]
   Indeed `g|kn`, while `g<n` and `n` is prime, so `(g,n)=1`.

2. Put
   \[
   A=h_2r_1/g,\qquad B=h_1r_2/g,\qquad C=(k/g)n.
   \tag{P.3}
   \]
   Then `(A,B)=1` and every actual prime-pair solution satisfies
   \[
   \boxed{(AB,C)=1}.
   \tag{P.4}
   \]
   If a prime `ell|A,C`, then the equation `Ap_1-Bp_2=C` forces `ell|p_2`; but `ell<=|A|\ll HR\ll G\asymp p_2`, impossible. The argument for `B` is symmetric.

3. Every nonzero-shift solution has
   \[
   \boxed{p_1\ne p_2}.
   \tag{P.5}
   \]
   If `p_1=p_2=p`, then `(A-B)p=C=(k/g)n`. Since `p<G\ll n`, `p!=n`, while `|k/g|=O(1)<p`; hence `p|(k/g)` is impossible.

4. The coprime Diophantine equation
   \[
   Ap_1-Bp_2=C
   \tag{P.6}
   \]
   has the exact one-parameter form
   \[
   \boxed{p_1=u_0+Bt,\qquad p_2=v_0+At}
   \tag{P.7}
   \]
   for one particular solution `(u_0,v_0)`. The physical prime box is contained in a `t` interval of length
   \[
   X\ll \frac{Gg}{\max(|h_2|r_1,|h_1|r_2)}+1.
   \tag{P.8}
   \]
   Enlarging to a full interval of this length is harmless for an upper bound. Since `max(|h_2|r_1,|h_1|r_2)\ll HR`, one may choose a containing interval with `X\gg G/(HR)=N^{c_beta}` whenever the physical intersection is nonempty; thus `log X\asymp log N` uniformly on compact cells.

5. The two linear forms in (P.7) have an exact local root count. For a prime `ell`, let `nu(ell)` be the number of `t mod ell` for which
   \[
   (u_0+Bt)(v_0+At)\equiv0\pmod\ell.
   \]
   Using `(A,B)=1`, `(AB,C)=1`, and `Au_0-Bv_0=C`, one gets
   \[
   \boxed{
   \nu(\ell)=
   \begin{cases}
   1,&\ell\mid ABC,\\
   2,&\ell\nmid ABC.
   \end{cases}}
   \tag{P.9}
   \]
   If `ell|A` or `ell|B`, exactly one form has a root and the other is a nonzero constant mod `ell`. If `ell\nmid AB`, the two roots coincide iff `ell|C`.

   Actual odd prime solutions force `2|ABC`: if `A,B` are both odd then (P.6) makes `C` even, while if one of `A,B` is even then `2|AB`. Hence `nu(2)=1` and there is no parity singularity.

6. Therefore the exact Selberg local product is
   \[
   \boxed{
   \mathfrak S(A,B,C)
   =2C_2\prod_{\substack{\ell\mid ABC\\\ell>2}}
   \frac{\ell-1}{\ell-2},
   }
   \tag{P.10}
   \]
   with
   \[
   C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
   \]
   The identity follows by comparing the `nu(ell)=1` factor `ell/(ell-1)` with the generic `nu(ell)=2` factor `ell(ell-2)/(ell-1)^2`.

   Uniformly,
   \[
   \boxed{\mathfrak S(A,B,C)\ll\log\log N.}
   \tag{P.11}
   \]
   Indeed
   \[
   \frac{\ell-1}{\ell-2}
   =\frac\ell{\ell-1}\left(1+\frac1{\ell(\ell-2)}\right),
   \]
   the second Euler product converges, and the first restricted product is `M/phi(M)` for the squarefree kernel of `ABC`, hence `O(loglog(3|ABC|))`; here `|ABC|=N^{O(1)}`.

7. Vaughan's Selberg-sieve framework applies directly to the interval sequence in (P.7): for squarefree `d`, the number of `t` in an interval of length `X` for which `d` divides the product of the two forms is
   \[
   X\nu(d)/d+O(\nu(d)),
   \]
   by CRT. Choosing a fixed-power sieve level below the physical primes gives
   \[
   \boxed{
   \#\{(p_1,p_2)\text{ for fixed }h_i,r_i,k,n\}
   \ll
   \frac{Gg}{\max(|h_2|r_1,|h_1|r_2)}
   \frac{\log\log N}{(\log N)^2},
   }
   \tag{P.12}
   \]
   with the `+1`/endpoint cases absorbed because `G/(HR)` is a fixed positive power of `N`.

8. Summing (P.12) coefficient-blindly over all material `h_i` and residuals `r_i~R` costs only the natural equality volume. Since `g|k`, for bounded nonzero `k` one has `g=O_k(1)`, and
   \[
   \sum_{1\le |h_1|,|h_2|\ll H}
   \sum_{r_1,r_2\asymp R}
   \frac{G}{\max(|h_2|r_1,|h_1|r_2)}
   \ll
   GR\sum_{a,b\le CH}\frac1{\max(a,b)}
   \ll G R H=P.
   \tag{P.13}
   \]
   Consequently, for each fixed prime `n~P` and each bounded nonzero shift `k`,
   \[
   \boxed{
   \#\{(h_1,h_2,r_1,r_2,p_1,p_2):\text{(P.1)}\}
   \ll_k
   P\frac{\log\log N}{(\log N)^2}.
   }
   \tag{P.14}
   \]
   A fixed finite collection of nonzero shifts has the same order. If a future localizer permits `|k|\le(log N)^B`, the safe blind bound gains the explicit corresponding divisor/shift-family factor and should not be called purely iterated-logarithmic.

9. The residual Möbius sign is **not** geometrically annihilated on nonzero shifts. Let
   \[
   c=(r_1,r_2).
   \]
   Then `c|g|k`. Writing the squarefree residuals as
   \[
   r_1=c s_1,\qquad r_2=c s_2,
   \qquad (s_1,s_2)=1,
   \]
   gives
   \[
   \boxed{\mu(r_1)\mu(r_2)=\mu(s_1)\mu(s_2).}
   \tag{P.15}
   \]
   Only the bounded common factor `c` is squared out. The two macroscopic residual signs survive literally. The coefficient-blind sieve bound (P.14) takes no cancellation credit from them and erases them only when absolute values are deliberately taken.

10. Fixed-target legality is pointwise. The Selberg sieve is applied for each actual prime `n`, each actual bounded shift `k`, and the inherited fixed-adversarial-`N` smooth/one-count localizer held fixed. No average over the Goldbach target is introduced. The local product (P.10) is uniform in `A,B,C`, including the prime factor `n|C`; its contribution is `(n-1)/(n-2)=1+O(1/P)`.

## Interpretation

The nonzero shifted centered Gram is already much thinner coefficient-blindly than the zero-shift proportional floor: its raw support has the natural **two-prime sieve density** `1/(log N)^2`, up to the unavoidable local `O(loglog N)` factor. Moreover the physical residual Möbius signs survive on the nonzero shifts because any common residual divisor is forced into the bounded divisor set of `k`.

This does **not** prove the centered equality theorem or Goldbach. A support upper bound is positive and cannot be reinterpreted as signed cancellation. It does, however, reduce the analytic successor problem: after the proportional `k=0` family is separately centered, a future theorem only needs to monetize the still-surviving `mu(s_1)mu(s_2)` or another source of cancellation beyond the coefficient-blind two-prime support scale.

## Primary source used positively

Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve*, January 13, 2025, author-hosted at Penn State. The direct source was inspected, including Example 5 (binary Goldbach), where the two-form root model has `rho(p)=1` at target-dividing primes and `rho(p)=2` otherwise, together with the general Selberg upper-bound setup. A reproducible copy is cached at

`outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`

SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

No claim from G584 or Routes258–260 was used in this provisional derivation.

**Goldbach remains OPEN.**
