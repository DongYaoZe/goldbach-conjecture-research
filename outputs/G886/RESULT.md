# G886 RESULT — exact repaired I30 pair-orbit discriminant map

Date: 2026-09-01  
Durable child: `goldbach-g886-260901`  
Logical session: `s_2dedbf3ca983a6806f1c0857`

## Verdict

\[
\boxed{\textbf{REPAIR/PASS: the repaired top-orbit discriminant is labelwise explicit, but it is NOT an }r,r'\textbf{-moving discriminant.}}
\]

The main conclusion is a correction to the schematic notation used in frozen G838.

After the exact Route344/G684 character/cusp repair is inserted **before positivity**, the common DFI residues `r,r'` occur only in the Gauss/Dirichlet-character coefficients. For every fixed repaired physical/orbital cell, they do **not** enter the Kloosterman orbital arguments. Consequently the true labelwise discriminant has the form

\[
\boxed{
\Delta_{r,r',d;\Lambda,\Lambda'}
=\Delta_{d;\Lambda,\Lambda'}
=4A_{d;\Lambda,\Lambda'}B_{d;\Lambda,\Lambda'}
\pmod{C_{d;\Lambda,\Lambda'}},
}
\tag{0.1}
\]

whenever the corresponding clean classical `O x O` pair orbit is

\[
k\longmapsto S(A_{d;\Lambda,\Lambda'}k,
                 B_{d;\Lambda,\Lambda'}k;
                 C_{d;\Lambda,\Lambda'}).
\tag{0.2}
\]

The DFI pair variables remain outside this discriminant as the exact scalar/channel factor

\[
\boxed{
q^{-2}e_q((r-r')d)
\,\Gamma_{\Lambda}(r)
\overline{\Gamma_{\Lambda'}(r')}.
}
\tag{0.3}
\]

Thus `r=r'` is **not** a discriminant degeneracy. It merely kills the explicit DFI phase in (0.3).

On an odd squarefree clean orbital modulus `C` with `(2AB,C)=1`, the complete common-`k` transform is exactly

\[
\boxed{
\sum_{k\bmod C\atop(k,C)=1}
S(Ak,Bk;C)e_C(hk)
=
\prod_{p\mid C}
\left(1+p\Big(\frac{h^2-4AB}{p}\Big)\right).
}
\tag{0.4}
\]

Hence the quadratic polynomial is squarefree modulo every `p|C`:

\[
\boxed{P_{A,B}(h)=h^2-4AB,\qquad
P'_{A,B}(h)=2h,}
\tag{0.5}
\]

and the only local algebraic degeneracy is

\[
\boxed{p\mid 2AB.}
\tag{0.6}
\]

In the equal-slope clean orbit `A=B=U`, this specializes to

\[
\boxed{\Delta=4U^2,}
\tag{0.7}
\]

with two distinct root classes `h=\pm 2U (mod p)` for every odd `p\nmid U`.

The repaired character/cusp labels alter how this clean discriminant is represented, but not its coherent value. Let one repaired side have

\[
v=\frac q{(q,sc)},\qquad c=h_0c_0,\qquad S=sh_0,
\qquad (c_0,v)=1,
\tag{0.8}
\]

and, for a character `chi mod v` with primitive conductor `d_chi`,

\[
g_\chi=(S,d_\chi),
\qquad
w_\chi=\frac{d_\chi}{g_\chi}.
\tag{0.9}
\]

If the residual DFI phase is

\[
e_v(\eta r c_0),\qquad (\eta r,v)=1,
\]

then G684's exact repaired identity gives

\[
\boxed{
\begin{aligned}
&e_v(\eta r c_0)S(m,k;Sc_0)\\
&=\sum_{\chi\bmod v}
\frac{\overline\chi(\eta r)\tau_v(\chi)}{\varphi(v)}
\sum_{u\bmod g_\chi}^{*}
S^{(S d_\chi,\chi^*)}_{\infty,u/S}
\left(m,w_\chi k;S\sqrt{w_\chi}\,c_0\right).
\end{aligned}
}
\tag{0.10}
\]

This formula proves the `r`-independence of the orbit geometry: `r` appears only in `bar chi(r)`.

There are two further exact repaired facts.

First, the generalized source width cancels from the material-frequency phase modulus. The source modulus is

\[
C_{\rm geom}=S\sqrt{w_\chi}\,c_0,
\]

while the material index is `w_chi k`; G684's explicit CRT parametrization reduces the phase back to the ordinary denominator

\[
\boxed{M=Sc_0=sc.}
\tag{0.11}
\]

Thus one must **not** replace the G838 character modulus by `M w_chi`, `M sqrt(w_chi)`, or any other width-inflated conductor.

Second, at a fixed cusp numerator `u`, the generalized Kloosterman orbit is a congruence-restricted ordinary orbit. If

\[
a_u\equiv c_0\bar u\pmod{g_\chi},
\]

then its common-`k` Fourier transform has the exact Ramanujan-root form

\[
\boxed{
\widehat{\mathcal O}_{M,g_\chi,a_u}(h)
=
\sum_{y\bmod M\atop(y,M)=1\atop y\equiv a_u\,(g_\chi)}
 c_M(A\bar y+B y+h),
}
\tag{0.12}
\]

where `c_M` is the Ramanujan sum. For an odd prime `p|M`:

- if `p\nmid g_chi`, the local factor is the full quadratic-discriminant factor
  \[
  1+p\Big(\frac{h^2-4AB}{p}\Big);
  \]
- if `p|g_chi` and the cusp residue fixes `y=a_u mod p`, the local factor is instead
  \[
  \boxed{c_p(Aa_u^{-1}+Ba_u+h),}
  \tag{0.13}
  \]
  a one-residue affine selector, not a quadratic-character factor.

Summing coherently over the complete cusp numerator packet restores the unrestricted unit root count and hence (0.4). Therefore the top-conductor quadratic character is a theorem-facing object only **after the repaired cusp packet is kept coherent**. Positive separation of cusp labels before this recombination can destroy the clean discriminant structure.

This yields the exact exceptional-orbit classification needed by a successor G887-type theorem:

1. **2-adic primes:** (0.4) is an odd-squarefree formula; the 2-part needs a separate local table.
2. **Primes dividing `AB`:** `h^2-4AB` becomes locally repeated/degenerate; these are genuine algebraic exceptional primes.
3. **Prime-power orbital modulus:** repeated-root/Hensel multiplicities replace the simple Legendre factor; use the exact root-count/Ramanujan formula rather than (0.4).
4. **Fixed cusp primes `p|g_chi`:** one cusp orbit is a restricted affine-root selector (0.13); it is not an independent full-conductor quadratic-character orbit. Coherent cusp recombination repairs it.
5. **Non-coprime pair-orbit moduli / overlap descendants:** clean CRT multiplication can fail and the local conductor must be rebuilt prime by prime.
6. **Diagonal/identity orbit sectors `D x D`, `D x O`, `O x D`:** these are outside the G838 top `O x O` discriminant mechanism and must be estimated separately.
7. **Root classes `h^2=4AB`:** these are finitely many resonant Fourier classes, not a globally degenerate orbit when `(2AB,C)=1`.
8. **`r=r'`:** not exceptional for the discriminant; only the DFI phase is principal.
9. **physical `d=0`:** excluded from the I30 far core used by frozen G837; if reintroduced, the principal common-`q` channel has a separate normalization issue.

The strongest nondegeneracy corridor proved here is therefore:

\[
\boxed{
C\text{ odd squarefree},\quad (2AB,C)=1,
\quad\text{and the full repaired cusp packet kept coherent}.}
\tag{0.14}
\]

On this corridor the top-conductor polynomial `h^2-4AB` is squarefree at every prime factor of `C`, uniformly in `r,r'` and in the repaired character labels.

A crucial limitation remains. Frozen G792 intentionally leaves the one-side operators `f_r^\pm` abstract. Therefore the ancestry does **not** determine a further universal formula expressing

\[
A_{d;\Lambda,\Lambda'},\quad
B_{d;\Lambda,\Lambda'},\quad
C_{d;\Lambda,\Lambda'}
\]

solely in the original physical variables for every `O x O` convolution orbit. Claiming such a formula would require specifying the exact one-side test-function/convolution orbit map that G792 deliberately suppresses. What G886 proves exactly is the repaired dependence theorem: once an `O x O` orbit `(A,B,C)` is fixed, all Route344 character/cusp repairs and both DFI residues propagate according to (0.1)--(0.13), and the discriminant itself is independent of `r,r'`.

This materially changes the next analytic target. A successor theorem should not search for cancellation from a moving `Delta(r,r')`. It must estimate

\[
\boxed{
\frac1{q^2}\sum_{r,r'}^{*}
 e_q((r-r')d)
\Gamma_{\Lambda}(r)\overline{\Gamma_{\Lambda'}(r')}
\sum_h W_{\Lambda,\Lambda'}(h)
\chi_{C_{\Lambda,\Lambda'}}
(h^2-\Delta_{\Lambda,\Lambda'}),
}
\tag{0.15}
\]

with the **phase/character coefficients** supplying the `r,r'` coupling and the quadratic discriminant fixed on each repaired orbital cell.

In other words, G838's notation `Delta_{r,r',d}` should be repaired to a cell-dependent `Delta_{d;Lambda,Lambda'}` unless a future explicit pretrace construction introduces new arithmetic `r`-dependence into the orbital slopes.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Dependency gate and chronology

The task packet explicitly forbids positive use of G824/G830 unless they become frozen before G886's dependency gate.

At the gate:

- G792 RESULT was read-only and hash-valid:
  `de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1`;
- G838 RESULT was read-only and hash-valid:
  `8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1`;
- G824 had become read-only/hash-valid and therefore was legally available, but it is an M2 task and is not used substantively in the I30 derivation;
- G830 still had a writable RESULT and no RESULT.sha256 at the gate, so it was treated only as provisional/unrelated H4 material and was not used positively.

Additional frozen I30 ancestry used positively: G649, G684, G743, G744, G749, G837, G839, G840.

No target averaging is introduced. The inherited I30 core is already downstream of positive second moments, so no erased Mobius/kappa/root-number sign is reused.

---

## 2. Exact repaired one-side arithmetic

Start from frozen G649's one-side DFI block

\[
\mathcal K_{q,r}^{\pm}(d,k;\xi)
=
\sum_{s,c}
\alpha_s^\pm\beta_c^\pm
V_{d,k,q,\xi}^{\pm}(s,c)
 e_q(\pm rsc)
 S(A\bar d,k;sc).
\tag{2.1}
\]

Fix one valuation cell. G684 proves

\[
v=q/(q,sc),\qquad c=h_0c_0,\qquad S=sh_0,
\qquad Sc_0=sc,\qquad(c_0,v)=1.
\tag{2.2}
\]

The residual additive phase is

\[
e_v(\eta r c_0)
\]

for a fixed unit `eta` on the cell. Multiplicative Fourier inversion gives

\[
e_v(\eta r c_0)
=
\sum_{\chi\bmod v}
A_v(\chi;\eta r)\overline\chi(c_0),
\]

\[
A_v(\chi;\eta r)
=
\frac{\overline\chi(\eta r)\tau_v(\chi)}{\varphi(v)}.
\tag{2.3}
\]

For the primitive parent `chi*` with conductor `d_chi`, define

\[
g_\chi=(S,d_\chi),\qquad
w_\chi=d_\chi/g_\chi.
\tag{2.4}
\]

G684's source-legal packet identity is exactly (0.10). In particular the arithmetic orbit

\[
S^{(Sd_\chi,\chi^*)}_{\infty,u/S}
(m,w_\chi k;S\sqrt{w_\chi}c_0)
\]

contains no `r`. All `r`-dependence is in the scalar coefficient (2.3).

After opening the positive pair square, the resulting `r,r'` coefficient therefore has the form

\[
\boxed{
A_v(\chi;\eta r)
\overline{A_{v'}(\chi';\eta' r')}
=
\mathfrak c_{\chi,\chi'}
\overline\chi(r)\chi'(r'),
}
\tag{2.5}
\]

with a fixed scalar `mathfrak c` containing Gauss factors, unit phases and normalizations. The same statement holds on the second repaired I30 side. Multiplying all four packet coefficients gives the exact product-character pair coefficient; no orbital slope acquires an `r` or `r'`.

This is the core repaired map.

---

## 3. Fixed-cusp orbit as a restricted ordinary Kloosterman orbit

G684's explicit CRT lifting proves more than source legality. For a fixed `chi,u`, every ordinary Kloosterman unit `y mod M=Sc0` belongs to exactly one cusp numerator according to

\[
y\equiv c_0\bar u\pmod{g_\chi}.
\tag{3.1}
\]

Therefore, suppressing the fixed multiplier scalar, a fixed-cusp orbit may be represented arithmetically as

\[
\mathcal O_{M,g,a}^{A,B}(k)
=
1_{(k,M)=1}
\sum_{y\bmod M}^{*}
1_{y\equiv a\,(g)}
 e_M(k(A\bar y+B y)).
\tag{3.2}
\]

Its complete common-`k` transform is

\[
\begin{aligned}
\widehat{\mathcal O}_{M,g,a}(h)
&=\sum_{k\bmod M}^{*}
\mathcal O_{M,g,a}(k)e_M(hk)\\
&=\sum_{y\bmod M}^{*}
1_{y\equiv a\,(g)}
\sum_{k\bmod M}^{*}
 e_M(k(A\bar y+B y+h))\\
&=\boxed{
\sum_{y\bmod M}^{*}
1_{y\equiv a\,(g)}
 c_M(A\bar y+B y+h)}.
\end{aligned}
\tag{3.3}
\]

This identity is exact for arbitrary `M` and is the correct repaired replacement for blindly attaching a Legendre symbol to each individual cusp.

When `g=1` and `M=p` is odd prime, the zero condition is

\[
Ay^2+hy+B\equiv0\pmod p,
\tag{3.4}
\]

whose discriminant is `h^2-4AB`. Counting its roots gives G838's prime factor

\[
1+p\Big(\frac{h^2-4AB}{p}\Big).
\tag{3.5}
\]

When `p|g`, `y` is fixed by the cusp condition and the local transform is the affine Ramanujan factor (0.13). Summing the complete cusp packet removes the restriction and returns (3.5).

Thus the repaired cusp labels do not create a new discriminant; they refine the root set before coherent recombination.

---

## 4. Nondegeneracy and exceptional orbits

For the clean odd squarefree factor, the polynomial is

\[
P(h)=h^2-4AB.
\]

A repeated root modulo an odd prime `p` requires a common solution of

\[
P(h)\equiv0,\qquad P'(h)=2h\equiv0\pmod p.
\]

Hence `h=0` and `4AB=0 mod p`. Therefore

\[
\boxed{P\text{ is squarefree mod }p\iff p\nmid 2AB.}
\tag{4.1}
\]

This proves (0.14).

For `A=B=U`, the roots are exactly `h=±2U`. They are distinct modulo every odd `p\nmid U`. The root classes are resonant but not degenerate.

Prime powers require the exact Ramanujan/root-count formula (3.3); an application of a quadratic-character theorem must first separate the squarefree top conductor or prove the needed prime-power analogue.

Primes in `g_chi` are not algebraically bad after coherent cusp recombination, but a theorem that insists on fixing one cusp must treat them as restricted-orbit exceptional primes.

---

## 5. What cannot be derived from G792/G838 alone

G792 deliberately denotes the one-side nonseparable operators by abstract objects `f_r^±`. Its positive square proves the exact channel identity

\[
q^{-2}\sum_{r,r'}e_q((r-r')d)
((f_r^+)^**f_{r'}^+)\boxtimes
((f_r^-)^**f_{r'}^-),
\]

but does not print the arithmetic map from each convolution orbit to a triple `(A,B,C)`.

G838 accordingly writes `A_{r,r',d},B_{r,r',d},C_{r,r',d}` schematically. G886 can now remove the false implication that the Route344 repair itself makes these quantities move with `r,r'`; it does not. But without an explicit choice of the pretrace test/operator convolution, there is no source-legal way to manufacture a universal closed formula for `A,B,C` in the original balanced variables on every generalized `O x O` descendant.

Therefore the exact promoted statement is the dependence theorem (0.1), not an invented physical-variable identity.

A future pair-trace implementation that specifies the test operators may of course produce additional arithmetic `r`-dependence. If so, that dependence must be derived from that new operator, not attributed retroactively to the frozen Route344 Gauss/cusp repair.

---

## 6. Finite diagnostic

`outputs/G886/CHECKER.py` verifies with exact finite arithmetic:

- the repaired same-cusp orbit is represented by the root polynomial `h^2-4AB` after coherent cusp recombination;
- the source width `w_chi` cancels from the material-frequency denominator;
- clean coprime pair-orbit CRT examples reduce to an equal-slope model `S(Uk,Uk;C)`;
- the clean full transform has discriminant `4U^2`;
- on odd squarefree top conductors with `(U,C)=1`, all root classes are simple.

Final diagnostic output:

```text
PASS repaired same-cusp orbit => discriminant square-class h^2-4 9747 orbits
PASS repaired width cancels from material-frequency modulus
PASS clean coprime pair orbit CRT => S(Uk,Uk;C) 38 cases
PASS clean full transform discriminant Delta=4 U^2 203 cases
PASS clean odd squarefree top conductor is locally nondegenerate
G886 EXACT DIAGNOSTICS PASS
```

These computations are diagnostics only; Sections 2--4 contain the exact proofs.

---

## 7. Primary-source audit

The only external source used positively for the repaired cusp geometry was read directly from the local primary TeX:

Sary Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, `outputs/G56/drappeau_src/divtm-siegel.tex`, SHA-256

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

The directly checked source facts are:

- definition of scaling matrices and singular cusps;
- generalized Kloosterman sums for a pair of singular cusps;
- scaling-matrix changes only introduce fixed linear phases in Fourier indices;
- the source Kuznetsov geometric kernel and generalized-cusp framework.

Current-status check on the primary arXiv record `1504.05549`: the current version is **v4**, last revised 11 December 2016, with journal reference *Proc. London Math. Soc.* 114 (2017), 684--732; no withdrawal marker is present.

The stronger restricted-root identity (3.3) is not imported from a theorem: it is deduced from frozen G684's exact CRT lift and finite Fourier orthogonality.

No withdrawn/corrected external theorem is used positively. No Lean/lake. No push.

---

## 8. Claim ledger

| Claim | G886 status |
|---|---|
| G792 exact common-`k` projector and nonseparable `r,r'` positive square | frozen proved input |
| G838 clean common-`k` transform `h^2-4AB` | frozen proved input |
| repaired DFI residue `r` enters Gauss coefficient only | **proved exact from G684 packet formula** |
| repaired generalized Kloosterman orbit depends on `r` | **NO** |
| true repaired discriminant depends on `r,r'` on a fixed orbit cell | **NO; schematic G838 subscript repaired** |
| labelwise clean discriminant | **`Delta=4AB`** |
| source width `w_chi` inflates material discriminant conductor | **NO; exact cancellation** |
| fixed cusp numerator gives unrestricted quadratic character | **NO; restricted Ramanujan root selector** |
| coherent cusp packet restores full quadratic discriminant | **YES / exact** |
| odd squarefree nondegeneracy criterion | **`(2AB,C)=1`** |
| `r=r'` is discriminant exceptional | **NO** |
| 2-adic / prime-power / overlap descendants need separate local treatment | **YES** |
| ancestry determines universal physical formula for every convolution-orbit `(A,B,C)` | **NO; G792 leaves `f_r` abstract** |
| top-conductor I30 character estimate proved | **NO / OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## Bottom line

The requested map exists, but its most important feature is that the frozen repaired arithmetic removes an apparent variable rather than adding one.

The Route344/G684 character/cusp repair sends the common DFI residue into a coherent Gauss-character coefficient. Once a pair orbital cell is fixed, its common-`k` discriminant is

\[
\boxed{\Delta=4AB}
\]

and is independent of `r,r'`. Generalized cusp widths do not enlarge the material conductor. Individual cusp numerators impose congruence restrictions on the quadratic root variable; the full discriminant character is recovered only after the cusp packet is recombined coherently.

Accordingly the next top-conductor theorem should exploit the **joint DFI phase / product-character coefficient against a fixed-on-cell quadratic discriminant trace**, not seek stationary phase from a nonexistent `r -> Delta` motion created by the repair itself.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
