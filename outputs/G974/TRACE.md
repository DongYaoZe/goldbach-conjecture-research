# G974 TRACE — spectral attack on the literal U1 A0 determinant shell

Date: 2026-09-01
Durable child: `goldbach-g974-260901`
Logical session: `s_79794d233d9a7cebaed8ed03`

## 0. Task and durable execution

Executed `tasks/G974.md`:

> Start from G917's exact A0 formula. Keep the actual Poisson factors and determinant equation `a2 r1 p1-a1 r2 p2=cn` before positivity. Seek a Kloosterman/relative-trace/spectral estimate giving the required fixed negative logarithm for the aggregate fixed-target covariance.

A fresh Local Shell Goal-mode session was started before substantive work. The durable child was bound successfully:

```text
goldbach-g974-260901 session=s_79794d233d9a7cebaed8ed03
```

No STRICT BLIND fence applies. Writes are restricted to `outputs/G974`. Fixed adversarial even `N` is retained; no target averaging is introduced; no Möbius/kappa/root-number sign is reused after the inherited positive chronology. No Lean/lake. No push.

Protocol/task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
eb6e4eed159c53d80f87c1209f384758338a2bc0d010042d566902c96a1cdb86  tasks/G974.md
```

## 1. Frozen dependency gate

Re-opened and re-hashed the main A0 ancestry. All listed RESULT files were read-only and their sidecars matched:

```text
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  outputs/G917/RESULT.md
073759980203f95656d3b1057ae08c170b79d8ef4a98c52ab7dd9a62ad7f2ad2  outputs/G918/RESULT.md
2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  outputs/G919/RESULT.md
dd974fd7dd98b652ce62769d7a4b104febececcb9ee7ac1ea096161fa2be0ac7  outputs/G722/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  outputs/G924/RESULT.md
```

Maintained synthesis context:

```text
d96d2627e6a16a621e6da88a26e1783cb6a6dffd20887473596c6b4b99658e37  synthesis/PARENT_ROUTE_420_U1_StageB_A1_A0_wave36.md
63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce  synthesis/PARENT_ROUTE_425_wave36_maintained_frontier.md
```

No new external theorem is used positively in G974. The new promoted statements are exact scaling/Fourier/interface algebra. Frozen G722's literature comparisons are inherited as already-audited project input.

## 2. Starting formula from G917

The literal fixed-target layer is

```text
X_{e,c}(N)
 = sum_j integral
   C_{j,1}(e a1; r1 p1) conjugate(C_{j,2}(e a2; r2 p2))
   e(-N e c/(r1 r2 p1 p2))
   d nu^{phys}_{j,e,c,N},
```

with exact shell

```text
a2 r1 p1-a1 r2 p2 = c n.
```

The aggregate is

```text
A0(N)=sum_(e,c) kappa_E(c) X_{e,c}(N),
kappa_E(c)=A_E(c)-1,
```

and the sufficient target is

```text
|A0(N)| << Q0 P L^(-4-delta).
```

The giant-prime coordinates in the Stage-A measure are already continuous shell variables. This chronology is essential below.

## 3. New exact anisotropic scaling

Use

```text
Q0=N^(1/2)
P=N^beta
H=P/Q0
R=H^2
G=Q0/R.
```

Exact identities:

```text
R G = Q0
H R G = P
R^2 G^2 = N.
```

Normalize

```text
a_i=H x_i
r_i=R y_i
p_i=G z_i
n=P u.
```

Then the determinant becomes exactly

```text
x2 y1 z1-x1 y2 z2 = c u,
```

with all normalized variables in fixed compact boxes.

Matrix interpretation:

```text
M = [[a2 r1, a1 r2],
     [p2,    p1   ]]
