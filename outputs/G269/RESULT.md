# G269 RESULT — explicit formula / zero-density attack A

## Verdict

**Negative certificate + theorem near-miss, with one positive cleanup lemma.**

For the Route118 correlation
\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
the character family naturally attached to the progression does **not** create a zero-density average at fixed even `N`. After a negligible cleanup of `(N,q)>1`, every Dirichlet character whose modulus divides `q` is constant on `N-qm`. Primitive characters and all of their imprimitive lifts therefore give scalar copies of the same `S_q(N)`.

A character modulus not absorbed by `q` can vary with `m`, but then residue decomposition turns the problem into prime distribution in progressions with the Möbius weight still attached. Ordinary explicit-formula/zero-density prime-AP estimates are unweighted; removing `mu` by summation-by-parts total variation loses the full length and is quantitatively fatal. Avoiding that loss requires a new weighted bilinear/dispersion theorem, not merely a stronger zero-density exponent.

Thus this attack does not close the selector face and, on the `q=1` atom, returns to the fixed-target two-Möbius hard slice identified by Routes111/117/121.

---

## Averaging source

**Native characters: none.**

Let `(N,q)=1`, let `r|q`, and let `chi` be any Dirichlet character modulo `r`. Then
\[
N-qm\equiv N\pmod r
\]
for every `m`, hence
\[
\boxed{\chi(N-qm)=\chi(N).}
\]
Therefore
\[
\boxed{
\sum_{m<N/q}\mu(m)\Lambda(N-qm)\chi(N-qm)
=\chi(N)S_q(N).
}
\tag{269.1}
\]
The whole native character family has rank one. Averaging over characters only averages copies of the same number.

If `chi (mod q)` is induced by a primitive character `chi* (mod f)`, `f|q`, then every `N-qm` is a unit modulo `q`, and
\[
\chi(N-qm)=\chi^*(N-qm)=\chi^*(N).
\]
Thus nonprimitive classes do not add independent phases either.

**The only genuine candidate averaging variable is an auxiliary modulus `r` not absorbed by `q`, or the outer `q` family itself.** Neither is supplied for free by a zero-density theorem:

- an auxiliary `r` leaves a Möbius-weighted prime-AP correlation;
- a Cauchy average over `q` asks for a new fixed-`N` second moment of `S_q(N)`.

---

## Fixed-N audit

The obstruction is exact precisely because `N` is fixed.

### 1. Noncoprime `q` are negligible

Write `g=(N,q)>1`. Since `g|(N-qm)`, a nonzero `Lambda(N-qm)` forces `N-qm=p^k` for a single prime `p`. If `g` has two distinct prime divisors then `S_q(N)=0`; if `g` is a power of one prime, then
\[
|S_q(N)|\le\sum_{p^k<N}\log p\le\log N.
\]
For the Route118 truncated support `q<=Q` with
\[
Q=\exp(O((\log\log N)^4))=N^{o(1)},
\]
and `|c_R(q)|<=tau(q)`, the elementary identity
\[
\sum_{q\le Q}\tau(q)\le Q(1+\log Q)
\]
gives
\[
\boxed{
\sum_{\substack{q\le Q\\(q,N)>1}}|c_R(q)S_q(N)|
\ll Q(1+\log Q)\log N=N^{o(1)}=o(N/\log N).
}
\tag{269.2}
\]
Hence it is legal to assume `(N,q)=1` at theorem scale.

### 2. Fixing `N` kills native-character variation

Under `(N,q)=1`, (269.1) shows that characters modulo `q` or any divisor/conductor of `q` are constant on the sampled prime arguments. This is stronger than saying that a known theorem is not uniform enough: **there is no character averaging variable in the correlation to begin with.**

A possible exceptional real primitive character is not diluted by this family. If one exists at a conductor dividing `q`, its value on `N-qm` is the same constant for every `m`, and imprimitive lifts repeat the same phase. It must be isolated separately in any explicit-formula treatment.

### 3. Auxiliary moduli restore variation but not decoupling

