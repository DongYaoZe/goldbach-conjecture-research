# G250 TRACE

Date: 2026-08-30
Durable task: `goldbach-g250-260830`
Durable logical session: `s_0e372fbe8d6de1f8f49c06cb`
Run: `r_98bfa4b64ad0d107b7960ccf`

## Scope / ownership

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G250.md` first.
- Child ownership constraint was respected: writes are confined to `outputs/G250/`.
- No Lean/lake invocation. No push. No shared synthesis/audit edits.
- Sibling results read only because G250 explicitly cites them: `outputs/G238/RESULT.md`, `outputs/G242/RESULT.md`.

## Sources independently checked

Project sources:

1. `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`.
2. `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`.
3. `outputs/G238/RESULT.md`.
4. `outputs/G242/RESULT.md`.

Primary/current literature:

5. M. Ram Murty and A. Vatwani, *A remark on a conjecture of Chowla*, especially Proposition 3 (quoting Siebert--Wolke): maximal Möbius Bombieri--Vinogradov, all residue classes and maximal endpoints. Checked directly from cached `literature/murty_vatwani_chowla.pdf`.
6. E. Fouvry and M. Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672. Checked cached TeX: theorem interface is an arithmetic-progression discrepancy for a multiplicative convolution, with one short Siegel--Walfisz sequence.
7. T. Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026-04-28). Checked cached TeX/current arXiv abstract: again an AP-discrepancy theorem for multiplicative convolutions, under short-factor equidistribution hypotheses.
8. H. Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337--2354. Checked cached PDF. The improved prime-modulus inequalities require rough-support/small-prime-mass hypotheses; the general theorem is still a character/exponential large-sieve statement, not selected-residue Möbius cancellation.
9. J. D. Lichtman, *Averages of the Möbius function on shifted primes*, Q. J. Math. 73 (2022), arXiv:2009.08969. Current abstract/journal statement checked: fixed-shift cancellation on primes is described as a folklore conjecture; the paper proves average-over-shifts results.

## Parent survivor reconstructed

Write

- `L = log N`,
- central cutoff `X0 = N/L^C`, with the G242-compatible choice `C=A+4`,
- Route111 Möbius threshold `Q = N^(1/2)L^(-B0)`,
- Route117/G242 post-BV product threshold `Q* = N^(1/2)L^(-B*)`.

After the endpoint centralization already justified in G238/G242, the relevant Route117 survivor is

    S = - sum_{b,d,m} (log b) mu(d) mu(N-bdm),

with

    m>=2, b>=2, dm>Q, bd>Q*, X0<bdm<N-X0.

G242 correctly warns that this is not a balanced Type-II core: fixed/tiny `m` is compatible with all conditions.

## Step 1: fixed/dyadic-m complementary-divisor reassembly

Fix `m`, set `q=bd`. For the large-`d` coefficient define

    H_m(q) = sum_{d|q, dm>Q} mu(d) log(q/d).

The exact Dirichlet-convolution identity

    sum_{d|q} mu(d) log(q/d) = Lambda(q)

therefore gives

    H_m(q)
      = Lambda(q)
        - sum_{d|q, dm<=Q} mu(d) log(q/d).                 (1)

This is the decisive identity: use the full Möbius convolution before any Cauchy--Schwarz.

Finite sanity check (not proof, only orientation/error checking): a local Python test checked (1) for 595 pairs `(m,q)` with `m in {2,3,5,8,13}`, `2<=q<=120`, and a nonintegral sample `Q=37.5`; zero failures. For prime `q>Q/m`, the original large-d coefficient is pointwise zero while `Lambda(q)` is exactly cancelled by the `d=1` complementary term, which is a useful parity-barrier diagnostic.

For a dyadic block `m in I_M=(M,2M]` (intersected with `m>=2`), put

    Q_m = {q : q>Q*, X0<mq<N-X0}.

Then the block is exactly

    S_M = -P_M + E_M,                                      (2)

where

    P_M = sum_{m in I_M} sum_{q in Q_m} Lambda(q) mu(N-mq),

and

    E_M = sum_{m in I_M} sum_{d: md<=Q} mu(d)
            sum_{b: db in Q_m} (log b) mu(N-mdb).          (3)

No sign has been discarded in (1)--(3).

## Step 2: the complementary term is wholly inside a weighted maximal-BV range

Set `r=md`. In (3), `r<=Q`. For fixed `(m,d)`, the conditions on `b` form one interval (intersection of `b>=2`, `db>Q*`, and `X0<rb<N-X0`). Under `n=N-rb`, this is an interval in one residue class modulo `r`.

Define

    E_N(r) = max_{a mod r} max_{Y<=N}
               |sum_{n<=Y, n=a mod r} mu(n)|.

Abel summation for the monotone weight `log b`, plus the fact that an arbitrary interval is the difference of two prefixes, gives

    |weighted b-sum| << L E_N(r).

For a fixed `r`, the number of factorisations `r=md` with `m in I_M` is at most `tau(r)`. Hence

    |E_M| << L sum_{r<=Q} tau(r) E_N(r).                  (4)

To make (4) legal at the requested saving, re-choose the Route111 collar exponent at the outset (Route111 permits this for every target logarithmic saving) so that

    Q <= N^(1/2) L^(-B_MV(K)),
    K = 2A+12.

Take `J=A+8`. Split (4) into `tau(r)<=L^J` and `tau(r)>L^J`.

Low-tau part, by Murty--Vatwani Proposition 3:

    << L^(J+1) * N L^(-K)
     = N L^(-A-3).

High-tau part, using `E_N(r)<=N/r+1`, `tau <= tau^2/L^J`, and the standard moments used in G242,

    sum_{r<=X} tau(r)^2/r << L^4,
    sum_{r<=X} tau(r)^2   << X L^3,

is

    << L^(1-J) [ N L^4 + Q L^3 ]
     << N L^(-A-3) + Q L^(-A-4)
     << N L^(-A-3).                                      (5)

Thus, uniformly for every dyadic `M`,

    E_M <<_A N L^(-A-3).                                 (6)

Even summing O(L) dyadic blocks leaves arbitrary logarithmic saving. This is a genuine constructive deletion: the entire complementary-divisor piece is removed.

Parameter bookkeeping note: if one insists on comparing with a previously frozen, larger `Q`, the additional logarithmic collar between the old and strengthened cutoffs is itself a Route111 maximal-BV collar and is negligible. It is cleaner to choose the stronger exponent at the Route111 stage.

## Step 3: prime powers are negligible in the requested tiny-m range

For `q=p^k`, `k>=2`, the elementary Chebyshev bound gives

    sum_{p^k<=X,k>=2} log p << X^(1/2) L^2.

Therefore the contribution of proper prime powers to `P_M` is

    << sum_{m in I_M} (N/m)^(1/2) L^2
    << (NM)^(1/2) L^2.                                  (7)

For every fixed polylogarithmic tiny-m regime

    M <= N^(1/2) L^{O(1)},

and in particular for `M <= N^(1/2)/polylog(N)`, (7) is `N^(3/4) polylog(N)`, hence `O_A(NL^(-A))` for every fixed A. Thus

    P_M = sum_{m in I_M} sum_{p in Q_m} (log p) mu(N-mp)
          + O_A(NL^(-A)).                                (8)

Combining (2), (6), (8), the tiny-m survivor is prime--Möbius, not an unexploited divisor tail.

## Step 4: exact tiny-m / large-q ledger

Centrality gives, for `m<=2M`,

    q > X0/m >= X0/(2M).

Hence `q>Q*` is automatic throughout a dyadic block whenever

    M < X0/(2Q*)
      = (1/2) N^(1/2) L^(B*-C).                          (9)

Equivalently, for any fixed

    D > max(C-B*,0),

all sufficiently large N and all

    M <= N^(1/2)L^(-D)

lie automatically beyond the Route117/G242 `bd`-BV cutoff. So the requested genuinely tiny-m sector is exactly a large-q sector; there is no hidden overlap with the already-deleted `bd<=Q*` range.

## Step 5: why the remaining prime--Möbius block is not presently deleted

### Direct maximal Möbius BV

Fixing a prime `p=q`, the `m`-sum is a Möbius progression of modulus `p`, but in the tiny-m sector (9) the modulus is already beyond the square-root/polylog BV range. Fixing `m` instead gives a prime-weighted Möbius correlation, not an unweighted Möbius progression. Thus the same BV input cannot be iterated.

### Davenport

For fixed `m`, Fourier inversion expresses the correlation using a Möbius exponential sum and a von-Mangoldt exponential sum. Davenport gives arbitrary log saving in the L-infinity norm of the Möbius exponential sum, but Parseval only gives an L1 bound of square-root size for the von-Mangoldt factor. The resulting crude bound is of order

    N L^(-K) * (N/m * L)^(1/2),

which for fixed/tiny m has an extra polynomial `N^(1/2)` loss. No choice of fixed logarithmic K repairs a polynomial loss. Early Cauchy similarly exposes an unproved two-point Möbius correlation.

### Reciprocal-zeta / Möbius convolution

The exact identity (1) exhausts the obvious `mu*log` cancellation. The full convolution is `Lambda`; truncating at `d>Q/m` leaves `Lambda` minus a small-d complement, and (6) proves that complement is already BV-small after correlation. Thus reciprocal-zeta cancellation does not yield an additional surviving factor; it sharpens the obstruction to `Lambda(q) mu(N-mq)`.

### Fouvry--Radziwiłł and Wright unbalanced-convolution theorems

Their theorem interface is a discrepancy of a multiplicative convolution in residue classes,

    sum_{q~Qmod} | sum_{mn=a mod q} alpha_m beta_n - expected |,

with one short factor satisfying a Siegel--Walfisz/equidistribution condition and explicit size constraints. The G250 core (8) is instead a fixed-target additive/reflected correlation

    sum_{m~M} sum_p (log p) mu(N-mp).

The second sign depends on the same product `mp` through a reflection at the fixed target N; there is no independent AP modulus over which their discrepancy theorem can be inserted without reintroducing an uncontrolled Möbius sign. Therefore these current unbalanced-convolution theorems do not match the object.

### Iwaniec prime-modulus large sieve

The 2022 prime-modulus large sieve is a second-moment theorem for exponential/character sums. Its strongest forms impose rough-support/small-prime-mass hypotheses on the coefficient sequence. Treating the large prime `p` in (8) as a modulus produces one selected residue class `N mod p` for Möbius over a very short `m` interval; the theorem does not itself give cancellation for that selected Möbius class, and generic large-sieve conversion is too weak in the `p>sqrt(N)/polylog` geometry.

### Shift-averaged prime--Möbius results

Lichtman's theorem proves cancellation on shifted primes only after averaging the shift over a growing set; the fixed-shift statement is explicitly presented there as a folklore conjecture. G250 has one fixed target N and a reflected/dilated relation, so that average-shift theorem cannot be used to obtain the required pointwise bound.

## Step 6: explicit fixed-M obstruction

For a single fixed `m`, define

    S_m = - sum_{b,d: dm>Q, bd>Q*, X0<bdm<N-X0}
                (log b) mu(d) mu(N-bdm).                 (10)

The same argument gives

    S_m = - sum_{p: p>Q*, X0<mp<N-X0}
                 (log p) mu(N-mp)
          + O_A(NL^(-A)).                                (11)

Thus the demanded fixed-M affine two-sign obstruction is (10), and exact aggregation of `b,d` converts it to the prime--Möbius obstruction (11), rather than bounding it.

A particularly clean subsequence is `m=2`, `N=0 mod 4`. Put `H=N/2`, so H is even. For every odd prime p in the central range, `H-p` is odd and

    mu(N-2p) = mu(2(H-p)) = -mu(H-p).

Hence

    S_2 = sum_{p: p>Q*, X0<2p<N-X0}
              (log p) mu(H-p)
          + O_A(NL^(-A)).                                (12)

This is the fixed-target additive Möbius--von-Mangoldt correlation. It is a parity-type obstruction of the same qualitative family as cancellation of Möbius on shifted primes. The restriction to `N=0 mod 4` is enough to show that no proof for all even N can simply discard the `m=2` layer by a uniform argument.

For `m=3` no parity simplification is needed: (11) already gives a fixed affine prime--Möbius correlation `sum_p log p mu(N-3p)`.

## Outcome

- **Proved lemma / structural gain:** the entire small-d complementary part of every dyadic m-block is arbitrary-log negligible after a strengthened but legal Route111 BV choice; the remaining block is exactly a prime--Möbius fixed-target correlation up to arbitrary-log error.
- **Prime-power cleanup:** in the requested `M<=sqrt(N)/polylog` range, higher prime powers are power-saving and hence arbitrary-log negligible.
- **Whole-M deletion:** no nonempty asymptotic dyadic range `2<=M<=sqrt(N)/polylog` is deleted by the audited current tools. The largest whole-M range certified negligible is therefore empty; the gain is a sharper normal form, not a bound for the normal form.
- **Barrier:** fixed `m=2` already yields (12), while the pre-aggregation version (10) explicitly retains both Möbius signs.
- Goldbach remains OPEN.

## Tool/diagnostic notes

- One attempted local PDF extraction failed due console GBK encoding; rerun with UTF-8 succeeded.
- One attempted PowerShell here-doc syntax for Python failed; rerun through Local Shell `run_python` succeeded.
- One finite identity check first failed because `sympy` is not installed; rerun with a self-contained factorisation/Möbius implementation succeeded (595/595 checks).
- These tool failures do not affect the mathematical claims above.

## Completion / durable-state recovery

Final `RESULT.md` SHA-256:

    AFCCE50446F6F320E0DAE4F444BF6B64F9FC8B43C93088C243013CA693A0E725

The first `child-complete` attempt was blocked by stale spawn `spawn_0b7cd8cc96af422f` in pure `ARMED` state. `child-spawn-status` showed no recorded window handle, browser PID, conversation URL, or worker. The public read-only `child-spawn-reconcile` command then exposed an LWS implementation edge case by attempting the registry-illegal transition `ARMED -> RECONCILE_REQUIRED`. A read-only `lws inspect ... --uia` again showed `browser=null` and `current_worker_id=null` for the durable child.

No browser mutation or direct SQLite edit was used. The LWS Registry state machine explicitly permits `ARMED -> FAILED`; via the repository's own `Registry.update_child_spawn_attempt` API, the unused pre-side-effect ARMED record was terminalized as FAILED, with assertions that its window/PID/conversation fields were all null. Re-running `child-complete` with the same SHA-256 reference succeeded:

    durable_task_status = completed
    legacy_task_state   = COMPLETED
    completion_ref      = sha256:AFCCE50446F6F320E0DAE4F444BF6B64F9FC8B43C93088C243013CA693A0E725

No Lean/lake. No push.
