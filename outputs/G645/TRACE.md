# G645 TRACE — full proportional U1 zero-shift projector audit

Date: 2026-08-31

Durable child: `goldbach-g645-260831`

Logical session: `s_0a641584671bad76e005415d`

## 0. Protocol and scope

Read first:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G645.md`.

Resolved the actual durable registry entry as `goldbach-g645-260831` and bound it to the fresh logical session above.

Task constraints obeyed throughout:

- fixed adversarial even `N`;
- no target averaging;
- physical Möbius/kappa signs and one-count structure retained;
- no sign reused after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G645`.

G645 is not a blind task.

## 1. Project inputs read

Required synthesis:

1. `synthesis/PARENT_ROUTE_253_hostile_certified_U1_equality_centered_incidence_interface.md`
2. `synthesis/PARENT_ROUTE_291_hostile_certified_U1_equality_density_ratio_hierarchy.md`
3. `synthesis/PARENT_ROUTE_292_candidate_U1_equality_Beq6_numerical_thresholds.md`

Supporting exact project derivations inspected:

- `outputs/G575/RESULT.md` — exact character incidence and zero-shift proportional family;
- `outputs/G617/RESULT.md` — exact ratio graph and prescribed-window `D`-face hierarchy;
- `outputs/G626/RESULT.md` — strict-blind hostile replay of the density/ratio hierarchy;
- `outputs/G627/RESULT.md` — numerical restoration ledger and explicit statement that the full projector is still open;
- `outputs/G605/RESULT.md` — physical-compensation guardrail at positive second moment;
- `outputs/G590/RESULT.md` — signed/nonzero-shift structural comparison.

Hashes recorded in RESULT.md.

No positive new external theorem was needed. The new claims are elementary algebra/linear algebra on top of hostile-certified project geometry, so there is no external primary-source theorem to import.

## 2. Starting exact character packet

G575 gives, for prime `n~P`, the joint physical coefficient

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p)
\]

and character packet

\[
T_n(\chi)=\sum_{h,r,p}\alpha_n(h,r,p)\chi(h)\overline{\chi(rp)}.
\]

The weight `w_n` is kept joint. It may contain:

- prescribed residual windows;
- one-count conventions;
- smooth localizers;
- numerator/gcd masks;
- root-number phases;
- fixed target `N` dependence.

No factorization of `w_n` is used in G645.

The exact character incidence is

\[
\frac1{n-1}\sum_{\chi\bmod n}|T_n(\chi)|^2
=
\sum_{1,2}\alpha_{n,1}\overline{\alpha_{n,2}}
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}.
\]

Every congruent pair has

\[
h_1r_2p_2-h_2r_1p_1=kn.
\]

On the maintained compact equality packet, `k=O(1)`.

## 3. Key regrouping: exact rational slope

Define

\[
\rho(h,r,p)=h/(rp)\in\mathbb Q^\times.
\]

For each exact rational slope define

\[
A_n(\rho)=\sum_{h/(rp)=\rho}\alpha_n(h,r,p).
\]

Because `n` is prime and all reciprocal variables are units modulo `n`,

\[
T_n(\chi)=\sum_\rho A_n(\rho)\chi(\rho).
\]

This regrouping preserves every actual physical coefficient exactly.

The integer zero shift satisfies

\[
k=0
\iff h_1r_2p_2=h_2r_1p_1
\iff \rho_1=\rho_2\text{ in }\mathbb Q.
\]

Therefore the complete `k=0` Gram is

\[
\mathfrak G_n=\sum_\rho |A_n(\rho)|^2.
\]

This immediately removes the apparent need to enumerate the proportional family by a dyadic collection of `(a,b)`: the entire family is one exact diagonal in rational-slope space.

## 4. Reduced-ratio expansion

To match Route253 coordinates, expand one rational-slope diagonal pair.

Hostile-certified size separation first gives

\[
p_1=p_2=p.
\]

Then

\[
h_1r_2=h_2r_1.
\]

The signs of `h_1,h_2` agree. Let

\[
d=(|h_1|,|h_2|),
\quad
h_1=\sigma ad,
\quad
h_2=\sigma bd,
\quad(a,b)=1.
\]

