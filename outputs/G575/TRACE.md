# G575 TRACE — blind audit of G562 equality weighted h×p rigidity / centered incidence

Date: 2026-08-31
Durable child: `goldbach-g575-260831`
Logical session: `s_59ea2edd8d2dcea99b675e13`

## 0. Blindness / protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G575.md` first. The exact persisted durable id was verified by `lws child-prompt` and bound to this fresh Goal-mode logical session.

Before the blind provisional freeze, **no** `outputs/G562/RESULT.md`, `outputs/G562/TRACE.md`, or synthesis derived from G562 was read. Allowed inputs read in the blind phase:

- `synthesis/PARENT_ROUTE_242_hostile_certified_U1_macroscopic_J_prime_transition_component.md`;
- `outputs/G550/RESULT.md`;
- `outputs/G464/RESULT.md` and its short TRACE;
- task/manifests only for role/boundary context.

Fixed adversarial even `N` is preserved throughout. No target averaging is introduced. No Lean/lake. No push.

## 1. Equality geometry

On a compact strict cell

\[
9/16<\beta<7/12,
\]

put

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q_0=N^{\beta-1/2}.
\]

At exact transition equality `Z=1`, Route242/G550 give

\[
R=H^2=N^{2\beta-1},\qquad G=Q_0/R=N^{3/2-2\beta},\qquad RG=Q_0,
\]

and hence

\[
HRG=P.
\]

The legal material-frequency range allows a fixed polylog extension

\[
0<|h|\ll H L^{B_h},\qquad L=\log N,
\]

with fixed `B_h`.

Exact power margins used below are

\[
\frac{HG}{P}=N^{1-2\beta}\le N^{-1/8-o(1)},
\]

\[
\frac GH=N^{2-3\beta}\ge N^{1/4+o(1)},
\]

\[
\frac GR=N^{5/2-4\beta}\ge N^{1/6+o(1)},
\]

and even

\[
\frac G{HR}=N^{3-5\beta}\ge N^{1/12+o(1)}.
\]

Thus every fixed polylog material enlargement is absorbed uniformly on compact beta cells.

## 2. Blind lemma A: exact weighted h×p rigidity

Let `n~P` be prime and let `p_i~G` be primes. Suppose all reciprocal variables are units modulo `n` and

\[
h_1\overline{p_1}\equiv h_2\overline{p_2}\pmod n.
\]

Then

\[
n\mid h_1p_2-h_2p_1.
\]

But

\[
|h_1p_2-h_2p_1|\ll HG L^{B_h}=P\,N^{1-2\beta}L^{B_h}=o(P),
\]

so for sufficiently large `N` the congruence forces the integer equality

\[
h_1p_2=h_2p_1.
\]

Since `G/H` has a fixed positive power margin, each prime `p_i` is larger than every nonzero legal `|h_j|`. If `p_1\ne p_2`, primality forces `p_1|h_1`, impossible. Hence

\[
\boxed{p_1=p_2,\qquad h_1=h_2.}
\]

This is uniform through the legal polylog material range. Classification: **proved lemma**.

A finite prime-modulus diagnostic checked the injection on a toy family; it is evidence only, not the proof.

## 3. Character incidence opened before any positive simplification

On the G550 pre-triangle packet, for one prime `n~P` and unit support define a general inherited coefficient

\[
a_n(h,r,p)=c_h\,\mu(r)\,w_n(h,r,p),
\]

where `w_n` contains the certified smooth/one-count/numerator-gcd factors and the smooth reciprocity factor. No factorization of `w_n` is assumed.

For a Dirichlet character modulo the prime `n`, define the joint character polynomial

\[
T_n(\chi)
=\sum_{h,r,p}a_n(h,r,p)\,\chi(h)\overline{\chi(rp)}.
\]

Elementary multiplicative-character orthogonality gives the exact all-character incidence identity

\[
\frac1{n-1}\sum_{\chi\bmod n}|T_n(\chi)|^2
=\sum_{\substack{h_1,r_1,p_1\\h_2,r_2,p_2}}
a_{n,1}\overline{a_{n,2}}
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}.
\tag{3.1}
\]

Removing the principal character gives the exact principal-centered kernel

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=\sum_{1,2}a_{n,1}\overline{a_{n,2}}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}-\frac1{n-1}
\right).
\tag{3.2}
\]

Thus principal character centering does **not** by itself delete exact-equality pairs: a zero-shift pair still carries coefficient `1-1/(n-1)`.

No external theorem is used in (3.1)–(3.2).

## 4. Nonunit / prime-power cleanup

The task-facing incidence is on prime `n~P`.

