# G1011 RESULT — quarter-conductor composite quadratic trace theorem

Date: 2026-09-01  
Durable logical session: `s_77fe759c8ee985f469c7863e`  
Durable child: `goldbach-g1011-260901`

## Verdict

\[
\boxed{
\textbf{NO FIXED-POWER QUARTER-CONDUCTOR SAVING PROVED;}\\
\textbf{NEW EXACT TWO-SPECTRUM DIAGONAL-RIDGE TRANSFORM + SHARP SELF-DUAL METHOD OBSTRUCTION.}
}
\]

G1011 does **not** close I30.  It does isolate the coprime cross-conductor obstruction more sharply than the previous phrase “a character of modulus `P^4` on a length-`P` interval”.

On the clean cross-conductor Gram sector, let

\[
C_1,C_2=P^{2+o(1)},\qquad (C_1,C_2)=1,
\qquad H=P^{1+o(1)},
\tag{0.1}
\]

with `C_i` odd squarefree, and let `D_i` be locally nondegenerate integer discriminants, `(D_i,C_i)=1`.  Put

\[
f_i(h)=\chi_{C_i}(h^2-D_i),
\qquad
T_{12}:=\sum_h B((h-h_0)/H)f_1(h)f_2(h),
\tag{0.2}
\]

where `B` is one of the physical low-complexity smooth profiles certified by frozen G950.  The same physical `h` is counted once in both factors.

For

\[
K_i(m):=\sum_{x\bmod C_i}f_i(x)e_{C_i}(mx),
\qquad
\Theta(\theta):=\sum_h B((h-h_0)/H)e(-h\theta),
\tag{0.3}
\]

frozen G952's exact finite transform gives

\[
K_i(m)=S(-D_i,-\overline4_i m^2;C_i).
\tag{0.4}
\]

G1011 proves the exact **two-spectrum one-window identity**

\[
\boxed{
T_{12}
=\frac1{C_1C_2}
\sum_{m_1\bmod C_1}\sum_{m_2\bmod C_2}
K_1(m_1)K_2(m_2)
\Theta\!\left(\frac{m_1}{C_1}+\frac{m_2}{C_2}\right).
}
\tag{0.5}
\]

Let

\[
L=C_1C_2,
\qquad
M\equiv m_1C_2+m_2C_1\pmod L.
\tag{0.6}
\]

The map `(m_1,m_2) -> M` is a bijection.  If `\widetilde D` is the CRT lift

\[
\widetilde D\equiv D_1\pmod{C_1},
\qquad
\widetilde D\equiv D_2\pmod{C_2},
\tag{0.7}
\]

then exactly

\[
f_1(h)f_2(h)=\chi_L(h^2-\widetilde D),
\tag{0.8}
\]

and, under the bijection (0.6),

\[
K_1(m_1)K_2(m_2)
=K_L(M)
=S(-\widetilde D,-\overline4_LM^2;L).
\tag{0.9}
\]

Thus (0.5) is not a heuristic factorization: it is exactly the global Fourier expansion

\[
\boxed{
T_{12}
=\frac1L\sum_{M\bmod L}
S(-\widetilde D,-\overline4_LM^2;L)\Theta(M/L).
}
\tag{0.10}
\]

The important new point is the geometry of the support in `(m_1,m_2)`.

For every fixed `A`, G950's smoothness gives

\[
\Theta(\theta)
\ll_A P^{o(1)}H(1+H\|\theta\|)^{-A}.
\tag{0.11}
\]

Consequently, up to a power-small tail, the active two-spectrum set is the oblique ridge

\[
\mathcal R
=\left\{(m_1,m_2):
\left\|\frac{m_1}{C_1}+\frac{m_2}{C_2}\right\|
\lesssim P^{\varepsilon}/H
\right\}.
\tag{0.12}
\]

Since (0.6) is bijective,

\[
\boxed{
|\mathcal R|
\ll P^{o(1)}\frac{L}{H}
=P^{3+o(1)}.
}
\tag{0.13}
\]

Moreover, for a typical fixed `m_1`, there are

\[
\asymp C_2/H=P^{1+o(1)}
\tag{0.14}
\]