Let `r` be auxiliary and write `m=a+rk`. For fixed `a`,
\[
N-qm=N-qa-qrk
\]
is a prime progression of modulus `qr`. Suppose an **unweighted** prime-AP theorem supplies
\[
A_a(K)=M_a(K)+E_a(K),\qquad
E_a^*=\max_{u\le K}|E_a(u)|.
\]
Summation by parts against `b_k=mu(a+rk)` has error
\[
\le E_a^*\left(|b_K|+\sum_{k<K}|b_{k+1}-b_k|\right)
\le(2K+1)E_a^*.
\tag{269.3}
\]
After all nonempty residue classes are restored, their total `K`-length is `~N/q`; including the endpoint terms gives `O((N/q+r)E^*)`. In the only nontrivial range `r<=N/q` this is
\[
O((N/q)E^*).
\]
For `r>N/q`, each auxiliary class contains at most one sampled `m`, so the AP decomposition supplies no useful averaging.
To beat the target `N/log N` by this unweighted interface would require
\[
\boxed{E^*=o(q/\log N).}
\tag{269.4}
\]
This is the exact loss from discarding the signed Möbius structure. A successful auxiliary-character route must instead prove a weighted estimate that keeps `mu(a+rk)` inside the theorem.

---

## Quantitative ledger

Let
\[
L=\log N,
\qquad R=\exp((\log\log(3N))^3),
\qquad Q=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\]
After Route118, the relevant selector support is `q=1` or `R<q<=Q`, with `P^+(q)<=R`, and
\[
M_q:=\#\{m:m<N/q\}\asymp N/q,
\qquad |c_R(q)|\le\tau(q).
\]
The required final scale is
\[
\boxed{o(N/L).}
\]

The ledgers for the attempted averaging mechanisms are:

1. **Noncoprime `q`:** by (269.2), total contribution
   \[
   O(Q(1+\log Q)L)=N^{o(1)}=o(N/L).
   \]

2. **Native character family:** dimension `phi(r)` formally, but effective rank **1** by (269.1). There is no saving to ledger; character averaging reproduces `S_q(N)`.

3. **Outer `q` Cauchy:** even the conservative bound `|c_R(q)|<=q` gives
   \[
   \left|\sum_{q\le Q}c_R(q)S_q(N)\right|
   \ll Q^{3/2}\left(\sum_{q\le Q}|S_q(N)|^2\right)^{1/2}.
   \]
   Thus this specific use of Cauchy would require the new fixed-target mean square
   \[
   \boxed{
   \sum_{q\le Q}|S_q(N)|^2
   =o\!\left(\frac{N^2}{L^2Q^3}\right).
   }
   \tag{269.5}
   \]
   Sharper divisor moments reduce the subpower `Q` loss but do not remove the need for a new `S_q` second moment. Current character zero-density does not imply (269.5).

4. **Auxiliary modulus + unweighted prime AP:** total-variation loss is `(N/q)E^*`, requiring (269.4). This is far below the scale supplied by an ordinary explicit-formula prime-AP theorem.

5. **Current zero-density-to-explicit-formula resolution:** Chen–Gupta–Li, Corollary 1.4, under its good zero-free-region hypothesis and in the smooth-modulus subcase, yields prime-AP asymptotics when
   \[
   h/\phi(q)\ge x^{17/30+\epsilon}.
   \]
   With `x~N` and Route118 `q=N^{o(1)}`, this means
   \[
   h\ge N^{17/30+\epsilon+o(1)},\qquad h/q=N^{17/30+\epsilon+o(1)}
   \]
   original `m`-lattice points per resolved interval. This is polynomially coarser than the Möbius sign spacing. The corollary is used only as an **optimistic conditional benchmark**, not as an unconditional input for the selector.

---

## Primary-source ledger

### Chen–Gupta–Li 2026

Bin Chen, Vishal Gupta, Yung Chi Li, **“Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions,”** arXiv:2507.08296v2 [math.NT], revised 27 July 2026, 58 pp.

