# G728 TRACE — H4 half-integral-weight / quadratic-form spectral attack

Date: 2026-09-01
Durable child: `goldbach-g728-260831`
Logical session: `s_81ed5b1c49bb13120a8a86a7`
Goal plan: `37e59a4e55f64ffc80cec16ba96d4827`

## T00 — protocol and task

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G728.md`, SHA-256 `fa4dcdcdbcb26f8ed12433cc727ea42d8a7380020d1d2f34cc3899238caadfb7`.

Task objective: treat the Route362 exact square-discriminant root as an arithmetic family of quadratic forms and attack it through theta series, half-integral Kuznetsov/Salié sums, Shimura/Waldspurger and related spectral counts, while preserving the physical two-Liouville sign and fixed adversarial target `N`.

Hard constraints observed:

- fixed adversarial even `N` throughout;
- no target averaging used as a proof step;
- physical Möbius/kappa/root-number signs not reused after positivity;
- primary source required for every positive external theorem;
- only writes under `outputs/G728`;
- no Lean/lake and no push;
- RESULT must be frozen/read-only, hashed and used for durable completion;
- Goldbach remains OPEN absent a complete audited proof.

## T01 — durable bind

The natural date guess `goldbach-g728-260901` was not registered in LWS. The existing dispatch is

`goldbach-g728-260831`.

Bound it to the fresh logical session with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g728-260831 --session-id s_81ed5b1c49bb13120a8a86a7
```

which returned

`goldbach-g728-260831 session=s_81ed5b1c49bb13120a8a86a7`.

No ambiguous browser spawn was created by this child.

## T02 — project algebra reconstructed independently

Read:

- `synthesis/PARENT_ROUTE_362_candidate_H4_quadratic_discriminant.md`, SHA-256 `c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342`;
- `synthesis/PARENT_ROUTE_345_hostile_certified_H4_primitive_two_Liouville_reduction.md`, SHA-256 `49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef`;
- `outputs/G708/RESULT.md`, SHA-256 `d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994`.

Reconstructed the primitive H4 anatomy:

\[
g=(E,E'),\ h=(n,n'),\ (g,h)=1,\ r=ghs,
\]

\[
E=gX,\ E'=gX',\ n=hY,\ n'=hY',
\]

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2.
\]

With

\[
M=XY',
\]

one has

\[
M+c_2s=X'Y
\]

and the exact hard sign

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=
\lambda(M)\lambda(M+c_2s).
\]

Put `P=akgh`. Then independently recovered

\[
kgX^2+(Ps-c_2)X+ahM=0,
\]

