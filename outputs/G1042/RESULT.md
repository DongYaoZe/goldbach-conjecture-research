# G1042 RESULT — the known prime-specific vector theorem meets, but does not cross, the 4/7 wall

Date: 2026-09-03

Durable child: `goldbach-g1042-260901`

Logical session: `s_4bdeeee128c5d41a4af9437a`

## Executive verdict

G1042 finds a literal prime-specific theorem for the reciprocal prime sum produced by G980, but it does **not** certify any nonempty fixed interval with

\[
\beta>\frac47.
\]

The decisive current prime input is the Korolev–Changa estimate for homogeneous Kloosterman sums with primes.  In the G980 geometry

\[
q\asymp N^{1/2},\qquad P=N^\beta=q^{2\beta},\qquad H=P/q=N^{\beta-1/2},
\]

with `4/7 < beta < 7/12`, their theorem is in its long-range branch and gives, on the primitive face `(Nh,q)=1`,

\[
T_q(h):=\sum_{n\asymp P}\Lambda(n)W(n/P)e_q(Nh\bar n)
\ll P^{15/16}N^{o(1)}.
\tag{1042.1}
\]

The dyadic/smooth form follows from the published initial-segment theorem by the same legal fixed-depth Abel/Stieltjes restoration already used in the G980 packet; it changes no power exponent.

This pointwise prime saving is real.  However, once the physical `h` sum is restored, it gives

\[
\sum_{h\asymp H}c_hT_q(h)
\ll H P^{15/16}N^{o(1)}.
\tag{1042.2}
\]

By contrast, the exact complete-`h` energy identity gives

\[
\sum_{h\bmod q}|T_q(h)|^2
=q\sum_{x\bmod q}|A_q(x)|^2
\ll P^2N^{o(1)},
\tag{1042.3}
\]

and therefore the neutral vector estimate

\[
\sum_{h\asymp H}c_hT_q(h)
\ll P H^{1/2}N^{o(1)}.
\tag{1042.4}
\]

The ratio of the prime-pointwise route (1042.2) to the neutral vector route (1042.4) is

\[
H^{1/2}P^{-1/16}
=N^{(7\beta-4)/16}.
\tag{1042.5}
\]

Hence the two estimates are exactly equal at `beta=4/7`, and the prime-pointwise route is strictly worse by a fixed power for every `beta>4/7`.

More strongly, every Hölder interpolation generated solely from the complete `L^2` energy (1042.3) and the Korolev–Changa `L^infty` bound (1042.1) is non-improving to the right of `4/7`.  For `2 <= p <= infinity`,

\[
\|T_q\|_p
\ll P^{15/16+1/(8p)}N^{o(1)},
\tag{1042.6}
\]

so bounded material coefficients give

\[
\left|\sum_hc_hT_q(h)\right|
\ll H^{1-1/p}P^{15/16+1/(8p)}N^{o(1)}.
\tag{1042.7}
\]

Relative to (1042.4), its power ratio is

\[
N^{\frac{p-2}{16p}(7\beta-4)}.
\tag{1042.8}
\]

This is `1` at `p=2`, and is a strict loss for every `p>2` and every `beta>4/7`.  Thus the natural attempt to combine the actual-prime pointwise theorem with the exact vector energy cannot manufacture a post-`4/7` gain.

The current 2026 Pascadi bilinear Kloosterman estimates also do not close this short-`h` geometry.  In the physical near-prime factorization `q=rp`, the residual factor has size `r=H^2`; the first term of the near-prime corollary contributes `r/sqrt(H)=H^{3/2}` when the short bilinear variable is `H`.  In the more general bounded-coefficient theorem, the displayed short-variable term

\[
q^{(1-\delta)/4}/\widetilde N^{1/2},\qquad 0\le\delta\le 1/24,
\]

with `widetilde N <= H <= q^{1/6}`, is at least

\[
q^{5/32},
\tag{1042.9}
\]

and is therefore power-losing.  These are theorem-interface failures, not impossibility results for a new prime-specific covariance theorem.

Consequently the certified G1042 interval is

\[
\boxed{\textbf{EMPTY}.}
\tag{1042.10}
\]

The sharp successor is a genuinely **joint prime/h full-vector covariance theorem**, not a stronger scalar prime Fourier norm and not pointwise prime cancellation followed by positive `h` restoration.  A sufficient fixed-`q` target is

