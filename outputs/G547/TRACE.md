# G547 TRACE — hostile source/ledger audit of the M2 proper-projector tail

Date: 2026-08-31
Owned write scope: `outputs/G547/` only.
No Lean/lake. No push. Per task packet, no Git, Python, or Python LWS CLI after task read.

## T00 — task/protocol and infrastructure state

Read `tasks/G547.md` and `00_RESEARCH_PROTOCOL.md`.

A new native Local Shell logical Goal session was created:

` s_7f355d0ad461aa67c9db0746 `

Before the task packet had been successfully read, one attempted Python-LWS bind of
`goldbach-g547-260831` returned `unknown child dispatch`. The task packet then revealed an explicit Wave21 repair rule: do not invoke Git, Python, or Python LWS CLI; if registry completion is unavailable, record it as deferred rather than blocking the mathematics. No further prohibited command was used.

## T01 — target sources

Read directly:

- G536 RESULT/TRACE;
- G535 and G517 RESULT;
- Parent Routes225, 231, 234;
- G418, G446, G448, G478, G491;
- Routes194, 206, 218;
- Vaughan's extracted primary large-sieve notes, Theorem 4.

G535/G517 certify the exact proper-projector coordinate. Route231/234 correctly label G536 as a one-child candidate awaiting hostile audit.

## T02 — first fatal-looking source issue: all-character large sieve

G536 writes, after grouping `v=mu`,

\[
\sum_{d\asymp D}\sum_{\chi\bmod d}|H_\chi|^2
\ll(D^2+H)H,
\]

\[
\sum_{d\asymp D}\sum_{\chi\bmod d}|V_\chi|^2
\ll(D^2+MU)\frac UM,
\]

and cites the standard multiplicative large sieve.

Vaughan Theorem 4 is explicitly a **primitive-character** theorem with weight `q/phi(q)`. It does not state either all-character formula above. This is the same interface error already found hostilely in G446 for G418: a principal-character subfamily can violate the naive all-character `Q^2` moment by a fixed power.

Therefore G536 is not a literal PASS.

## T03 — exact conductor repair of the all-character step

Keep one primitive-numerator reduced-modulus block first. Let the theorem modulus be `r0`, and let a character modulo `r0` be induced from primitive `psi mod c`, with

\[
r_0=cs,
\qquad(c,s)=1.
\]

Squarefreeness and the exact Gauss identity give

\[
\tau_{r_0}(\chi;A)
=\mu(s)\psi(s)\overline{\psi(A)}\tau_c(\psi),
\qquad(A,r_0)=1.
\]

The outer `mu(r0)` cancels the induced lift sign:

\[
\mu(r_0)\tau_{r_0}(\chi;A)
=\mu(c)\psi(s)\overline{\psi(A)}\tau_c(\psi).
\]

For a fixed dyadic conductor-lift block, the factor `1/phi(s)` is retained and Vaughan Theorem 4 is applied only to primitive `psi mod c`. Summing the lift block costs at most fixed logarithmic factors because

\[
\sum_{s\asymp S}\phi(s)^{-1}\ll (\log N)^{O(1)}.
\]

If the h-polynomial has length `H0`, the grouped-v polynomial length is

\[
X=MU,
\]

and its coefficient energy is `E`, the repaired conductor block is

\[
\boxed{
F(c;H_0,X,E)
\ll
c^{-1/2}
\big((c^2+H_0)H_0\big)^{1/2}
\big((c^2+X)E\big)^{1/2}
(\log N)^C.
}
\tag{T03.1}
\]

This includes the principal conductor `c=1`; there the exact Gauss factor is constant-sized, not `sqrt(r0)`, exactly as required by G446.

Thus imprimitive/principal characters require exact conductor bookkeeping, but they do not force a worse M-exponent.

## T04 — grouped coefficient energy is stronger than G536 stated

For the dangerous small/intermediate M range,

\[
M\le H(\log N)^K,
\qquad P=N^{\beta/2},
\qquad H=N^{\beta-1/2}.
\]

Because `beta<1`,

\[
M\ll P N^{-c_\beta}
\]

with a fixed-power margin. Hence every prime divisor arising from the `m` factor is much smaller than the two P-sized primes in

\[
u=p_1p_2.
\]

For a fixed product `v=mu`, the two P-sized prime factors are therefore recoverable uniquely, up to the bounded ordered swap when the prime boxes overlap; then m is forced. The representation multiplicity is **O(1)** on each fixed prime-box/tensor cell, not merely a generic `N^{o(1)}` divisor bound.

Therefore, for the legal normalized localizer class,

\[
\boxed{
\sum_v|c_M(v)|^2
\ll
\frac UM(\log N)^C.
}
\tag{T04.1}
\]

Indeed Cauchy over the O(1) representations gives

\[
\sum_v|c_M(v)|^2
\ll
\left(\sum_{m\asymp M}\phi(m)^{-2}\right)
\sum_{u=p_1p_2}|c(u)|^2,
\]

