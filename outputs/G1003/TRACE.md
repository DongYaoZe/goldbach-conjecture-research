# G1003 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g1003-260901`  
Logical session: `s_eb0f48e1d642595622d7f059`

## Scope and protocol

- Read `tasks/G1003.md` and `00_RESEARCH_PROTOCOL.md` first.
- Bound the durable logical session to `goldbach-g1003-260901`.
- Goal: attack the exact `q=1` fixed-master H4 lattice surviving G885/G948, preserving physical sign chronology and returning either a fixed logarithm or a sharp obstruction.
- No STRICT BLIND fence applies to G1003.
- No Lean/lake. No push. Writes restricted to `outputs/G1003`.

## Frozen dependencies read

The following RESULTs were read and then hash/read-only validated before positive use:

- G885: target-gcd assignment/Walsh structure; exact singleton obstruction at `q=1`.
- G948: arbitrary-log deletion of large `q`; `q=1` survives untouched.
- G672: deterministic target-gcd descent, exact signs/masks and complementary hard packet.
- G647: exact pre-positive affine fibre, punctured `tau` mean square and Gram kernel.
- G708/G729: primitive determinant/common-discriminant/reflection autocorrelation.
- G782: zero-mode and root-lattice barriers.
- G834: fixed-master target lift.
- G595/G609/G612/G619: pre-Cauchy primitive projector, all-`tau` Fourier chronology, and hostile repairs.

Validated SHA-256 hashes are recorded in RESULT.md §10. Every one matched its sidecar and each RESULT was read-only.

Neighboring G1000--G1009 task packets were read only as planning context so G1003 would not duplicate the small-q commutator/composite-Walsh/determinant-energy tasks. No neighboring G100x RESULT was read.

## Step 1 — specialize the exact target-gcd chronology to q=1

From G672,

`E=dE1`, `k=e k2`, `n=de n2`, `c=de c2`, and

`mu(E)mu(n)=mu(e)mu(E1)mu(n2)`.

The two `mu(d)` factors were already squared away upstream. For `q=de=1`, necessarily `d=e=1`, so the surviving target-gcd sign is `mu(e)=1` and the reduced variables are the physical variables themselves.

The remaining inner coefficient before positivity is exactly `mu(E)mu(n)` in

`kE+a n=c`.

The exact q=1 masks include `(E,c)=(n,c)=1`. If a prime divided both E and n it would divide c, contradiction. Therefore `(E,n)=1`; on nonzero Möbius support both are squarefree, hence

`mu(E)mu(n)=mu(En)`.

This was the first sharpening: the q=1 two-Möbius coefficient contains only one parity bit.

## Step 2 — identify the one-copy master sequence before the determinant square

Fix k and parameterize the affine fibre

`E_t=E0+a t`, `n_t=n0-k t`, `kE_t+a n_t=c`.

Using the G834 master reflection

`R_c(x)=lambda(x)lambda(2c-x)`, set `x_t=2a n_t`.

Then `2c-x_t=2kE_t`. Complete multiplicativity and squarefreeness give

`R_c(x_t)=lambda(ak) mu(E_t)mu(n_t)`, hence

`mu(E_t)mu(n_t)=lambda(ak)R_c(x_t)`.

Also `x_{t+1}=x_t-2ak`.

This shows that the fixed-master reflection is already present **one copy earlier** than G729: before Cauchy/mean square, before same-side gcds g,h, and before determinant s.

Cross-check: G595 (595.32) already had an equivalent selected reflected-Liouville form with coordinate `x=kE` and target c. G1003 therefore did not claim the existence of a reflected form as wholly new; the new synthesis is its exact q=1 identification with the later G834 master sequence and the no-go consequences below.

## Step 3 — reducible quadratic/parity coordinate

Set `Q_k(t)=E_t n_t`. Direct expansion gives

`Q_k(t)=-ak t^2+(a n0-kE0)t+E0 n0`.

Its discriminant is

`(a n0-kE0)^2+4akE0n0=(a n0+kE0)^2=c^2`.

Thus the two Möbius signs are a single Möbius sign on a reducible quadratic of exact square discriminant:

`mu(E_t)mu(n_t)=mu(Q_k(t))`.

Equivalent symmetric coordinate: `z_t=kE_t-a n_t`, giving

`Q_k(t)=(c^2-z_t^2)/(4ak)` and `z_{t+1}=z_t+2ak`.

