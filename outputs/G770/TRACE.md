# G770 TRACE — Li–Liu positive certificate × global gcd-incidence coordinate

Date: 2026-09-01
Durable child: `goldbach-g770-260901`
Logical session: `s_0148e2beb8f5e49b2c4f29dc`

## 0. Protocol / binding

- Read `tasks/G770.md` and `00_RESEARCH_PROTOCOL.md` first.
- Task is not STRICT BLIND. G745 is explicitly named by the task and its frozen/hash-validated result was read as certified project evidence.
- Started a new Local Shell durable logical session `s_0148e2beb8f5e49b2c4f29dc`.
- Queried the authoritative LWS child prompt and confirmed child id `goldbach-g770-260901`.
- Bound that child to the logical session with `child-bind-session`.
- Constraints maintained: fixed adversarial even `N`, no target averaging in positive claims, no Lean/lake, no push, writes only under `outputs/G770`.

## 1. Frozen G745 evidence read

Read:

- `outputs/G745/RESULT.md`, frozen SHA-256 `ee1abb0a7215af41124c8576755a98bce83a6623f23d921f6b6d4d0b31019371`;
- `outputs/G745/TRACE.md`;
- preserved Li–Liu primary TeX `outputs/G745/sources/li_liu_src/1+1.9v2.tex`, SHA-256 `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

G745 supplies the exact incidence kernel

`C_N(d,e)=#{1<=m<N:d|m,e|(N-m)}`

and, after `g=(d,e)`, the reciprocal phase

`e_b(-h (N/g) \bar a)`.

It also audited Li–Liu Theorem 1.1, but G770 reread the primary TeX directly before using it positively.

## 2. Primary Li–Liu locations checked

Directly inspected the primary TeX around:

- 260–280: definition of Proposition `(1+a)` and Theorem 1.1;
- 824–905: Goldbach weighted sieve, `A={N-p:p<(1-eps)N}`, basic pointwise weight `w(n)`, exact prime/semiprime case split;
- 560–630 and 650–673: definition of sieve atom `S(A,P,z)` and well-factorable linear sieve statement;
- 1020–1210: Proposition `Goldbachweight1` and definitions of `G_1,...,G_12`;
- 1758–1845: specialization `alpha=4/53, beta=4/33, gamma=3/11, tau=9/19-eps` and start of the unconditional evaluation;
- 2317–2329: final numerical bound `4D_{1,1.9} >= 0.00172 C(N)N/log^2N`.

No secondary source was used as the basis of a positive theorem claim.

## 3. First bridge attempt considered and rejected as unnecessarily lossy

A natural first idea was to replace the prime indicator on the `p=N-m` side by `Lambda(p)/log p` and then insert G745's divisor identity for `Lambda`.

This is inferior because:

- `Lambda/log` also sees prime powers;
- exact removal of those prime powers needs an extra correction;
- the variable `1/log p` couples to the incidence variable;
- Li–Liu's theorem is stated for unweighted prime counts.

This route was therefore not used in the final bridge.

## 4. Exact universal Möbius-incidence transform

Key observation: every arithmetic function has an exact divisor expansion by Möbius inversion.

For `f`, define `fhat=mu*f`. Then

`f(n)=sum_{d|n} fhat(d)`.

Hence for arbitrary `f,g`,

`sum_{m<N} f(m)g(N-m)`

`=sum_{d,e<N} fhat(d) ghat(e) C_N(d,e)`.

This is finite algebra and requires no approximation.

This became the master bridge because it allows an exact prime indicator instead of von Mangoldt.

## 5. Exact prime coefficient kappa

Set `P(n)=1_{n prime}` and

`kappa=mu*P`.

Then

`P(n)=sum_{d|n} kappa(d)` exactly, and

`kappa(d)=sum_{p|d, p prime} mu(d/p)`.

On squarefree `d` with `omega(d)=k`,

`kappa(d)=k(-1)^(k-1)`.

Important hostile finding: `kappa` is not multiplicative, so G745's cancellation

`mu(ga)mu(gb)=mu(a)mu(b)`

has no analogue for `kappa(ga)kappa(gb)`.

The common gcd must remain inside the coefficient.

## 6. Exact Li–Liu sieve atom bridge

For a generic atom

`S(A_c;P(Q),z)`,

write

`P_Q(z)=product_{ell<z, ell>2, (ell,Q)=1} ell`.

The condition `(m,P_Q(z))=1` equals