- Since `h<<n`, `r<<n`, and `p<<n` by fixed powers, the reciprocal variables are automatically nonzero modulo `n` for sufficiently large `N`.
- The exceptional target-forced layer `n|N` contains at most one prime `n>N^{1/2}`. Its contribution to the pre-triangle packet is trivially fixed-power small after the physical `H^{-1}` normalization.
- If the Vaughan/Λ reassembly temporarily includes prime powers `n=\ell^j`, `j>=2`, there are only `O(P^{1/2}L)` such integers in the dyadic interval. Trivial restoration gives a fixed-power saving because `(1+\beta)/2<1`.

Hence the character incidence may be stated on prime unit `n` without silently losing a critical layer. Classification: **proved elementary cleanup**.

## 5. Bounded integer-shift decomposition

Every congruent pair in (3.1) has an integer shift

\[
h_1r_2p_2-h_2r_1p_1=k n.
\tag{5.1}
\]

Because

\[
HRG=P
\]

and only a fixed polylog extension occurs in `h`, one has

\[
\boxed{|k|\ll L^{B_h}.}
\tag{5.2}
\]

So the complete incidence has only polylogarithmically many physical shift layers. `k=0` is the exact equality layer; it must be classified before asking for any centered subdiagonal theorem.

## 6. Blind lemma B: exact zero-shift classification

Suppose

\[
h_1r_2p_2=h_2r_1p_1.
\tag{6.1}
\]

Because `p_i~G` are prime and `G/(HR)>=N^{1/12+o(1)}`, if `p_1\ne p_2` then `p_1` divides `h_1r_2`, whose absolute value is strictly smaller than `p_1` for large `N`, impossible. Therefore

\[
p_1=p_2=:p.
\]

Equation (6.1) becomes

\[
h_1r_2=h_2r_1.
\tag{6.2}
\]

Since `r_i>0` and `h_i\ne0`, the two `h_i` have the same sign. Write

\[
h_1=\sigma a d,\qquad h_2=\sigma b d,
\qquad \sigma\in\{\pm1\},\qquad (a,b)=1.
\]

Then (6.2) says `a r_2=b r_1`. Hence

\[
\boxed{r_1=a s,\qquad r_2=b s}
\tag{6.3}
\]

for an integer `s>0`. Conversely every legal tuple of this form is a zero-shift solution.

Equivalently, write each pair `(h,r)` by its reduced rational ratio. For a primitive pair `(d,s)=1`, every member of the same zero-shift ray is

\[
(h,r)=(\sigma a d,a s).
\]

Thus the zero-shift set is a **proportional Gram family**, not merely the literal diagonal `a=b=1`.

Classification: **proved lemma**.

## 7. Fate of the physical Möbius sign

The physical residuals are squarefree. A legal proportional solution therefore forces `a,b,s` squarefree with the corresponding coprimalities. Then

\[
\mu(r_1)\mu(r_2)
=\mu(as)\mu(bs)
=\mu(a)\mu(b)\mu(s)^2
=\boxed{\mu(a)\mu(b)}.
\tag{7.1}
\]

The Möbius sign of the **common** residual factor `s` disappears exactly in the second moment. It is illegal to claim cancellation from `mu(s)` after the positive Gram expansion. Only the scale factors `a,b` retain Möbius signs.

For one reduced rational ray `(d,s)` and fixed prime `p`, the whole zero-shift block can be written schematically as

\[
\left|
\sum_{a\in\mathcal A(d,s)}
\mu(a)c_{\sigma ad}\,\widetilde w_n(a;d,s,p)
\right|^2,
\tag{7.2}
\]

where the common factor `mu(s)` has squared away. No generic cancellation in the `a`-sum is certified by the allowed inputs.

A finite Möbius diagnostic checked (7.1) exactly for squarefree examples.

## 8. Size of the zero-shift proportional floor

A coefficient-blind count is enough to see why this block is structural. Parameterize by coprime comparable `a,b`. The legal `d`-range has size

\[
\ll H L^{B_h}/\max(a,b),
\]

and the legal `s`-range has size

\[
\ll R/\max(a,b).
\]

Since `r_1,r_2~R`, one has `a\asymp b`; dyadically summing `a,b` gives only a logarithm. Even without using prime density,

\[
\#\{k=0\text{ pairs for fixed }n\}
\ll HRG\,L^{O(1)}
=\boxed{P L^{O(1)}}.
\tag{8.1}
\]

