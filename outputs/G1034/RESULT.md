# G1034 RESULT — hostile synthesis of the Wave37 A0 reductions

Date: 2026-09-01
Durable child: `goldbach-g1034-260901`
Logical session: `s_d931220413a7b0a54bea40f0`

## Verdict

\[
\boxed{\textbf{HOSTILE SYNTHESIS PASS WITH SCOPE REPAIRS; ONE CANONICAL A0 TARGET}}
\]

G1034 audits G975, G976, G977, and G983 together against the frozen literal A0 ancestry. The four reductions are mutually compatible once their stages are separated correctly. They do **not** prove the missing A0 estimate. They do identify the exact theorem class that remains and rule out several overclaims.

The final canonical object is still the literal fixed-target G917 scalar, but G976's finite resonance basis is a useful exact change of coordinates. Let

\[
L=\log N,\qquad Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=P/Q_0,
\]

on a maintained compact strict U1 equality cell. For bounded nonzero physical `c`, bounded `e|k`, and

\[
\mathcal X_{e,c}(N)
=
\sum_j\int
\mathcal C_{j,1}(ea_1;r_1p_1)
\overline{\mathcal C_{j,2}(ea_2;r_2p_2)}
 e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
 d\nu^{\rm phys}_{j,e,c,N},
\tag{1034.1}
\]

retain literally the G917 determinant shell

\[
a_2r_1p_1-a_1r_2p_2=cn,
\qquad (a_1,a_2)=1,
\qquad 0<|k|=|ec|=O(1).
\tag{1034.2}
\]

No arbitrary material coefficient or arbitrary measure is allowed in (1034.1). The physical Poisson factors are

\[
\boxed{
\mathcal C_i(h;q)
=\frac{F_i}{q}\widehat W_i(hF_i/q).
}
\tag{1034.3}
\]

The prime-residual A0 chronology has no free physical sign left: `kappa(1)=1`, the residual Möbius pair is `+1`, and the root-number phase has already been used to reconstruct the reciprocal kernel and then paired with its conjugate. None may be reused after positivity.

Let `alpha_E` be the generic conditioned constant projection with no unconditioned odd prime dividing the bounded quotient. Define

\[
\operatorname{rad}_E(c)
:=\prod_{\substack{p\mid c\\ p>2,\ p\text{ unconditioned}}}p.
\tag{1034.4}
\]

The frozen one-prime means give exactly

\[
\frac{p/(p-1)}{p^2/(p^2-1)}=1+\frac1p,
\]

so

\[
\boxed{
\mathfrak A_E(c)
=\alpha_E
\prod_{p\mid\operatorname{rad}_E(c)}\left(1+\frac1p\right)
=\alpha_E
\sum_{d\mid\operatorname{rad}_E(c)}\frac1d.
}
\tag{1034.5}
\]

For every squarefree `d` occurring in these bounded quotient layers define the exact physical resonance moment

\[
\boxed{
\mathcal M_d(N)
:=
\sum_{\substack{(e,c)\in\mathcal K_N\\ d\mid c}}
\mathcal X_{e,c}(N).
}
\tag{1034.6}
\]

Then the literal G917 A0 scalar has the exact finite normal form

\[
\boxed{
\mathcal A_0(N)
=(\alpha_E-1)\mathcal M_1(N)
+
\alpha_E
\sum_{\substack{d\in\mathcal D_N\\d>1}}
\frac{\mathcal M_d(N)}d,
}
\tag{1034.7}
\]

where `#D_N=O(1)` because the physical quotient `c=O(1)` on a fixed compact cell. This is an exact change of basis, not an estimate and not a probabilistic covariance.

The **canonical A0 theorem target** is therefore simply

\[
\boxed{
\left|
(\alpha_E-1)\mathcal M_1(N)
+
\alpha_E
\sum_{\substack{d\in\mathcal D_N\\d>1}}
\frac{\mathcal M_d(N)}d
\right|
\ll
Q_0P\,L^{-4-\delta}
}
\tag{1034.A0}
\]

for some fixed `delta>0`, uniformly for every sufficiently large fixed adversarial even `N` and every maintained compact strict U1 cell. Every `M_d` in (1034.A0) contains the complete literal physical data of (1034.1); no target average and no coefficient-uniform positive replacement is permitted.