`sum_{s|(m,P_Q(z))} mu(s)`.

The prime condition on `N-m` equals

`sum_{e|N-m} kappa(e)`.

Thus exactly

`S(A_c;P(Q),z)`

`=sum_{s|P_Q(z)} mu(s) sum_e kappa(e) C_{N,eps}(lcm(c,s),e)`.

This preserves both physical signed systems before positivity:

- `mu(s)` from Li–Liu inclusion-exclusion;
- `kappa(e)=sum mu(k)P(e/k)` from the prime coordinate.

Every displayed `G_j` is a finite outer sum of such atoms, including the atoms with moving sifting endpoint. Therefore the whole signed Li–Liu certificate has an exact representation

`L_LL(N)=sum_{D,e} Lambda_LL,N(D) kappa(e) C_{N,eps}(D,e)`.

No asymptotic theorem is needed for this algebra.

## 7. Exact branch coordinate

Define the semiprime selector

`B_N(m)=1` iff `m=rq` with `r,q` prime and `r^10<=q^9`.

The exponent condition gives the exact `(1+1.9)` relation and forces `r<q`, so there is no double counting.

Set

`rho_N=mu*B_N`.

Then

`P_N=sum kappa(d)kappa(e)C_N(d,e)`

and

`S_N=sum rho_N(d)kappa(e)C_N(d,e)`.

Therefore

`P_N-S_N=sum (kappa(d)-rho_N(d))kappa(e)C_N(d,e)`.

The physical signs inside `rho_N` are

`rho_N(d)=sum_{k|d} mu(k) B_N(d/k)`.

Again they were not simplified or passed through an absolute value.

## 8. Gcd/Fourier descent

For each `d,e`, let `g=(d,e)`. If `g` does not divide `N`, the incidence is zero. Otherwise write

`d=ga, e=gb, N=gM, (a,b)=1`.

Then the same exact positive-solution count from G745 appears:

`C_M(a,b)=#{x,y>=1: ax+by=M}`.

For `T=floor((M-1)/a)`, its finite Fourier representation has phase

`e_b(-hM abar)`.

For the Li–Liu interval `m>eps N`, only the `x` interval changes; the reciprocal phase and the fixed target remain the same.

Thus the geometry is genuinely shared while coefficient signs remain branch-specific.

## 9. Shortest sufficient theorem identified

Write

`D_{1,1.9}(N)=P_N+S_N`.

Li–Liu gives

`P_N+S_N > 0.0004 C(N)N/log^2N`.

Therefore it is sufficient to prove, for some fixed `eta>0`,

`P_N-S_N >= -(0.0004-eta) C(N)N/log^2N`.

In the new coordinate this is the single estimate

`sum_{d,e} (kappa(d)-rho_N(d)) kappa(e) C_N(d,e)`

`>= -(0.0004-eta) C(N)N/log^2N`.

Then

`2P_N=(P_N+S_N)+(P_N-S_N) >= eta C(N)N/log^2N > 0`.

This was selected as the shortest sufficient theorem because it leaves possible cancellation between the two branches visible. The stronger direct target `S_N <= (0.0004-eta) C(N)N/log^2N` would also suffice but is less sign-sensitive.

Classification: open theorem target, not proved here.

## 10. Diagnostic

Created `bridge_check.py` and ran it for `N=30,42,60,84`.

It verifies:

- Möbius inversion for prime indicator `kappa`;
- Möbius inversion for semiprime selector `rho`;
- direct prime/semiprime correlations equal their double-incidence forms;
- the exact branch contrast identity;
- direct incidence equals gcd-descended incidence for all `d,e<N`;
- three sample Li–Liu-type sieve atoms equal their exact `mu(s)kappa(e)` incidence expansions.

Captured output in `bridge_check.txt` ending with

`G770_BRIDGE_DIAGNOSTIC=PASS`.

These finite checks are diagnostic only.

## 11. Final classification before freeze

- universal divisor-incidence transform: `proved_lemma`;
- exact prime `kappa` coordinate: `proved_lemma`;
- exact Li–Liu sieve-atom and full-certificate bridge: `proved_lemma`;
- exact prime/semiprime common coordinate: `proved_lemma`;
- shared gcd/Fourier phase: `proved_lemma`;
- cancellation of common gcd signs for `kappa/rho`: false in general and explicitly not used;
- branch-contrast bound at Li–Liu margin: `open`;
- Goldbach conjecture: `OPEN`.
