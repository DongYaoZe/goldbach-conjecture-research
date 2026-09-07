# G1084 TRACE

Date: 2026-09-02
Durable child: `goldbach-g1084-260901`
Logical session: `s_885c81474647666423c67dbe`
Task: M1 wildcard after the hostile high-shell downgrade.

## 1. Task and evidence gate

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G1084.md`, and `tasks/G1084_PROMPT.txt`. G1084 is not STRICT BLIND.

The binding hostile starting point is frozen G1016: the favorable primitive relative-trace algebra is correct, but the local pointwise high-divisor-shell ratio cannot be multiplied by a supposed `ARK^2` shellwise positive envelope. The two physical delta constraints are restored only by complete recombination on an independently unfolded `(b_1,b_2,r)` state space.

Frozen evidence used positively or as hostile context was independently read and hash-checked: G736, G841, G1016--G1020, and the newly returned Wave38 G1078, G1079, G1081 and G1083. Their hashes are recorded in `SOURCE_MANIFEST.txt`.

At the continuation gate, G1080 had a writable `RESULT.md` with no `RESULT.sha256`. It was read only as unfinished corroboration and is not a premise for any G1084 positive conclusion. The modular-shell identity appearing there is independently rederived below.

Wave38 status materially changed during G1084: G1078, strict-blind G1079, G1081 and G1083 became frozen/read-only with matching hash sidecars. This allowed G1084 to audit the proposed physical-first bypass rather than treating it as an unfinished suggestion.

No target averaging is introduced. `N` is one fixed adversarial sufficiently large even integer throughout.

## 2. Primary external theorem audit

The only external theorem used positively is D. R. Heath-Brown, *A new form of the circle method, and its application to quadratic forms*, J. Reine Angew. Math. 481 (1996), 149--206, Theorem 1.

The cached primary source under `outputs/G736/sources/` was read directly. The source gives, for integer `n`,

`delta(n) = c_Q Q^{-2} sum_{c>=1} sum_{a mod c}^* e_c(an) h(c/Q,n/Q^2)`

with `c_Q=1+O_M(Q^{-M})`, and the source proof records the basic bound `h(x,y) << x^{-1}`. Hashes are in `SOURCE_MANIFEST.txt`.

A current 2026-09-02 status check found the published paper still listed in the Oxford Research Archive. A targeted current search located no correction, withdrawal or retraction affecting Theorem 1. No other external theorem is promoted by G1084.

## 3. Frozen physical/unfolded geometry

Use the hostile-certified M1 affine coordinates

`q_j=q_0+a_0 j`,
`B_j=B_0+c_0 j`,
`b_{j,k}=B_j+q_j k`,
`a_0 B_0-q_0 c_0=N_0`.

The common physical quotient is `r_0=c_0+a_0 k`. For the two live rows put

`X_i=a_0 b_i-N_0`,
`E_i(r)=X_i-q_i r`.

The physical state satisfies

`E_1(r_0)=E_2(r_0)=0`.

G736 unfolds `b_1,b_2,r` independently and inserts two delta symbols. The physical coefficient remains linearly

`mu(q_1) mu(q_2) beta_K^circ(b_1) conjugate(beta_K^circ(b_2))`

with all common-one-count, gcd, kappa/root-number/Buchstab and smooth masks retained in the outer coefficient.

The physical trivial scale is `A R K^2 N^{o(1)}`. The independent semiprime-value scale before the two deltas is

`B_0=QK=RK K^{o(1)}`.

## 4. Re-derivation of the favorable divisor shell as modular deltas

This is the sharpest direct form of the G1016 transfer obstruction.

On the favorable sector, let

`C=c_1 c_2`, `(c_1,c_2)=1`,

and define `rho mod C` by

`rho == X_1 q_1^{-1} (mod c_1)`,
`rho == X_2 q_2^{-1} (mod c_2)`.

The exact primitive relative trace is

`T_C(rho)=sum_{d|C} mu(d) (C/d) sum_{r == rho (mod C/d)} W(r/R)`.

Fix `d|C`. Because `(c_1,c_2)=1`, write uniquely

`d=d_1 d_2`, `d_i=(d,c_i)`, `m_i=c_i/d_i`.

Then `C/d=m_1m_2` and `(m_1,m_2)=1`. The congruence

`r == rho (mod C/d)`

is equivalent to the pair

`r == rho (mod m_i)`, `i=1,2`.

Since `q_i` is a unit modulo `c_i`, hence modulo `m_i`, and

`rho == X_i q_i^{-1} (mod m_i)`,

we have the exact equivalence

`r == rho (mod m_i) <=> m_i | E_i(r)`.

Therefore one divisor shell is exactly

`mu(d) (C/d) sum_{r == rho (mod C/d)} W(r/R)`

`= mu(d_1d_2) m_1m_2 sum_r W(r/R) 1_{m_1|E_1(r)} 1_{m_2|E_2(r)}`.

This identity is proved here from CRT and does not rely on unfinished G1080.

Classification: `proved_lemma`.

## 5. New hostile sharpening: every high shell contains an unsuppressed double-zero detector frequency

Open the modular indicators exactly:

`m_i 1_{m_i|E_i} = sum_{s_i mod m_i} e_{m_i}(s_i E_i)`.

The pair `(s_1,s_2)=(0,0)` occurs with coefficient exactly one, independent of `m_i` and hence independent of the shell size `d`.

Thus the coherent high-shell projector `d>D` has a principal Fourier shadow

`M_{>D}(C)=sum_{d|C,d>D} mu(d)`.

This coefficient has no generic `D^{-1}` saving. For example, if `c_1,c_2` are distinct primes larger than `D`, then the high divisors are `c_1,c_2,c_1c_2` and

`M_{>D}(C)=-1-1+1=-1`.

The extreme shell `d=C` is even more explicit: `m_1=m_2=1`, so

`T_{d=C}=mu(C) sum_r W(r/R)`.

It carries no modular restriction and no remnant of either physical delta density.

This proves that increasing the shell threshold cannot by itself repair G1016. The pointwise local ratio `C/d` is exactly compensated by the coarsening of the modular delta conditions. Any aggregate high-shell theorem must use nonzero detector frequencies and/or the four physical arithmetic structures coherently before positivity.

Classification: `proved_lemma / exact obstruction`.

## 6. Transfer-debt ledger

The all-sector Ramanujan formula for a fixed unfolded state is exact:

`T_{c_1,c_2}(X_1,X_2)=sum_x W(x/R) c_{c_1}(X_1-q_1x)c_{c_2}(X_2-q_2x)`.

Frozen hostile G1078 independently confirms this formula and the failure of G1018's later quantifier switch.

For a nonzero integer defect `M`, the elementary bounds

`|c_c(M)| <= (c,M)`

and

`sum_{c<<Q} (c,M)/c << tau(|M|) log Q`

combined with Heath-Brown `h(c/Q,M/Q^2)<<Q/c` imply that one normalized circle copy controls a nonzero defect only by

`Q^{-1} N^{o(1)}`

under absolute values.

But one physical delta inside an independently unfolded `b` slot of length `B_0=QK` has density `B_0^{-1}`. Comparing these scales leaves

`B_0/Q=K`

of unpaid transfer per unresolved delta. Two unresolved deltas therefore leave a `K^2` debt. This is a scale diagnosis, not a lower bound for the signed sum, but it precisely explains why a `Q^{-1}` or `Q^{-2}` local Ramanujan absolute-value gain does not automatically restore the physical one-count on the unfolded state space.

Classification: `proved scale ledger / not an impossibility theorem`.

## 7. Audit of frozen G1079: physical-first redundant-delta bypass

G1079 is a completed strict-blind reconstruction, frozen/read-only with matching hash sidecar. G1084 independently checked its key proof.

Start with one already physical state `omega`, so the common quotient `r_0` and `X_i=q_i r_0` are already fixed. Insert the redundant exact identity

`V(r_0/R)=sum_{x in Z} V(x/R) delta(X_1-q_1x) delta(X_2-q_2x)`.

Because each `q_i` is nonzero and `X_i=q_i r_0`, both deltas select the unique integer `x=r_0`. No physical `b_i`, `q_i`, row, or one-count variable is unfolded; only the dummy integer `x` is new.

Apply Heath-Brown Theorem 1 separately to the two redundant deltas. After summing primitive numerators, one circle is

`c_Q Q^{-2} sum_c h(c/Q,n/Q^2)c_c(n)`.

For `x!=r_0`, let `t=r_0-x!=0`; then `n=q_i t!=0`. From `h<<Q/c` and the weighted gcd sum,

`Q^{-2} sum_c |h(c/Q,q_i t/Q^2)c_c(q_i t)| << Q^{-1}N^{o(1)}`.

Two copies give `Q^{-2}N^{o(1)}` for one nonzero displacement `t`. A compact `R`-scale dummy quotient cell has `O(RN^{o(1)})` such displacements. Hence, state by state,

`|R_off(omega)| << R Q^{-2} N^{o(1)} = Q^{-1+o(1)}`

because strict M1 has `R=QK^{-o(1)}`.

Only now is the already physical positive envelope used, giving

`M_off << A R K^2 Q^{-1+o(1)}`.

This is legal because every outer state was physical before the redundant circle decomposition existed. It is not the G1018 unfolded-shell inference.

There is also an exact sanity check: for the complete unpartitioned redundant circle sum and `t!=0`, each single delta expansion equals `delta(q_i t)=0`, so the complete off-identity term cancels identically. The absolute estimate above is useful for fixed-complexity circle pieces.

G1084 therefore independently PROMOTES the G1079 physical-first bypass.

Classification: `proved component bypass`, literature-dependent only on the directly checked Heath-Brown theorem.

## 8. Identity-circle recombination is exactly the identity operator

Frozen G1081 gives the correct next step, and G1084 rechecks it directly from Heath-Brown Theorem 1.

At `n=0`,

`1=c_Q Q^{-2} sum_c phi(c) h(c/Q,0)`.

Taking two independent copies,

`1=c_Q^2 Q^{-4} sum_{c_1,c_2} phi(c_1)phi(c_2) h(c_1/Q,0)h(c_2/Q,0)`.

Writing

`phi(c_1)phi(c_2)=c_1c_2 [phi(c_1)/c_1][phi(c_2)/c_2]`

shows that the complete two-circle positive local-density operator is a reproducing projector whose total scalar is exactly one.

Thus the physical-first bypass does not leave a fifth arithmetic weight capable of supplying a logarithm or a `K` power. After complete identity-circle recombination, all circle-density algebra disappears and the physical four-structure coefficient is reproduced unchanged.

Classification: `proved exact identity / primary-source dependent`.

## 9. Integration with G1020 square deletion

Frozen G1020 proves a genuine `K^{-1/2+o(1)}` deletion of every centered pair term touching an internal repeated semiprime prime `p=t`.

Let

`beta_K^ne(n)=sum_{pt=n,p!=t} omega_P(p)omega_T(t)`,
`gamma_K=beta_K^ne-lambda_K`.

After the square layer is removed, the theorem-facing physical coefficient is

`mu(q_1)mu(q_2) gamma_K(b_1) conjugate(gamma_K(b_2))`.

On the maintained hard packet the exact physical relations include

`q_2=q_1+a Delta`,
`b_2=b_1+r Delta`,
`a b_1-q_1 r=N_0`,

plus large `|Delta|`, low determinant/modulus excess, own/cross units, no shared physical semiprime prime, and the exact common one-count.

On the actual--actual insertion level, G1020's crossed products

`x_1=q_2 b_1`, `x_2=q_1 b_2`

satisfy

`x_1-x_2=N_0 Delta`,
`(x_1,x_2)=(q_1,q_2)=K^{o(1)}`,
`mu(x_1)mu(x_2)=mu(q_1)mu(q_2)`.

This coordinate is parity preserving. It creates no extra Möbius sign.

## 10. The requested final covariance saving still fails

After the legally certified physical-first bypass and exact identity-circle recombination, the remaining hard core is circle-free:

`C_phys = sum_{omega in P_hard} Omega_omega mu(q_1)mu(q_2) gamma_K(b_1) conjugate(gamma_K(b_2))`.

The desired theorem is

`|C_phys| << A R K^{2-delta} N^{o(1)}`

for some fixed `delta>0`.

G1084 does not prove this estimate, nor a fixed logarithmic saving for this long-shift distinct-semiprime core.

The reasons are now cleaner than before:

1. high-shell geometry cannot provide the missing gain by a positive transfer; Section 5 exhibits its unsuppressed zero detector frequency;
2. the all-sector physical-first bypass removes the geometric descendants but leaves the physical identity coefficient unchanged;
3. the complete identity local-density operator is exactly scalar one;
4. after the square deletion, semiprime insertion preserves Möbius parity;
5. expanding `gamma=(beta^ne-lambda)` termwise before the gain recreates the zero-insertion raw affine Möbius/Mertens channel identified by frozen G841/G1019;
6. frozen G1083 independently reaches the same conclusion from the PP-RT interface: no fixed `K` power is currently proved.

Therefore the task's requested full final-core saving is not achieved.

## 11. Weakest sufficient successor theorem after the bypass

The physical-first bypass allows a strictly simpler successor than the pre-bypass full unfolded-kernel theorem.

No circle variables, shell variables, or two-delta transfer statement need appear in the theorem statement. It is enough to prove directly on the already physical hard packet:

**Physical parity-preserving insertion-covariance theorem.** There exists a fixed `delta>0` such that, uniformly on every compact strict-M1 cell for one fixed adversarial sufficiently large even `N`,

`|sum_{omega in P_hard} Omega_omega mu(q_1)mu(q_2) gamma_K(b_1) conjugate(gamma_K(b_2))|`

`<< A R K^{2-delta} N^{o(1)}`,

where:

- `P_hard` is the exact one-counted physical state set after the already certified support deletions;
- `gamma_K` is the literal distinct-prime semiprime coefficient minus its scalar one-point profile, not an arbitrary centered array;
- the zero/one/two insertion levels remain coherent until the gain is obtained;
- both physical Möbius factors and every still-live kappa/root-number/Buchstab sign remain available until the gain;
- on the two-insertion level one may use the parity-preserving crossed products, but they do not replace the one- and zero-insertion counterterms.

This is weaker than G1083's unfolded full-kernel successor because G1079+G1081 now permit complete physical recombination before the analytic theorem is invoked.

## 12. Finite diagnostics planned

A task-owned checker will verify:

1. the favorable modular-shell identity against direct congruence enumeration;
2. the high-shell principal coefficient `sum_{d>D,d|C}mu(d)` and the prime-pair example `=-1`;
3. the extreme `d=C` unrestricted-shell identity;
4. the physical-first dummy quotient uniqueness;
5. finite weighted-gcd bounds supporting the `Q^{-1}` one-circle scale;
6. the exact identity-circle normalization algebra on finite symbolic coefficients;
7. the G1020 parity-preserving crossed-product algebra on random small admissible examples.

Finite checks are diagnostic only; the mathematical proofs are the exact arguments above.

## 13. Final mathematical verdict before closeout

`PROMOTE physical-first all-sector bypass; REJECT generic positive unfolded high-shell transfer; exact circle identity recombines to scalar one; final circle-free parity-preserving insertion covariance remains open.`

G1084 obtains new exact obstruction/normal-form information and independently certifies the physical-first bypass, but it does not prove the requested fixed `K` power or logarithmic saving for the final long-shift four-structure covariance.

M1 remains OPEN. Binary Goldbach remains OPEN.

No Lean/lake. No push. Writes are confined to `outputs/G1084`.