compatible `m_2`.  The first local frequency itself still ranges through all `C_1=P^{2+o(1)}` residue frequencies.

This kills the optimistic rectangular picture.  The physical one-count window does **not** produce two independent dual intervals of lengths

\[
C_1/H\asymp P,\qquad C_2/H\asymp P.
\tag{0.15}
\]

It supplies only **one** Fourier localization constraint for **two** local spectra.  Large local frequencies may cancel in the combination `m_1/C_1+m_2/C_2`, leaving the `P^3` ridge (0.12), rather than a `P x P` box of only `P^2` points.

Equivalently, at

\[
L=P^{4+o(1)},\qquad H=P^{1+o(1)}=L^{1/4+o(1)},
\tag{0.16}
\]

the global dual width is

\[
\boxed{L/H=P^{3+o(1)}=L^{3/4+o(1)}.}
\tag{0.17}
\]

This is the sharp quarter-conductor obstruction found by G1011.

Termwise Weil on (0.10) is not merely insufficient; it is worse than direct counting.  Since `(\widetilde D,L)=1`,

\[
|S(-\widetilde D,-\overline4_LM^2;L)|
\ll L^{1/2+o(1)}.
\tag{0.18}
\]

Combining (0.11), (0.17), and (0.18) gives only

\[
|T_{12}|\ll L^{1/2+o(1)}=P^{2+o(1)},
\tag{0.19}
\]

whereas direct counting is

\[
|T_{12}|\ll H=P^{1+o(1)}.
\tag{0.20}
\]

So a completion-plus-Weil argument loses a full power `P` on the quarter-conductor cross row.

There is nevertheless a precise sense in which the obstruction is **locally self-dual**.  Each local conductor has

\[
H=C_i^{1/2+o(1)}.
\tag{0.21}
\]

Thus each factor separately lies at the G952 square-root/self-dual Fourier threshold.  But the physical Gram entry contains one common `h`, not two independent `h` variables.  Fourier expansion therefore gives two local spectra coupled by the single ridge equation (0.12).  Separating the two factors positively by Cauchy gives only

\[
|T_{12}|
\le
\left(\sum_h|B_h||f_1(h)|^2\right)^{1/2}
\left(\sum_h|B_h||f_2(h)|^2\right)^{1/2}
\ll H P^{o(1)},
\tag{0.22}
\]

which is the trivial scale.  Completing one or both factors and then restoring them by Parseval cannot itself generate a power: finite Fourier transform is unitary up to normalization and

\[
\widehat{\widehat f}(x)=C f(-x).
\tag{0.23}
\]

This is a **method-class obstruction**, not an impossibility theorem for a genuinely new arithmetic correlation estimate along the ridge.

A second exact obstruction occurs on the balanced four-prime subfamily

\[
C_1=p_1p_2,\qquad C_2=p_3p_4,\qquad p_j\asymp P,\qquad H\asymp P.
\tag{0.24}
\]

Any standard factor-cancelling `q`-van-der-Corput shift which is a nonzero multiple of one local prime has only

\[
R_j\le H/p_j=O(1)
\tag{0.25}
\]

usable shift multiples.  Thus the factorization into four prime pieces provides no polynomial shift reservoir at the hostile quarter threshold.  G1011's finite checker verifies the exact finite analogue.

The classical Burgess exponent supplies an independent comparison certificate.  Even for an ordinary linear nonprincipal character modulo `L`, the standard bound

\[
\sum_{n\le H}\chi(n)
\ll_r H^{1-1/r}L^{(r+1)/(4r^2)+o(1)}
\tag{0.26}
\]

at `H=L^{1/4}` has ratio to `H`

\[
L^{1/(4r^2)+o(1)},
\tag{0.27}
\]

not a negative power, for every fixed `r`.  This is only a benchmark—the G1011 trace is polynomial and composite—but it confirms that the exact `1/4` location is the classical critical endpoint, not a routine Burgess range.

The current 2026 literature does not repair the ridge interface.  Blomer--Pascadi, arXiv:2607.24311v1, Theorem 1.1, is a two-independent-variable **rectangular** bilinear form

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;c)
\tag{0.28}
\]

