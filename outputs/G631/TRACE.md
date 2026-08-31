# G631 TRACE — direct M1 final large-separation cross-unit low-gcd covariance attack

Date: 2026-08-31
Durable child: `goldbach-g631-260831`
Logical session: `s_93278fd7eb456e7e7b7b65d8`

## 0. Scope and verdict discipline

Task: attack only the final determinant-top M1 survivor after the hostile-certified Route248/254/277 reductions, independently checking any G615 cleanup actually used. Fixed adversarial even target `N` is maintained throughout. No target average is introduced. The physical signs `mu(q_1)mu(q_2)` and the true centered semiprime coefficient `beta_K^circ` are not replaced by arbitrary positive envelopes in any claimed cancellation step.

No whole-M1 fixed-power estimate is proved in G631. The output is a structural sharpening plus a source-audited no-current-theorem certificate. Binary Goldbach remains open.

Read before the attack:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G631.md`;
- hostile-certified `synthesis/PARENT_ROUTE_248_hostile_certified_M1_joint_conductor_determinant_top_face.md`;
- hostile-certified `synthesis/PARENT_ROUTE_254_hostile_certified_M1_factor_size_nonunit_overlap.md`;
- hostile-certified `synthesis/PARENT_ROUTE_277_hostile_certified_M1_high_shared_conductor_graph.md`;
- for independent reconstruction of G615 cleanup, hostile-certified Routes236/244 plus `outputs/G615/RESULT.md` and `TRACE.md` only after re-deriving the relevant affine facts.

The final live collar is
\[
R=QK^{-o(1)},\qquad S_i=q_i/d_i=K^{o(1)},\qquad e=K^{o(1)},\qquad Q=N^{1/2},
\]
with low shared conductor/modulus gcd, huge lcm, own and cross unit semiprime factors, and
\[
|j_1-j_2|=K^{1-o(1)}.
\]
The target mean-square saving remains
\[
\mathcal M_{\rm core}\ll A_0 R K^{2-\delta}N^{o(1)}
\]
for some fixed `delta>0`, where `A_0=Q/K` and inherited subpower `e,S_i` factors are harmless only when restored in their certified positive partitions.

## 1. Independent reconstruction of the final affine packet

After descending the determinant gcd `e`, write
\[
a=e a_0,\qquad r=e r_0,\qquad N=eN_0.
\]
On the primitive determinant-top face the exact affine grid is
\[
q_j=q_0+a_0j,
\qquad
B_j=B_0+c_0j,
\qquad
b_{j,k}=B_j+q_jk.
\]
The base coefficients satisfy
\[
a_0B_0-q_0c_0=N_0.
\]
Consequently, for `Delta=j_2-j_1`,
\[
\boxed{q_{j_2}b_{j_1,k}-q_{j_1}b_{j_2,k}=N_0\Delta.}
\tag{631.1}
\]
Opening the true semiprime factors gives
\[
\boxed{q_2p_1t_1-q_1p_2t_2=N_0\Delta.}
\tag{631.2}
\]
No target average enters either identity.

Route254 independently supplies on each compact strict M1 cell
\[
p_i,t_i\gg K^2N^{\eta}
\]
for a fixed positive `N`-power margin (with the precise two margins depending on which physical prime factor is named `p` or `t_1`). Hence the already-selected own/cross-unit final core has no short-box shared-prime diagonal. Route277 gives, on its formal low-gcd complement,
\[
g:=(q_1,q_2)\le K^{\gamma+o(1)}
\tag{631.3}
\]
for any fixed split exponent `0<gamma<1`, while the complementary high-gcd component is already deleted by the certified divisor graph.

The affine primitive condition `(a_0,q_j)=1` implies exactly
\[
\boxed{
(q_1,q_2)=(q_1,a_0\Delta)=(q_1,\Delta)
=(q_2,\Delta)=g.
}
\tag{631.4}
\]
This identity is essential below.

## 2. New exact lemma: the generic determinant fibre is a g-fold thickening of the physical common-k line

Fix `j_1,j_2`, hence `q_1,q_2,B_1,B_2`, and suppose integers `b_1,b_2` satisfy the same determinant relation as the physical pair:
\[
q_2b_1-q_1b_2=N_0\Delta.
\]
Subtract the `k=0` instance of (631.1):
\[
q_2(b_1-B_1)=q_1(b_2-B_2).
\]
Write
\[
q_1=gq_1',\qquad q_2=gq_2',\qquad (q_1',q_2')=1.
\]
Then there is a unique integer `u` such that
\[
\boxed{
b_1=B_1+q_1'u,
\qquad
b_2=B_2+q_2'u.
}
\tag{631.5}
\]
The original physical common-`k` pair is exactly the sublattice
\[
\boxed{u\equiv0\pmod g,\qquad u=gk.}
\tag{631.6}
\]
Thus compressing (631.1) to a generic determinant equation does not erase the physical step irrecoverably: it enlarges the physical line by exactly a `g`-fold lattice thickening. On the final Route277 survivor this thickening is at most `K^{gamma+o(1)}`.

Equivalently the physical selector has the exact additive decomposition
\[
\boxed{
1_{g\mid u}=\frac1g\sum_{s\bmod g}e_g(su).
}
\tag{631.7}
\]
A future determinant theorem that is uniform under this small additive twist can therefore retain the one-count condition explicitly. The normalized twist average itself costs no additional factor `g`; however a theorem that first extends the `u` interval from the physical `K` points to all `gK` determinant points may still pay the natural density/thickening factor. Thus a generic theorem with a `K^{-delta_0}` gain remains useful if it either respects the progression `u=0 mod g` directly, or if its saving dominates the possible `K^{gamma+o(1)}` thickening.

This is a proved elementary lemma, not a cancellation theorem.

## 3. Determinant-relative additive large sieve: exact spacing is still at the Q^{-2} wall

The own-unit condition `(q_j,b_{j,k})=1` is equivalent to `(q_j,B_j)=1`, so the affine frequencies `B_j/q_j` are reduced fractions. From (631.1) at `k=0`,
\[
\frac{B_1}{q_1}-\frac{B_2}{q_2}
=
\frac{N_0\Delta}{q_1q_2}.
\tag{631.8}
\]
On the maintained unit root `(N_0,q_1q_2)=1`. Put `Delta=g delta`. From (631.4), `(delta,q_1/g)=(delta,q_2/g)=1`. Hence the exact reduced denominator `D_{12}` of (631.8) is
\[
\boxed{
D_{12}=\frac{q_1q_2}{g\,(\delta,g)}.
}
\tag{631.9}
\]
In particular
\[
\frac{q_1q_2}{g^2}\le D_{12}\le\frac{q_1q_2}{g}=[q_1,q_2].
\tag{631.10}
\]
Since `q_i~Q`, low gcd and huge lcm mean the reduced denominator is itself huge, typically `Q^2K^{-o(1)}`. The only universal separation supplied by reduced rationality is therefore of Farey size
\[
\left\|\frac{B_1}{q_1}-\frac{B_2}{q_2}\right\|
\ge \frac1{D_{12}}
\ge \frac{g}{q_1q_2}
\asymp \frac g{Q^2},
\tag{631.11}
\]
which can be merely `Q^{-2+o(1)}` because the final survivor includes `g=1`.

Thus the huge-lcm geometry does not improve a standard additive-frequency large sieve; it makes the available denominator large. A spacing-only dual large sieve must still tolerate an inverse-spacing constant as large as `Q^2K^{o(1)}`, enormously above the desired `K`-scale covariance (`K<=N^{1/12+o(1)}` while `Q=N^{1/2}`). Large separation `|Delta|=K^{1-o(1)}` does not fix this: it changes the numerator in (631.8), but (631.9) shows that after the exact gcd cancellation the denominator remains at the product-modulus scale.

This is a quantitative no-go for a *generic spacing-only* determinant-relative large sieve, not a no-go for a new arithmetic trace theorem using the numerator structure.

## 4. Factorization-preserving theorem tests

### 4.1 Bettin--Chandee determinant theorem

Primary source read directly from the cached TeX source:
Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, cached as `literature/bettin_chandee_1502.00769_source`.

Their determinant corollary is structurally close to
\[
m_1n_2-m_2n_1=\Delta,
\]
but it provides two arbitrary arithmetic coefficient slots and smooth weights in the other two slots. The G631 opened determinant (631.2) simultaneously carries

- `mu(q_1)`;
- `mu(q_2)`;
- the true prime-product arithmetic restriction in `p_1t_1`;
- the true prime-product arithmetic restriction in `p_2t_2`.

If the arbitrary slots are assigned to `q_1,q_2`, the semiprime entries would have to be smooth; if assigned to the semiprime entries, the Möbius variables would have to be smooth. Large separation, low gcd and cross-unit conditions do not legalize either substitution. Taking absolute values to make a slot smooth erases exactly a sign/centered structure the task requires us to preserve. Therefore this is a source-checked no-match.

The new selector (631.7) shows that the physical common-`k` condition is not the principal obstacle to a future Bettin--Chandee-style theorem; the missing arithmetic slots are.

### 4.2 Assing--Blomer--Li

Primary TeX `literature/assing_blomer_li_2005.13915.tex` was read directly. The printed main shifted-convolution theorem has divisor/automorphic structure and does not provide a literal specialization with two Möbius coefficients plus two centered semiprime factorizations on (631.2). Recombining `p_it_i` into a generic coefficient returns to the already critical compressed coordinate. No positive use is made.

### 4.3 Blomer--Pascadi 2026 bilinear Kloosterman theorem

Primary cached source `literature/blomer_pascadi_2607.24311_source` was decoded in memory and read directly. Their general theorem gives a strong fixed-modulus bilinear estimate
\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\]
with arbitrary coefficients in two slots and, in balanced ranges, a genuine fixed power over classical bounds. This is a strong precedent but not a literal G631 theorem: the final M1 packet has two varying almost-coprime moduli/conductors, a shared physical affine `k`, and four arithmetic coefficient structures after opening the semiprimes. No certified transformation was found that converts (631.2) to their fixed-`c` kernel without first compressing or positively squaring away one of the required structures.

### 4.4 Kerr--Shparlinski--Wu--Xi incomplete reciprocal bilinear theorem

A direct primary text copy of the paper on bilinear forms with Kloosterman sums was read. Their Theorem 2.4 controls incomplete reciprocal/Kloosterman bilinear forms with arbitrary weights for a **fixed modulus**.

There is a tempting but illegal shortcut. At fixed `j`, the semiprime condition is schematically
\[
pt\equiv B_j\pmod{q_j},\qquad PT\asymp q_jK.
\]
If the `t`-weight were a smooth interval, Poisson/completion could leave a dual length about `q_j/T=P/K`. But the physical `t`-weight is a prime weight inside `beta_K`; its discrete Fourier transform is not rapidly decaying and in general occupies all `q_j` frequencies. Replacing it by a smooth interval would erase one of the two prime factors whose structure G631 is required to preserve. Hence the advertised short dual length is not source-legal here. This shortcut is explicitly **refuted**.

### 4.5 Sparse-modulus large sieve

Stephan Baier, *The large sieve with sparse sets of moduli*, was read from `literature/baier_sparse_large_sieve_0508417.tar` (the file is gzip-compressed TeX). Theorems 1--2 control additive large-sieve sums over sparse sets of moduli under distribution hypotheses. They concern Fourier values, typically with all reduced numerators for each selected modulus, and their gain is governed by additive fraction spacing/distribution.

Equation (631.9) shows why this does not solve G631 merely from the low-gcd/huge-lcm condition: the natural one-frequency affine fractions can still have only `Q^{-2+o(1)}` guaranteed spacing. More importantly, applying a generic additive large sieve requires turning the centered semiprime/Möbius covariance into an arbitrary Fourier coefficient vector, which is precisely the collapse forbidden by the task unless one first proves that it preserves the needed gain. No positive use is made.

## 5. Root-number covariance test and an important correction

Route248/G585 already warns that near-full primitive characters are constant along the `k`-progression because `d_i|q_i` and
\[
b_{j_i,k}\equiv B_{j_i}\pmod{d_i},
\]
and the same near-full conductor is too large to recur at two distinct `j` points. Large separation strengthens the no-repeat geometry but does not create a common character variable.

During G631 an apparent further simplification was tested and rejected. The original top reciprocal kernel before the second Poisson step is not `e_q(N\bar u)` but
\[
\boxed{\mu(q)e_q(Nh\bar u),\qquad u=pt_1t_2,}
\tag{631.12}
\]
as printed in the directly checked G514 ancestry. After Poisson, the determinant-top congruence gives `N\bar u=ell mod q`, so the phase becomes `e_q(h ell)`. The physical scales are `h~H` and `ell~Q/H`, hence `h ell/q` is unit scale, not `o(1)`. Therefore a claimed “almost constant top reciprocal phase” would be false. It is not used anywhere in G631.

No current primary theorem was found that proves a genuinely cross-modulus covariance of the different root numbers jointly with `mu(q_i)` and both centered semiprime coefficients before the exact conductor reassembly. This route remains open.

## 6. What the new determinant-fibre lemma buys

The exact parametrization (631.5)--(631.7) gives a cleaner future theorem interface than a generic four-variable determinant bound.

For a fixed large-separation pair `(j_1,j_2)`, write `g=(q_1,q_2)` and `q_i=gq_i'`. The physical covariance is a progression-restricted determinant-fibre correlation of the form
\[
\sum_{u\asymp gK_R}
1_{g\mid u}\,
\beta_K^\circ(B_1+q_1'u)
\overline{\beta_K^\circ(B_2+q_2'u)}
\times (\text{inherited smooth/positive weights}),
\tag{631.13}
\]
with the exterior sign `mu(q_1)mu(q_2)` still present when the `j`-pairs are summed. The support of `beta_K^circ` must still be opened as the true two-prime coefficient when a theorem needs factorization.

Thus an adequate new theorem could take either of two equivalent-looking forms:

1. **progression-preserving determinant covariance:** directly estimate (631.13) uniformly for `g<=K^{gamma+o(1)}` and large `Delta`, keeping the two Möbius and two semiprime structures; or
2. **small-twist determinant theorem:** after (631.7), give the same fixed `K`-power bound uniformly in `s mod g` for the additive twist `e_g(su)`, with enough gain to absorb any natural `g`-fold thickening if the theorem sums the full determinant fibre.

A theorem that merely gives arbitrary coefficients in **two** determinant slots is still insufficient. A theorem with four arithmetic slots, or two Möbius slots plus two explicitly factorized prime-product slots, is the actual missing input.

## 7. Finite diagnostic

`outputs/G631/CHECKER.py` checks only exact finite algebra. It is not evidence for Goldbach or for an infinite cancellation estimate. Current output:

```text
affine_cases=12000
parameterization_checks=160962
reduced_denominator_checks=6226
common_k_selector=PASS
determinant_frequency_denominator=PASS
```

The checker verifies:

- (631.1) on exact affine grids;
- the complete parametrization (631.5);
- physical iff `g|u` in (631.6);
- the affine gcd identity (631.4);
- the reduced denominator formula (631.9) whenever `(N_0,q_1q_2)=1`.

## 8. Claim classification

| Claim | Status |
|---|---|
| final collar `R=QK^-o, S_i=e=K^o`, low gcd, large separation, cross-unit | inherited from hostile-certified Routes248/254/277 + independently checked G615 cleanup |
| generic determinant fibre parametrization (631.5) | **proved_lemma** |
| physical common-`k` selector `u=0 mod g` (631.6)--(631.7) | **proved_lemma** |
| `g=(q_1,q_2)=(q_i,Delta)` | **proved_lemma / inherited primitive affine geometry** |
| reduced denominator formula (631.9) | **proved_lemma** |
| spacing-only additive/sparse large sieve gives fixed `K` power on final core | **no-go for this mechanism** |
| prime-weight completion automatically gives dual length `q/T` | **refuted** |
| top reciprocal phase is almost constant | **refuted after restoring physical `h`** |
| Bettin--Chandee direct specialization | **primary-source no-match** |
| Assing--Blomer--Li direct specialization | **primary-source no-match** |
| Blomer--Pascadi 2026 direct fixed-modulus specialization | **primary-source no-match** |
| Kerr--Shparlinski--Wu--Xi direct short-dual specialization | **primary-source no-match** |
| cross-modulus primitive-root-number + semiprime covariance gain | **open** |
| four-arithmetic-slot / progression-preserving determinant theorem | **new theorem interface / open** |
| `M_core << A_0 R K^{2-delta}N^{o(1)}` | **open** |
| whole M1 deletion | **NO** |
| binary Goldbach | **OPEN** |

## 9. Parent-facing conclusion

The final M1 obstruction survives. G631 does, however, remove one ambiguity in the theorem design. Passing from the physical common-`k` affine grid to the determinant equation enlarges each fixed `(q_1,q_2)` fibre by exactly a low-gcd congruence coordinate; the physical line is `u=0 mod g`, and `g<=K^{gamma+o(1)}` on the formal survivor. Therefore a future determinant/spectral theorem need not mysteriously recover `k`: it can be asked to preserve one explicit small progression/twist.

What current theorems still lack is not merely the one-count geometry but the arithmetic slot capacity: two Möbius factors and two true centered semiprime factorizations must remain coupled. Standard spacing, same-character orthogonality, a fake short completion of the prime factor, or a two-arbitrary-slot determinant theorem does not yield the required fixed power.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]


## 10. Final pre-freeze validation ledger

Before freezing `RESULT.md`:

- scoped Git status was exactly `?? outputs/G631/`;
- `git diff --check -- outputs/G631` reported no whitespace errors;
- strict UTF-8 validation passed for `CHECKER.py`, `RESULT.md`, and `TRACE.md`, with zero U+FFFD replacement characters, trailing whitespace lines, or tab characters;
- the Local Shell MCP `secret_scan` scoped to `outputs/G631/**` returned zero findings;
- `CHECKER.py` reran successfully with the exact PASS ledger recorded in Section 7;
- all G631-created files are under `outputs/G631`; no Lean/lake command and no push command was invoked.

`RESULT.md` is frozen and hashed only after this ledger. Its post-freeze SHA-256 and durable completion reference are written by the completion step and are not used to alter any mathematical claim above.

## Final completion fence — 2026-08-31 continuation

The mathematical RESULT was not modified on continuation. `RESULT.md` was frozen read-only and hashed:

`sha256:aac1cb1abb4d58dbf5aab216aff26fb44ef7a6cb7b3ed8388b99c4abb47b807d`

The sidecar `RESULT.sha256` records this digest. Final checker/scope/UTF-8/secret validation and durable-child completion are performed below without modifying `RESULT.md`.

Durable completion succeeded:

- child task: `goldbach-g631-260831`
- `durable_task_status=completed`
- `legacy_task_state=COMPLETED`
- generation `0`, protocol revision `1`
- completion ref: `sha256:aac1cb1abb4d58dbf5aab216aff26fb44ef7a6cb7b3ed8388b99c4abb47b807d:outputs/G631/RESULT.md`

Post-freeze checker passed (`common_k_selector=PASS`, `determinant_frequency_denominator=PASS`), hash recheck matched, `RESULT.md` remained `ReadOnly, Archive`, scoped Git status remained only `?? outputs/G631/`, `git diff --check` was clean, all four child files decoded as strict UTF-8 with zero trailing whitespace/tabs, and the Local Shell secret scan returned zero findings. No Lean/lake command and no `git push` command was invoked.