\[
\boxed{
\sum_{h\asymp H}c_h
\sum_{n\asymp P}\Lambda(n)W(n/P)e_q(Nh\bar n)
\ll P H^{-\theta}N^{o(1)}
}
\tag{1042.11}
\]

for some fixed `theta>0` on a nonempty compact `beta` interval, with the exact physical coefficient, gcd descendants and bounded-variation restoration included.  Equivalently, after G980 completion,

\[
\sum_hc_h\frac1q\sum_{k\ne0}\widehat A_q(k)S(Nh,k;q)
\ll P H^{-\theta}N^{o(1)}.
\tag{1042.12}
\]

Because the physical packet has the outside factor `1/H` and at most `Q=N^{1/2}` moduli, while `P=QH`, (1042.11) restores globally to

\[
\frac QH\,P H^{-\theta}=N H^{-\theta},
\tag{1042.13}
\]

which is fixed-power subcritical.  This makes explicit what the next theorem must see: covariance between the **actual prime Fourier vector** and the short `h`-Kloosterman family, or an equally strong signed cross-modulus mechanism before positivity.

Binary Goldbach remains **OPEN**.

---

## 1. Fixed-target packet inherited from G980

Fix one sufficiently large adversarial even integer `N`; no target averaging is used.

The maintained post-`4/7` equality scales are

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q=N^{\beta-1/2},
\tag{1042.14}
\]

\[
R=H^2=N^{2\beta-1},\qquad G=Q/R,
\qquad \frac47<\beta<\frac7{12}.
\tag{1042.15}
\]

The physical modulus is `q=rp ~ Q`, with `r` squarefree and `Omega(r)=7`, and `p` the unique giant prime.  In this strip `p>r` at power scale, so the physical one-count remains uniquely recoverable from `q=rp`.

G980 proved the exact reciprocity-to-completion identity

\[
\sum_n a_ne_q(Nh\bar n)
=\frac1q\sum_{k\bmod q}\widehat A_q(k)S(Nh,k;q),
\tag{1042.16}
\]

where

\[
A_q(x)=\sum_{n\equiv x\pmod q}a_n,
\qquad
\widehat A_q(k)=\sum_n a_ne_q(-kn).
\tag{1042.17}
\]

This conversion is exact and linear.  It takes no absolute value, squares no physical coefficient, and leaves the residual/giant-prime one-count and all still-live Möbius/kappa/root-number descendants untouched.

G1042 therefore starts after the algebraic conversion.  Its question is whether the **actual prime vector** in (1042.16) admits a theorem stronger than coefficient-uniform positive restoration.

---

## 2. Literal prime-specific source match: Korolev–Changa

Primary source audited directly:

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94–101; English translation Math. Notes 108:1 (2020), 87–93, DOI `10.4213/mzm12693` / `10.1134/S0001434620070081`.

The current MathNet record was checked during this child run; no correction or withdrawal marker invalidating the theorem used below was found.

Their Theorem 1 treats arbitrary modulus `q`, `(a,q)=1`, and

\[
q^{1/2+\varepsilon}\le X\le q^{3/2}.
\]

In the longest displayed branch `q^{12/13} <= X <= q^{3/2}`, the theorem yields, up to `q^{o(1)}`,

\[
\sum_{n\le X}'\Lambda(n)e_q(a\bar n)
\ll X^{15/16}q^{o(1)}.
\tag{1042.18}
\]

In the G1042 packet `X=P=q^{2\beta}`, and

\[
2\beta\in(8/7,7/6)\subset(12/13,3/2),
\tag{1042.19}
\]

so the last branch applies throughout the entire post-`4/7` strip.  On the clean primitive face, take `a=Nh` with `(Nh,q)=1`.  Dyadic localization and a fixed smooth weight are recovered by Abel/Stieltjes partial summation at logarithmic cost only, giving (1042.1).

This is a literal prime-specific input; unlike an arbitrary-coefficient bilinear theorem, it uses the arithmetic nature of the prime coefficient.

**Classification:** `primary-source literature input, positively matched on the primitive face`.

---

## 3. Direct pointwise restoration still gives no deletion interval

Using (1042.1), bounded physical `c_h`, and positive restoration in `h`,

\[
\frac1H\sum_{h\asymp H}c_hT_q(h)
\ll P^{15/16}N^{o(1)}.
\tag{1042.20}
\]