and saves `c^{-1/32}` when both intervals have length `\sqrt c`.  Pascadi, arXiv:2511.08445v2, gives stronger Type-II savings on suitably composite moduli, including `c^{-1/12}` for a balanced semiprime at square-root length.  Neither statement is a theorem for (0.5): G1011 has two different local moduli, one common physical coordinate, and the oblique ridge (0.12), or equivalently one square-argument Kloosterman frequency of width `L^{3/4}` in (0.10).  No current source theorem inspected has this input category.

The older diagonal/nuclear-norm warning of G838/G954 remains consistent with the new ridge calculation.  If one artificially duplicates the physical variable as `(h_1,h_2)` and inserts `1_{h_1=h_2}` to manufacture a rectangular bilinear problem, the diagonal matrix has

\[
\|I_H\|_{S_2}=H^{1/2},
\qquad
\|I_H\|_{S_1}=H.
\tag{0.29}
\]

A generic rank-one decomposition therefore costs a factor `H^{1/2}=P^{1/2}` relative to the Hilbert scale.  On a local modulus `c\asymp P^2`, the published savings `c^{-1/32}=P^{-1/16}` and `c^{-1/12}=P^{-1/6}` do not pay this tax.  More importantly, such duplication obscures the exact one-count chronology and is not a legal substitute for a diagonal-preserving theorem.

Accordingly, the minimal successor is now sharper than “prove Burgess at the quarter conductor”.  It is a **ridge-preserving two-spectrum theorem**.  In its clean pointwise model it would prove, for some fixed `\sigma>0`,

\[
\boxed{
\frac1L
\sum_{m_1\bmod C_1}\sum_{m_2\bmod C_2}
K_1(m_1)K_2(m_2)
\Theta\!\left(\frac{m_1}{C_1}+\frac{m_2}{C_2}\right)
\ll H P^{-\sigma},
}
\tag{0.30}
\]

uniformly on the actual clean repaired cross-conductor packet, or prove the corresponding weighted two-spectrum energy estimate over the physical orbital family before any positive separation of the two local spectra.  An equivalent global formulation is a fixed-power estimate for the `L^{3/4}`-length, square-argument Kloosterman trace in (0.10) that uses cancellation unavailable to termwise Weil and does not merely complete back to the original `h` sum.

Because G1007--G1010 had no finished RESULT at the G1011 dependency gate, G1011 does **not** claim that a particular `\sigma` in (0.30) closes the whole physical I30 normalization.  The exact closure exponent must be combined with the final calibrated `q` baseline and actual two-spectrum effective support.  What G1011 establishes is the analytic theorem shape that the coprime quarter-conductor cross rows themselves require.

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Fixed target, one-count, and sign chronology

The target `N` is one fixed adversarial sufficiently large even integer throughout.  No target averaging is introduced.

G1011 works on the cross-conductor Gram coefficient already produced downstream of the inherited positive I30 energy.  It does not resurrect any physical Möbius, `kappa`, root-number, orientation, or DFI sign that an earlier positive norm erased.  The only oscillation manipulated here is the still-present quadratic-character dependence of the common physical `h` coordinate.

The exact one-count chronology is essential:

1. frozen G838/G950 identifies one material/common frequency and, after the second transform, one physical smooth `h` profile;
2. frozen G951 identifies an off-diagonal coprime pair of moving conductors and the CRT product character;
3. G1011 Fourier-expands the two local character factors **without duplicating `h`**;
4. the one `h` sum produces the one ridge factor `Theta(m_1/C_1+m_2/C_2)`;
5. no positive norm is taken until after this exact identity is visible.

Replacing step 3 by two independently windowed `h` sums would count a different object.

---

## 2. Frozen project inputs

The following hashes were recomputed before positive use:

```text
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305  outputs/G950/RESULT.md
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
d6f2e8e389c44fce7c34c8ecefe12257b873ad09a920b16510b710493d65d7f5  outputs/G952/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
367f272b42bf3c5498f6f4b0507a71bbc8e9d7785109c97deb485486ee2b4c56  outputs/G954/RESULT.md
```

Only completed/hash-stable results are used as project theorems.  The task packets G1007--G1010 were read for coordination; at the dependency gate they had no completed `RESULT.md` and no statement from them is used positively.

