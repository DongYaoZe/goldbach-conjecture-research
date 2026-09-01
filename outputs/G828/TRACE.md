# G828 TRACE — spectral reciprocity for the M2 joint material-prime packet

Date: 2026-09-01
Logical session: `s_9841c60c8cdee71e959cb160`
Write boundary: `outputs/G828/` only.

No Lean/lake. No push. Fixed adversarial even target `N` throughout. No target averaging used as a positive input.

## T00 — task / protocol / batch

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G828.md`;
- `tasks/BATCH_25_G796_G843_MANIFEST.md`.

Started Local Shell logical session `s_9841c60c8cdee71e959cb160` and a five-step Goal plan.

G828 is not STRICT BLIND. No unfinished Wave34 sibling result existed when the task began, so no provisional sibling theorem was used.

## T01 — corrected M2 inherited packet

Read frozen G718/G742/G789/G790/G794/G795 and Route394/395 context.

The exact hard pre-h-Poisson divisor cell is inherited from G790/G795:

```text
r = v d,
K_r(u) = mu(r) sum_{d|r} 1/phi(v) e_d(bar(v) bar(u)),
u = s p1 p2 overline(N h),
e_d(bar(v) bar(u)) = e_d(N h overline(s v p1 p2)).
```

On the descended unit cell set

```text
C = N overline(s v) (mod d).
```

Then the live phase is `e_d(C h overline(p1 p2))` and `(h,s)=1` is retained exactly.

G794 is the governing hostile repair: freezing h and restoring it positively costs `H=Q^(2 beta-1)`, so the task must keep h inside the oscillatory/spectral object.

## T02 — exact Kloosterman completion

With Drappeau's classical orientation

```text
S(m,n;d)=sum_{x mod d}^* e_d(m bar(x)+n x),
```

proved by finite additive orthogonality

```text
e_d(m bar(u)) = 1/d sum_{a mod d} S(m,a;d) e_d(-a u).
```

For the two-prime additive Fourier vector

```text
B_d(a)=sum_{p1,p2} b1(p1)b2(p2)e_d(-a p1 p2),
```

this gives

```text
T_d(C)=1/d sum_a B_d(a) sum_h a_h S(C h,a;d).
```

For unit C, changing x=C y in the Kloosterman sum gives

```text
S(C h,a;d)=S(h,C a;d),
```

hence after `b=C a`

```text
T_d(C)=1/d sum_b B_d(C^-1 b) sum_h a_h S(h,b;d).
```

This is the exact first-stage reciprocity: h is literally a Kloosterman index and the fixed target enters only through a permutation of the auxiliary additive vector.

## T03 — discovered and repaired unit-support saturation

Naively applying a spectral L2 norm to B_d is suboptimal because p1p2 always lies in the unit group. Uniform mass on units has a large nonzero additive Fourier vector.

Defined

```text
F_d(r)=sum_{p1p2=r mod d} b1 b2,
T_d=sum_r^* F_d(r),
F_d^circ(r)=F_d(r)-T_d/phi(d),
B_d^circ(a)=sum_r^* F_d^circ(r)e_d(-a r).
```

Then exactly

```text
B_d(a) = T_d/phi(d) c_d(-a) + B_d^circ(a),
B_d^circ(0)=0.
```

The uniform component in the original reciprocal phase is

```text
T_d/phi(d) sum_r^* e_d(C h bar(r))
 = T_d/phi(d)c_d(C h)
 = mu(d)T_d/phi(d)
```

on the squarefree unit cell. Its direct physical bound is `H^2 log^O` per hard d and `QH N^o` after H^-1 and level restoration, hence power-small vs Q^2.

This baseline must be removed linearly before Cauchy; otherwise its Ramanujan Fourier norm creates a fake sqrt(H) wall.

## T04 — centered Parseval and multiplicative interpretation

Exact additive Parseval:

```text
sum_a |B_d^circ(a)|^2
 = d sum_r^* |F_d(r)-T_d/phi(d)|^2
 = d V_d.
