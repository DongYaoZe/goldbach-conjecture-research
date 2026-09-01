# G781 TRACE — aggregate Salié kernel with linked physical coefficient

Date: 2026-09-01 (+08:00)  
Logical session: `s_c49d226b424c8b45043d8f97`  
Write scope: `outputs/G781/` only

## 0. Task and protocol

Task packet: `tasks/G781.md`, SHA-256

`cdaa2f70cbfa3ff58c4f62c96d36c61422d4c77b94da08bab3865a8cfbc0cf73`.

Research protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Hard constraints retained:

- fixed adversarial even target `N` throughout;
- no target averaging promoted to a fixed-target H4 claim;
- preserve physical Möbius/Liouville/kappa/root-number and one-count information;
- no positive norm followed by reuse of a spent sign;
- no Lean/lake;
- no push;
- all writes confined to `outputs/G781`;
- Goldbach remains open absent a complete independently audited proof.

A durable Local Shell logical session was started and used for the task:

`s_c49d226b424c8b45043d8f97`.

A Goal plan tracked five stages: frozen-input read, primary-source audit, theorem mapping/analysis, writing, and final validation.

## 1. Frozen starting packet

Read frozen/hash-validated G727 RESULT, SHA-256

`4bf36a931dcb4b8b6f7579bfc1f749a8f815386bf70ae12c108ffe9cf2bcdf60`.

G727 gives the exact physical discriminant variables

\[
P=akgh,\qquad H=2P,\qquad C_-=c_2-Ps,
\]

\[
A(M)=4PM-C_-^2,
\]

and every physical tuple satisfies

\[
A(M)=-z^2,
\qquad
z=z_0+Ht.
\]

Its prime-coprime complete lattice kernel is

\[
\mathcal K_{q,\nu}(A;H,z_0)
=\frac1q\sum_{b(q)}^*e_q(bA)
\sum_{r(q)}e_q\left(b(z_0+Hr)^2+\nu r\right).
\tag{T1}
\]

G727 converts this, by quadratic Gauss completion, into a normalized Salié sum. It also proves that individual Salié square-root cancellation is normalization-neutral and identifies the zero mode as

\[
\mathcal K_{q,0}=\varepsilon_q^2(A/q)
\]

for good prime moduli.

The physical coefficient remains

\[
\lambda(M)\lambda(M+c_2s)W_{\rm phys},
\]

where `W_phys` includes the exact physical selectors/localizers and one-count/root data.

Also read frozen:

- G728 RESULT, SHA `fbe31969e3acf5f119b13d040cf19304efe314225312d748a7309736854a7eec`;
- G729 RESULT, SHA `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`;
- G780 RESULT, SHA `6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54`.

These were used only as frozen evidence. G728 identifies the unary-theta exceptional channel, G729 the fixed-target reflection autocorrelation, and G780 the generic orientation of the physical signed root.

## 2. New exact on-shell evaluation

The central observation was to evaluate (T1) **after imposing the exact physical relation** `A=-z^2`, rather than to keep treating the Salié sum as a generic trace function.

For prime `q` and `(q,H)=1`, interchange the `b` and `r` sums:

\[
\mathcal K_{q,\nu}(-z^2)
=
\frac1q\sum_{r(q)}e_q(\nu r)
\sum_{b(q)}^*
 e_q\left(b((z_0+Hr)^2-z^2)\right).
\]

For a prime modulus,

\[
\sum_{b(q)}^*e_q(bD)=-1+q\mathbf 1_{D\equiv0(q)}.
\]

Therefore

\[
\boxed{
\mathcal K_{q,\nu}(-z^2;H,z_0)
=
\sum_{r:(z_0+Hr)^2\equiv z^2(q)}e_q(\nu r)
-\mathbf 1_{q\mid\nu}.
}
\tag{T2}
\]

This is an exact identity, not an estimate.

If `q\nmid z`, the two roots are

\[
r_+=(z-z_0)\bar H,
\qquad
r_-=(-z-z_0)\bar H.
\]

Because a physical root is `z=z_0+Ht`,

\[
r_+=t\pmod q.
\]

Thus, for `q\nmid z\nu`,

\[
\mathcal K_{q,\nu}
=
 e_q(\nu t)
+
 e_q\left(\nu(-t-2z_0\bar H)\right).
\tag{T3}
\]