**Theorem 1.2, printed p. 3.** For every divisor `q1|q` and `1/2<sigma<1`, it gives explicit bounds for
\[
\sum_{\chi\bmod q}N(\sigma,T,\chi).
\]
The theorem records the uniform consequence
\[
\boxed{
\sum_{\chi\bmod q}N(\sigma,T,\chi)
\le(qT)^{o(1)}
\left(q^{\frac73(1-\sigma)}T^{2(1-\sigma)}
+(qT)^{\frac{30}{13}(1-\sigma)}\right),
}
\tag{269.6}
\]
and, if `q` is `T`-smooth,
\[
\sum_{\chi\bmod q}N(\sigma,T,\chi)
\le(qT)^{\frac{30}{13}(1-\sigma)+o(1)}.
\]
The authors state that the best exponent in a uniform `(qT)^{A(1-sigma)+o(1)}` bound supplied by the theorem is `A=7/3`.

**Primitive/nonprimitive audit, Section 12, printed p. 51.** The proof may be restricted to primitive characters modulo `q`; nonprimitive characters are recovered by applying the final estimate for all factors of `q` and summing. Thus the final theorem genuinely sums all characters, but nonprimitive classes are conductor-derived rather than a new oscillatory family.

**Exceptional-character audit, printed p. 3.** The paper explicitly notes the possible exceptional real simple zero attached to a nontrivial real primitive character. G269 does not invoke a zero-free theorem to remove it; it tracks it algebraically and observes that a native exceptional character is constant on `N-qm` just like every other native character.

**Corollary 1.4, printed p. 4.** Under its stated good zero-free-region hypothesis, for `(a,q)=1` it gives
\[
\psi(x+h;q,a)-\psi(x;q,a)=(1+o(1))h/\phi(q),
\]
with a smooth-modulus subcase valid when `h/phi(q)>=x^{17/30+epsilon}`. The paper explicitly says this follows from Theorem 1.2 via a smoothed explicit formula. G269 uses only the stated resolution scale as a conditional best-case comparison.

**No theorem from this source controls a correlation carrying the coefficient `mu((N-n)/q)` at every prime-lattice point.** That missing weight hypothesis is exactly the interface failure.

No other external theorem is used in the proved G269 lemmas.

---

## Reusable statement

### Native-character zero-density no-go lemma

Fix an integer `N` and let
\[
S_q(N)=\sum_{m<M_q}a_mF(N-qm)
\]
for arbitrary coefficients `a_m` and any arithmetic function `F`. Suppose `(N,q)=1`.

For every divisor `r|q` and every Dirichlet character `chi (mod r)`,
\[
\boxed{
\sum_{m<M_q}a_mF(N-qm)\chi(N-qm)
=\chi(N)S_q(N).
}
\tag{269.7}
\]
Hence all native character twists lie in a one-dimensional space. Passing to primitive conductors or adding imprimitive lifts does not create an averaging variable. In particular, a zero-density theorem whose averaging family is only the characters of `q` (or its divisor conductors) cannot, **by character averaging alone**, yield cancellation in `S_q(N)`.

For the Route118 specialization `a_m=mu(m)`, `F=Lambda`, the `(N,q)>1` selector contribution over `q<=Q=N^{o(1)}` is `o(N/log N)` by (269.2), so the lemma applies to the whole theorem-scale native-character problem after negligible error.

To escape the lemma one must introduce a modulus not absorbed by `q` or average the target. With fixed `N`, an auxiliary modulus leaves a Möbius-weighted prime-AP correlation; using only an unweighted AP discrepancy incurs the exact total-variation loss (269.3). Therefore a successful escape requires a new weighted bilinear/dispersion theorem, not a stronger native-character zero-density exponent.

### Sharp first obstruction

\[
\boxed{
\text{The first obstruction is algebraic rank one, not the numerical zero-density exponent.}
}
\]

Any future “explicit formula + zero density” proposal for this face should first name a character/modulus family for which `chi(N-qm)` is genuinely nonconstant **and** state a theorem that retains the Möbius weight. Otherwise it collapses back to `S_q(N)`, and the `q=1` localization returns to the fixed-target two-Möbius core.

---

## Goldbach

**OPEN.** No closure of binary Goldbach is claimed.
