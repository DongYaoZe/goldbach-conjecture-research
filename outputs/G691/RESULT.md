# G691 RESULT — Fourier/dispersion audit of the H4 macroscopic sparse-progression selector

Date: 2026-08-31
Durable child: `goldbach-g691-260831`
Logical session: `s_d5610f1720c19e066a48aca5`

## Verdict

**SHARPER STRUCTURAL REDUCTION / GENERIC FOURIER–LARGE-SIEVE NO-GO. No fixed-log deletion of the full H4 aggregate is proved. H4 and Goldbach remain OPEN.**

Starting from the exact G681/Route340 cross-Liouville representation and retaining the fixed adversarial target, every physical sign, one-count selector and the actual Fourier-overlap/root-number kernel, G691 proves four useful facts.

1. The macroscopic progression in the standard-shift variable `M` can be divided by one endpoint exactly. If
   \[
   E'=E+ar,
   \qquad
   M=En',
   \]
   then the physical class `M mod EE'` is equivalent to the **unit progression**
   \[
   \boxed{n'\equiv b_{E'}:=c_2\bar a\pmod{E'}.}
   \tag{691.1}
   \]
   Thus the literal selector modulus drops from `EE'` to one macroscopic endpoint `E'`.
2. This reduction has an exact price: the standard additive shift becomes a growing-affine Liouville factor,
   \[
   \boxed{
   \lambda(M)\lambda(M+c_2r)
   =\lambda(E)\lambda(n')\lambda(En'+c_2r).
   }
   \tag{691.2}
   \]
   Hence “standard shift + huge modulus” and “smaller modulus + growing slope” are two exact coordinates of the same obstruction. Fourier-resolving the selector does not make both difficulties disappear simultaneously.
3. Additive reciprocity removes the fixed-target residue phase from the `r`-oscillation. For `q=E'`,
   \[
   e_q\!\left(h(n'-b_q)\right)
   =e_a\!\left(hc_2\bar E\right)
   e\!\left(\frac{h(an'-c_2)}{aq}\right),
   \tag{691.3}
   \]
   since `q=E+ar≡E mod a`. The first factor is independent of `r`. This is a genuine simplification of any future dispersion theorem, but the second factor still carries the macroscopic reciprocal denominator `E+ar` and is multiplied by the same `r`-dependent Liouville/kernel coefficient.
4. A coefficient-blind dual large sieve cannot by itself provide the required logarithmic saving. In fact, on any unsaved dyadic `r` block, even the optimistic Elliott/Baier ideal sparse-moduli scale `(N+QS)Z` returns the trivial selected-point scale after the legal Cauchy step. The actual G691 coefficient sequence varies with `r`, so the real interface is strictly harder than this optimistic benchmark.

The minimum new **selector-specific** input exposed by G691 is therefore a signed sparse-progression discrepancy theorem for the exact two-Liouville affine sequence and physical kernel. A separate dense two-Liouville term remains at Fourier frequency zero unless another source-legal theorem controls it.

No Chowla conjecture or target averaging is assumed. No sign is reused after a positive norm.

---

## 1. Certified starting coordinate

Work on one cleaned hard ordinary-H4 state after the maintained target-gcd and determinant/gcd deletions. Put

\[
K_0=K/e,
\qquad
T\asymp Y/(dK),
\qquad
\mathfrak S_{d,e}=K_0T^2=Y^2/(d^2eK).
\tag{691.4}
\]

The exact tau-Plancherel packet has endpoints

\[
E'=E+ar,
\qquad
n'=n-kr,
\qquad
kE+an=kE'+an'=c_2,
\tag{691.5}
\]

and determinant

\[
En'-E'n=-c_2r.
\tag{691.6}
\]

After the hostile-certified same-side cleanup,

\[
g=(E,E'),\qquad h=(n,n'),\qquad (g,h)=1,\qquad r=ghs,
\tag{691.7}
\]

with `g,h` restricted to fixed polylogarithmic size and the primitive determinant `s` in the macroscopic surviving region. G681 additionally removed logarithmically large cross gcds before any sign was spent.

On squarefree endpoint support the exact cross-Liouville identity is

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2r),
\qquad M:=En'.
}
\tag{691.8}
\]

For fixed `E,r`, the endpoint equation forces

\[
k\equiv\kappa:=c_2\bar E\pmod a,
\qquad k=\kappa+aj,
\tag{691.9}
\]

and with

\[
q_{E'}:=\frac{c_2-\kappa E'}a
\tag{691.10}
\]

one has

\[
n'=q_{E'}-E'j,
\qquad
M=Eq_{E'}-EE'j.
\tag{691.11}
\]

Let `V_{E,r}(j)` denote the actual pulled-back physical Fourier-overlap/localizer/root-number coefficient. G691 never replaces it by a free sign sequence.

**Classification:** inherited hostile-certified/candidate structural input plus exact algebra; no new analytic theorem is used here.

---

## 2. Exact modulus drop: `EE'` to `E'`

Equation (691.11) says that the `M` variable lies in one class modulo `EE'`. But `M=En'`, and the physical class has a simpler exact description.

From (691.10),

\[
a q_{E'}=c_2-\kappa E'\equiv c_2\pmod{E'}.
\]

Because the inherited masks give `(a,E')=1`,

\[
\boxed{q_{E'}\equiv c_2\bar a\pmod{E'}.}
\tag{691.12}
\]

Therefore

\[
\boxed{n'\equiv b_{E'}:=c_2\bar a\pmod{E'}.}
\tag{691.13}
\]

Conversely, every `n'` in the physical interval satisfying (691.13) may be written as `q_{E'}-E'j` for an integer `j`; the inherited support on `k=\kappa+aj` then selects the same physical `j` window. Thus this is an equivalence, not a relaxation.

The target class is a reduced residue class. Indeed, if a prime divided both `n'` and `E'`, then the endpoint equation

\[
kE'+an'=c_2
\]

would force that prime to divide `c_2`, contradicting `(E',c_2)=1`. Hence

\[
\boxed{(n',E')=1.}
\tag{691.14}
\]

This means additive detection modulo `E'` and multiplicative-character detection modulo `E'` are both exact options.

### The exact price

Dividing the standard-shift coordinate by `E` changes the Liouville geometry:

\[
\lambda(M)=\lambda(E)\lambda(n'),
\]

so

\[
\boxed{
\lambda(M)\lambda(M+c_2r)
=\lambda(E)\lambda(n')\lambda(En'+c_2r).
}
\tag{691.15}
\]

On the selected progression, `En'+c_2r=E'n`, so (691.15) is exactly the original four endpoint signs after complete multiplicativity. Away from the selected class, however, the ambient second factor is the growing affine form `En'+c_2r`.

Thus the modulus drop is **not** a free analytic gain. It trades the standard-shift pair for a growing-slope pair.

**Classification:** `proved_lemma`.

---

## 3. Exact additive Fourier decomposition

Transport the physical `j` weight to a smooth/compact ambient weight `W_{E,r}(x)` in the variable `x=n'`, with the understanding that only the exact physical support is used after the progression projector. Define

\[
F_{E,r}(x)
:=\lambda(E)\lambda(x)\lambda(Ex+c_2r)W_{E,r}(x).
\tag{691.16}
\]

Then the physical inner packet is exactly

\[
P_{E,r}
=\sum_{x\equiv b_q\ (q)}F_{E,r}(x),
\qquad q=E'.
\tag{691.17}
\]

Additive orthogonality gives

\[
\boxed{
P_{E,r}
=\frac1q\sum_{h\bmod q}e_q(-hb_q)
\sum_xF_{E,r}(x)e_q(hx).
}
\tag{691.18}
\]

No absolute value has been taken and every physical arithmetic sign remains inside `F`.

### Zero frequency versus sparse discrepancy

Split

\[
P_{E,r}=P^{(0)}_{E,r}+D_{E,r},
\tag{691.19}
\]

where

\[
P^{(0)}_{E,r}
=\frac1q\sum_xF_{E,r}(x)
\tag{691.20}
\]

and

\[
D_{E,r}
=\frac1q\sum_{\substack{h\bmod q\\h\ne0}}
 e_q(-hb_q)
\sum_xF_{E,r}(x)e_q(hx).
\tag{691.21}
\]

The zero frequency is not automatically small. The ambient `x` interval has roughly `q` times as many points as the selected progression, so the factor `1/q` restores the same natural point count. Controlling (691.20) still requires arithmetic cancellation in the dense growing-affine two-Liouville sequence.

The genuinely selector-specific obstruction is therefore (691.21).

**Classification:** `proved_lemma`; analytic estimates for both pieces are `open`.

---

## 4. Additive reciprocity removes the target phase from `r`

Since `b_q≡c_2\bar a mod q`, the standard reciprocity identity

\[
\frac{\bar a}{q}+\frac{\bar q}{a}
\equiv\frac1{aq}\pmod1
\tag{691.22}
\]

gives

\[
e_q(-hc_2\bar a)
=e_a(hc_2\bar q)
 e\!\left(-\frac{hc_2}{aq}\right).
\tag{691.23}
\]

But

\[
q=E'=E+ar\equiv E\pmod a,
\]

hence `\bar q≡\bar E mod a`. Combining the two Fourier phases yields the exact formula

\[
\boxed{
 e_q\!\left(h(x-b_q)\right)
 =e_a(hc_2\bar E)
  e\!\left(\frac{h(ax-c_2)}{a(E+ar)}\right).
}
\tag{691.24}
\]

The first factor is independent of `r`. Thus the fixed Goldbach target does **not** create an additional erratic `r`-phase after reciprocity. All nontrivial `r` dependence lies in the reciprocal denominator `E+ar`, the Liouville factor `\lambda(Ex+c_2r)`, the support, and the physical kernel.

This is useful theorem-interface cleanup. It does not itself create cancellation because the coefficient multiplying the reciprocal phase depends on the same `r`.

**Classification:** `proved_lemma`.

---

## 5. Parseval certificate: Fourier detection alone is only residue-class energy

For fixed `q` and any finite sequence `A_x`, put

\[
S_h=\sum_xA_xe_q(hx).
\]

Exact finite Fourier orthogonality gives

\[
\boxed{
\frac1q\sum_{h\bmod q}|S_h|^2
=\sum_{u\bmod q}
\left|\sum_{x\equiv u\ (q)}A_x\right|^2.
}
\tag{691.25}
\]

Therefore applying Cauchy in `h` after (691.18) merely bounds the target progression by the positive energy of **all** residue classes. No Liouville sign survives as a usable one-point cancellation input after this positive norm unless an additional arithmetic theorem is inserted.

This is the finite-group analogue of the earlier tau-large-sieve no-free-lunch in G647, now in the actual sparse-progression coordinate.

**Classification:** `proved_lemma`.

---

## 6. Even an ideal sparse-moduli large sieve does not give the missing log

This section is a **no-go benchmark**, not an invocation of an unproved theorem.

Stephan Baier's primary paper *The large sieve with sparse sets of moduli* records the classical bound

\[
(N+Q^2)Z
\]

and discusses Elliott's ideal sparse-moduli scale

\[
\boxed{(N+QS)Z,}
\tag{691.26}
\]

where `S` is the number of moduli. Baier proves general bounds under distribution hypotheses, but (691.26) itself is presented as the optimistic/conjectural benchmark. G691 deliberately grants this best-case scale to test whether a coefficient-blind large sieve could possibly solve the physical selector.

Take one unsaved dyadic `r` block of cardinality `S` and fix `E`. Split the sign of `r` if necessary. The moduli are

\[
q_r=E+ar.
\tag{691.27}
\]

They are distinct. On a block `|r|\asymp R`, after orienting the endpoints one has

\[
q_r\gg aR,
\tag{691.28}
\]

so in particular the macroscopic modulus size `Q` is not smaller than the number of available `r` values except by the already explicit support sparsity. Let `J` denote the selected progression length. The ambient `x` interval has length

\[
N_x\asymp QJ.
\tag{691.29}
\]

Now make two **optimistic simplifications** that favor the large sieve:

1. pretend all `r` use the same coefficient sequence, although the real `F_{E,r}` depends on `r` through `\lambda(Ex+c_2r)` and the physical kernel;
2. grant the ideal energy bound (691.26).

Cauchy applied to the Fourier expansion has coefficient-square mass

\[
\sum_{r}\sum_{h\bmod q_r}\frac1{q_r^2}
\asymp \frac{S}{Q}.
\tag{691.30}
\]

For a 1-bounded sequence, `Z\asymp N_x\asymp QJ`. The ideal large-sieve energy would therefore give at best

\[
\begin{aligned}
\left|\sum_rP_{E,r}\right|
&\ll
\left(\frac SQ\right)^{1/2}
\bigl((QJ+QS)(QJ)\bigr)^{1/2}\\
&=oxed{\bigl(SQJ(J+S)\bigr)^{1/2}}.
\end{aligned}
\tag{691.31}
\]

The trivial selected-point scale is `SJ`. Their squared ratio is

\[
\boxed{
\frac{Q(J+S)}{SJ}.
}
\tag{691.32}
\]

Since the physical geometry gives `Q\gg S` on a genuine dyadic `r` block, (691.32) is bounded below by a positive constant and in the natural full block is at least of order one. There is **no fixed negative power of `log N`** available from this architecture. If the actual masks make `S` logarithmically smaller, that sparsity itself is already the required arithmetic saving and should be proved directly rather than attributed to the large sieve.

The original standard-shift `M` coordinate has modulus `EE'`, which is larger; its coefficient-blind Fourier large-sieve ledger is strictly worse. Thus the exact modulus drop of Section 2 is the favorable Fourier coordinate, and even there the ideal generic large sieve is critical.

The actual Baier theorem is weaker/more conditional than the ideal benchmark and, crucially, requires one common coefficient sequence across the moduli. G691 has a different `r`-dependent two-Liouville/kernel sequence for every modulus. Hence no positive Baier attachment is claimed.

**Classification:** generic Fourier/dual-large-sieve architecture = **NO FIXED-LOG GAIN**; this is a rigorous scale comparison conditional only on the stated optimistic benchmark, not a theorem that no arithmetic-specific dispersion can succeed.

---

## 7. Why primitive-determinant grouping does not remove the selector

Route331 writes

\[
g=(E,E'),\qquad h=(n,n'),\qquad r=ghs.
\tag{691.33}
\]

Two exact observations matter.

First,

\[
g=(E,r)
\tag{691.34}
\]

because `E'=E+ar` and `(a,E)=1`. Likewise,

\[
h=(n,r)
\tag{691.35}
\]

because `n'=n-kr` and `(k,n)=1`.

Thus `g` is an outer `(E,r)` quantity, but `h` depends on `n`, hence on the inner `j` (or `x`) coordinate. Consequently

\[
s=\frac{r}{gh}
\tag{691.36}
\]

is **not** a pure outer `(E,r)` parameter in the reversed sparse-progression coordinate. Grouping by exact primitive determinant before summing the progression requires an additional `j`-dependent gcd selector.

Second, after the hostile cleanup `g,h` are only polylogarithmic. Splitting them exactly costs only the already budgeted logarithmic bookkeeping, but it changes a macroscopic `r` by at most polylogarithmic factors. It does not turn `E'` into a small modulus. On the live primitive-determinant bulk, `s` is still macroscopic.

So primitive determinant grouping remains useful structural bookkeeping, but it does not by itself supply the missing Fourier cancellation.

**Classification:** `proved_lemma` / no-free-lunch for naive outer-`s` grouping.

---

## 8. Regrouping by the modulus returns the old growing-affine correlation

There is another exact commuting diagram.

Group first by `E'`. For a selected `x=n'`,

\[
k=\frac{c_2-ax}{E'}
\tag{691.37}
\]

is fixed. As `E` varies in the physical class `E\equiv E' mod a`, write

\[
r=\frac{E'-E}{a}.
\tag{691.38}
\]

Then

\[
En'+c_2r=E'n,
\qquad
n=\frac{c_2-kE}{a}.
\tag{691.39}
\]

Hence the inner outer-family sum becomes, exactly, a growing-affine two-Liouville correlation in `E` (or `r`):

\[
\lambda(E)\lambda\!\left(\frac{c_2-kE}{a}\right)
\tag{691.40}
\]

with the original physical kernel transported along the same family.

Therefore attempting to make the modulus common before Cauchy simply reassembles the Route308/G647 growing-coefficient correlation. This is the other side of the coordinate trade in Section 2.

**Classification:** `proved_lemma`; no new analytic saving.

---

## 9. Sign-spending audit of the natural dispersion moves

The physical sign is exact before any positive norm. The following common moves are legal but do not create reusable signs.

- **Cauchy in `h`:** by (691.25), replaces the target class by positive residue-class energy. One cannot then invoke the original `\lambda(x)` sign as if it remained a linear sum.
- **Cauchy in `r`:** spends the outer endpoint sign `\lambda(E)` on a fixed-`E` slice and creates correlations between the two `r`-dependent factors `\lambda(Ex+c_2r_1)` and `\lambda(Ex+c_2r_2)`. This is a new arithmetic correlation, not a free large-sieve coefficient.
- **Cauchy in `x`:** squares out `\lambda(x)` and leaves a positive moment of the second affine Liouville factor.
- **Full Parseval:** gives (691.25), exactly the unsaved progression energy unless a new arithmetic estimate is inserted.

Thus a successful dispersion argument must use the Liouville arithmetic **inside** the `E,r,h,x` family before the corresponding sign is erased.

---

## 10. Sharpened minimum new theorem

Let `Omega_{d,e}` be the exact cleaned physical `(E,r)` family and let `W_{E,r}` be the transported G647/G681 kernel. Put

\[
q=E',\qquad b_q=c_2\bar a\pmod q,
\]

\[
F_{E,r}(x)=\lambda(E)\lambda(x)\lambda(Ex+c_2r)W_{E,r}(x).
\]

Define the exact sparse discrepancy

\[
\boxed{
\Delta_{E,r}
:=
\sum_{x\equiv b_q\ (q)}F_{E,r}(x)
-\frac1q\sum_xF_{E,r}(x).
}
\tag{691.41}
\]

By (691.18),

\[
\Delta_{E,r}
=\frac1q\sum_{h\ne0}
 e_a(hc_2\bar E)
 \sum_xF_{E,r}(x)
 e\!\left(\frac{h(ax-c_2)}{aq}\right).
\tag{691.42}
\]

### Weakest exact selector theorem

A direct successor sufficient for the **selector discrepancy** is: for some fixed `eta>0`, uniformly in every hard fixed target/state,

\[
\boxed{
\sum_{(E,r)\in\Omega_{d,e}}
\Delta_{E,r}
\ll
\mathfrak S_{d,e}(\log N)^{-\eta},
}
\tag{691.43}
\]

with all physical endpoint masks, root-number/kappa factors and the actual Fourier-overlap kernel retained.

This is weaker and more specialized than a generic sparse-progression Chowla theorem. It is also genuinely arithmetic: Sections 5–6 show that coefficient-blind Fourier/large-sieve energy cannot furnish it automatically.

### Robust sufficient BDH-type version

A stronger but reusable theorem would give a fixed-log saving in the corresponding second moment of `\Delta_{E,r}` over the exact determinant family, strong enough that one final Cauchy in `(E,r)` yields (691.43). Such a theorem must allow the `r`-dependent Liouville affine factor and physical kernel; a standard large sieve for one fixed sequence is insufficient.

### Dense zero-frequency term

Even (691.43) does not by itself bound the full physical aggregate. One must also control

\[
\boxed{
\sum_{(E,r)\in\Omega_{d,e}}
\frac{\lambda(E)}{E'}
\sum_x\lambda(x)\lambda(Ex+c_2r)W_{E,r}(x)
}
\tag{691.44}
\]

with a compatible fixed-log saving, unless another source-legal argument removes it. Equation (691.44) is a **dense growing-affine two-Liouville** problem rather than a sparse-selector problem.

Thus G691 separates the remaining H4 theorem interface into two logically distinct arithmetic inputs:

1. dense averaged affine two-Liouville cancellation (zero Fourier frequency);
2. signed sparse-progression discrepancy (nonzero Fourier frequencies).

No current theorem is asserted to supply either exact physical statement.

---

## 11. Exact finite diagnostic

A local exact/finite diagnostic checked 94,787 affine configurations generated from coprime `a,E,E'` data and verified simultaneously:

- the endpoint integrality conditions;
- `En'-E'n=-c_2r`;
- `M+c_2r=E'n`;
- the full `M mod EE'` selector;
- the reduced selector `n'≡c_2\bar a mod E'`;
- the reciprocity identity (691.24) for every finite Fourier frequency in the sampled cases.

A further 189,574 finite checks verified the exact Fourier delta identity on selected and off-class points.

These computations are diagnostic only; Sections 2–4 are direct algebraic proofs.

A separate numerical scale check confirmed the algebra of the ideal-large-sieve ratios in Section 6; it is not evidence for an infinite arithmetic estimate.

---

## 12. Claim classification

| Claim | G691 status |
|---|---|
| exact G681 two-Liouville standard-shift packet | **assumed valid per task / independently algebra-checked** |
| `M mod EE'` selector reduces to `n'≡c_2 a^{-1} mod E'` | **proved_lemma** |
| selected class is a unit class | **proved_lemma** |
| modulus reduction keeps standard shift unchanged | **NO; exact trade (691.15)** |
| additive Fourier expansion (691.18) | **proved_lemma** |
| reciprocity phase cleanup (691.24) | **proved_lemma** |
| fixed-target residue still oscillates independently in `r` after reciprocity | **NO** |
| Fourier Cauchy/Parseval alone gives saving | **NO; exact residue-energy identity** |
| classical/ordinary sparse large sieve closes selector | **NO** |
| even Elliott/Baier ideal `(N+QS)Z` benchmark forces fixed-log saving | **NO; scale-saturates on physical dyadic blocks** |
| exact primitive determinant `s` is an outer `(E,r)` variable after reversal | **NO; `h=(n,r)` depends on inner coordinate** |
| grouping by `E'` removes both selector and growing slopes | **NO; it reassembles growing-affine two-Liouville correlation** |
| fixed-log bound for exact physical H4 aggregate | **OPEN** |
| H4 | **OPEN** |
| Goldbach | **OPEN** |

---

## 13. Provenance

Project sources read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G691.md`, SHA-256 `c6dbd9d99d267aa0a641cb36366633443649cb239bc5151951342892d9547eab`;
- `tasks/G691_PROMPT.txt`, SHA-256 `d6a0f1992a75998bed0c6fee2df9d61a6ba739a79b79e7f1b1a49942deb17ee8`;
- Route331, SHA-256 `32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae`;
- candidate Route340, SHA-256 `2bcca8b5f1ba00a3b042d2589a4b6724efca8defb9ec08156c220c709a9a21d6`;
- G681 RESULT, SHA-256 `2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d`;
- G647 RESULT, SHA-256 `0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b`;
- G668 RESULT, SHA-256 `b38c3d166c3a15a32529c789dda56621f4bb6dbcd64ead4bb66d91db984e2318`.

Parallel G690's RESULT/TRACE was deliberately **not** read; G691 was carried out independently of that sibling attack.

Primary literature read directly for the large-sieve benchmark:

- Stephan Baier, *The large sieve with sparse sets of moduli*, primary TeX `literature/baier_sparse_large_sieve_0508417/sparse1.tex`, SHA-256 `ba99bc4457271d44286d4455e83b4a3a770efd7039a6e0a7f0bec08379ccbfcb`. The paper states the classical `(N+Q^2)Z` inequality, discusses Elliott's ideal `(N+QS)Z` sparse-moduli conjectural scale, and proves its own conditional/general sparse-moduli bounds. G691 does **not** treat the ideal scale as a theorem; it is deliberately used as an optimistic no-go benchmark.

No external theorem is used positively to prove a new H4 cancellation estimate.

## Bottom line

The macroscopic selector is more structured than Route340's `EE'` notation initially suggests:

\[
M=En',\qquad n'\equiv c_2\bar a\pmod{E'}.
\]

This exact factorization and the reciprocity identity remove one layer of cosmetic difficulty. But they also expose the genuine conservation law of the obstruction:

\[
\boxed{
\text{standard two-Liouville shift + modulus }EE'
\quad\longleftrightarrow\quad
\text{growing-affine two-Liouville + modulus }E'.
}
\]

Generic Fourier orthogonality, determinant grouping and coefficient-blind sparse/dual large sieve do not break this trade. The next theorem must exploit the Liouville arithmetic jointly with the varying determinant/modulus family **before** a positive norm spends the relevant sign. The sharp selector-specific target is the signed discrepancy (691.43), with the dense zero-frequency term (691.44) handled compatibly.

**H4 remains OPEN. Goldbach remains OPEN.**