Restoring the `Q=N^{1/2}` physical moduli positively gives global power

\[
Q P^{15/16}
=N^{1/2+15\beta/16+o(1)}.
\tag{1042.21}
\]

At the two limiting endpoints,

\[
E_{\rm KC}(4/7)=\frac{29}{28}>1,
\qquad
E_{\rm KC}(7/12)=\frac{67}{64}>1.
\tag{1042.22}
\]

Thus direct use of the prime theorem gives no fixed-power deletion anywhere in the target strip.

It is useful but potentially misleading to note that the scalar prime theorem saves

\[
P^{-1/16}=q^{-\beta/8}
\tag{1042.23}
\]

against the trivial pointwise prime sum.  At `beta=4/7`, `beta/8=1/14`, numerically the same exponent as G980's extra full-vector saving threshold.  These are **not additive savings**.  The pointwise route has already forfeited the complete-`h` square-root energy gain.  At `beta=4/7`, (1042.23) is exactly consumed by replacing that `h`-energy estimate with pointwise restoration; equation (1042.5) shows the two routes merely tie.  No additional `1/14` remains to close the packet.

---

## 4. Exact complete-h energy identity

For the actual residue aggregation

\[
A_q(x)=\sum_{n\equiv x(q)}a_n,
\]

define

\[
T_q(h)=\sum_x^*A_q(x)e_q(Nh\bar x).
\]

On `(N,q)=1`, complete additive orthogonality in `h mod q` gives exactly

\[
\begin{aligned}
\sum_{h\bmod q}|T_q(h)|^2
&=q\sum_x^*|A_q(x)|^2.
\end{aligned}
\tag{1042.24}
\]

As in G980, because `P/q=H`, every residue class meets the physical hard interval in `O(H)` integers.  After the already-certified fixed-depth coefficient separation,

\[
\max_x|A_q(x)|\ll HN^{o(1)},
\qquad
\sum_x|A_q(x)|\ll PN^{o(1)}.
\tag{1042.25}
\]

Therefore

\[
q\sum_x|A_q(x)|^2
\ll qHPN^{o(1)}=P^2N^{o(1)},
\tag{1042.26}
\]

hence

\[
\|T_q\|_{\ell^2(h\bmod q)}\ll PN^{o(1)}.
\tag{1042.27}
\]

Restricting to the physical interval `h~H` and pairing with `||c||_2 << H^{1/2}N^{o(1)}` yields (1042.4).

After the outside `1/H`, one fixed modulus costs `P/H^{1/2}`; restoring `Q` moduli gives

\[
Q P H^{-1/2}=N H^{1/2},
\tag{1042.28}
\]

which is exactly the neutral G980 scale.  Thus the `h`-energy identity is another exact representation of the same material half-square-root wall, not a new loss.

---

## 5. Interpolation obstruction: prime pointwise + exact energy cannot cross 4/7

Combine

\[
\|T_q\|_2\ll PN^{o(1)}
\]

with

\[
\|T_q\|_\infty\ll P^{15/16}N^{o(1)}.
\]

Riesz/Hölder interpolation gives, for `2 <= p <= infinity`,

\[
\|T_q\|_p
\ll
P^{2/p}\,
P^{(15/16)(1-2/p)}N^{o(1)}
=P^{15/16+1/(8p)}N^{o(1)}.
\tag{1042.29}
\]

For bounded material coefficients,

