# G885 TRACE

Date: 2026-09-01
Durable session: `s_1711a05d68ba60111e88227b`
Task: sparse fixed-master-target reflection theorem.

## 0. Constraints followed

- Fixed adversarial Goldbach target throughout; no target averaging was used positively.
- Started a new durable Goal session and bound `goldbach-g885-260901` to it before substantive work.
- Read `tasks/G885.md` and `00_RESEARCH_PROTOCOL.md` first.
- Wrote only under `outputs/G885`.
- No Lean/lake. No push.
- Preserved the G672 sign chronology: the two `mu(d)` copies are spent as `mu(d)^2=1`; the surviving target-gcd sign is `mu(e)`.
- No external theorem is used positively in the new G885 lemmas.

## 1. Dependency gate

Positive frozen inputs used:

- `outputs/G834/RESULT.md`, hash `48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b`;
- `outputs/G729/RESULT.md`, hash `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`;
- `outputs/G672/RESULT.md`, hash `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`.

Dispatch warning chronology:

- G824 was unfinished at dispatch time.  At the G885 dependency gate it had become read-only and hash-valid, with `RESULT.sha256` value `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.  It is an M2 task and was not used positively in G885.
- G830 was still not frozen/hash-valid at the dependency gate: there was no `RESULT.sha256` and `RESULT.md` was not read-only.  Its result was not read or used positively.

## 2. Starting coordinate

From G834/G729, for each physical state `omega`,

`q_omega=d_omega e_omega`,
`r_omega=q_omega x_{0,omega}`,
`m_omega=2 q_omega P_omega`,

and the arithmetic sign is sampled from the single master reflection

`R_c(n)=lambda(n)lambda(2c-n)`

as

`B_omega(t)=R_c(r_omega-m_omega t)`.

The determinant pair is `B_omega(t)B_omega(t+s)` with the actual physical kernel still attached.

## 3. New target-gcd Walsh derivation

For fixed squarefree `q=de`, every prime of `q` is assigned either to `d` or `e`.  Label the set assigned to `e` by `S`.  Then

`mu(e_S)=(-1)^|S|`.

Define `A_q(S)` to be the complete scalar physical contribution of that `(d_S,e_S)` state before multiplying by the outer `mu(e_S)`, and define it to be zero if the state is empty.  Therefore the exact signed block is

`H_q=sum_S (-1)^|S| A_q(S)`.

With forward assignment differences `Delta_i`, finite inclusion-exclusion gives

`H_q=(-1)^omega(q) Delta_1 ... Delta_k A_q(empty)`.

Consequences checked algebraically:

- assignment-independent pieces cancel for every `q>1`;
- every multilinear assignment term of degree below `omega(q)` cancels;
- only the highest-order assignment covariance survives;
- the `q=1` block is a singleton and survives with sign `+1`.

Thus perfect target-gcd covariance would kill all `q>1` but cannot kill `q=1`.  This is a strict no-go only for using `mu(e)` as the sole cancellation source; other physical signs may still matter.

## 4. New two-dimensional lattice Gram derivation

Because the H4 object is an autocorrelation, the natural bare lattice is a pair lattice

`L_{m,r}(X)={(x,y): x=y=r mod m, 1<=x,y<=X}`.

For two compatible congruence systems, one coordinate intersects in one class modulo `lcm(m1,m2)`.  Hence the pair intersection is

`X^2/lcm(m1,m2)^2 + O(X/lcm+1)`.

After normalization, the asymptotic Gram coefficient is

`gcd(m1,m2)^2/(m1 m2)`.

For the ideal common-`P` divisor family `m_q=2Pq`, `q|c`, squarefree `c`, the common factor cancels.  Prime-by-prime factorization gives the exact row identity

`sum_{q'|c} gcd(q,q')^2/(q q') = prod_{p|c}(1+1/p) = sum_{d|c}1/d <= 1+log c`.

This is a real geometric improvement relative to one-dimensional divisor-lattice coherence, but it is only a positive operator-norm statement.  It does not create Liouville cancellation, it erases physical signs if applied too early, and the actual `P_omega` is state-dependent.

## 5. Resulting theorem split

The G834 single fixed-master theorem target separates naturally into:

1. a `q=1` master-lattice fixed-target reflection estimate;
2. a `q>1` highest-Walsh-assignment covariance estimate.

The two-dimensional Gram can support the second only after a legal sign-preserving covariance/centering step.  Neither estimate is proved by the frozen packet.

## 6. Diagnostics

Created `CHECKER.py` to test the exact finite identities.

An initial diagnostic run failed in the **test construction** for `omega(q)=1`: the synthetic test function contained both a linear term and the declared “top” monomial, which are the same degree when there is only one assignment bit.  The mathematical Walsh identity was not implicated.  The test was repaired by starting the lower-vs-top-degree test at `omega(q)>=2`.

Final diagnostic output:

```text
PASS Walsh constant cancellation 9
PASS top Walsh finite-difference identity 3
PASS lower-degree assignment annihilation 3
PASS two-dimensional divisor Gram row 5
PASS common-P Gram invariance
PASS finite-box pair-lattice intersections 4
G885_CHECKER=PASS
```

Preserved as `CHECKER.txt`.

## 7. Final status

New proved lemmas:

- target-gcd `mu(e)` is the highest Walsh character on the fixed-`q` assignment cube;
- lower-order assignment-covariant pieces cancel exactly;
- `q=1` is an unavoidable singleton for `mu(e)`-only arguments;
- pair-lattice normalized coherence is `gcd^2/(m1*m2)`;
- ideal common-`P` divisor pair-lattice Gram row is the harmonic divisor sum `prod(1+1/p)<=1+log c`.

Open:

- actual top-Walsh covariance saving with all physical state dependence attached;
- fixed-log cancellation on the `q=1` master lattice;
- full G834/G885 H4 estimate.

Goldbach remains OPEN.