```

For factorable prime coefficients, multiplicative character Plancherel gives

```text
V_d = 1/phi(d) sum_{chi != chi0 mod d} |P1(chi) P2(chi)|^2,
P_i(chi)=sum_p b_i(p) chi(p).
```

Thus the prospective second-stage theorem is a fixed-modulus nonprincipal two-prime fourth/cross-fourth moment at diagonal scale.

## T05 — primary source: level-d Kuznetsov and orbit isolation

Read directly from cached primary TeX

`outputs/G56/drappeau_src/divtm-siegel.tex`.

Relevant lines:

- 358--391: Gamma_0(q), infinity cusp, C(infinity,infinity)=q N, usual Kloosterman sum;
- 470--473: Hankel transform bounds;
- 479--493: Kuznetsov formula;
- 539--549: regular spectral large sieve;
- 603--615: weighted exceptional spectral large sieve.

For level q=d, the geometric moduli at infinity are d,2d,3d,... . Partition auxiliary b and h into fixed-ratio multiplicative cells narrower than factor 2. On each cell choose phi_A=1 on the c=d Bessel-argument range and supported away from its halves. This isolates c=d exactly.

The spectral coefficient packets are then

```text
sum_{b~A} B_d^circ(C^-1 b) sqrt(b) rho_f(b),
sum_{h~H,(h,s)=1} a_h sqrt(h) rho_f(h).
```

No positive h-cardinality has appeared.

## T06 — regular spectral ledger

Drappeau's regular large sieve in the trivial multiplier case is

```text
(T^2 + mu(cusp) M^(1+eps)) ||coeff||_2^2.
```

The infinity cusp is equivalent to 1/d, so `mu(infinity)=1/d`. With both A<=d and H<d and with the Hankel transform's rapid real-spectrum decay, dyadic T summation yields

```text
regular b packet <= log^O ||B_A^circ||_2^2,
regular h packet <= log^O ||a_H||_2^2.
```

Thus spectral Cauchy costs sqrt(H), not H.

## T07 — exceptional spectrum matching

For X_A=sqrt(AH)/d <<1, the exceptional Hankel transform can grow as

```text
X_A^(-2|t|)
 = (d/A)^|t| (d/H)^|t|.
```

Drappeau's individual-level exceptional large sieve has regular quality for a coefficient length M<d whenever Y<=d/M. Apply it with

```text
Y_b=d/A,
Y_h=d/H.
```

The two Cauchy weights multiply to the exact exceptional growth. Therefore the exceptional spectrum is controlled at the same logarithmic scale as the regular spectrum. No Ramanujan/Selberg conjecture is inserted.

## T08 — final transformed bound

After summing O(log d) auxiliary cells,

```text
|T_d^circ(C)| <= log^O ||B_d^circ||_2 ||a_H||_2
               <= log^O sqrt(d V_d) sqrt(H)
               =  log^O sqrt(d H V_d).
```

At balanced M2, P^2=dH, so a sufficient critical-scale theorem is exactly

```text
V_d <= P^2 log^O.
```

For prime-indicator normalization the literal diagonal has P^2/log^2 size, so diagonal-strength variance would additionally yield a logarithmic gain.

No such fixed-adversarial-d variance theorem was proved in G828.

## T09 — literature/current-status checks

Web/current publisher audit on 2026-09-01:

1. Drappeau's paper is published in Proc. London Math. Soc. 114 (2017), 684--732, DOI 10.1112/plms.12022; current arXiv record 1504.05549. No correction/withdrawal affecting the used spectral statements was found.
2. Hu--Petrow--Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum Math. Sigma 14 (2026), e27, DOI 10.1017/fms.2026.10176, is published/current. Its adelic relative-trace framework is architecture evidence only; no theorem from it is used to assert the G828 bound.
3. Current spectral-reciprocity searches found sophisticated Kuznetsov/Voronoi/level-aspect reciprocity formulas, but no black-box theorem matching the fixed-d semiprime centered variance or the physical varying-level mu(r)/phi(v) packet.

## T10 — diagnostic finite checker

Created `outputs/G828/CHECKER.py` and ran it.

Recorded output:

```text
ALL G828 FINITE IDENTITIES PASSED
checks 1784
```

It checks the finite Kloosterman inversion, scaling identity, Ramanujan baseline decomposition, centered Parseval, and uniform-unit reciprocal baseline for prime and composite squarefree examples. Diagnostic only.

## T11 — mathematical verdict before freeze

G828 succeeds in constructing the requested spectral transform and in showing that the h-family is a genuine spectral average rather than a positive cardinality. The exact transformed hard quantity is controlled by `sqrt(d H V_d)`.

The decisive unresolved input is the diagonal-strength fixed-modulus semiprime reduced-residue variance

```text
V_d << P^2 log^O
```

or a nonseparable signed cross-level relative-trace theorem that avoids requiring this pointwise in d.

Formal second positive transforms cannot be claimed to exploit the physical Möbius/root-number signs after Cauchy. Goldbach remains OPEN.

## T12 — provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
8662307e911bc0e773bd90377fd7c8b595e53887d4d2bec8cc861520706e613c  tasks/G828.md
63f35de862a8c168fe88bd3b4caf6aac83c7c47993753ec3302ce387001cbc62  tasks/BATCH_25_G796_G843_MANIFEST.md
56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  outputs/G718/RESULT.md
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e  outputs/G742/RESULT.md
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  outputs/G789/RESULT.md
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  outputs/G790/RESULT.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c  outputs/G795/RESULT.md
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

Freeze/validation/completion entries are appended only before RESULT is frozen; RESULT is never modified after hashing.