and

\[
\sum_{m\asymp M}\phi(m)^{-2}\ll M^{-1},
\qquad
\sum_u|c(u)|^2\ll U(\log N)^C.
\]

Squarefree restrictions, `(m,u)` restrictions, and modulus coprimalities only restrict the positive energy. This repair is important: an unspecified `N^{o(1)}` would not by itself be beatable by an arbitrarily large fixed power of `log N`; the exact semiprime geometry upgrades the relevant multiplicity loss to a fixed logarithmic cost.

## T05 — primitive-numerator block algebra

Put

\[
D=Q/M,
\qquad U=QH,
\qquad X=MU,
\qquad E\ll U M^{-1}L^C,
\quad L=\log N.
\]

For `M<=HL^K`,

\[
\frac X{D^2}
=rac{M^3H}{Q}
\le \frac{H^4}{Q}L^{3K}
=N^{4\beta-5/2+o(1)},
\]

whose worst endpoint exponent is `-1/6`. Also `H/D^2` is smaller. Thus at the full reduced modulus scale the D^2 terms dominate with fixed power room.

If one were on the primitive-conductor face `c=D`, (T03.1) gives

\[
D^{-1/2}(D^2H)^{1/2}
\left(D^2\frac UM\right)^{1/2}
=D^{3/2}\sqrt{\frac{HU}{M}}.
\]

Using `D=Q/M` and `U=QH`,

\[
\boxed{
D^{3/2}\sqrt{HU/M}
=\frac{Q^2H}{M^2}.
}
\tag{T05.1}
\]

The arithmetic conversion in G536 is exactly correct.

## T06 — lower primitive conductors do not worsen T05.1

For any primitive conductor `c<=D`, compare (T03.1) with

\[
B_0:=D^{3/2}\sqrt{HE}.
\]

The squared ratio is

\[
\frac{F(c)^2}{B_0^2}
\ll
\frac{1}{D^3}
\left(
 c^3+cX+cH+\frac{HX}{c}
\right).
\tag{T06.1}
\]

The first three terms are maximal near the full conductor and are controlled by the already-fixed-power-small ratios `X/D^2` and `H/D^2`. The last is maximal at `c=1` and equals

\[
\frac{HX}{D^3}
=\left(\frac{M^2H}{Q}\right)^2.
\]

For `M<=HL^K`,

\[
\frac{M^2H}{Q}
\le \frac{H^3}{Q}L^{2K},
\]

whose hostile-top N-exponent is `-1/4`. Hence the principal and every other low-conductor face are fixed-power below the repaired `B0` ceiling after the conductor/lift dyadic sums are restored.

Therefore exact conductor decomposition repairs the source error while preserving

\[
\boxed{
\mathfrak C_{prim}(M)
\ll Q^2H M^{-2}L^C.
}
\tag{T06.2}
\]

## T07 — nonprimitive numerator repair

G536 stated its Fourier step on `(Nh,d)=1`, but its global wording said “entire literal proper-projector tail”. To audit that scope, partition exactly by

\[
g=(Nh,d),
\qquad d=g r.
\]

Because d is squarefree, write

\[
a=(g,N),
\qquad t=g/a,
\qquad(a,t)=1.
\]

Then `t|h`; write `h=t h_0`. The phase descends exactly:

\[
 e_d(Nh\bar v)
=e_r\!\left((N/a)h_0\bar v\right),
\qquad
\left((N/a)h_0,r\right)=1.
\tag{T07.1}
\]

So the reduced h-length is

\[
H_0\asymp H/t,
\]

and the reduced physical modulus is at most

\[
R_0\asymp D/g.
\]

Apply the exact conductor repair T03 inside this gcd layer. For primitive conductor `c<=D/g`, the squared ratio to `B0^2=D^3HE` is bounded by

\[
\boxed{
\frac1{tD^3}
\left(
 c^3+cX+\frac Ht c+\frac{HX}{t c}
\right).
}
\tag{T07.2}
\]

Using `c<=D/g=D/(at)` gives four corresponding envelopes:

\[
\frac1{a^3t^4},
\qquad
\frac{X}{a t^2D^2},
\qquad
\frac{H}{a t^3D^2},
\qquad
\frac{HX}{t^2D^3}.
\tag{T07.3}
\]

After square roots, the first is absolutely summable over all squarefree `a,t`:

\[
\sum_{a\mid\mathrm{rad}(N)}a^{-3/2}
\sum_{t\ge1}t^{-2}
\ll1.
\]

The other three carry the fixed-power-small factors

\[
(X/D^2)^{1/2},
\quad(H/D^2)^{1/2},
\quad(HX/D^3)^{1/2}=M^2H/Q.
\]

Their residual divisor/harmonic sums are at worst `N^{o(1)}` and are therefore absorbed by those fixed positive power margins. Exact gcd support and legal tensor localizers introduce only fixed logarithmic dyadic costs in the leading term.