One Salié branch is literally the original physical root coordinate. The other is the opposite algebraic square-root branch.

At `nu=0`, if `q\nmid z`, there are two roots and the `-1` correction leaves

\[
\boxed{\mathcal K_{q,0}=1.}
\tag{T4}
\]

If `q|z` and `q\nmid H`, there is one repeated root and the same correction gives `0`.

This directly rederives G727's character formula on physical support:

\[
\varepsilon_q^2(-z^2/q)=1
\]

for `q\nmid z`.

**Classification:** new `proved_lemma`.

## 3. Squarefree composite zero-mode extension

For odd squarefree `q`, the zero mode can be written as

\[
\mathcal K_{q,0}(-z^2)
=
\frac1q\sum_{r(q)}c_q((z_0+Hr)^2-z^2).
\tag{T5}
\]

When `(q,Hz)=1`, CRT splits `r mod q` prime-by-prime and the Ramanujan sum is multiplicative. The normalized sum therefore factors into the product of the corresponding prime zero modes. Each prime factor contributes `1` by (T4), so

\[
\boxed{\mathcal K_{q,0}(-z^2)=1}
\tag{T6}
\]

for every odd squarefree `q` coprime to `Hz`.

Thus the square-class coherence is not a prime-only accident.

**Classification:** new `proved_lemma`.

## 4. Quadratic large-sieve primary-source audit

Fetched the primary paper directly from the Oxford Research Archive into the task-owned source directory:

`outputs/G781/sources/heath_brown_realchar_1995.pdf`

SHA-256

`33f15853cad9933955197e1f4ad5a25e204a4c4377a87d36e7e3835d2cd93e68`.

Primary source:

D. R. Heath-Brown, *A Mean Value Estimate For Real Character Sums*, Acta Arith. 72 (1995), 235--275.

Theorem 1 gives the quadratic large sieve with both modulus and argument restricted to positive odd squarefree values:

\[
\sum_{m\le M}^*
\left|\sum_{n\le N}^*a_n(n/m)\right|^2
\ll_\varepsilon
(MN)^\varepsilon(M+N)
\sum_{n\le N}^*|a_n|^2.
\]

The paper's introduction explicitly discusses the obstruction from square support. Corollary 2 removes the squarefree restriction on the arguments at the price of a square-pair energy term involving all pairs with square product.

Mapping to H4:

\[
A_j=-z_j^2.
\]

For any real primitive character whose conductor is coprime to every `z_j`,

\[
\chi(A_j)=\chi(-1)\chi(z_j^2)=\chi(-1)
\]

for every `j`. Therefore

\[
\sum_j a_j\chi(A_j)=\chi(-1)\sum_j a_j.
\]

The character columns coincide on the physical square class. In the nonsquarefree energy, every pair of square-supported arguments contributes to the square-pair term. Hence the optimal quadratic large-sieve orthogonality is exactly the wrong interface for the physical `A=-z^2` locus.

This provides an exact theorem-facing no-go: the quadratic character cannot supply a new saving unless the physical coefficients themselves already cancel.

**Classification:** primary literature + exact application obstruction.

## 5. Current 2026 modular-root/Salié sources

### 5.1 Baier 2601.15448v4

A task-owned primary PDF was already present from the earlier part of this child and was read directly:

`outputs/G781/sources/baier_2601.15448v4.pdf`

SHA-256

`340f0ccf9953f413eef741ff5eb2c7ffbc2ce55cc2e7d21a3adb4e088a2f7312`.

Title: Stephan Baier, *On certain bilinear sums with modular square roots and applications*, arXiv:2601.15448v4 (3 Jul 2026).

The paper proves unconditional estimates for bilinear exponential sums over modular square roots and additive energies, motivated by the large sieve for square moduli.

It is a genuine near-match, but the H4 coefficient/root support is not a literal theorem input: G781 has an affine square radicand, an oriented exact root selector, and linked physical Fourier/one-count data after completion.

### 5.2 Baier 2605.01635v3

Primary PDF:

`outputs/G781/sources/baier_2605.01635v3.pdf`

SHA-256

`58023fda80a440f1b3c8d332b452e5bf401bc4a583ef89fe1eba7248e606bdfd`.

