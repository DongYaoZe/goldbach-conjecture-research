# G269 TRACE — explicit formula / zero-density attack A

Date: 2026-08-30
Role: research / independent heterogeneous exploration
Durable child: `goldbach-g269-260830`
Logical session: `s_3b8ac591fb492384b5b4e0fc`

## Discipline and read boundary

- Read `tasks/G269.md`, `00_RESEARCH_PROTOCOL.md`, and the cited parent synthesis Routes 111, 116, 117, 118, 120, 121, 122.
- Did **not** read G270 and did not read sibling child RESULT/TRACE files.
- No Lean/lake command and no push.
- All writes in this child are confined to `outputs/G269`.
- Fixed even target `N` is preserved throughout.

## 1. Starting point

Route118 gives
\[
\mathcal P_R(N)=\sum_{q<N}c_R(q)S_q(N),\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
where
\[
R=\exp((\log\log(3N))^3),\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
\]
For every fixed target log-saving exponent, the exact support/tail reductions leave only
\[
q=1\quad\hbox{or}\quad R<q\le Q,
\qquad Q=\exp(O((\log\log N)^4))=N^{o(1)},
\]
and all surviving `q` are `R`-smooth. The target scale is
\[
o(N/\log N).
\]
The assigned question is whether characters, explicit formulae, and zero-density estimates can turn the fixed-target correlation into a usable average.

## 2. Elementary non-coprime cleanup

Let `g=(N,q)>1`. For every summand put `n=N-qm`. Then `g|n`. If `Λ(n) != 0`, then `n=p^k` for one prime `p`.

- If `g` has at least two distinct prime divisors, no such `n` exists, hence `S_q(N)=0`.
- If `g=p^j` is a prime power, the possible nonzero terms have `n=p^k`. For each `k` there is at most one `m`, and therefore
  \[
  |S_q(N)|\le \sum_{p^k<N}\log p\le \log N.
  \]

Also
\[
|c_R(q)|\le \tau(q),\qquad
\sum_{q\le Q}\tau(q)=\sum_{d\le Q}\lfloor Q/d\rfloor\le Q(1+\log Q).
\]
Thus
\[
\sum_{\substack{q\le Q\\(q,N)>1}}|c_R(q)S_q(N)|
\le Q(1+\log Q)\log N=N^{o(1)}=o(N/\log N).
\]
This is a useful positive reduction: at theorem scale, the character audit may restrict to `(N,q)=1`.

## 3. Native-character rank-one obstruction

Assume `(N,q)=1`. Let `r|q` and let `chi` be **any** Dirichlet character modulo `r`. Then for every `m`,
\[
N-qm\equiv N\pmod r,
\]
and both numbers are units modulo `r`. Hence
\[
\chi(N-qm)=\chi(N).
\]
Consequently, for
\[
T_{q,r}(\chi):=\sum_{m<N/q}\mu(m)\Lambda(N-qm)\chi(N-qm)
\]
one has the exact identity
\[
\boxed{T_{q,r}(\chi)=\chi(N)S_q(N).}
\]
Thus the vector indexed by characters is one-dimensional. Averaging over characters does not average the correlation: every native character twist is just a unit scalar multiple of the same `S_q(N)`.

This persists under primitive/nonprimitive decomposition. If `chi (mod q)` is induced by the primitive `chi* (mod f)`, `f|q`, then `N-qm` is a unit modulo `q` and
\[
\chi(N-qm)=\chi^*(N-qm)=\chi^*(N).
\]
So imprimitive lifts supply repeated copies rather than new oscillation.

### Exceptional-character audit

If one of the primitive conductors `f|q` carries a distinguished real character with a possible exceptional zero, the algebra above shows that its character value is also constant on the progression. It is therefore not diluted by the native character family. Any explicit-formula argument must isolate that character/zero and control its contribution separately; zero-density counting of the remaining characters cannot make this one deterministic contribution disappear.

This statement does not assume that an exceptional zero exists; it says what happens if the usual exceptional case is present.

## 4. Why summing over divisors or q does not manufacture the missing family

The divisor family `r|q` is already covered by the rank-one identity. It only changes the constant scalar `chi(N)`.

Varying `q` is a genuine family, but it changes at once:

- the length `M_q=floor((N-1)/q)`;
- the lattice `N-qm`;
- the residue class and modulus;
- the Möbius sample `mu(m)`;
- and, in Route118, the signed selector coefficient `c_R(q)`.

A Cauchy step is legal only with an explicit loss. Conservatively, since `|c_R(q)|<=tau(q)<=q`,
\[
\Big|\sum_{q\le Q}c_R(q)S_q(N)\Big|
\le \Big(\sum_{q\le Q}|c_R(q)|^2\Big)^{1/2}
     \Big(\sum_{q\le Q}|S_q(N)|^2\Big)^{1/2}
\ll Q^{3/2}\Big(\sum_{q\le Q}|S_q(N)|^2\Big)^{1/2}.
\]
Because `Q=N^{o(1)}`, the coefficient loss is subpower, but one still needs the genuinely new fixed-target second moment
\[
\sum_{q\le Q}|S_q(N)|^2=o\!\left(\frac{N^2}{(\log N)^2Q^3}\right)
\]
under this conservative norm (or the correspondingly sharper version using divisor moments). The zero-density theorem checked below is an average of *zeros over characters for a fixed modulus*; the rank-one identity gives no implication from that theorem to this `S_q` second moment. In particular `q=1` remains an unaveraged atom.

Thus “sum over q and then use zero density” has not produced an averaging source; it merely states a new mean-square theorem for the original fixed-target correlations.

## 5. Auxiliary modulus: exact variation loss

To make a character actually oscillate with `m`, its modulus must not be absorbed by the native `q`. Let an auxiliary modulus be `r` and split
\[
m=a+rk.
\]
Then
\[
N-qm=N-qa-qrk,
\]
so for fixed `a` the prime variable lies in one progression modulo `qr`.

Suppose an unweighted prime-progression theorem gives for a fixed class `a`
\[
A_a(K):=\sum_{k\le K}\Lambda(N-qa-qrk)=M_a(K)+E_a(K),
\]
and write `E_a^*=max_{u<=K}|E_a(u)|`. Discrete summation by parts against
\[
b_k=\mu(a+rk),\qquad |b_k|\le1,
\]
gives exactly an error bounded by
\[
E_a^*\left(|b_K|+\sum_{k<K}|b_{k+1}-b_k|\right)
\le (2K+1)E_a^*.
\]
No cancellation in `mu` has been used. Summing over the nonempty `a` classes has total `K`-mass about
\[
M_q\asymp N/q.
\]
More precisely the endpoint `+1` terms give `O((M_q+r)E^*)`. In the only nontrivial progression-decomposition range `r<=M_q` this is
\[
O((N/q)E^*).
\]
(If `r>M_q`, the classes contain at most one sampled `m` and an AP theorem has not created an averaging problem to exploit.)
To be `o(N/log N)` it would require
\[
E^*=o(q/\log N).
\]
That is the exact loss from replacing the signed aggregate by the total variation allowed by an ordinary unweighted prime-AP theorem. Existing zero-density/explicit-formula prime distribution estimates are nowhere near such a lattice-scale discrepancy for these subpower `q`.

Avoiding this loss requires a theorem that controls the **weighted** quantity with `mu(a+rk)` still present, or a bilinear/dispersion estimate that couples the prime errors to those signs. Such a theorem is new arithmetic input; it is not a corollary of a zero count by itself.

## 6. Primary-source check: current zero-density theorem and its AP resolution

Primary source used for the theorem-interface audit:

Bin Chen, Vishal Gupta, Yung Chi Li, *Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions*, arXiv:2507.08296v2, 27 Jul 2026, 58 pages.

### Theorem 1.2, printed p. 3

For any divisor `q1|q` and `1/2<sigma<1`, the paper gives an explicit zero-density estimate for
\[
\sum_{\chi\bmod q}N(\sigma,T,\chi).
\]
The uniform consequence recorded in the theorem is
\[
\boxed{
\sum_{\chi\bmod q}N(\sigma,T,\chi)
\le (qT)^{o(1)}
\left(q^{\frac73(1-\sigma)}T^{2(1-\sigma)}
      +(qT)^{\frac{30}{13}(1-\sigma)}\right).
}
\]
If `q` is `T`-smooth, the theorem records the sharper
\[
\sum_{\chi\bmod q}N(\sigma,T,\chi)
\le(qT)^{\frac{30}{13}(1-\sigma)+o(1)}.
\]
The theorem's best exponent uniform in `q,T` is `7/3`.

### Primitive/nonprimitive classes, Section 12, printed p. 51

At the start of Section 12 the authors explicitly say that they may restrict the proof to primitive characters modulo `q`, because the nonprimitive characters are included by applying the final estimate for all factors of `q` and summing. This is exactly compatible with the conductor audit above: the theorem counts all characters in its final statement, but the proof's genuinely new large-value input is primitive, with imprimitive classes recovered through conductors/factors.

### Corollary 1.4, printed p. 4: optimistic explicit-formula benchmark

Under a stated sufficiently good zero-free-region hypothesis, with `(a,q)=1` and `q1|q`, `q1>=sqrt(q)`, Corollary 1.4 proves
\[
\psi(x+h;q,a)-\psi(x;q,a)=(1+o(1))\frac{h}{\phi(q)}.
\]
In the smooth-modulus subcase the stated range includes
\[
\frac h{\phi(q)}\ge x^{17/30+\epsilon}.
\]
The authors state immediately after the corollary that it is deduced from Theorem 1.2 via a smoothed explicit formula.

This corollary is **conditional on its zero-free-region hypothesis**, so it is used here only as an optimistic resolution benchmark, not as an unconditional estimate for Route118. Route118's retained `q` are `R`-smooth and `q<=Q=N^{o(1)}`. With `x~N`, even this optimistic benchmark has
\[
h\ge N^{17/30+\epsilon+o(1)},
\qquad
h/q=N^{17/30+\epsilon+o(1)}
\]
original `m`-lattice points inside one resolved prime interval. The Möbius weight changes on every `m` step. Thus the available zero-density-to-explicit-formula interface resolves the prime side on a polynomially coarser scale than the sign sequence that must be retained.

## 7. First exact obstruction

The first exact obstruction is not a deficient zero-density exponent. It occurs before optimizing exponents:

\[
\boxed{
\text{For every native character modulus }r\mid q,
\quad \chi(N-qm)=\chi(N).
}
\]

So native characters provide **no averaging source at all** for fixed `N`. Introducing a non-native modulus restores variation only by creating a weighted prime-AP problem in which the Möbius weight remains. Removing that weight by total variation costs the full length `N/q`; retaining it requires a new fixed-target bilinear theorem.

This route therefore collapses back to the selector face / `q=1` two-Möbius hard slice unless such a new weighted theorem is supplied.

## 8. Classification

- noncoprime-q cleanup: **proved_lemma**;
- native-character rank-one identity: **proved_lemma**;
- imprimitive/conductor duplication: **proved_lemma** on values on the progression;
- latest zero-density theorem statement: **literature**, primary-source checked;
- short-interval AP comparison: **literature / theorem near-miss**, and explicitly conditional where Corollary 1.4 is conditional;
- inference that current zero-density alone closes `S_q`: **refuted as an interface claim**;
- new weighted auxiliary-modulus dispersion theorem: **open**;
- Goldbach: **OPEN**.

## Freeze record

RESULT.md frozen read-only before digest. SHA-256: `612dfbefec6bf70dc2be8c70cf1a55fe54e88a5de0996b1fb6556368f0c5aab3`.
No subsequent RESULT.md edits permitted for this child.

