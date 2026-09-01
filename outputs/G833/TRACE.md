# G833 TRACE

Date: 2026-09-01 (+08:00)

## Assignment

Task: `tasks/G833.md` — H4 theta-centered physical coefficient after G781 on-shell collapse.

Required: use certified Route368 plus frozen G780/G781; compute the coherent unary-theta/on-shell square-class coefficient with the actual physical Liouville/localizer weight; subtract it exactly if possible; seek a theorem for the remainder; carry the G781 zero Salié mode `=1`; fixed adversarial even `N`; no target-average substitution; no Lean/lake; no push; write only under `outputs/G833`.

## Frozen-input verification

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G833.md`, SHA-256 `5bb2dd8073b86dda416e000e07d990bfdc6391c0d1922b4ab828be2a664c6b7b`.
- `synthesis/PARENT_ROUTE_368_hostile_certified_H4_quadratic_discriminant_coordinate.md`, SHA-256 `4040c408aead0fc5fd4fca96931f0104bc49982da4f8708699b4c2a0a899e105`.
- `outputs/G780/RESULT.md`, actual SHA-256 `6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54`; its `RESULT.sha256` contains the same hash.
- `outputs/G781/RESULT.md`, actual SHA-256 `0e25f6c2862ab2b9732bf2bcc0d54576f2c0762915451630f471e3ca0e66eb41`; its `RESULT.sha256` contains the same hash.

Also read frozen G727/G728 to reconstruct the theorem-facing delta/Salié and half-integral theta interfaces.  These were used only for context and source tracing; G833's new algebra starts from the explicitly frozen G780/G781 statements.

## Starting identities

Route368/G780:

\[
P=akgh,
\quad H=2P,
\quad C_-=c_2-Ps,
\quad M=XY',
\]

\[
C_-^2-4PM=z^2,
\qquad z=z_0+Ht.
\]

Actual signed physical root amplitude:

\[
C_{\rm phys}(\omega,z)
=\lambda(M)\lambda(M+c_2s)
\mathbf1_{\rm legal}(z)W_{\rm phys}(\omega,z).
\]

G780 orientation lemma: if both signed roots are legal for the same outer state, then `a=k=g=h=1`; generically there is one physical orientation.

G781 good-prime on-shell kernel:

\[
\mathcal K_{q,\nu}
=\sum_{r:(z_0+Hr)^2\equiv z^2(q)}e_q(\nu r)
-\mathbf1_{q\mid\nu},
\]

and for `(q,Hz)=1` the roots are

\[
r_+=t,
\qquad
r_-=-t-2z_0\bar H.
\]

Hence

\[
\mathcal K_{q,\nu}
=e_q(\nu t)+e_q(\nu r_-)-\mathbf1_{q\mid\nu}.
\]

In particular `K_{q,0}=1`.  This zero mode was explicitly retained throughout G833.

## Exploration 1 — zero-mode subtraction is insufficient

First candidate: define a centered kernel by subtracting only `1_{nu=0}`.

Failure: for every `nu != 0`, the G781 kernel still contains `e_q(nu t)`, the exact physical root branch.  Thus a zero-mode-only centering removes the scalar coherent mode but not the coherent root branch across nonzero Fourier frequencies.

Conclusion: the exact finite-field analogue of physical theta centering must remove the whole branch `e_q(nu t)`.

## Exploration 2 — exact physical-root branch subtraction

Define

\[
\mathcal P^{\rm phys}_{q,\nu}=e_q(\nu t),
\qquad
\mathcal K^{\perp\rm phys}_{q,\nu}
=\mathcal K_{q,\nu}-\mathcal P^{\rm phys}_{q,\nu}.
\]

Then directly

\[
\mathcal K^{\perp\rm phys}_{q,0}=0,
\]

and for `nu != 0`

\[
\mathcal K^{\perp\rm phys}_{q,\nu}
=e_q(\nu r_-).
\]

This is exact.  It carries rather than discards the zero mode: `K_{q,0}=1` is absorbed by `P^{phys}_{q,0}=1`.

New observation: using

\[
r_-=-t-2z_0\bar H,
\]

the centered nonzero kernel is

\[
\mathcal K^{\perp\rm phys}_{q,\nu}
=e_q(-2\nu z_0\bar H)e_q(-\nu t).
\]

Thus after exact branch subtraction the good-prime remainder is an ordinary additive Fourier character, not a genuinely new Salié kernel.

## Exploration 3 — is the subtraction a useful counterterm?

Let

\[
\widehat B(\nu)=q^{-1}\sum_rB(r)e_q(-\nu r).
\]

Then Fourier inversion gives

\[
\sum_\nu\widehat B(\nu)e_q(\nu t)=B(t).
\]

Therefore the entire coherent physical branch, when paired with the actual completion coefficients, reconstructs the original local value.  It is an exact projector/counterterm only in a bookkeeping sense; restoring it restores the original physical term.

Likewise

\[
\sum_\nu\widehat B(\nu)\mathcal K^{\perp\rm phys}_{q,\nu}
=B(r_-)-\widehat B(0).
\]

This makes the analytic issue explicit rather than eliminating it.

Important guardrail: G780 says the exact opposite signed root is generically not a second legal physical state.  It does **not** imply that an off-shell/periodized pre-delta coefficient array must vanish on the residue class `r_-`.  G833 therefore does not delete the `r_-` term.

## Exploration 4 — theorem shape for the centered remainder

For `nu != 0` and coefficients `a_t`,

\[
\sum_ta_t\mathcal K^{\perp\rm phys}_{q,\nu}
=e_q(-2\nu z_0\bar H)\sum_ta_te_q(-\nu t).
\]

Thus the needed estimate is precisely additive Fourier decay of the linked physical H4 coefficient.  A positive Parseval identity gives only

\[
\sum_\nu\left|\sum_ta_te_q(-\nu t)\right|^2
=q\sum_t|a_t|^2,
\]

so coefficient-blind `L^2` treatment returns the physical energy.  Any saving must exploit the arithmetic of the actual `lambda(M)lambda(M+c2s) W_phys` array before positivity.

This is a sharper interface than a generic larger Salié large sieve.

## Primary-source check for post-theta remainder comparisons

### Louvel

Read primary source directly from cached TeX:

`outputs/G728/sources/louvel_src/SalieSums.tex`

SHA-256 `ef93ce1d375e7f7ea3765f2717b8c30a0a1e4d44d8e15327c06a57c023f7b2ce`.

Relevant lines in the source: Corollary 1.2 states

\[
\sum_{c\le X}S(m,\ell;c)
=C(m,\ell)X+O_{m,\ell}(X^{3/4+\varepsilon}).
\]

The introduction explicitly identifies the weight-`1/2` exceptional eigenvalue `3/16` as central to the main term.  The current arXiv primary page `1107.5282` was checked on 2026-09-01; no withdrawal notice was present.

Use classification: **positive fixed-index comparison only**, not physical H4 attachment.

### Qihang Sun

Read cached primary PDF directly with `pdftotext`:

`outputs/G728/sources/sun_2309.05233.pdf`.

Theorem 1.3 explicitly writes the same-sign Kloosterman average as exceptional spectral terms (`r_j in i(0,1/4]`) plus a uniform error.  The paper later discusses exceptional eigenvalues in `[3/16,1/4)`.  The current arXiv primary page `2309.05233` was checked on 2026-09-01; no withdrawal notice was present.

Use classification: **theorem-interface comparison only**.  It confirms the proper order “retain exceptional spectrum, bound remainder”; it is not asserted to estimate G833's moving linked coefficient.

## Diagnostic checker

Created `outputs/G833/CHECKER.py`.

It directly evaluates the prime kernel and checks:

1. G781 on-shell two-root formula;
2. exact physical-branch subtraction;
3. centered zero mode equals zero only after carrying/subtracting the physical branch;
4. Fourier inversion of the branch gives `B(t)`;
5. Fourier inversion of the centered remainder gives `B(tminus)-Bhat(0)`.

The standard shell Python command was blocked by the host safety layer, so the project-approved `run_python` execution path was used instead.  Output:

```text
prime_kernel_and_centered_branch_checks=38636
fourier_inversion_branch_centering=PASS
q= 5 t,tminus= 2 4 mean= (4.6+2.2j)
q= 7 t,tminus= 3 1 mean= (4.428571428571429+3j)
q= 11 t,tminus= 2 1 mean= (5+2.8181818181818183j)
q= 13 t,tminus= 2 6 mean= (4.923076923076923+2.923076923076923j)
q= 17 t,tminus= 2 3 mean= (5.0588235294117645+2.8823529411764706j)
checks=PASS (diagnostic only)
```

Finite computation is diagnostic only; all new claims used in RESULT are proved algebraically.

## Result classification

New proved lemmas:

- full physical root branch is `e_q(nu t)` on a good prime on-shell state;
- exact branch-centered kernel has zero mode `0` and nonzero modes `e_q(nu tminus)`;
- branch subtraction Fourier-inverts to the original physical local value;
- centered nonzero remainder is exactly an additive Fourier character/reflection of the physical lattice variable.

New no-go / theorem-interface conclusion:

- subtracting the entire coherent branch is exact but tautological as a counterterm for the original H4 quantity;
- after subtraction, a useful theorem must prove additive Fourier decay of the linked physical coefficient, not generic Salié cancellation;
- positive Parseval alone has no reserve.

Not proved:

- no full all-modulus centered transform (bad/composite delta moduli remain);
- no fixed-log estimate for the restored theta/physical branch;
- no fixed-log estimate for the complete moving physical centered remainder;
- no H4 closure;
- no binary Goldbach proof.

## Final status

\[
\boxed{\text{G833 gives an exact branch-centering reduction, not a fixed-log H4 estimate.}}
\]

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