Title: Stephan Baier, *Partial progress towards the large sieve for square moduli*, arXiv:2605.01635v3 (20 Jul 2026).

Theorem 6(i) handles bilinear modular-root sums for odd squarefree moduli with arbitrary separable weights. Corollary 7(i), in the unshifted case, has

\[
\Sigma_0
\ll
(L^{1/2}M^{1/2}r^{1/4}+M)
\|\alpha\|_2\|\beta\|_\infty r^\varepsilon.
\]

The explicit `+M` term is a useful warning: current strong modular-root technology itself retains a coherent nonoscillatory contribution. G781 does not assert that Baier's `+M` is algebraically identical term-by-term to (T4), but the theorem does not provide the missing cancellation of the square/root-count mode.

The physical H4 coefficient also fails the separable/root-symmetric interface: the one-count chooses an oriented root, and the exact localizer/Fourier coefficient becomes joint in the physical variables.

### 5.3 Shparlinski--Xiao

Read the primary PDF cached by frozen G727:

`outputs/G727/sources/shparlinski_xiao_2601.10113.pdf`

SHA-256

`6bab12aac2a001debd50ff638c526bc46cd778e06dcd4b64edd0279d56475c3e`.

Theorem 2.5 gives a prime-modulus shifted Type-II bound for

\[
\sum_{m,n}\alpha_m\beta_n
\sum_{x^2\equiv amn+b(q)}e_q(\lambda x)
\]

with separable weights and `gcd(a lambda,q)=1`.

The certified C4 anatomy makes the H4 radicand an affine shifted product, so the kernel geometry is close. The theorem still cannot take the physical coefficient: the second Liouville sign and selectors are joint in the product variables, and the hard zero-frequency channel is outside the nonzero-frequency hypothesis.

### 5.4 Blomer--Pascadi

Read the primary PDF cached by G727:

`outputs/G727/sources/blomer_pascadi_2607.24311.pdf`

SHA-256

`d2e5b377f427390e55b8b24917bc9712c220f037bfec295ccae882d1a6c76f5a`.

Theorem 1.1 treats ordinary Kloosterman sums `S(am,n;c)` for arbitrary moduli and separable sequences, with a power saving in the critical range. The printed theorem is not a shifted-Salié/root theorem. The fact that quadratic characters are central to its proof does not license replacing its kernel by (T1).

Moreover the new exact on-shell lemma means that any Salié analogue still needs an explicit square-class/theta main before a coefficient-blind norm estimate can hold on H4 support.

## 6. Current-web freshness audit

Because the task asks for current Salié/Blomer--Pascadi-style technology, a fresh web search was run on 2026-09-01 for 2026 bilinear Salié, quadratic-character and all-modulus results.

The search reconfirmed:

- Shparlinski--Xiao arXiv:2601.10113;
- Baier arXiv:2601.15448v4 and 2605.01635v3;
- Blomer--Pascadi arXiv:2607.24311v1.

A corrected Kloosterman-fraction preprint surfaced in the search and was not used positively. No later primary theorem was found with the exact all-modulus shifted-Salié + oriented linked-H4 coefficient interface.

## 7. Relation to the theta obstruction

Frozen G728 proves that the equality-square discriminant lies in the exceptional unary-theta channel. Frozen G780 proves that generically only one signed algebraic root is a legal physical root.

The new formula (T2) gives the local finite-field explanation:

- at `nu=0`, the square class contributes the constant kernel `1`;
- at nonzero `nu`, the Salié sum is the Fourier sum of the algebraic roots;
- one phase is exactly the physical root coordinate `t`;
- the other phase is the opposite algebraic root, which G780 says is generically not another physical state.

Thus there is no hidden root-pair antisymmetry to average. The coherent square-class/root branch is the local manifestation of the unary-theta main term.

The physical theta coefficient still contains

\[
\lambda(M)\lambda(M+c_2s)W_{\rm phys}.
\]

So theta subtraction is only useful if the removed term is separately estimated or physically compensated.

## 8. Relation to reflection autocorrelation

Frozen G729 rewrites the physical sign as

\[
B_\omega(t)B_\omega(t+s)
\]

for a fixed-target Liouville reflection sequence on the moving root lattice.