The imported facts needed here are:

- G838: the physical energy is diagonal in one common base frequency and the second transform produces a one-dimensional quadratic-discriminant trace rather than a dense two-variable Kloosterman form;
- G950: the actual post-transform `h` profile is a compact smooth low-complexity family, so (0.11) is source-legal;
- G951: coprime cross-conductor Gram factors glue by CRT to modulus `L=C_1C_2`, with top geometry `L\asymp P^4`, `H\asymp P`;
- G952: the complete Fourier transform of `chi_C(h^2-D)` is the square-argument Kloosterman sum (0.4);
- G953/G954: positive separation, arbitrary moving vectors, and generic dense-bilinear attachment do not already provide the missing transverse power.

---

## 3. Proof of the two-spectrum diagonal-ridge theorem

Finite Fourier inversion gives

\[
f_i(h)=\frac1{C_i}\sum_{m_i\bmod C_i}K_i(m_i)e_{C_i}(-m_ih).
\tag{3.1}
\]

Insert (3.1) for `i=1,2` into (0.2), interchange finite sums, and recognize the remaining physical `h` sum as `Theta`.  This proves (0.5).

For the CRT map, if

\[
m_1C_2+m_2C_1\equiv0\pmod{C_1C_2},
\]

reduction modulo `C_1` gives `m_1C_2=0 mod C_1`, hence `m_1=0 mod C_1`; similarly `m_2=0 mod C_2`.  Therefore (0.6) is injective, hence bijective by cardinality.

Also

\[
\frac{M}{L}
\equiv \frac{m_1}{C_1}+\frac{m_2}{C_2}\pmod1.
\tag{3.2}
\]

The CRT character identity (0.8) is frozen G951 and follows directly from multiplicativity of Jacobi symbols over coprime moduli.  Taking the complete additive Fourier transform of (0.8), using (3.2), gives (0.9).  Applying frozen G952 to the squarefree modulus `L` yields the final Kloosterman expression in (0.9).

For (0.13), smooth summation by parts gives (0.11).  Restricting to

\[
\|M/L\|\le P^\varepsilon/H
\]

leaves at most

\[
1+2LP^\varepsilon/H
\]

residue classes `M mod L`, and hence exactly the same number of `(m_1,m_2)` pairs by bijectivity.  The complement is power-small after choosing the fixed smoothness order sufficiently large.  This proves the ridge cardinality.

Everything in this section is exact algebra or elementary Fourier analysis; no external theorem is used.

---

## 4. Why the ridge is the sharp obstruction

At the top scale, each local conductor satisfies `C_i/H=P^{1+o(1)}`.  If two independent physical windows existed, one might hope to keep only `P` frequencies on each side.  But there is only one physical window.  Equation (0.5) proves that the actual localization is one codimension-one condition in a space of `C_1C_2=P^{4+o(1)}` frequency pairs, leaving `P^{3+o(1)}` pairs.

That extra factor `P` relative to a hypothetical `P x P` rectangle is not a loose estimate; it is the exact dimension of the missing independent localization.

The obstruction is therefore structural:

\[
\boxed{
\text{two locally self-dual spectra} + \text{one common physical window}
\Longrightarrow \text{one }P^3\text{ diagonal ridge, not a }P^2\text{ rectangle}.
}
\tag{4.1}
\]

A successful theorem must cancel *along that ridge* or exploit additional physical/orbital averaging before the ridge is converted to a positive norm.

---

## 5. Primary/current literature audit

No external theorem is used positively in the proof of Sections 3--4.  The following current primary sources were read to test whether an existing theorem already controls (0.5).