Thus the proportional block is diagonal-sized at the natural triple-incidence scale. In the inherited equality normalization this is precisely the sort of deterministic floor which can saturate a coefficient-blind `Q_0P` critical energy after the physical frequency normalization. It therefore must be subtracted/handled explicitly before one asks for a genuinely subdiagonal theorem.

No cancellation claim is made in (8.1).

## 9. Two distinct centerings are required

There are two logically different deterministic pieces.

### 9.1 Character/principal centering

Equation (3.2) removes the principal character/uniform residue mean. This is the usual character centering.

### 9.2 Geometric zero-shift centering

Let `Z_n` denote the complete weighted `k=0` proportional Gram from (6.3), including the literal diagonal and every `a\ne b` proportional pair. Removing only the literal diagonal is insufficient.

A safe doubly-centered remainder is obtained by removing the principal mode and the **entire** proportional block. At pair level it is supported on

\[
0<|k|\ll L^{B_h}.
\]

This leaves no forced exact-ratio Gram floor. It does **not** prove cancellation: the remaining bounded nonzero shifts may still correlate strongly.

## 10. Blind successor theorem target

The allowed G550/G464 normalization says that a useful equality weighted-frequency theorem must beat the coefficient-blind critical energy by `L^{-2-2eta}` after all fixed source logs are charged.

Accordingly the scope-correct successor is:

### Doubly-centered bounded-shift incidence target

For every compact strict `9/16<beta<7/12` cell, fixed adversarial even `N`, exact equality `R=H^2`, `RG=Q_0`, every certified pre-triangle smooth/numerator-gcd/one-count packet, and some fixed `eta>0`, prove that the normalized nonprincipal incidence **after subtracting the complete `k=0` proportional Gram** satisfies

\[
\boxed{
\mathcal E_{\mathrm{cent},\,k\ne0}
\ll
Q_0P\,L^{-2-2\eta}.
}
\tag{10.1}
\]

Equivalent pair-facing form: prove the same normalized bound for the signed correlations from

\[
h_1r_2p_2-h_2r_1p_1=k n,
\qquad 0<|k|\ll L^{B_h},
\]

after the principal uniform term and the exact proportional `k=0` block are removed.

By the already-certified G550 equality ledger, (10.1) would supply the missing logarithmic subdiagonal gain. It averages over the internal prime variable `n`, not over the fixed Goldbach target `N`.

Status of (10.1): **OPEN theorem target**. The present audit proves only that it is the correct centered geometry and that no exact zero-shift obstruction remains after the full proportional block is removed.

## 11. Blind provisional classification

**PROVISIONAL VERDICT: REPAIR.**

- `h×p` rigidity modulo prime `n~P`: **PASS / proved**.
- full triple zero-shift being only literal diagonal: **false**; the exact proportional family (6.3) survives.
- common residual Möbius `mu(s)` providing cancellation in that family: **false** after the Gram expansion; it squares away.
- principal-character centering alone removing the zero-shift floor: **false**.
- correct successor: principal center **plus complete proportional `k=0` Gram subtraction**, then the open subdiagonal bounded-shift target (10.1).

The final PASS/REPAIR/FAIL against G562 itself will be fixed only after this blind provisional is frozen and G562 is opened for comparison.

Goldbach remains OPEN.

## 12. Post-PROVISIONAL unblinding and hostile comparison

Blind `PROVISIONAL.md` was frozen read-only before any G562 RESULT/TRACE or derived synthesis was read.

Frozen provisional SHA-256:

`afcb7c8a1c359648908426dfc3cdda014743654cc5e4ede44c9066de9cd226e0`.

Only after that freeze did G575 read:

- `outputs/G562/RESULT.md`, frozen SHA-256 `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- `outputs/G562/TRACE.md`, SHA-256 `ab1ad49ed2b31b71ad890e0799adc378c291742757bea22735252a8d96c3eedb`;
- derived parent map `PARENT_ROUTE_246_wave22_direct_attack_map.md`, SHA-256 `ea43c694a2ad827b64ecf9e072eb228870f9394e07b60bae9c93247ccb0526ba`.

The blind provisional was intentionally conservative: it assigned REPAIR in case G562 had promoted the fixed `(h,p)` diagonal lemma to a diagonal-only statement for the full `(h,r,p)` incidence. After unblinding, that feared error is **not present**.

G562 independently states all of the following correctly:

1. exact equality geometry `R=H^2`, `RG=Q0`, `HRG=P`;
2. weighted `h x p` rigidity modulo prime `n~P` with fixed-power margin, including a fixed polylog material enlargement;
3. the full character incidence `h_2 r_1 p_1 = h_1 r_2 p_2 (mod n)`;
4. the exact zero-shift reduction `p_1=p_2`, then `r_1=a s`, `r_2=b s` after `h_1=d a`, `h_2=d b`, `(a,b)=1`;
5. the sign identity `mu(r_1)mu(r_2)=mu(a)mu(b)mu(s)^2`, explicitly warning that the common cofactor sign is squared out;
6. the need to center **past the proportional zero shift**, not merely past the principal character or literal diagonal;
7. the successor target `E_h^cent << Q0 P L^(-2-2 eta)` after fixed logs, with no target averaging.

Thus the mathematical content requested by G575 is independently reproduced.

### Scope guardrail 1 — bounded shift

G562 writes `k=O(1)` on fixed dyadic supports. This is correct for the actual G550 packet displayed as `0<|h| << H`: since `HRG=P`, the two products are `O(P)`. G562's separate rigidity lemma also allows any fixed polylog enlargement.

If a future localizer enlarges the **actual support** to `|h| << H L^B` rather than merely requiring smooth control on that larger range, then the correct statement is `|k| << L^B`; this is still only a fixed polylog family and must simply be charged to the fixed logarithmic normalization. This is a guardrail, not a flaw in G562's stated fixed-support result.

### Scope guardrail 2 — schematic character factorization

G562 displays a factorized character polynomial schematically. The hostile-safe exact statement is the joint-weight polynomial used in this TRACE,

`T_n(chi)=sum_{h,r,p} a_n(h,r,p) chi(h) conjugate(chi(rp))`,

which permits the inherited `Gamma_{n,h}(r,p)` coupling. Orthogonality gives the same incidence without assuming factor independence. G562 labels its factorized display schematic and does not use independent factorization to claim a saving, so this is also a scope clarification rather than a repair.

## 13. Final hostile classification

**PASS.**

The blind REPAIR contingency is discharged by the actual G562 text: G562 already includes the proportional zero-shift family and correctly squares out the common `mu(s)` sign. Its centered successor theorem is scope-correct.

Certified by G575:

- weighted `h x p` rigidity: **proved lemma / PASS**;
- bounded-shift full incidence: **proved algebraic reformulation / PASS**;
- zero-shift proportional classification: **proved lemma / PASS**;
- common residual Möbius sign squared out: **proved identity / PASS**;
- principal-only or literal-diagonal-only centering: **insufficient**, correctly avoided by G562;
- doubly/geometrically centered nonzero-shift energy target `Q0 P L^(-2-2eta)`: **OPEN but correctly formulated / PASS as theorem interface**;
- whole equality U1 closure: **not proved**;
- Goldbach: **OPEN**.

## 14. Source hash ledger

Blind inputs:

- `tasks/G575.md`: `ac14497a4473802f172fc95f8e77eaf243e0f7944d11f078cdeb942de01f69d0`;
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route242: `c2063d5eed69fd6595eead5ac313016dd6c14d42186bf8ca9682569e00f220dd`;
- G550 RESULT: `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G464 RESULT: `e7686c0080fb87e4320e8a694daf777c740ed6daee7a6202b441277ed3ddfc6b`.

Post-freeze comparison:

- G562 RESULT: `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G562 TRACE: `ab1ad49ed2b31b71ad890e0799adc378c291742757bea22735252a8d96c3eedb`;
- Route246: `ea43c694a2ad827b64ecf9e072eb228870f9394e07b60bae9c93247ccb0526ba`.

No external theorem is used positively in the new G575 proof: the rigidity, incidence, zero-shift classification, and Möbius identity are elementary algebra/orthogonality. The primary-source requirement is therefore not triggered by a new imported positive theorem.

## 15. Diagnostic checker

`outputs/G575/checker.py` independently verifies exact endpoint exponents, a toy `h/p` injection, exhaustive toy zero-shift proportional classification under the size hypothesis, and the common-`s` Möbius identity. The first run reached the final print but failed because the Windows GBK console could not encode the `ö` in `Möbius`; changing only that print string to ASCII `Mobius` made the checker PASS. This was an environment-encoding issue, not a mathematical failure.

## 16. Freeze / completion audit

Blind `PROVISIONAL.md` remained read-only and hash-stable after unblinding:

`afcb7c8a1c359648908426dfc3cdda014743654cc5e4ede44c9066de9cd226e0`.

Final `RESULT.md` was frozen read-only with SHA-256:

`9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`.

Required sidecar `RESULT.sha256` was written as the same digest plus `RESULT.md`.

Pre-freeze structure/checker PASS; secret scan under `outputs/G575/*` returned zero findings. No edit to the frozen RESULT/PROVISIONAL files is permitted after these hashes.