Equation (1034.A0) is exactly G917.A0 rewritten in its finite principal-resonance basis. It is weaker than demanding separate bounds for all `M_d`, all `c`, or all `(e,c)`. It is the one theorem target G1034 recommends to the parent.

\[
\boxed{\textbf{A0 remains OPEN. U1 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Status gate: what G1034 is and is not certifying

At the G1034 dependency gate:

- G975 had `RESULT.md` but no `RESULT.sha256` and was writable;
- G976 had `RESULT.md`/`TRACE.md` but no `RESULT.sha256` and was writable;
- G977 had `RESULT.md` but no `RESULT.sha256` and was writable;
- G983 was read-only with a matching SHA sidecar.

Therefore G975--G977 are treated as **provisional planning evidence**, not as frozen premises. G1034 independently rederives the portions of their claims that are promoted below from frozen/hash-valid G583, G703, G819, G820, G864, G916, G917, G918, G919, G924, G974, and G983.

All of those positive inputs were rehashed and found read-only with matching sidecars before use.

No new external analytic theorem is used positively in G1034. In particular, G975's comparisons with modern complete-Kloosterman bilinear bounds are not needed for the canonical A0 synthesis and are not promoted here. Hence G1034 has no new literature theorem interface requiring a fresh positive source import.

Fixed adversarial `N` is retained throughout. No target averaging. No Lean/lake. No push.

---

## 2. Zero-shift audit: correct lemma, wrong object if called A0

G975's zero-shift observation is correct on the prime-residual physical scale, but its scope must be stated carefully.

In an earlier opened material energy, suppose

\[
h_2r_1p_1=h_1r_2p_2,
\tag{1034.8}
\]

with `r_i~R` prime, `p_i~G` prime, and `|h_i|\ll H L^B`. On the strict range below `7/12`, after a fixed polylogarithmic collar one has

\[
r_i>|h_j|,
\qquad
p_i>|h_j|r_k.
\tag{1034.9}
\]

If `p_1!=p_2`, primality and (1034.9) would force `p_1` to divide one of `h_1,r_2,p_2`, impossible. Hence `p_1=p_2`. Cancelling gives `h_2r_1=h_1r_2`; the same size/primality argument gives `r_1=r_2`, then `h_1=h_2`.

Thus the reopened zero shift is exactly diagonal:

\[
\boxed{
 h_2r_1p_1=h_1r_2p_2
 \Longrightarrow
 (h_1,r_1,p_1)=(h_2,r_2,p_2).
}
\tag{1034.10}
\]

**Scope repair.** Literal G917 A0 already assumes

\[
0<|k|=O(1).
\]

Therefore (1034.10) does **not** diagonalize the A0 theorem target. It only removes the `k=0` collision family if one moves earlier and reopens an energy which contains zero shift. The substantive A0 object is the bounded **nonzero** determinant shift (1034.2).

So the claims

> “A0 zero shift is diagonal, therefore A0 is diagonal”

or

> “the G975 zero-shift lemma supplies the missing A0 saving”

are rejected.

**Classification:** proved exact arithmetic lemma; not an A0 closure.

---

## 3. Finite bounded-c resonance compression: PASS

G976's algebraic compression survives independent audit.

Frozen G703 gives at an unconditioned odd prime

\[
m_p(0)=\frac{p^2}{p^2-1}
\quad(p\nmid c),
\qquad
m_p(1)=\frac p{p-1}
\quad(p\mid c).
\]

Their exact ratio is

\[
\frac{m_p(1)}{m_p(0)}=\frac{p+1}{p}.
\]

Factoring all generic means into `alpha_E` proves (1034.5), and inserting it into

\[
\mathcal A_0=\sum_{e,c}(\mathfrak A_E(c)-1)\mathcal X_{e,c}
\]

proves (1034.7) by finite divisor expansion.

The Hermitian involution of G917 gives

\[
\mathcal X_{e,-c}=\overline{\mathcal X_{e,c}},
\]

and `d|c` is even under `c -> -c`; hence every complete oriented `M_d` is real after pairing. This provides a real finite basis, not an antisymmetric cancellation.

The finite dimension is itself a no-go against a coefficient-free logarithm. Since `#D_N=O(1)`, a finite Fourier transform, a finite covariance matrix, or a change of basis can modify norms only by cell-dependent constants. It cannot produce an `N`-dependent negative power of `log N` by orthogonality alone.

Moreover frozen G916 already closes the centered A1 modes by a fixed power, and G918 deletes genuinely nonprincipal bounded/polylogarithmic material modes. The high local variance is summable because the relative one-prime variance is

\[
\frac{2}{p^2(p-1)}\asymp p^{-3}.
\]

Thus the remaining local arithmetic issue really is the finite principal vector (1034.6), not a growing Euler-fluctuation family.

**Classification:** exact algebra PASS; no analytic saving follows automatically.

---

## 4. Actual Poisson coefficient: general canonical resonance

The actual physical coefficient is not an arbitrary `c_h`; frozen G864/G917 give (1034.3). On a fixed oriented Stage-A cell, after all same-scale smooth factors are retained, the one-sided material sum has canonical continuum limit

\[
\boxed{
\mathcal P_{\sigma,e,W}[U](s)
:=
\int_0^\infty
\widehat W(\sigma e x)U(x,s)\,dx.
}
\tag{1034.11}
\]

For a divisor state `d|a`,

\[
H^{-1}
\sum_{\substack{a>0\\d\mid a}}
\widehat W(\sigma e a/H)U(a/H,s)
=
\frac1d\mathcal P_{\sigma,e,W}[U](s)
+O(dH^{-1}L^C).
\tag{1034.12}
\]

This is the correct universal form of the principal material resonance.

The full two-sided Poisson identity

\[
\sum_{h\in\mathbb Z}\widehat W(h/H)=0
\]

is real but does not force (1034.11) to vanish. Stage A is oriented and uses a same-scale test `U`; the relevant pairing is not the constant test. The opposite orientation is the Hermitian conjugate, so the complete pair is a real part rather than an antisymmetric zero.

Frozen G918 gives the exact Ramanujan version of the same phenomenon: after `d|a`, a unit additive frequency modulo `D` is power-small unless `D|d`; when `D|d`, it becomes principal and yields the `1/d` main in (1034.12). Those resonant divisor states reconstruct the constant projection `A_E(c)` which A1 subtracts. They cannot be discarded and then reused as a second A0 cancellation.

**Classification:** frozen proved input plus exact synthesis; no free Poisson logarithm.

---

## 5. G983 Mellin residue: valid explicit witness, not a universal cell constant

G983's new one-sided Mellin identity is correct for the bare profile. If `W` is compactly supported away from zero and

\[
M_{-1}(W):=\int_0^\infty W(t)\frac{dt}{t},
\]

then for fixed positive integers `e,d` and `lambda -> 0+`,

\[
\boxed{
\lambda
\sum_{\substack{a\ge1\\d\mid a}}
\widehat W(ea\lambda)
=
-\frac{i}{2\pi e d}M_{-1}(W)+O_W(\lambda).
}
\tag{1034.13}
\]

For the concrete G583 dyadic cutoff

\[
w(x)=\chi(x)-\chi(2x),
\]

the telescoping substitution gives exactly

\[
M_{-1}(w)=\log2.
\]

Hence the bare one-sided mean is

\[
-\frac{i\log2}{2\pi e}+O(\lambda).
\]

Opening the primitive gcd projector on two bare symmetric copies gives

\[
\boxed{
\lambda^2
\sum_{(a_1,a_2)=1}
\widehat w(ea_1\lambda)
\overline{\widehat w(ea_2\lambda)}
=
\frac{3(\log2)^2}{2\pi^4e^2}
+O\!\left(\lambda\log\frac1\lambda\right).
}
\tag{1034.14}
\]

The positive constant follows from

\[
\sum_d\frac{\mu(d)}{d^2}=\frac1{\zeta(2)}=\frac6{\pi^2}.
\]

This is a strong explicit **method witness**: the actual Poisson coefficient, bare two-sided zero mean, and primitive gcd projector do not imply a universal material contraction.

But G1034 narrows the wording of the conclusion. A theorem-facing Stage-A cell generally contains the same-scale factor `U(a/H,s)`. Its canonical resonance is (1034.11), not universally the number `-i log2/(2 pi e)`. The `log 2` value is the exact G583 bare-profile / `U=1` witness and proves that no coefficient-blind material-only theorem can force every normalized resonant matrix coefficient to vanish.

Therefore G1034 rejects the overclaim

> “every physical Stage-A A0 cell has universal Mellin main `-i log2/(2 pi e)` or the universal positive rank-one constant (1034.14).”

What is universal is the **operator form** (1034.11); G983 supplies an explicit nonzero legal profile showing that this operator class has no structural zero.

G983 itself correctly stops short of a lower bound for the full A0 scalar. G1034 preserves that guardrail.

---

## 6. Joint Poisson / central-dual audit: PASS as a representation, NO free gain

The core G977 calculation is independently supported by frozen G974/G864 geometry.

Write one literal material factor on a smooth cell as

\[
B_i(h;q_i)=H_i^{-1}\phi_i(h/H_i),
\qquad
\phi_i=\widehat W_i U_i.
\tag{1034.15}
\]

If the determinant delta is opened coherently before separating the two copies, ordinary Fourier inversion and Poisson summation give

\[
\sum_{h_1,h_2}
B_1(h_1)\overline{B_2(h_2)}
\delta(h_2q_1-h_1q_2-ecn)
=
\int_{\mathbb R}
S_1(-tq_2)\overline{S_2(-tq_1)}e(-tecn)dt,
\tag{1034.16}
\]

with

\[
S_i(\theta)=
\sum_{m\in\mathbb Z}
\widehat\phi_i(H_i(m-\theta)).
\tag{1034.17}
\]

The exact critical identity

\[
HQ_0=P
\tag{1034.18}
\]

implies that the central determinant-dual packet, after `u=Pt`, becomes

\[
\boxed{
\frac1P
\int_{\mathbb R}
\widehat\phi_1(\lambda_1u)
\overline{\widehat\phi_2(\lambda_2u)}
 e(-ec\nu u)du
}
\tag{1034.19}
\]

up to arbitrary-power smooth tails, with `lambda_i,nu~1` on the compact cell.

Thus (1034.19) is a fixed Archimedean cross-correlation. There is no `N`-growing frequency in the central packet and no Fourier identity forcing it to vanish. This is precisely consistent with frozen G974's stronger scale statement

\[
HRG=P,\qquad R^2G^2=N,
\]

which makes the entire Stage-A determinant, reciprocal phase and Poisson kernel a fixed compact normalized operator.

Similarly, Parseval gives

\[
\int_0^1|S_i(\theta)|^2d\theta
=
\sum_h|B_i(h)|^2
\asymp H_i^{-1}\|\phi_i\|_2^2.
\tag{1034.20}
\]

This is the already-paid Poisson material energy. Counting it as a second `H^{-1}` or an extra logarithm would double-count the normalization.

Hence the coherent Poisson representation is useful for locating the principal channel, but a positive coefficient-only large sieve after (1034.16) cannot close A0 from Fourier structure alone.

**Classification:** exact/coherent representation PASS; claimed free positive gain REJECTED.

---

## 7. No-go chronology: canonical firewall

G1034 consolidates the Wave37 no-go statements into one chronology.

### 7.1 Local A1 dispersion cannot be reused

Frozen G916 proves centered A1 because the actual smooth material coefficient equidistributes divisor classes around their uniform main, and that main is exactly the subtracted `A_E(c)`. In A0 there is no second centered subtraction. Reapplying the same BV theorem reconstructs the principal resonance.

\[
\boxed{\text{A1 dispersion controls deviation from the main; A0 is the main.}}
\]

### 7.2 Nonprincipal Ramanujan/Poisson cancellation cannot be reused

G918 deletes nonresonant modes. The modes that escape are exactly those made principal by physical divisor/projector states; their `1/d` densities reconstruct `A_E(c)`. They are A0, not an error term.

### 7.3 Full two-sided Poisson zero mean cannot be reused

The live theorem uses oriented same-scale tests. The relevant functional is (1034.11), generally nonzero. Opposite orientations give conjugation, not antisymmetry.

### 7.4 Primitive-gcd Möbius is not a second stochastic sign

The auxiliary `mu(d)` in

\[
1_{(a_1,a_2)=1}
=\sum_{d|a_1,d|a_2}\mu(d)
\]

is an exact pre-positive projector. It may remain coherent in a future signed theorem. If it is restored by its positive `d^{-2}` envelope, its sign has been spent and cannot later be reclaimed. The physical residual Möbius pair in A0 is already `+1`.

### 7.5 Root-number and kappa signs are already spent

Literal G917 A0 has `kappa(1)=1`; the normalized root number has already reconstructed the reciprocal phase and then paired with its conjugate. Neither can be used again.

### 7.6 `c <-> -c` is Hermitian, not antisymmetric

\[
X_{e,-c}=\overline{X_{e,c}},
\]

so the pair contributes twice a real part. No forced sign cancellation exists.

### 7.7 Standard circle/spectral off-diagonal control is not enough

Frozen G919/G974 show that if one undoes Stage A to recover a discrete arithmetic trace, the physical divisor resonances produce the principal/identity orbit. Replacing that orbit by its CRT density reconstructs A0. Making the minor/off-diagonal spectrum tiny while estimating the identity orbit separately leaves the obstruction intact.

### 7.8 Reverse Poisson is a reassembly, not a gain

Frozen G924 returns the pre-split packet exactly to `qb+nf=N`. The sparsity ratio is the same `H^{-1}` already present in Poisson. It cannot be charged twice.

These firewalls rule out the advertised free-cancellation architectures without proving that the signed physical A0 scalar is large.

---

## 8. Relation of the Wave37 successor routes to the canonical target

The four Wave37 routes live at different stages and should not be conflated.

### G976 / G977 / G983: A0-stage representations

- G976 changes the finite arithmetic basis of the exact A0 scalar.
- G977 changes the material/determinant-dual representation and isolates the fixed principal Archimedean kernel.
- G983 supplies an explicit nonzero Mellin/rank-one witness showing that material-only positive contraction has no structural zero.

All three point back to the same canonical theorem (1034.A0): cancellation must come from the **outer fixed-target physical state covariance**, not from a coefficient-free transformation of the material coordinate.

### G919 / G974: earlier resonant relative-trace formulation

Undoing Stage A can make an arithmetic trace available, but the principal resonant family must remain signed before its CRT/identity collapse. A proof of the G919/G974 signed resonant-major theorem plus the matching minor theorem would imply (1034.A0). It is an earlier-stage implementation of the same unresolved covariance, not a free alternative main term.

### G924 / G975: stronger pre-Cauchy bypass

A coefficient-specific theorem preserving `H^{-1/2}` before the destructive Irving/Stage-A splits would bypass A0 entirely and reach `beta<7/12`. G975's sparse determinant restriction proposal is one possible analytic language for that stronger theorem.

The zero-shift diagonal lemma helps only with the reopened diagonal. The hard nonzero determinant family remains. No current certified theorem proves the pre-Cauchy `H^{-1/2}` gain.

Therefore G924/G975 are **stronger bypass architectures**, not the canonical minimal A0 theorem.

---

## 9. Canonical theorem target in operator language

For theorem engineering, (1034.A0) may be read as follows.

Before any new positive norm, retain simultaneously:

- fixed adversarial even `N`;
- literal determinant shell (1034.2);
- exact one-count measure and semiprime factorization;
- residual primes, giant primes and hard prime;
- exact physical Poisson coefficients (1034.3), or equivalently their principal operators (1034.11) after certified nonresonant cleanup;
- the slow reciprocal phase in (1034.1);
- bounded `(e,c)` layers;
- the exact primitive-gcd projector if its sign is to be used;
- local conditioned projectors and the finite principal quotient-resonance coefficient (1034.7);
- no physical sign that has already been erased upstream.

Then prove the one aggregate scalar estimate (1034.A0). Cancellation may occur across `e,c,d`, smooth cells, residual/giant/hard-prime states, or the complete principal Archimedean kernels. No separate fibrewise theorem is required.

This is the weakest theorem that directly closes the present Stage-A A0 interface.

---

## 10. Independent diagnostics

`outputs/G1034/checker.py` is standard-library only. It independently checks:

1. prime-residual zero-shift diagonalization under explicit size guardrails;
2. the local ratio `m_p(1)/m_p(0)=1+1/p`;
3. the exact transformation from the direct bounded-`c` scalar to the finite resonance-moment formula (1034.7) for arbitrary signed rational sample masses;
4. the exact U1 exponent identities `HRG=P`, `R^2G^2=N`, and `HQ0=P`;
5. the algebraic value of G983's bare-profile primitive rank-one constant from `M_-1(w)=log 2` and `1/zeta(2)=6/pi^2`.

Passing output:

```text
G1034 HOSTILE DIAGNOSTICS PASS
zero_shift_cases 729
local_ratio_checks 5
resonance_transform_checks 8
scale_identity_checks 9
bare_rank_one_constant 0.007398483172640793
finite checks are diagnostic only
```

The finite checks are diagnostic only. The promoted infinite statements have the exact derivations above or are imported from the frozen/hash-valid project inputs stated in Section 1.

---

## 11. Claim ledger

| Claim | G1034 hostile verdict |
|---|---|
| G975/G976/G977 whole RESULTs | **PROVISIONAL at dependency gate; not promoted wholesale** |
| G983 RESULT | **frozen/hash-valid input** |
| reopened prime-residual `k=0` family is diagonal | **PASS / independently proved** |
| literal G917 A0 includes `k=0` | **NO; A0 has `0<|k|=O(1)`** |
| zero-shift diagonalization closes A0 | **REJECTED** |
| local ratio `m_p(1)/m_p(0)=1+1/p` | **PASS exact** |
| finite bounded-c resonance normal form (1034.7) | **PASS / independently proved** |
| finite resonance basis itself supplies a log | **NO** |
| high local variance gives a growing logarithmic reservoir | **NO; summable** |
| centered A1 / nonprincipal low modes remain the A0 obstruction | **NO; already closed/deleted upstream** |
| actual oriented Poisson resonance is the operator (1034.11) | **PASS / frozen + exact synthesis** |
| full two-sided Poisson zero mean kills A0 | **NO** |
| G983 bare Mellin residue (1034.13) | **PASS** |
| G583 bare value `M_-1(w)=log 2` | **PASS exact** |
| primitive bare rank-one constant (1034.14) | **PASS** |
| the `log 2` constant is universal for every Stage-A cell | **REJECTED; general cell is U-dependent** |
| coherent central-dual kernel is fixed Archimedean scale | **PASS / consistent with frozen G974** |
| positive Poisson/large-sieve energy contains a second `H^-1` | **NO / double count** |
| primitive-gcd Möbius may be reused after positive restoration | **NO** |
| physical residual Möbius / root number / kappa supplies a new A0 sign | **NO** |
| `+c/-c` cancels antisymmetrically | **NO; Hermitian real aggregation** |
| standard circle/spectral minor theorem alone closes A0 | **NO; principal resonance reconstructs A0** |
| reverse Poisson gives a free sparsity saving | **NO; exact reassembly** |
| canonical theorem (1034.A0) | **OPEN / weakest direct A0 target** |
| pre-Cauchy `H^-1/2` bypass | **OPEN / stronger alternative** |
| Stage-A A0 | **OPEN** |
| U1 | **OPEN** |
| Goldbach | **OPEN** |

---

## Parent-facing statement

> **G1034 canonical Wave37 A0 synthesis.** The Wave37 reductions are compatible after stage/scope repair. The reopened prime-residual zero shift is exactly diagonal, but literal G917 A0 has `0<|k|=O(1)`, so this only cleans an earlier `k=0` energy and does not diagonalize A0. The bounded quotient local factor admits the exact finite principal-resonance expansion `A_E(c)=alpha_E sum_{d|rad_E(c)}1/d`; hence, with `M_d=sum_{d|c}X_{e,c}`, the complete literal A0 scalar is exactly `(alpha_E-1)M_1+alpha_E sum_{d>1}M_d/d`. Because `c=O(1)`, this is an O(1)-dimensional change of basis and yields no logarithm by itself. The actual Poisson coefficient has a genuine principal one-sided operator `P_{sigma,e,W}[U]=int_0^infty hat W(sigma e x)U(x)dx`; the full two-sided zero mean kills nonprincipal modes but not this same-scale resonance. G983's exact `M_-1(w)=log 2` and positive primitive rank-one constant are valid bare-profile witnesses proving there is no universal material-only contraction, but `log 2` is not a universal theorem-facing Stage-A cell constant when the physical same-scale test `U` is present. Joint Poisson puts the central determinant-dual packet on fixed Archimedean scale and positive Parseval sees only the already-paid `H^-1` material energy. A1/BV, Ramanujan nonresonance, primitive positive restoration, root number, residual Möbius, Hermitian orientation, standard circle minors, and reverse Poisson may not be reused to claim another saving: each either has already reconstructed the A0 principal main or has been spent by positivity. Therefore the one canonical direct theorem is the fixed-target aggregate physical covariance `(1034.A0)`, retaining the literal G917 one-count/determinant/Poisson/phase data until the principal-resonant outer-state cancellation is obtained. G919/G974 are earlier signed relative-trace formulations of the same obstruction; G924/G975 propose a stronger pre-Cauchy `H^-1/2` bypass. None is presently proved. A0, U1, and Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