\[
\Delta=(c_2-Ps)^2-4PM=(kgX-ahY')^2=z^2.
\]

Also recovered

\[
(C_--z)(C_-+z)=4PM,
\qquad C_-=c_2-Ps.
\]

This already shows the binary form is split `U^2-V^2`.

## T03 — initial spectral question

The central audit question was sharpened to:

> Does the exact condition `Delta=z^2` create a genuinely oscillatory half-integral cusp packet, or does it lie primarily in the unary-theta / split exceptional spectrum?

If the latter, half-integral Kuznetsov can at most estimate a theta-orthogonal remainder after a main term is separated; it cannot by itself bound the original physical root selector.

## T04 — current primary Andersen--Duke source

Downloaded under task scope:

`outputs/G728/sources/andersen_duke_1801.08174v2.pdf`

SHA-256:

`2321aa055861622532bb223d10aa49baebf85a940a3643a5071b67ca909d9923`.

This is the current corrected arXiv v2. The paper itself notes that the published version used a regularization that was erroneously claimed equivalent to the current one. G728 uses the corrected v2 only.

Direct checks:

### Theorem 1.3

For half-integral plus-space Kloosterman sums, write

\[
m=v^2d',\qquad n=w^2d
\]

with fundamental discriminants `d,d'`. The strong uniform modulus-average theorem assumes

\[
\boxed{d,d'\text{ not both equal to }1.}
\]

Thus it excludes the case in which both Fourier indices are squares.

### Why the both-square case is excluded

In the proof of the Maass contribution, the primary source states:

- the lowest eigenvalue is `lambda_0=3/16`;
- it corresponds to `u_0=y^(1/4) theta(z)` or its conjugate;
- its Fourier coefficients are supported on squares;
- because the theorem's `m,n` are not both squares, this `j=0` term does not appear;
- only then does the proof continue with `j>=1` and the Shimura/Baruch--Mao lift.

This source statement is the decisive G728 structural observation.

### Quadratic Weyl sums

Andersen--Duke define a quadratic-root Weyl sum

\[
T_m(d',d;c)
=
\sum_{b\bmod c\atop b^2\equiv D\,(c)}(\text{genus weight})e(2mb/c),
\]

and relate it by Kohnen's identity to plus-space Kloosterman sums.

Their Theorem 2.2 assumes explicitly

\[
\boxed{D\text{ positive and nonsquare}.}
\]

So the source's real-quadratic/root cancellation theorem is geometrically disjoint from Route362's exact-square discriminant.

## T05 — Louvel primary Salié/root source

Downloaded:

- `outputs/G728/sources/louvel_1107.5282.pdf`, SHA-256 `d377ef6816f21a42722d41c7b26089a8ccc0e2c51b5ea00b46b21fccde3f4b72`;
- arXiv source archive and extracted `outputs/G728/sources/louvel_src/SalieSums.tex`, SHA-256 `ef93ce1d375e7f7ea3765f2717b8c30a0a1e4d44d8e15327c06a57c023f7b2ce`.

Direct primary formula:

\[
S(m,\ell;c)
=
\sum_{x\bmod c\atop x^2\equiv m\,(c)}e(2x\ell/c).
\]

Louvel gives exactly

\[
S(m,\ell;c)
=
\sum_{d\mid(\ell,c)}
\sqrt{d/c}\,\bar\epsilon_{c/d}
K_2(m,\ell^2/d^2;c).
\]

This produces the key square-square lemma for Route362:

- physical `m=Delta=z^2` is square;
- every second Salié index `ell^2/d^2` is square.

Thus every Fourier mode of the naked root congruence lies in the both-square half-integral channel.

### Louvel first moment

Corollary 1.2 gives

\[
\sum_{c\le X}S(m,\ell;c)
=C(m,\ell)X+O_{m,\ell,\epsilon}(X^{3/4+\epsilon}).
\]

The main coefficient is zero for nonsquare `m` and positive explicit for square `m`; for `ell=1` it is `8/pi^2`.

The paper explains that the exceptional eigenvalue `3/16` is central to the phenomenon and gives an explicit orthogonal basis of the weight-`1/2` modular-form space by theta functions.

This is a direct arithmetic demonstration that square roots can have a linear spectral main term rather than a cancellation-only modulus average.

## T06 — exact unary-theta interpretation

The elementary theta series

\[
\theta(\tau)=\sum_{z\in Z}e(z^2\tau)
\]

has Fourier coefficient equal to the number of integer roots of `z^2=m`.

Therefore the naked equality-square selector is already a unary-theta coefficient. The legal root weight makes it a weighted square-supported distribution but does not create a certified orthogonality to theta.

For an exact integer square `m=t^2`, the congruence roots `x=±t mod c` exist for every modulus `c`. This explains the coherent spectral main term without any automorphic formalism: the global roots survive every auxiliary modulus.

## T07 — current Qihang Sun source

Downloaded current PDF:

`outputs/G728/sources/sun_2309.05233.pdf`

SHA-256:

`787e458a2172d4c830cd34e936ae219bcf0e1b1f91692cb434d9a5b41f3dcf66`.

The PDF is dated 15 April 2025.

Direct Theorem 1.3 check: the same-sign half-integral Kloosterman modulus average equals an explicit sum over exceptional spectral parameters `r_j in i(0,1/4]` plus a uniform error.

The paper's Linnik--Selberg reformulation subtracts the `r_j=i/4` / eigenvalue `3/16` term explicitly.

Interpretation for G728:

- modern uniform theory can strongly control the remainder after exceptional spectrum is removed;
- it does not prove that the exceptional theta coefficient of a signed physical packet is small;
- Route362 has no certified physical identity compensating that removed term.

## T08 — Baruch--Mao / Waldspurger source

Downloaded:

`outputs/G728/sources/baruch_mao_math0301115.pdf`

SHA-256:

`a2ad21f8696c44c33f87a251f24e68c2fe203117ede67641bf1fe19430f77fe0`.

The primary paper gives a cuspidal Shimura/Waldspurger formula relating half-integral Fourier coefficients to quadratic-twist central `L`-values.

Andersen--Duke apply precisely this package to the `j>=1` half-integral Maass spectrum after the bottom theta term has disappeared. Their square-multiple relation has schematic form

\[
w\rho_j(dw^2)
=
\rho_j(d)\sum_{\ell|w}\ell^{-1}\mu(\ell)\chi_d(\ell)a_j(w/\ell),
\]

and Baruch--Mao packages `rho_j(d)` via `L(1/2,v_j x chi_d)`.

For Route362 this says:

- Waldspurger can be relevant to the cusp complement;
- the unary theta vector is separate from that cuspidal package;
- the external physical coefficient `lambda(M)lambda(M+c2s)` does not become a fixed automorphic Fourier coefficient.

No cancellation is claimed from Waldspurger after a positive norm erases the Liouville sign.

## T09 — split quadratic-form audit

Route362's equation

\[
(c_2-Ps)^2-z^2=4PM
\]

is `U^2-V^2=4PM`. The form has discriminant `4` and factors over `Q`.

Thus the “quadratic-form family” is the split boundary case, not a nonsplit real quadratic field/class-group family. Factoring gives the already-known primitive divisor pair.

This exactly explains why Andersen--Duke's positive-nonsquare-discriminant Weyl-sum theorem is not a literal attachment.

## T10 — post-independent comparison with frozen G715

Only after the theta/Salié source conclusion was obtained, read frozen

`outputs/G715/RESULT.md`, SHA-256 `4d88f10bf5e6268e0f63c38baa7d038935fbc772b26ad41493af535121ee1f9f`.

Verified:

- file is read-only;
- `RESULT.sha256` matches the current bytes.

G715 had independently hostile-certified the Route362 algebra (with converse/root-lattice scope repairs), identified the split form, and found no literal half-integral/Kuznetsov attachment. It also noted Louvel's exceptional square main term.

G728 adds the sharper exact statement:

\[
\boxed{\text{Louvel root Fourier transform of Route362 lies in square-square indices term by term}.}
\]

Together with Andersen--Duke's proof, this identifies the bottom unary-theta mode as the precise spectral obstruction, not merely a generic “exceptional term.”

## T11 — sign/positivity audit

The hard sign is

\[
\lambda(M)\lambda(M+c_2s).
\]

It is independent of the root Fourier index for fixed physical `(M,s)` and is not made oscillatory by introducing a root modulus.

If one applies spectral Cauchy/large sieve to the cusp complement, no later Liouville cancellation is claimed from the squared coefficient.

The theta term is more serious: it sits outside the cusp complement. The naked square selector has nonzero theta projection by definition. No inherited root-number/kappa/localizer identity proves that the full physical coefficient is orthogonal to the complete unary-theta exceptional space.

Therefore the safe order is:

1. exact signed spectral identity;
2. isolate the full exceptional theta space;
3. prove/compensate its physical coefficient before positivity;
4. only then use cusp/continuous Kuznetsov estimates.

Step 3 is currently open.

## T12 — sharp successor theorem

Define the physical H4 square-root packet

\[
\mathcal H_{d,e}
=
\sum_{\Omega_{quad}(d,e)}
\lambda(M)\lambda(M+c_2s)
\sum_{z^2=\Delta\atop z\ legal}W_{phys}.
\]

A genuine spectral successor must derive an exact decomposition

\[
\mathcal H_{d,e}
=
\mathcal M_{theta,d,e}
+
\mathcal C_{d,e}
+
\mathcal E_{d,e}
\]

and prove a fixed negative logarithm for **all three pieces**, with the physical sign unsquared until legally estimated.

Existing half-integral Kuznetsov technology may help the cusp/continuous part after a theorem-facing modulus transform is built. No source supplies a small bound for the physical theta term. Simply projecting it away changes the target quantity because the exact square selector is itself theta support.

## T13 — independent checker

Created `outputs/G728/CHECKER.py` and ran it.

It checks:

- unary-theta square support for 10,000 indices;
- coherent exact roots `±t mod c` in 2,976 states;
- square-square second indices in 473 divisor/frequency states;
- Route362 quadratic/discriminant/split identities in 9,504 generated physical endpoint states.

Output:

```text
CHECK=PASS
theta_support_checks=10000
coherent_exact_square_root_checks=2976
square_square_index_checks=473
route362_quadratic_checks=9504
spectral conclusion checked algebraically: exact-square root modes are square-square; analytic theta-main-term claim is source-dependent, not finite-verified
```

Finite checks are diagnostic only.

## T14 — pre-freeze classification

- Route362 algebra: `proved/rechecked`, independently hostile-certified by frozen G715 with two scope repairs.
- Exact-square selector = unary-theta support: `proved_lemma`.
- Root Fourier/Salié square-square anatomy: `proved_lemma + primary exact Louvel identity`.
- Bottom `3/16` theta mode and Andersen--Duke both-square exclusion: `literature / source interface`.
- Louvel linear main term for square root sums: `literature`.
- Sun exceptional-term subtraction: `literature / current uniform interface`.
- Shimura/Waldspurger control of cusp complement: `literature`, no theta deletion.
- Physical theta main term small: `OPEN`.
- Theta-centered signed relative trace: `OPEN successor`.
- H4: OPEN.
- Goldbach: OPEN.

No target average, no Lean/lake, no push.

## T15 — freeze, integrity and durable completion

Pre-freeze gates:

- `CHECKER.py`: PASS;
- task-authored trailing-whitespace findings: `0`;
- `git diff --check -- outputs/G728`: clean;
- task-scoped secret scan: zero findings;
- all writes are under `outputs/G728`;
- downloaded primary-source bytes were left unmodified;
- no Lean/lake and no push.

`RESULT.md` was set read-only and hashed from the frozen bytes.

Frozen SHA-256:

`fbe31969e3acf5f119b13d040cf19304efe314225312d748a7309736854a7eec`.

The digest is stored in `outputs/G728/RESULT.sha256`. `RESULT.md` was not modified after freeze.

`child-spawn-status goldbach-g728-260831 --json` returned an empty list, so no spawn reconciliation was required.

Official durable completion succeeded with:

- child task `goldbach-g728-260831`;
- `durable_task_status=completed`;
- generation `0`;
- protocol revision `1`;
- legacy task state `COMPLETED`;
- completion ref `file:outputs/G728/RESULT.md#sha256=fbe31969e3acf5f119b13d040cf19304efe314225312d748a7309736854a7eec`.

H4 remains OPEN. Goldbach remains OPEN.