det M = c n.
```

The first row has physical scale `H R=H^3`, the second row scale `G`, and their determinant scale is `(H R)G=P`. Dividing the rows by these scales makes `det(M_tilde)=c u=O(1)`.

This is the first main G974 lemma: after natural physical normalization the Stage-A determinant is not a growing-determinant family.

## 4. Actual Poisson coefficient becomes fixed smooth data

On a fixed smooth cell write the physical pre-Poisson length as

```text
F_i=(Q0/H) f_i#,
f_i# ~ 1.
```

Since

```text
q_i=r_i p_i=Q0 y_i z_i,
h_i=e a_i=e H x_i,
```

G917's exact coefficient

```text
C_i(h;q)=(F_i/q) hat W_i(h F_i/q)
```

becomes

```text
C_i(e a_i; r_i p_i)
 = H^-1 [f_i#/(y_i z_i)]
   hat W_i(e x_i f_i#/(y_i z_i)).
```

Thus each material side is exactly the already-known `H^-1` factor times a fixed normalized smooth function. The material frequency `h~H` is canceled by the source ratio `F/q~H^-1`; no large Fourier argument survives.

## 5. Reciprocal phase becomes fixed scale

Using `R^2 G^2=N`,

```text
e(-N e c/(r1 r2 p1 p2))
 = e(-e c/(y1 y2 z1 z2)).
```

The normalized phase and all normalized derivatives are `O(1)` on a strict compact cell. In original variables a derivative costs one reciprocal physical scale, so total variation across a dyadic box is only `O(1)`.

Hence the surviving reciprocal phase can be kept coherently but cannot be credited with an `N`-dependent oscillatory saving.

## 6. Continuous shell Fourier transform is fixed bandwidth

The shell scales as

```text
delta(a2 r1 p1-a1 r2 p2-c n) dp1 dp2
 = (G^2/P)
   delta(x2 y1 z1-x1 y2 z2-c u) dz1 dz2.
```

With the Fourier convention `delta(s)=int_R e(t s) dt`, write `tau=P t`:

```text
delta(P Phi)
 = P^-1 int_R e(tau Phi) d tau.
```

After normalized scaling every coefficient of `Phi` is order one. The smooth determinant transform therefore has fixed bandwidth in `tau`; there is no power-sized dual family. Its zero frequency is a genuine average of the normalized shell weight and is not algebraically forced to vanish.

Conclusion recorded in RESULT as the Stage-A spectral-neutrality lemma:

```text
Fourier/Plancherel/operator-norm analysis in the continuous determinant coordinate
is, after physical scale extraction, a fixed compact operator problem.
No coefficient-blind L^-delta contraction follows from the shell geometry.
```

This is a no-go for a proof architecture, not a lower bound for the actual signed A0 scalar.

## 7. Arithmetic relative trace requires undoing Stage A

After Stage A, `p1,p2` occur inside a continuous delta-shell integral. The matrix in Section 3 is not being summed over an integral arithmetic orbit. Therefore there is no theorem-facing Kloosterman modulus/cusp/orbital sum on which a genuine automorphic trace can act.

To obtain an arithmetic trace one must restore the discrete prime determinant before the giant-prime Archimedean main is taken.

This matches G864's category warning but is now sharpened by the exact fixed-scale normalization above.

## 8. Identity/principal orbit obstruction before Stage A

Frozen G918/G919 prove the exact resonance anatomy when the discrete determinant is restored:

- genuinely nonprincipal small-denominator material modes are fixed-power small under the actual Poisson coefficient;
- physical primitive/local divisor restrictions can turn those frequencies principal;
- the resonant states sample the exact uniform CRT densities;
- their Euler restoration reconstructs `A_E(c)`;
- after A1 centering, the surviving principal contribution is `(A_E(c)-1)X_c`, exactly A0.

G974 translates this into relative-trace language:

```text
principal / identity orbit = A0 obstruction,
nonidentity / Kloosterman orbit = complement.
```

Therefore a standard trace formula followed by separate absolute estimates of identity and off-diagonal pieces cannot close A0. Even an arbitrarily strong off-diagonal Kloosterman estimate leaves the identity contribution untouched.

A viable spectral theorem must keep the resonant identity family signed and coherently coupled before any orbitwise positivity.

## 9. Existing determinant black-box comparison

Frozen G722 already gives the optimistic direct Bettin--Chandee determinant error/main ratio

```text
N^(39/40-beta+o(1)),
```

whose excess exponent is `47/120` to `33/80` on the maintained strip.

The optimistic hard-prime grouping leaves

```text
N^(15/16-beta+o(1)),
```

with excess `17/48` to `3/8`.

The actual G917 Poisson coefficient cannot bridge these power gaps: the material slots were already treated favorably/smoothly in G722, and Section 4 shows the literal coefficient only becomes a fixed normalized smooth profile.

No new literature theorem is promoted by G974.

## 10. Sharp successor theorem

Minimal spectral successor:

```text
Restore the discrete determinant before Stage-A volume.
Keep actual Poisson factors, primitive/local divisors, one-count, hard/giant/residual primes,
bounded (e,c), fixed target, and all legal pre-positive signs.
On the exact resonant family where the material mode becomes principal only after physical divisor restrictions,
prove

|R_res^phys(N)| << Q0 P L^(-4-delta)

without first replacing the resonance by its uniform CRT identity main and without separately absolutizing identity/off-diagonal trace orbits.
```

This is the centered resonant determinant relative-trace target stated as G974-RT in RESULT.

Stronger global alternative: frozen G924 proves that a pre-Cauchy `H^-1/2` material theorem would bypass A0 entirely and extend the post-4/7 U1 frontier to `7/12`. G974 does not prove that theorem.

## 11. Diagnostic

Created only under `outputs/G974`:

```text
e4991355972525f36c3a58c96cfd4cd2502aebcd3526b6cbb9413ad85dec9e4d  CHECKER.py
81b16de34ac46a5330e268a534443292bfa1e784798f797786482a5cbdf793b3  CHECKER.txt
```

Final output:

```text
G974 CHECKER PASS
scale identity cases= 86 max phase error= 0.0
delta-Fourier rescaling cases= 60
toy identity-orbit Fourier cases= 4 max error= 2.5011143724258e-12
BC direct deficit endpoints= 47/120 33/80
BC hard-prime deficit endpoints= 17/48 3/8
half-material successor frontier= 7/12
```

The checker verifies exact scale identities and a finite determinant-congruence Fourier model in which the zero additive frequency is a nonzero product-average term. This is diagnostic only; the promoted claims are proved algebraically in RESULT.

## 12. Classification before sealing

```text
literal G917 A0 formula:                         frozen input
anisotropic fixed determinant scale:             PROVED
actual Poisson normalized fixed smooth profile:  PROVED
reciprocal phase fixed scale:                     PROVED
Stage-A continuous determinant large spectrum:   NO
Stage-A geometry-only spectral log:               NO-GO
arithmetic trace after Stage A:                   category mismatch
arithmetic trace before Stage A:                  available in principle
principal/resonant orbit before Stage A:          reconstructs A0
separately small Kloosterman off-diagonal closes A0: NO
current determinant black boxes:                  fixed-power supercritical
G974 centered resonant relative trace:            OPEN successor
G924 pre-Cauchy H^-1/2 theorem:                   OPEN stronger alternative
Stage-A A0:                                       OPEN
U1:                                               OPEN
Goldbach:                                         OPEN
```

Final validation, freeze/hash and durable completion are appended below after sealing.

## 13. Sealing validation

Pre-freeze validation:

```text
python outputs/G974/CHECKER.py     -> PASS
git status --short -- outputs/G974 -> ?? outputs/G974/
git diff --check -- outputs/G974   -> clean
trailing whitespace                 -> PASS
path scope                          -> PASS
Local Shell secret_scan             -> 0 findings
```

`RESULT.md` was then frozen read-only and hashed:

```text
3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d  RESULT.md
```

The same digest was written to `RESULT.sha256`. `RESULT.md` is not modified after this point.

## 14. Durable completion receipt

```text
child_task_id       = goldbach-g974-260901
durable_task_status = completed
legacy_task_state    = COMPLETED
generation           = 0
protocol_revision    = 1
completion_ref       = sha256:3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d
```

Goldbach remains OPEN.