1. **Valentin Blomer and Alexandru Pascadi**, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 July 2026.  Current arXiv record on 1 September 2026 shows v1 and no later correction/withdrawal.  Theorem 1.1 treats arbitrary modulus `c`, two independent interval variables `m,n`, and arbitrary sequences `alpha_m,beta_n`; at `N=sqrt(c)` it saves `c^{-1/32}` over the trivial scale.  This is a rectangular two-variable theorem, not (0.5).
2. **Alexandru Pascadi**, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445v2, revised 21 June 2026.  The current record explicitly says v2 contains revisions and minor corrections following referees' comments; it is not withdrawn.  Its Type-II composite-modulus method saves `c^{-1/12}` for a product of two comparable primes at square-root length.  Again the input is a genuine two-variable bilinear form, not the one-window ridge.
3. **Rena Chu**, *Estimates for short character sums evaluated at homogeneous polynomials*, arXiv:2501.12325v2; J. Lond. Math. Soc. (2) 112 (2025), no. 5, e70351.  The current v2 record says it aligns with the published version.  The theorem is for prime modulus and multidimensional boxes and is nontrivial down to side lengths `p^{1/4+kappa}` for `kappa>0`; it does not give an exact-endpoint one-dimensional composite theorem for (0.2).

These results show that nearby fixed-power cancellation is real, but none supplies the diagonal-ridge operator required here.

---

## 6. Finite diagnostics

`outputs/G1011/CHECKER.py` uses only the Python standard library.  It checks:

1. the exact local Fourier identity `K_i(m)=S(-D_i,-bar4 m^2;C_i)` on several odd squarefree composite moduli;
2. the CRT character identity (0.8) on every residue for one coprime composite pair;
3. the bijection `(m_1,m_2)->M` and exact factorization `K_L(M)=K_1(m_1)K_2(m_2)`;
4. the weighted two-spectrum inversion (0.5) numerically to floating-point precision;
5. a balanced four-prime finite model in which the ridge has exactly the predicted `L/H` scale and is much larger than the hypothetical separate `C_1/H x C_2/H` box;
6. the `H/p=O(1)` factor-cancelling shift depth;
7. the positive Burgess relative exponent `1/(4r^2)` at the exact quarter endpoint.

The diagnostic ends with

```text
G1011 CHECKER PASS
```

These computations are checks only; the identities are proved in Section 3.

---

## 7. Claim ledger

| Claim | Status |
|---|---|
| one fixed adversarial sufficiently large even `N`; no target average | **preserved** |
| physical common `h` counted once | **preserved / frozen G838-G950 input** |
| coprime cross-conductor CRT character collapse | **frozen G951 + independently checked** |
| local quadratic trace Fourier transform is square-argument Kloosterman | **frozen G952 + independently checked** |
| exact two-spectrum identity (0.5) | **NEW proved lemma** |
| `(m_1,m_2)->M` is a bijection and local spectra factor the global spectrum | **NEW proved lemma** |
| active smooth two-spectrum support has size `L/H=P^{3+o(1)}` | **NEW proved scale lemma** |
| physical support is a `P x P` rectangular dual box | **NO / refuted by exact ridge identity** |
| termwise Weil on the quarter-conductor global completion gives a saving | **NO; gives `P^{2+o(1)}` versus trivial `P^{1+o(1)}`** |
| separate positive Cauchy/Parseval creates a fixed power | **NO; equality-scale method obstruction** |
| balanced four-prime factor-cancelling A-process has polynomial shift depth | **NO; only `O(1)` shifts** |
| Blomer--Pascadi 2026 directly applies to the G1011 ridge | **NO; input geometry mismatch** |
| Pascadi v2 balanced-semiprime Type-II theorem directly applies | **NO; input geometry mismatch** |
| current published Chu theorem gives exact quarter-endpoint composite one-variable cancellation | **NO** |
| ridge-preserving two-spectrum fixed-power theorem (0.30) | **OPEN / minimal successor** |
| G1011 closes I30 | **NO** |
| binary Goldbach | **OPEN** |

---

## Bottom line

The cross-conductor quarter wall is now more explicit.  Two top local conductors `C_i~P^2` are individually at the square-root/self-dual length `H~P`, but the physical pair has only one common `h` window.  After exact local Fourier expansion, this single window localizes only the **sum** of the two normalized frequencies.  The result is an oblique family of `P^3` frequency pairs, exactly equivalent by CRT to a modulus-`P^4` square-argument Kloosterman trace of dual width `P^3`.

So the missing theorem is not an ordinary use of two square-root-length bilinear estimates.  It must preserve and exploit cancellation **along the coupled ridge** before positivity, or find additional genuine physical transversality that supplies the missing independent localization.

No such theorem is proved here.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