\[
\|c\|_{p'}\ll H^{1-1/p}N^{o(1)},
\tag{1042.30}
\]

so

\[
B_q:=\sum_{h\asymp H}c_hT_q(h)
\ll H^{1-1/p}P^{15/16+1/(8p)}N^{o(1)}.
\tag{1042.31}
\]

Divide by the neutral `P H^{1/2}`.  Using `H=N^{\beta-1/2}` and `P=N^\beta`, the exact exponent is

\[
\frac{p-2}{16p}(7\beta-4).
\tag{1042.32}
\]

For every `beta>4/7`, this is zero only at `p=2` and positive for every `p>2`.  Therefore no Hölder interpolation between the known prime pointwise theorem and the exact complete energy improves the G980 neutral vector bound.

This is the sharpest exact obstruction established by G1042.  It does **not** rule out a new moment theorem for the actual prime vector whose moments contain cancellation not implied by the two endpoint norms.

**Classification:** `proved lemma from exact energy + literature pointwise bound`.

---

## 6. Current 2026 bilinear Kloosterman interfaces do not repair the short-h geometry

A current primary source was also audited:

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geometric and Functional Analysis, published 21 August 2026, DOI `10.1007/s00039-026-00746-0`, arXiv `2511.08445`.

The current publisher/arXiv records were checked during this child run; no correction/withdrawal marker invalidating the inspected statements was found.

The paper contains significantly stronger arbitrary-coefficient complete-Kloosterman estimates than older balanced-range results.  Two interfaces were tested against the physical G1042 geometry.

### 6.1 Near-prime corollary

For a modulus factored as a prime times a residual factor, the near-prime corollary contains the normalized term

\[
\frac{q_{\rm residual}}{\sqrt{N_{\rm short}}}.
\tag{1042.33}
\]

Here the exact physical factorization has residual

\[
r=H^2,
\tag{1042.34}
\]

and one bilinear variable is the physical `h` variable of length `H`.  If the Fourier block is at least as long as `H`, the short variable is `H`, so (1042.33) is

\[
\frac{r}{\sqrt H}=H^{3/2},
\tag{1042.35}
\]

a power loss.  If the Fourier block is shorter than `H`, the denominator becomes even smaller.  Thus the near-prime factorization is geometrically hostile here despite being powerful in balanced settings.

### 6.2 General bounded-coefficient theorem

The bounded-coefficient theorem contains a displayed term

\[
\frac{q^{(1-\delta)/4}}{\widetilde N^{1/2}},
\qquad 0\le\delta\le\frac1{24},
\tag{1042.36}
\]

where `widetilde N` is the shorter bilinear length.  In the G1042 geometry,

\[
\widetilde N\le H=q^{2\beta-1}\le q^{1/6}.
\tag{1042.37}
\]

Even at the most favorable allowed `delta=1/24` and the largest possible `H=q^{1/6}`, (1042.36) is at least

\[
q^{23/96-1/12}=q^{5/32},
\tag{1042.38}
\]

so this theorem component is power-losing before any complete Fourier-block restoration.

Consequently the current 2026 general bilinear theorem does not supply the missing prime-specific covariance in this very short-`h` regime.

No modulus-average corollary is used positively in G1042: the physical vector `\widehat A_q(k)` itself changes with `q`, and no verified current theorem was found that accepts this exact varying prime vector together with the physical signed `q=rp` one-count without first replacing it by a coefficient-uniform envelope.

**Classification:** `primary-source theorem-interface no-go; not an impossibility theorem`.

---

## 7. Zero mode and sign/one-count chronology

G1042 keeps the G980 chronology intact.

1. `N` is fixed and adversarial throughout; there is no target averaging.
2. The physical modulus is retained as `q=rp`; no refactorization after positivity is used.
3. The completion (1042.16) is exact and linear, so surviving Möbius/kappa/root-number/Buchstab coefficients are not erased there.
4. The `k=0` completion mode is the G980 Ramanujan-sum mode and remains globally `O(PN^{o(1)})=o(N)`; it is separated before testing the nonzero vector.
5. The Korolev–Changa theorem is applied only on the primitive face `(Nh,q)=1`.  Failure to close already on this clean face is sufficient for the present theorem-interface no-go; no favorable gcd descendant is assumed.
6. A modulus-by-modulus absolute estimate spends the surviving cross-`q` sign.  G1042 never reuses that sign after such positivity.
7. No scalar `L^2` compression of the prime Fourier vector is claimed; G980's deterministic lower floor already warns that this cannot pay the whole material factor on a positive prime slice.

---

## 8. Weakest sufficient successor theorem

The current source inventory shows why a successful successor must be genuinely joint.

A sufficient fixed-modulus theorem is: for one fixed adversarial even `N`, on some compact nonempty `K subset (4/7,7/12)`, for the exact physical `q=rp`, hard-prime weight and material `h` coefficient, prove uniformly

\[
B_q
:=
\sum_{h\asymp H}c_h
\sum_{n\asymp P}\Lambda(n)W(n/P)e_q(Nh\bar n)
\ll P H^{-\theta}N^{o(1)}
\tag{1042.39}
\]

for some `theta=theta_K>0`, including fixed-target gcd descendants and all legal bounded-variation restoration.

After exact G980 completion this is precisely the prime-specific full-vector covariance statement

\[
\sum_hc_h\frac1q\sum_{k\ne0}\widehat A_q(k)S(Nh,k;q)
\ll P H^{-\theta}N^{o(1)}.
\tag{1042.40}
\]

Since the physical packet has outside normalization `1/H`, positive restoration of at most `Q` moduli gives

\[
\frac QH P H^{-\theta}
=N H^{-\theta}.
\tag{1042.41}
\]

Thus any fixed `theta>0` is enough for a fixed-power deletion on that compact interval.  At the exact endpoint-strength level, `theta=0` plus a separately proved sufficiently large negative logarithm after **all** physical restorations would also be useful, but G1042 does not claim such a theorem.

The important distinction is that (1042.39) is stronger than either endpoint estimate used in Section 5: it must detect cancellation in the **joint `(prime,h)` covariance**, not merely interpolate a scalar prime estimate with a complete-energy norm.

A signed joint `(h,k,q)` theorem before modulus-by-modulus positivity would be an equally valid successor, but it has a stronger interface and is not the weakest fixed-`q` target.

---

## 9. Exact diagnostics

`outputs/G1042/CHECKER.py` uses exact rational arithmetic to verify:

- the neutral G980 global endpoint exponents are `29/28` and `25/24`;
- the direct Korolev–Changa global endpoint exponents are `29/28` and `67/64`;
- the pointwise-prime/neutral ratio is exactly neutral at `beta=4/7` and worsens by `N^(1/192)` at `beta=7/12`;
- the scalar prime saving `P^(-1/16)=q^(-beta/8)` numerically equals `q^(-1/14)` at `beta=4/7`, but is not an additional saving beyond the `h`-energy route;
- every finite `p>=2` interpolation exponent in (1042.32) is nonnegative throughout the target strip;
- the Pascadi short-variable term has favorable lower exponent `5/32>0`;
- the certified post-`4/7` interval is `EMPTY`.

The checker is an exponent/algebra diagnostic only.  It is not substituted for any analytic theorem.

---

## 10. Provenance

Project inputs:

- `tasks/G1042.md`: SHA-256 `1989baad08e6f9f79f34c637d10203f7ea39a4d47bccd1be902407b969c86285`;
- `00_RESEARCH_PROTOCOL.md`: SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `outputs/G980/RESULT.md`: SHA-256 `e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616`.

Primary literature read for positive/current theorem comparison:

- M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94–101 / Math. Notes 108:1 (2020), 87–93, DOI `10.4213/mzm12693`, `10.1134/S0001434620070081`;
- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal. (published 21 Aug 2026), DOI `10.1007/s00039-026-00746-0`, arXiv `2511.08445`.

Older Korolev composite-modulus prime theorems were also inspected during source triage; they were not used in the decisive positive bound because the Korolev–Changa homogeneous theorem is the stronger literal match in the present range.

No Lean/lake command was used.  No push was performed.

---

## Final classification

\[
\boxed{
\begin{array}{c}
\text{G980 exact reciprocal }\to\text{ complete-Kloosterman completion: retained},\\
\text{current prime-specific pointwise theorem: PASS / literal match},\\
T_q(h)\ll P^{15/16}N^{o(1)},\\
\text{exact complete-}h\text{ energy: }\|T_q\|_2\ll PN^{o(1)},\\
\text{prime pointwise vs neutral vector at }\beta=4/7:\text{ EXACT TIE},\\
\text{prime pointwise for every }\beta>4/7:\text{ STRICTLY WORSE},\\
\text{all }L^2\text{--}L^\infty\text{ Hölder interpolants post-}4/7:\text{ NON-IMPROVING},\\
\text{current Pascadi near-prime / short-variable attachment: LOSING},\\
\text{certified post-}4/7\text{ interval: EMPTY},\\
\text{weakest live successor: joint prime/}h\text{ full-vector covariance }B_q\ll PH^{-\theta}.
\end{array}
}
\tag{1042.42}
\]

G1042 therefore sharpens the post-`4/7` obstruction: a prime-specific theorem **does exist**, but its present pointwise strength is exactly tangent to the existing vector wall at `4/7`.  Moving right requires a theorem that sees joint prime/Kloosterman covariance rather than a better coefficient-uniform restoration.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
