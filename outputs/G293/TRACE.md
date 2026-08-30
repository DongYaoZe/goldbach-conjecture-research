# G293 TRACE — dispersion attack on the Route123 boundary correlation

Date: 2026-08-30
Durable child: `goldbach-g293-260830`
Logical session: `s_323967741cb10b609e39fbba`
Status while writing: research complete; RESULT not yet frozen.

## 0. Scope / independence

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G293.md`;
- current parent synthesis Routes116--126.

I did **not** read sibling `RESULT.md` or `TRACE.md` files.  The workspace already had many unrelated untracked files before G293; `outputs/G293` did not exist at baseline.  Git baseline HEAD was
`d3c2f0b64fa878beded0d6a43cad59350f354c93`.

The relevant parent target is Route123

\[
\mathcal B_1(N)=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk),
\qquad
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q,
\]

with `D_R(y)!=0` only when `R<s_R(y)<=R^2`.  Route126 requires fixed adversarial `N`, preservation of signs, and forbids treating ordinary positive q/b-localized BDH or large-sieve bounds as a hidden solution of the parent core.

## 1. First exact simplification: d and k are not a new averaging family

Before any inequality, reassemble the Dirichlet convolution:

\[
\sum_{dk=n}\mu(d)\log k=(\mu*\log)(n)=\Lambda(n).
\]

Hence, exactly,

\[
\boxed{\mathcal B_1(N)=\sum_{y<N}D_R(y)\Lambda(N-y).}
\tag{T1}
\]

This is important for the requested dispersion orientations.  The apparent `(d,k)` family is a divisor-coordinate expansion of a single prime weight.  Localizing `d` or `k` before exploiting (T1) destroys that exact signed reassembly; in particular an ordinary `k`-localizer can recreate the fixed `k=2` atom warned about in Route126.  Thus I do not count `d` or `k` as a newly created legal modulus average.

The checker `check_pivotal_identity.py` separately verifies the formal-log identity `(mu*log)(n)=Lambda(n)` through `n=5000`.

## 2. Exact pivotal-prime lemma

Write

\[
u=u_R(y)=\prod_{p\le R}p^{v_p(y)},\qquad v=v_R(y)=y/u,
\qquad S=s_R(y)=\operatorname{rad}(u).
\]

Route123 gives

\[
D_R(y)=\mu(v)\left[
\mu(u)1_{u\le R}\log u+
\sum_{s\mid u,\ s\le R}\mu(s)\Lambda(u/s)
\right].
\]

On the only relevant case `S>R`, the first term is zero.  A nonzero summand in the second term forces
`u/s=p^e` for one prime `p<=R`.  Since `mu(s)!=0`, put `t=s`; then `t` is squarefree, R-smooth, `(p,t)=1`, and the threshold crossing is precisely

\[
\boxed{t\le R<pt\le R^2.}
\]

Conversely every such factorization contributes.  Therefore

\[
\boxed{
D_R(y)=
\sum_{\substack{p^e t v=y\\
p\le R,\ e\ge1\\
 t\le R<pt,\ t\ {\rm squarefree},\ P^+(t)\le R,\ (p,t)=1\\
 P^-(v)>R}}
\mu(t)\mu(v)\log p .
}
\tag{T2}
\]

The word “pivotal” is **termwise**, not a uniqueness statement about `y`: for squarefree `u`, several primes can satisfy `S/p<=R<S` and all occur with their signs.

### Checker correction caught during the run

My first draft mistakenly used only `R<pt<=R^2`, omitting `t<=R`.  The exact checker immediately found the counterexample `(R,y)=(6,30)`: the incorrect formula added `log 2` and `log 3`, whereas only removing the prime `5` crosses the cutoff (`30/5=6`).  After restoring `t<=R`, the checker passed on 36,000 pairs `(R,y)` with `2<=R<=13`, `1<=y<=3000`.  This is recorded because it is exactly the kind of threshold error G293 was meant to catch.

## 3. Boundary correlation in pivotal coordinates

Substituting (T2) into (T1) gives the exact signed family

\[
\boxed{
\mathcal B_1(N)=
\sum_{p\le R}(\log p)
\sum_{\substack{t\le R<pt\\ t\ {\rm sqfree},\ P^+(t)\le R,(p,t)=1}}
\mu(t)
\sum_{e\ge1}
\sum_{\substack{v\ge1,\ P^-(v)>R\\p^e t v<N}}
\mu(v)\Lambda(N-p^e t v).
}
\tag{T3}
\]

The outer `(p,t,e)` family has at most `O(R^2 log N)` formal slots, hence `N^{o(1)}` slots, but the actual modulus `p^e t` is **not** necessarily subpower: the radical `pt` is at most `R^2`, while the exponent `e` can make `p^e t` power-sized.

Also, directly from (T2),

\[
|D_R(y)|\le \sum_{p\mid S}\log p=\log S\le2\log R.
\tag{T4}
\]

## 4. What modulus does the pivotal prime really create?

Keeping the pre-reassembly variables, set `a=p^e t`.  The equation is

\[
dk+av=N.
\]

For `g=(a,d)`, solvability requires `g|N`.  Writing `a=ga_0`, `d=gd_0`, `N=gN_0`, `(a_0,d_0)=1`, one gets

\[
\boxed{k\equiv N_0\overline{d_0}\pmod{a_0},\qquad
v=(N_0-d_0k)/a_0.}
\tag{T5}
\]

Thus there is indeed a residue family, but its coefficient is

\[
\mu\!\left((N_0-d_0k)/a_0\right)
1_{P^-((N_0-d_0k)/a_0)>R},
\]

which depends on the modulus/residue parameters.  It is not one fixed sequence to which a classical character large sieve or BDH theorem can be applied.  For `e=1` the modulus `a_0` is subpower, but the coefficient mismatch already remains.  For `e>=2`, even the modulus itself can be power-sized.

This is the first exact answer to “average over p, d, or k?”: the pivotal prime gives a congruence, but not yet a theorem-compatible progression family.

## 5. Open the remaining Möbius sign: genuine moduli, but the boundary coefficient returns

For `v>1`, exactly

\[
\mu(v)=-\sum_{rs=v,\ s\ge2}\mu(r).
\]

On the R-rough support, both `r` and `s` are R-rough.  The `v=1` endpoint in (T3) is

\[
E_R(N)=
\sum_{p,t,e}\mu(t)(\log p)\Lambda(N-p^e t),
\]

with the boundary conditions from (T3).  Trivially

\[
|E_R(N)|\ll R^2(\log N)^3=N^{o(1)}=o(N).
\tag{T6}
\]

For the remaining terms put

\[
q=p^e t r.
\]

Now `r` is exactly the R-rough part of `q`, while `p^e t` is its full R-smooth part.  Grouping all pivotal representations of the latter reconstructs **the same boundary coefficient** `D_R(q)`.  Therefore

\[
\boxed{
\mathcal B_1(N)=E_R(N)-
\sum_{q<N/R}D_R(q)
\sum_{\substack{s\ge2,\ P^-(s)>R\\qs<N}}
\Lambda(N-qs).
}
\tag{T7}
\]

(The bound `q<N/R` follows because a nontrivial R-rough `s` is `>R`.)

This is the clean dispersion-ready form.  It also gives the main structural no-free-lunch point of G293:

- keep `r` outside the modulus -> retain the hard Möbius quotient coefficient;
- promote `r` into the modulus -> the moduli range up to `N/R=N^{1-o(1)}`, and the signed modulus weight is exactly `D_R(q)` again.

Thus pivotal-prime averaging does not turn the boundary into a dense family with generic coefficients; it turns it into a **special signed boundary-modulus family**.

## 6. gcd / nonprimitive residue layer

In (T7), if `g=(q,N)>1`, every prime-power term `Lambda(N-qs)` is divisible by `g`.  Unless `g` is supported on a single prime, the term is zero; otherwise only `O(log N)` prime powers are possible for each `q`, and `s` is then determined.  Using (T4) and `q<N/R`, the total noncoprime contribution is bounded crudely by

\[
\ll (N/R)(\log R)(\log N)^2=o(N).
\tag{T8}
\]

Hence a theorem comparison may legally restrict to `(q,N)=1`.  This also disposes of the residue-primitivity issue before invoking character language.  Imprimitive **characters** remain a separate standard conductor-decomposition issue in the large sieve/BDH theorem itself; see the primary-source notes below.

### Principal/zero mode is not discarded

Equation (T7) is a **sifted** prime progression because the quotient `s` must be R-rough.  A character/dispersion decomposition therefore has a principal contribution depending on that sieve restriction; it is not legitimate simply to replace the inner sum by the unsifted main `N/phi(q)`.  I have not proved cancellation of the signed principal aggregate over `D_R(q)`.  Consequently every theorem comparison below is only an attachment test: even a hypothetical off-zero estimate would still have to return and bound the exact principal/sieve main.  This zero-mode requirement is part of the final missing theorem.

## 7. Primary-source theorem audit

### 7.1 Fouvry--Iwaniec dispersion interface

Primary source: E. Fouvry and H. Iwaniec, *Primes in arithmetic progressions*, Acta Arith. 42 (1983), 197--218, DOI `10.4064/aa-42-2-197-218`.

Pages 198--199 define a finite-order, well-factorable function of level `D` and state the paper's main theorem (equation (1.1)): for fixed integer `a!=0`, well-factorable `lambda` of level
`Q=x^(4/7-epsilon)` has arbitrary-log mean cancellation in

\[
\sum_{(q,a)=1}\lambda(q)
\left(\pi(x;q,a)-\frac{\operatorname{li}x}{\varphi(q)}\right).
\]

The implied constant is allowed to depend on `a` (as well as `epsilon,A,kappa`).  Page 198 also displays the primitive-character large sieve and explicitly says its `Q^2+N` term sets the classical square-root limit; the beyond-root argument uses dispersion/Kloosterman structure.

**Mapping failure, in order:**

1. In (T7) the residue is the common integer `a=N`, while the asymptotic parameter is `x~N`.  FI's theorem is fixed-`a`; its constant may depend on `a`, and it supplies no uniformity for an adversarial parameter `a=N` growing with `x`.  This is already a fatal quantifier mismatch for fixed-N Goldbach.
2. The inner sum in (T7) is not the full prime progression: the quotient `s=(N-n)/q` is constrained to be R-rough.  So even ignoring item 1, FI (1.1) does not directly identify the left side.
3. The exact signed modulus coefficient is `D_R(q)`, not a cited well-factorable weight.  Opening the roughness or the Möbius quotient creates further factors/moduli; no legal factorization placing the full coefficient in FI's well-factorable class has been derived.
4. Range ledger: `q` in (T7) reaches `N/R=N^(1-o(1))`; FI reaches only `N^(4/7-epsilon)`.  Thus even a hypothetical repair of 1--3 would leave the whole `rho>=4/7` region for `q=N^rho`.

So there is no FI saving to claim.

### 7.2 BDH interface

Primary source: E. Bombieri, J. B. Friedlander, H. Iwaniec, *Primes in arithmetic progressions to large moduli*, Acta Math. 156 (1986), 203--251, DOI `10.1007/BF02399204`.

Theorem 0(a), p.212, is a Barban--Davenport--Halberstam theorem for **one fixed coefficient sequence** `(beta_n)` satisfying their Siegel--Walfisz assumption (A2).  It sums the squared discrepancy over all coprime residues and `q<=Q`, with `Q<=N(log N)^(-B_1)`.  The proof on pp.212--213 explicitly reduces characters induced from smaller conductors to primitive characters, so nonprimitive characters are part of the theorem's bookkeeping.

For (T7), either orientation fails the fixed-sequence hypothesis:

- use prime `n=N-qs` as the sequence variable: the extra factor `1_{P^-((N-n)/q)>R}` depends on `q`;
- use quotient `s` as the sequence variable: the coefficient `Lambda(N-qs)` depends on `q`.

Opening the quotient restriction until the prime sequence is fixed pushes the new divisor into the modulus and preserves the signed `D_R`/Möbius coefficient outside.  Applying Theorem 0(a) through Cauchy would then be a **positive quadraticization** that discards exactly the cross-modulus signs G293 is testing.  I therefore do not use BDH to assert a saving.

### 7.3 Classical character large sieve

Fouvry--Iwaniec 1983, p.198, displays the primitive-character large sieve

\[
\sum_{q\le Q}\sum_{\chi\bmod q}^{*}
\left|\sum_{n\le H}a_n\chi(n)\right|^2
\ll (Q^2+H)\sum_{n\le H}|a_n|^2.
\tag{T9}
\]

The coefficient sequence `a_n` is fixed independently of `q`; `*` means primitive characters.  Ordinary progression orthogonality uses all characters, and conductor decomposition only adds the usual divisor bookkeeping; it does not repair a modulus-dependent coefficient.

For `q=N^{rho+o(1)}`, `H~N`, the quadratic constant changes regime at `rho=1/2`.  The pivotal boundary contributes only subpower factors to this exponent ledger; it does not change `Q^2` into a smaller power.  More importantly, to get as far as (T9) one has already squared away the `D_R(q)` signs.  Hence a coefficient-blind positive large sieve is not a legal mechanism for the hoped-for cross-pivotal cancellation.

## 8. Explicit confrontation with the Route126 atom guardrail

The **boundary derivative itself** has no literal `q=1` term: `D_R(q)!=0` implies `s_R(q)>R`, so `D_R(1)=0`.  Therefore I am not using the q=1 atom as a fake reason that G293 must fail.

However, any claim that an *ordinary localization-stable* positive BDH/large-sieve theorem closes the full Route118/Route117 parent would still be forbidden by Route126, because such a theorem can isolate the original `q=1` or `b=2` atom.  G293 avoids that move.  Its negative conclusion is boundary-specific: after the exact pivotal transform, current FI/BDH/large-sieve hypotheses fail before giving a signed saving.

## 9. First precise obstruction / research target

The earliest theorem-facing obstruction is now sharper than “dispersion seems weak”:

> **Boundary dispersion mismatch.**  The pivotal prime produces an exact modulus family only after one chooses between (i) a small/smooth modulus with a modulus-dependent Möbius quotient coefficient, and (ii) the actual modulus `q=p^e t r`, whose signed coefficient recombines to `D_R(q)` and whose range is `q<N/R`.  No audited FI/BDH/classical-large-sieve theorem accepts this fixed-target, sifted-quotient, signed boundary coefficient with residue `N` uniformly in adversarial `N`.

A genuinely useful new theorem would have to be non-localization-stable and retain the single special signed weight `D_R(q)` through dispersion, including its principal/zero mode, rather than bound each q/p cell positively.

## 10. Exact checker

`outputs/G293/check_pivotal_identity.py` uses formal coefficients of `log p`, so no floating-point comparison is involved.  Final passing run:

`OK: pivotal identity checked on 36000 (R,y) pairs; mu*log=Lambda checked through 5000; T7 grouped identity checked on 819 (R,N) pairs.`

This is finite evidence for (T2), not a proof of the infinite Goldbach conjecture.
