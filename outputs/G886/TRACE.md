# G886 TRACE

Date: 2026-09-01  
Task: derive the exact repaired I30 `r,r'` to discriminant map.

## T1 — protocol and task gate

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G886.md`;
- `tasks/G886_PROMPT.txt`.

Hard fences retained: fixed adversarial even target; no target averaging; no reuse of signs erased by inherited positivity; only write under `outputs/G886`; no Lean/lake; no push.

Started durable logical session `s_2dedbf3ca983a6806f1c0857` and bound durable child `goldbach-g886-260901`.

## T2 — dependency chronology

At the dependency gate:

- G792: RESULT read-only/hash-valid, SHA-256 `de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1`;
- G838: RESULT read-only/hash-valid, SHA-256 `8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1`;
- G824: had become read-only/hash-valid before the gate, so legally available under the dispatch rule, but it is an M2 task and was not used substantively;
- G830: RESULT still writable and no RESULT.sha256 at the gate, so it remained provisional/unusable positively; it is an H4 task and was not needed.

Additional frozen I30 ancestry checked: G649, G684, G743, G744, G749, G837, G839, G840.

## T3 — starting exact DFI geometry

From frozen G649, one side of the coefficient-preserving DFI split is

`sum_{s,c} alpha_s beta_c V(s,c) e_q(+- r s c) S(A bar(d), k; sc)`.

Thus before any spectral repair the common DFI residue `r` occurs in the additive scalar twist, while the ordinary Kloosterman arguments are `m=A bar(d)` and `k`, with modulus `sc`.

This observation was used as a guardrail: any later claim that Route344 itself moves the Kloosterman orbit with `r` must be derived explicitly from the repair, not assumed.

## T4 — exact repaired one-side packet

Read frozen G684 in detail. On a fixed valuation cell:

- `v=q/(q,sc)`;
- `c=h0 c0`;
- `S=s h0`;
- `Sc0=sc`;
- `(c0,v)=1`.

The residual phase is `e_v(alpha c0)` with `alpha` a fixed unit multiple of the primitive DFI residue `r`.

The exact Gauss expansion is

`A_v(chi;alpha)=bar(chi)(alpha) tau_v(chi)/phi(v)`.

For primitive parent conductor `d_chi`:

- `g_chi=(S,d_chi)`;
- `w_chi=d_chi/g_chi`;
- level `S d_chi`;
- cusp packet `u mod g_chi`;
- material index `w_chi k`;
- generalized modulus `S sqrt(w_chi)c0`.

Crucial conclusion: after fixing `chi,u` the generalized Kloosterman orbit has no `r`; all `r`-dependence is the scalar `bar(chi)(r)`.

This is the main repair to G838's schematic notation `Delta_{r,r',d}`.

## T5 — source-facing cusp audit

Directly inspected local primary TeX

`outputs/G56/drappeau_src/divtm-siegel.tex`

SHA-256 `871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

Relevant primary-source facts checked directly:

- scaling matrices for singular cusps;
- singular-cusp criterion;
- generalized Kloosterman definition;
- scaling-matrix changes produce only fixed linear Fourier phases;
- Fourier coefficients at singular cusps and the general Kuznetsov interface.

Current source-status check: arXiv `1504.05549` lists the current version as v4, last revised 11 Dec 2016, with journal reference Proc. London Math. Soc. 114 (2017), 684--732. No withdrawal marker is present on the current arXiv record.

No stronger analytic theorem from Drappeau is used to prove the new discriminant map; only the source geometry/definitions are imported.

## T6 — width cancellation

G684's CRT proof identifies the ordinary material phase denominator as

`M=Sc0=sc`.

Although the generalized source modulus is `S sqrt(w_chi)c0` and the source index is `w_chi k`, the width cancels exactly in the Bessel/phase scaling. Therefore the material common-k discriminant conductor is not multiplied by `w_chi` or `sqrt(w_chi)`.

This is a second important repair: source width is metadata/normalization and cusp restriction, not a new quadratic-character modulus.

## T7 — fixed cusp as restricted root packet

G684 proves each ordinary Kloosterman unit `y mod M` lifts to exactly one cusp numerator and satisfies

`y = c0 bar(u) (mod g_chi)`.

For a generic clean common-k orbit with slopes `(A,B)`, define the fixed-cusp restricted orbit

`O(k)=1_(k,M)=1 sum_{y unit mod M, y=a (mod g)} e_M(k(A bar(y)+B y))`.

Finite Fourier orthogonality in `k` gives the exact transform

`hat O(h)=sum_{y unit, y=a (mod g)} c_M(A bar(y)+B y+h)`.

No external theorem is needed.

For odd prime `p`:

- if `p` is not frozen by the cusp condition, the root equation is `A y^2+h y+B=0`, hence discriminant `h^2-4AB` and local factor `1+p Legendre(h^2-4AB)`;
- if `p|g` and the cusp fixes `y=a`, the local factor is `c_p(A a^{-1}+B a+h)`, an affine selector rather than a quadratic-character factor.

Summing the complete cusp packet removes the root restriction and restores the full discriminant factor.

## T8 — r,r' dependence theorem

After the positive pair square, one Gauss coefficient pair is

`A_v(chi;eta r) conjugate(A_v'(chi';eta' r'))`

which factors as a fixed scalar times

`bar(chi)(r) chi'(r')`.

The same holds on both repaired sides. Thus the full DFI pair dependence is carried by

`q^-2 e_q((r-r')d) Gamma_Lambda(r) conjugate(Gamma_Lambda'(r'))`.

For any fixed classical `O x O` orbital triple `(A,B,C)` the discriminant is exactly

`Delta=4AB (mod C)`

and is independent of `r,r'`.

Therefore `r=r'` is not a discriminant degeneracy. It only makes the explicit DFI phase principal.

## T9 — nondegeneracy proof

For odd prime `p`, polynomial

`P(h)=h^2-4AB`

has repeated root iff `P=P'=0`, i.e. `h=0` and `p|AB`. Hence the clean squarefree nondegeneracy criterion is

`p not dividing 2AB` for every `p|C`, equivalently `(2AB,C)=1` when `C` is odd squarefree.

For equal slope `A=B=U`, roots are `h=+-2U`; they are distinct and simple for odd `p` not dividing `U`.

Exceptional/local-repair list recorded:

- p=2;
- p|AB;
- prime powers;
- fixed cusp primes p|g_chi before coherent cusp recombination;
- non-coprime/overlap orbit moduli;
- non-`O x O` geometric sectors;
- finitely many resonant root classes `h^2=4AB`;
- physical d=0 if reintroduced.

`r=r'` is explicitly NOT on the discriminant-exception list.

## T10 — underdetermination guardrail

G792 intentionally leaves one-side operators `f_r^+`,`f_r^-` abstract. Therefore it does not specify the arithmetic map from every convolution orbit to `(A,B,C)`.

G886 does not invent that missing map. The strongest legal result is the repaired dependence theorem:

once an orbital triple `(A,B,C)` is fixed, Route344/G684 labels and DFI residues propagate exactly as above, with `Delta=4AB` independent of `r,r'`.

A future explicit pretrace implementation may introduce additional arithmetic `r` dependence through its own test operator; that would be new data and must be derived there.

## T11 — finite checker

Created `outputs/G886/CHECKER.py` using only the Python standard library.

It checks:

- 9,747 repaired same-cusp arithmetic orbit instances against the quadratic root relation;
- exact width/material-modulus cancellation;
- clean coprime CRT pair-orbit examples;
- the full common-k transform with `Delta=4U^2`;
- simple roots on odd squarefree top conductors.

Execution ended with

`G886 EXACT DIAGNOSTICS PASS`.

Finite checks are diagnostic only; the exact proofs are in RESULT sections 2--4.

## T12 — conclusion before closeout

Promoted verdict: **REPAIR/PASS**.

The useful correction for G887 is not an explicit moving `r -> Delta` formula. The repaired frozen arithmetic instead shows that the DFI `r,r'` variables remain in the phase/product-character coefficient while the discriminant is fixed on each orbital cell.

Thus the next theorem should be phase-coherent in `r,r'` while estimating a fixed-on-cell quadratic-character trace; it should not rely on stationary phase from a nonexistent Route344-induced movement of the discriminant.

I30 remains OPEN. Goldbach remains OPEN.

## T13 — closeout

Final checker rerun passed. Marker scan `TODO|TBD|PLACEHOLDER|FIXME` is clean. `git status -- outputs/G886` shows only owned G886 files; no shared project file was edited by this child. Local Shell secret scan over `outputs/G886/**` returned zero findings.

Manual scope validation therefore passes: every created/modified artifact is under the assigned `outputs/G886` subtree.

RESULT is frozen and hashed after this TRACE append. Durable completion uses the exact frozen RESULT hash.

No Lean/lake. No push. I30 remains OPEN. Goldbach remains OPEN.