Consequently the numerator-gcd family does **not** invalidate the tail theorem:

\[
\boxed{
\mathfrak C(M)
\ll Q^2H M^{-2}L^C
}
\tag{T07.4}
\]

for the complete proper-projector material-frequency block in the range `M<=HL^K`, after exact conductor and numerator descent. This is a repaired proof, not G536's written all-character proof.

Nonunit v faces cause no extra main term: the original reciprocal phase already has `(v,d)=1`. After descent, ordinary Dirichlet characters extended by zero enforce `(v,r)=1`; the remaining `(v,g)=1` restriction is kept inside the fixed-g coefficient and only lowers its L2 energy.

## T08 — large-M handoff and arbitrary-log tail

Absolute values, without characters, give one dyadic block

\[
\boxed{
\mathfrak C(M)
\ll \frac QM H U L^C
=\frac{Q^2H^2}{M}L^C.
}
\tag{T08.1}
\]

Hence `M>=HL^K` is arbitrary-log negligible for K large enough relative to the requested accuracy and the fixed localizer loss.

For

\[
L^B<M\le HL^K,
\]

T07.4 gives a geometric dyadic `M^{-2}` tail. Choosing

\[
2B>A+C+O(1)
\]

makes it `O_A(Q^2HL^{-A})`.

Thus the G536 global tail conclusion survives the repairs:

\[
\boxed{
 m>(\log N)^{B(A)}
\quad\Longrightarrow\quad
O_A(Q^2H(\log N)^{-A})
}
\tag{T08.2}
\]

before Route125 normalization. After multiplying by the exact `H^{-1}` Poisson prefactor this is

\[
O_A(N(\log N)^{-A}).
\]

## T09 — fixed m remains genuinely critical

For fixed `m=m_0>1`, the repaired block theorem supplies only the constant factor `m_0^{-2}`. None of the exact restrictions creates a density tending to zero:

- `1/phi(m_0)` is constant;
- `q=dm_0` squarefree and `(d,m_0)=1` is a positive-density restriction in the modulus family;
- P-sized prime factors are eventually automatically coprime to fixed `m_0`;
- fixed numerator coprimality restrictions remove only fixed residue proportions on admissible target/frequency subfamilies.

The hostile exact example `m=3`, `q=3p`, `N=2^k` has leading projector/lift coefficient of magnitude tending `1/2`; G535/G517 also show the associated induced-character rank density tends `1/2`.

Therefore fixed m is not accidentally deleted by coefficient density, semiprime density, or principal-character normalization. A new phase-sensitive fixed-cofactor M2 theorem is still required.

## T10 — verdict

G536 is **REPAIR**.

PASS after explicit repair:

- exact proper-projector coefficient and `v=mu` grouping;
- inverse-totient square mass;
- grouped coefficient energy, sharpened to fixed-log loss using O(1) semiprime multiplicity;
- exact M^-2 algebra;
- D^2 dominance on the full-modulus face;
- full conductor decomposition, principal face and imprimitive characters after repair;
- nonprimitive numerator/gcd layers after repair;
- Route125 H^-1 restoration;
- large-M absolute handoff;
- arbitrary-log deletion of the whole literal proper quotient tail `m>L^B`;
- fixed small m remains critical.

FAIL as written:

- applying Vaughan's primitive large sieve as an all-character theorem after a uniform square-root Gauss bound.

The exact M exponent is unchanged:

\[
\boxed{M^{-2}.}
\]

The repaired tail is unchanged:

\[
\boxed{m>(\log N)^{B(A)}}
\]

is arbitrary-log negligible in the complete nonprimitive proper-projector material-frequency target.

This deletes no primitive M2 `m=1` face. Goldbach remains OPEN.

## Completion note

Per G547 task packet, Python/Git/Python-LWS CLI remain disabled during repair. The durable child dispatch was absent when the one pre-task-read bind attempt was made, so registry completion is deferred. RESULT will be frozen/read-only and hashed with PowerShell; native Local Shell logical session/Goal completion is still recorded separately.

## T11 — freeze/hash/scope and deferred registry completion

`RESULT.md` was frozen read-only after finalization.
SHA-256: `864d35dd79065709d3a0389358b21fae251f497873930ab4ac8c2a3521120f10`.
The digest was persisted in `RESULT.sha256` and recomputed successfully after freezing.
Native file-tree scope inspection shows exactly four child-owned files under `outputs/G547/`: `RESULT.md`, `RESULT.sha256`, `SOURCE_AUDIT.md`, and `TRACE.md`. Secret scan returned no findings.

Per the G547 task packet, Git, Python, and Python LWS CLI were not used after the packet was read. The one bind attempt made before the packet was successfully decoded returned `unknown child dispatch: goldbach-g547-260831`. Because the repair protocol explicitly forbids further Python LWS CLI, durable child registry completion is **deferred** rather than synthesized through a prohibited path. The native Local Shell logical Goal session is completed separately; the mathematical artifact is frozen and hash-addressed.