Candidate thought tested and rejected: treating the square discriminant as a rare-square incidence gain would be circular because the square is the exact factorization identity defining the physical fibre, not an extra sparse selector.

## Step 4 — test whether the exposed lambda(k) is an unused outer sign

The one-copy reflection may be written

`mu(E)mu(n)=lambda(a)lambda(k)R_c(2kE)`.

This initially looked promising because G647 later Cauchies over k and would square away `lambda(k)`.

Upstream chronology was therefore re-opened through G595/G609/G612/G647.

Result: the sign is not independent. `R_c(2kE)` already contains `lambda(k)` in the endpoint `lambda(2kE)`, so the displayed outer `lambda(k)` algebraically cancels it. Regrouping the physical divisor pair by `m=kE` gives exactly

`P_1^(tau)(m)=sum_{kE=m} mu(E) log(k)(k/E)^(i tau)`, with `P_1^(0)=Lambda` and the frozen all-tau identity `P_1^(tau)=Lambda_tau*h_tau`.

Therefore using the outside `lambda(k)` as a new Chowla sign would count the original `mu(E)` information twice. Candidate rejected exactly, not heuristically.

## Step 5 — test target reflection pairing

Exact involution:

`R_c(x)=R_c(2c-x)`.

For `x=2a n`, the reflected endpoint is `2kE`. For it to be another point of the same n-side lattice `2a Z`, one needs `a|kE`. The exact core has `(a,k)=(a,E)=1`, hence this occurs iff `a=1`.

Even when a=1, the reflection sign is equal, not opposite. Therefore no odd reflection pairing exists.

## Step 6 — test determinant orientation/root swap before positivity

G647's exact q=1 one-copy form is

`A_k(tau)=sum_t mu(E_t)mu(n_t)V_{k,t}(tau)`.

After the positive square, the kernel is Gram:

`G_k(t,u)=int V_t conjugate(V_u)`.

Hence `G_k(u,t)=conjugate(G_k(t,u))`. The arithmetic product is symmetric under swapping t,u, so the two orientations sum to `2 sign Re G`, not to zero.

Thus determinant orientation does not carry a hidden antisymmetric Möbius/root-number sign. Any useful physical-kernel effect would have to be a separately proved centering/orthogonality/covariance statement.

The relation to G729 was then checked. Once an off-diagonal pair is peeled by `g=(E,E')`, `h=(n,n')`, `r=ghs`, one primitive fibre step is `gh` original t-steps. Consequently the one-copy `2ak` lattice becomes the G729 sublattice of step `2akgh=2P`. This proves that the common-discriminant/determinant geometry is a reorganization of the same Gram expansion, not a new sign source.

## Step 7 — finite diagnostic

Created `outputs/G1003/CHECKER.py` (stdlib only) and ran it. It checks the exact small q=1 core, not an enlarged ambient model.

Final diagnostic:

```text
PASS q=1 one-copy reflection identities states=62105
PASS q=1 pair/determinant identities pairs=519704
PASS reducible quadratic Mobius form has exact discriminant c^2
PASS apparent outer lambda(k) is algebraically gauge, not a third sign
PASS reflection involution is even; same n-side lattice iff a=1 on legal core
PASS Gram endpoint-swap is Hermitian, not antisymmetric
G1003_CHECKER=PASS
```

Finite checks are evidence only; RESULT.md contains direct proofs.

## Step 8 — external theorem policy

No external theorem is used positively in G1003. The result relies positively only on exact algebra and frozen/hash-validated project statements. Existing literature-interface failures are mentioned only as inherited comparison from G595/G647/G729; G1003 does not promote a new external theorem or claim a new literature closure. Therefore no new primary-source theorem audit was required for a positive claim.

## Final conclusion

No fixed logarithmic deletion was proved.

The sharp obstruction is that q=1 has already collapsed, before positivity, to one fixed-master parity sequence

`mu(E_t n_t)=lambda(ak) R_c(x0-2ak t)`

with reducible quadratic discriminant `c^2`. Target-gcd Walsh is absent, reflection is sign-even, determinant orientation is Hermitian, and the apparent outer `lambda(k)` is only a coordinate gauge of the existing Möbius sign.

The minimal new analytic input is therefore a true fixed-target physical master-reflection/parity estimate, preferably before the outer positive norm if the actual Fourier/localizer/kappa/root-number structure has a useful centering or covariance.

Goldbach remains OPEN.
