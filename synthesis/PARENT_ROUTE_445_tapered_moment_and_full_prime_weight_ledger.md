# Parent Route445 — tapered coefficient moment and complete norm accounting

Canonical proof: outputs/PARENT_2026-09-05_U1TAPER/RESULT.md.
Fine steps: TRACE U016–U026. Active successor: outputs/PARENT_2026-09-05_U1TAPER/NEXT.md.

This continuation completes the finite tapered-cutoff investigation proposed by Route444. It is a parent derivation from declared project and primary literature inputs, awaiting independent adversarial review.

For fixed 0<eta<=1/60 use
\[
Z_0=N^{1/12+\eta},\quad Z_1=N^{1/12+2\eta},\quad
R=N^{1/6-3\eta},\quad D=\log(Z_1/Z_0).
\]
The exact modified Vaughan identity preserves an error N^(1-eta+o(1)) for all Type-I/proper-power/bad-gcd descendants. Both Type-II factors are >Z0 and the prime factor is >R.

The actual remaining coefficient
\[
c(n)=-\frac{\Lambda_{Z_1}(n)-\Lambda_{Z_0}(n)}D\quad(n>1)
\]
uses classical Barban–Vehov weights. From Murty Proposition 2.4 at fixed progression modulus 1,
\[
\sum_{M<n\le2M}c(n)^2=\frac M D+
O\!\left(\frac{M+Z_1^2}{D^2}\right).
\]
The independent direct counting proof with Zuniga Alterman Theorem 1 gives a coarser sufficient upper bound and retains the same counting-error scale. On the long complementary variable V>=sqrt(P), beta/2-2 log_N Z1>=23/480, so the squared norm is O_eta(V/log N), uniformly after unit projection.

The prime-short ratio norm squared costs HU log U. The long coefficient Fourier norm squared is O_eta(qV/log N). Their product and the exact complete Kloosterman norm yield only O_eta(q) per modulus, hence a neutral O_eta(N) total before further restoration. The prime weight consumes the coefficient's logarithmic saving.

At the lowest short-c boundary,
\[
c(n)=\mu(n)\log(n/Z_0)/D,\qquad Z_0<n\le2Z_0
\]
for sufficiently large N. A positive ratio-count estimate O(HU log H) also consumes the apparent gain there. Its actual signed ray energy remains unestimated. The middle short-c moment range is not silently covered by dropping an O(Z1^2) error.

Projected arbitrary-log additive cancellation passes to c by the exact logarithmic average of b_t. This does not establish reciprocal covariance.

Exact checks pass: 10,800 formal-log modified Vaughan identities; 60 vanishing cases; 60 boundary identities; 308 prime coefficient cases; 20 direct-versus-lcm moment expansions; 84 rational exponent checks.

The next bounded task is the actual signed short-boundary ratio-ray formula with all physical h selectors, including the distinction between power-length and polylogarithmic ray blocks. A general physically restored covariance saving remains the central open requirement.

U1, M2, H4, I30 and M1 retain their unclosed cores. Binary Goldbach remains OPEN. Route441 retains the detailed wider frontier; Routes443–444 remain predecessor component results.