G781 does not produce a new estimate for this reflection autocorrelation. Instead it shows that generic Salié/quadratic-character orthogonality does not bypass it: on the physical square locus the root kernel reconstructs the same `t` coordinate, and the zero mode is the identity.

Therefore any aggregate fixed-log theorem for the complete G781 transform must genuinely use cancellation in the physical linked coefficient, equivalent in current coordinates to a theta-weighted/reflection-autocorrelation estimate.

## 9. Diagnostic checker

Created task-owned `outputs/G781/checker.py`.

It verifies directly:

1. the prime complete-sum definition against the root formula (T2);
2. prime zero-mode collapse to `1` or `0` according to `q\nmid z` / `q|z`;
3. odd squarefree composite zero-mode collapse by direct Ramanujan-sum evaluation;
4. normalized quadratic-character columns are identical on negative-square arguments.

Run output:

```text
prime_on_shell_root_formula=PASS 18375
prime_zero_mode_collapse=PASS 3234
odd_squarefree_zero_mode_collapse=PASS 4536
quadratic_character_square_class_gram=PASS 129
checks=PASS (diagnostic only)
```

Finite checks are diagnostic only. The identities are proved algebraically above.

## 10. Analytic verdict

No fixed negative power of `log N` beyond the H4 normalization was obtained.

The failure is sharper than a mere lack of exponent range:

1. the physical radicand is in one quadratic square class;
2. the zero Salié/character mode is exactly coherent;
3. nonzero Salié modes include the physical root itself;
4. current modular-root bilinear theorems control separable oscillatory families and/or retain a coherent root-count term;
5. current ordinary-Kloosterman theorems do not supply the missing Salié interface;
6. spectral removal of the square-class channel is theta subtraction, whose coefficient is exactly the still-hard physical two-Liouville covariance.

Therefore a coefficient-blind aggregate Salié theorem is not the missing H4 input. The necessary new theorem must estimate the **centered and uncentered physical pieces separately**, in particular the oriented theta/square-class coefficient.

Target theorem:

\[
|\mathcal M_{\square/\theta,d,e}|
+|\mathcal D^{\perp\theta}_{d,e}|
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}
\]

for some fixed `delta>0`, with all physical signs/selectors retained until the relevant cancellation is extracted.

Status:

- new on-shell prime root formula: **PROVED**;
- squarefree zero-mode extension: **PROVED**;
- quadratic large-sieve attachment: **NO; square-class collapse**;
- current Baier/Shparlinski--Xiao/Blomer--Pascadi closure: **NO literal full-physical attachment**;
- fixed-log G781 aggregate: **OPEN**;
- H4: **OPEN**;
- Goldbach: **OPEN**.

No target averaging, no Lean/lake, no push.

## 11. Finalization and acceptance

Mechanical acceptance was run after the mathematical files were written.

`python outputs/G781/checker.py` passed with:

```text
prime_on_shell_root_formula=PASS 18375
prime_zero_mode_collapse=PASS 3234
odd_squarefree_zero_mode_collapse=PASS 4536
quadratic_character_square_class_gram=PASS 129
checks=PASS (diagnostic only)
```

Scoped repository checks:

- `git status --short -- outputs/G781` reported only `?? outputs/G781/`;
- `git diff --check -- outputs/G781` was clean;
- Local Shell secret scan over `outputs/G781/**/*` found zero findings.

`RESULT.md` was frozen read-only and its final SHA-256 is

`0e25f6c2862ab2b9732bf2bcc0d54576f2c0762915451630f471e3ca0e66eb41`.

`outputs/G781/RESULT.sha256` was written with that exact digest. The authoritative LWS scheduler identifies this child as `goldbach-g781-260901`, bound to logical session `s_c49d226b424c8b45043d8f97`.

No target averaging was introduced. No Lean/lake was used. No push was performed. All project writes stayed below `outputs/G781`.

The durable child-completion transition was then executed successfully with the immutable reference

`sha256:0e25f6c2862ab2b9732bf2bcc0d54576f2c0762915451630f471e3ca0e66eb41`.

LWS returned:

- `child_task_id = goldbach-g781-260901`;
- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `protocol_revision = 1`.

Final mathematical status remains: **G781 fixed-log aggregate OPEN; H4 OPEN; Goldbach OPEN.**