Then coprimality forces

\[
r_1=as,
\qquad r_2=bs.
\]

The coordinates are unique. Therefore

\[
\mathfrak G_n
=
\sum_{p,\sigma}
\sum_{(a,b)=1}
\sum_{d,s}^{legal}
 c_{\sigma ad}\overline{c_{\sigma bd}}
 \mu(as)\mu(bs)
 w_n(\sigma ad,as,p)
 \overline{w_n(\sigma bd,bs,p)}.
\]

All prescribed-window constraints remain imposed on the actual `as,bs` variables. This is the requested ratio-indexed exact identity.

On squarefree support,

\[
\mu(as)\mu(bs)=\mu(a)\mu(b),
\]

with `mu(s)^2` gone. For prescribed exactly-`J` residual primes, `mu(r)=(-1)^J` is constant, so the Gram does not contain a residual Möbius cancellation source.

## 5. Exact principal-centered dispersion subtraction

Principal removal gives

\[
\mathfrak E_n^\circ
=
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2.
\]

In slope coordinates,

\[
\mathfrak E_n^\circ
=
\sum_{\rho,\rho'}A_n(\rho)\overline{A_n(\rho')}
\left(1_{\rho\equiv\rho'\ (n)}-\frac1{n-1}\right).
\]

Splitting `rho=rho'` yields exactly

\[
\mathfrak E_n^\circ
=
\left(1-\frac1{n-1}\right)\mathfrak G_n
+\mathfrak D_n,
\]

where

\[
\mathfrak D_n
=
\sum_{\rho\ne\rho'}A_n(\rho)\overline{A_n(\rho')}
\left(1_{\rho\equiv\rho'\ (n)}-\frac1{n-1}\right).
\]

Important conclusion:

- `G_n` is extracted with coefficient exactly one up to the explicit principal factor;
- no ratio dyad count is introduced;
- algebraic projector/compensation fixed-log cost is `0`.

But `D_n` is indefinite.

A simple two-ratio example with no congruence and aligned amplitudes gives a negative cross term `-2/(n-1)`. Hence `D_n` is not a positive norm.

## 6. Why an actual positive pre-Cauchy projector is impossible

Let the ratio amplitudes form a vector `A` indexed by the finite physical ratio set `Theta_n`.

Any positive pre-Cauchy operation produces a quadratic form

\[
Q(A)=\langle K A,A\rangle
\]

with `K` positive semidefinite.

Exact coefficientwise removal of all proportional zero-shift faces requires

\[
K_{\rho\rho}=0
\]

for every physical ratio `rho`.

For a PSD matrix,

\[
|K_{\rho\rho'}|^2\le K_{\rho\rho}K_{\rho'\rho'}.
\]

Thus every off-diagonal is also zero, and `K=0`.

This rules out:

- an orthogonal character-space projector;
- a weighted positive ratio projector;
- a positive graph/Laplacian-type replacement whose diagonal has literally been removed;
- any other linear operation followed by an honest Hilbert norm that is claimed to retain off-diagonal covariance while killing all ratio diagonals.

### Physical-coordinate version

Let `C` aggregate physical coefficients by exact slope:

\[
(C\alpha)_\rho=A_n(\rho).
\]

For any physical linear operator `P`, the zero-shift Gram after projection is

\[
\|CP\alpha\|_2^2.
\]

If this is required to vanish for every packet, `CP=0`. But the transformed character packet equals

\[
T_{P\alpha}(\chi)=\sum_\rho(CP\alpha)_\rho\chi(\rho)=0.
\]

So exact removal of the whole Gram by a physical linear projector annihilates the whole packet, not only zero shift.

## 7. No finite log-norm workaround

Suppose a PSD kernel has every diagonal at most `eps`. Then

\[
|K_{ij}|\le eps
\]

for every pair by PSD Cauchy.

Hence suppressing zero shift by `L^{-c}` also suppresses any retained off-diagonal coefficient by at least `L^{-c}`. Multiplying the operator by `L^c` to restore off-diagonal scale restores the diagonal scale.

Therefore this is not a situation where the correct answer is “the projector costs one extra `log N`.” There is no finite positive projector exponent that implements the desired exact selective deletion.

The exact algebraic subtraction has zero log loss but loses positivity entirely.

## 8. Why quadratic subtraction after Cauchy is insufficient

The Cauchy stage needs a nonnegative energy. Since

\[
\mathfrak E_n^\circ
=
(1-1/(n-1))\mathfrak G_n+\mathfrak D_n,
\]

one cannot replace `E_n^circ` by `D_n` under a square root.

Using absolute values gives

\[
\mathfrak E_n^\circ
\le
(1-1/(n-1))\mathfrak G_n+|\mathfrak D_n|,
\]

which simply restores the Gram.

A packet with a single ratio fiber has `D_n=0` but positive `E_n^circ`, showing the failure exactly.

Therefore a useful compensation must be present in the original linear/dispersion identity before the positive norm, or a genuinely indefinite dispersion theorem must be proved.

## 9. Threshold arithmetic

Route292 is explicitly only a candidate numerical normalization. G645 preserves that status.

Let `B_eq` be the energy-level restoration exponent.

### Hypothetical exact full centering

Raw nonzero `J`-window energy:

\[
Q_0P L^{-2J-2+o(1)}.
\]

If a legal projector had additional energy cost `b`, the final linear exponent would be

\[
(B_{eq}+b-2J-2)/2.
\]

For `o(N/L)` one needs

\[
J>(B_{eq}+b)/2.
\]

Candidate `B_eq=6`, hypothetical `b=0`, gives `J=4`. G645 shows no nonzero positive exact projector realizes finite `b`.

### Literal diagonal only compensated

Generic one-window proportional face:

\[
Q_0P L^{-J-2+o(1)}.
\]

With candidate `B_eq=6`, `J=6` is the `N/L` boundary and `J=7` is strict. This remains conditional on a separate legal literal-diagonal compensation.

### No zero-shift compensation

Literal diagonal `D=emptyset` has raw scale

\[
Q_0P L^{-J-1+o(1)}.
\]

With candidate `B_eq=6`, the linear scale is

\[
N L^{(5-J)/2+o(1)}.
\]

Hence `J=7` is boundary and `J=8` is strict.

This gives the positive-architecture fallback threshold `J_min=8`, conditional on the candidate numerical budget and the prescribed-window model.

## 10. Finite diagnostic

Before writing the final result, an in-memory Python diagnostic checked:

- 14,400 instances of `k=0` iff exact rational slopes agree;
- 144 reduced-ratio reconstructions on matching-giant-prime/same-sign equal-slope pairs;
- equality of the rational-fiber Gram and direct pair expansion;
- candidate `B_eq=6` threshold boundaries `4/7/8` in the three centering scenarios.

The persisted checker is `outputs/G645/checker.py`.

These finite checks are diagnostic only.

## 11. Main conclusion

G645 supplies the exact object Route292 was missing at the algebraic level:

\[
\mathfrak G_n=\sum_\rho|A_n(\rho)|^2,
\]

or equivalently its unique reduced-ratio expansion. It can be subtracted exactly with zero fixed-log coefficient in an **indefinite** dispersion identity.

What does not exist is the stronger object needed by the current positive energy architecture: a nontrivial positive pre-Cauchy projector that kills the complete ratio diagonal but retains nonzero-shift covariance.

Therefore:

- zero-log algebraic extraction: **PASS**;
- zero-log positive physical projector: **NO-GO**;
- any finite-log positive exact projector: **NO-GO**;
- Route292 `J=4` actionable closure: **not obtained**;
- positive no-compensation fallback under candidate `B_eq=6`: **J=8**;
- U1 equality: **OPEN**;
- Goldbach: **OPEN**.

## Finalization

- RESULT SHA-256: `4801a3a8012214ab959b5f4b016ceaac49e4a4db9dd71fe2dd814e4017047395`
- RESULT frozen read-only and hash re-verified.
- RESULT.sha256 written under outputs/G645.
- Final task-owned scope contains RESULT.md, TRACE.md, checker.py, RESULT.sha256 only.
- Durable completion reference: `sha256:4801a3a8012214ab959b5f4b016ceaac49e4a4db9dd71fe2dd814e4017047395`
