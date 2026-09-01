# G726 RESULT — hard-prime/slope character covariance: exact CRT tensor kernel and arithmetic-main obstruction

Date: 2026-08-31  
Durable child: `goldbach-g726-260831`  
Logical session: `s_379b079e610b449af85939b2`

## 0. Verdict

\[
\boxed{\textbf{SHARPENED NEGATIVE / NEW EXACT CRT-TENSOR NO-GO; NO }J=7\textbf{ DELETION.}}
\]

G726 attacks the maintained prescribed-`J=7` U1 linear frontier at the point requested by the task: retain the hard-prime character/root-number packet **before positivity**, allow covariance across distinct hard-prime moduli and observable slopes, and keep the nonuniform affine singular-series local main explicit.

The main new result is an exact cross-modulus calculation. For distinct hard primes `n_1,n_2`, the nonprincipal Gauss/root-number transform does **not** create a genuinely new mixed character kernel. It tensorizes. After the exact per-modulus reassembly

\[
K_n(x)=e_n(-Nx)+\frac1{n-1},
\]

the two-modulus kernel is simply

\[
K_{n_1}(x_1)\overline{K_{n_2}(x_2)}.
\]

If the residue pair `(x_1,x_2)` is identified by CRT with a unit `u\pmod {n_1n_2}`, then the genuinely oscillatory product is the **linear additive character**

\[
\boxed{
 e_{n_1}(-Nu)e_{n_2}(Nu)
 =e_{n_1n_2}\!\bigl(N(n_1-n_2)u\bigr).
}
\tag{0.1}
\]

The remaining three terms are one-modulus additive characters or a constant. Thus complete CRT summation produces Ramanujan sums, not Kloosterman sums. There is no inverse `\bar u` and no literal kernel of the form

\[
S(am,b;n_1n_2)=\sum_{u\bmod n_1n_2}^{*}e_{n_1n_2}(amu+b\bar u).
\]

This matters because the strongest fresh source found in the raid, Blomer--Pascadi (2026), gives a fixed-power saving for bilinear forms with Kloosterman sums even at square-root length. The tempting scale coincidence

\[
n_1n_2\asymp P^2,
\qquad
\sqrt{n_1n_2}\asymp P
\]

is real, but the **literal G726 kernel is not their Kloosterman kernel**. No source-legal transform from the physical modulus-dependent slope packet to their theorem was found.

A second exact obstruction is that the affine low-prime arithmetic main commutes with the hard-prime character coordinate. For bounded nonzero affine parameter `c_0` and every low Ramanujan modulus `d<n`,

\[
\boxed{c_d(c_0n)=c_d(c_0).}
\tag{0.2}
\]

Hence the hostile-certified constant material projection

\[
\mathfrak A_{\mathcal P}(c_0)-1
\]

is coherent in the hard-prime modulus. Character centering in `n` does not algebraically remove it. The zero-mode obligation remains the signed physical volume `X_{c_0}`; a theorem that only kills nonprincipal/hard-character modes still does not close Stage A.

Therefore G726 finds no fixed `L^{-\sigma}`, `\sigma>0`, in the fully restored `J=7` packet. The exact character algebra supplies `\sigma=0`, and the promising 2026 Kloosterman theorem is presently a **near-match only**, not a positive attachment.

The surviving theorem is narrower than before: one needs a genuinely coefficient-specific signed covariance across the **modulus-dependent physical slope packets** (or a legal transform that first creates a nonseparable Kloosterman kernel) while separately retaining/cancelling the affine constant local main. Ordinary positive independent-modulus large sieve, CRT character tensorization, and low-mode character centering do not do this.

**Goldbach remains OPEN.**

---

## 1. Maintained `J=7` target

Write

\[
L=\log N,
\qquad Q_0=N^{1/2},
\qquad P=N^\beta,
\qquad \frac9{16}<\beta<\frac7{12}.
\]

On the hostile-certified U1 equality range one also has

\[
H=N^{\beta-1/2},\qquad
R=H^2,\qquad
G=N^{3/2-2\beta},
\qquad RG=Q_0,\quad HRG=P.
\]

Route335 certifies that the completely restored no-extra-cancellation `J`-packet has scale

\[
|\mathcal U_J^{\rm eq}|
\ll N L^{(5-J)/2+o(1)}.
\tag{1.1}
\]

Thus for `J=7`,

\[
|\mathcal U_7^{\rm eq}|
\ll N L^{-1+o(1)}.
\tag{1.2}
\]

Any genuinely new signed factor

\[
L^{-\sigma},\qquad \sigma>0,
\tag{1.3}
\]

in the fully restored original linear packet would suffice to make this component `o(N/L)`.

The task is therefore logarithmically delicate but conceptually sharp: **one fixed negative power of `log N` is enough**.

Classification: hostile-certified project input from Route335/G673.

---

## 2. Exact one-modulus character/root-number coordinate

Fix a hard prime `n\asymp P` with `(n,N)=1`. Let `A_n(\rho)` be the exact physical amplitude on an observable rational slope `\rho`, including the deterministic prescribed-`J` one-count, smooth/localizer, Möbius/`\kappa`, target and root-number chronology required by the maintained packet.

Aggregate only at the final residue observable:

\[
B_n(x):=\sum_{\rho\bmod n=x}A_n(\rho),
\qquad x\in\mathbb F_n^\times.
\tag{2.1}
\]

The exact nonprincipal Gauss/root-number identity is

\[
\frac1{n-1}
\sum_{\chi\ne\chi_0}
\tau(\overline\chi)\chi(y)
=e_n(y)+\frac1{n-1}.
\tag{2.2}
\]

Hence, with

\[
K_n(x):=e_n(-Nx)+\frac1{n-1},
\tag{2.3}
\]

the physical nonprincipal linear term is

\[
\boxed{
\mathcal L_n
=\sum_{x\in\mathbb F_n^\times}B_n(x)K_n(x).
}
\tag{2.4}
\]

Equivalently, after removing the uniform residue mean from `B_n`,

\[
\mathcal L_n
=\sum_x B_n^\circ(x)e_n(-Nx).
\tag{2.5}
\]

Route335/G673 already certifies that this transform by itself yields no fixed logarithm: it is an exact change of coordinates and the dual norm pays back the apparent proportional subtraction gain.

G726 now asks whether **different hard moduli** can interact before one returns to a positive direct-sum norm.

Classification: exact inherited identity, independently rechecked in `check_g726.py`.

---

## 3. New exact lemma: distinct hard moduli tensorize

Let `p,q\asymp P` be distinct hard primes with `(pq,N)=1`. For units

\[
x_p\in\mathbb F_p^\times,
\qquad
x_q\in\mathbb F_q^\times,
\]
let `u\in(\mathbb Z/pq\mathbb Z)^\times` be their CRT lift:

\[
u\equiv x_p\pmod p,
\qquad
u\equiv x_q\pmod q.
\tag{3.1}
\]

The exact cross-modulus root-number kernel is simply

\[
\boxed{
\mathcal K_{p,q}(x_p,x_q)
:=K_p(x_p)\overline{K_q(x_q)}.
}
\tag{3.2}
\]

Expanding (2.3),

\[
\begin{aligned}
\mathcal K_{p,q}
={}&e_p(-Nu)e_q(Nu)
+\frac1{q-1}e_p(-Nu)
+\frac1{p-1}e_q(Nu)
+\frac1{(p-1)(q-1)}.
\end{aligned}
\tag{3.3}
\]

The first term has the exact CRT form

\[
\begin{aligned}
 e_p(-Nu)e_q(Nu)
&=\exp\!\left(2\pi iNu\left(-\frac1p+\frac1q\right)\right)\\
&=\boxed{e_{pq}\!\bigl(N(p-q)u\bigr)}.
\end{aligned}
\tag{3.4}
\]

Thus every term in (3.3) is either

1. a linear additive character on the CRT unit variable;
2. a one-factor linear additive character; or
3. a constant.

There is **no inverse CRT variable**.

If one completes over all units `u\pmod{pq}`, then (3.4) gives the Ramanujan sum

\[
\sum_{u\bmod pq}^{*}e_{pq}(N(p-q)u)
=c_{pq}(N(p-q)),
\tag{3.5}
\]

not a Kloosterman sum.

This is not a soft theorem-interface mismatch. It is an exact algebraic identity for the literal centered reciprocal/root-number kernel.

### Character-side formulation

Using normalized root numbers, the same statement is the tensor identity

\[
\mathcal K_{p,q}(x_p,x_q)
=\frac{\sqrt{pq}}{(p-1)(q-1)}
\sum_{\substack{\chi\ne\chi_0\ (p)\\\psi\ne\psi_0\ (q)}}
\varepsilon(\overline\chi)\overline{\varepsilon(\overline\psi)}
\chi(x_p)\overline{\psi(x_q)}.
\tag{3.6}
\]

The transform is the tensor product of the two one-modulus Fourier transforms. Merely replacing `(\chi,\psi)` by the corresponding CRT character modulo `pq` does not create new orthogonality; it only relabels the same tensor basis.

### Consequence

A theorem whose only new step is

\[
\text{separate hard-modulus character transforms}
\longrightarrow
\text{CRT relabeling}
\longrightarrow
\text{Cauchy/positive norm}
\]

cannot supply the missing logarithm. The only place for new cancellation is the **physical coefficient family across different moduli/slopes**, or an additional analytic transform which changes the kernel before positivity.

Classification: **new proved exact lemma**.

---

## 4. Why the 2026 critical Kloosterman theorem does not attach literally

A fresh primary-source search found a highly relevant new theorem:

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026), Theorem 1.1.

For a modulus `c`, intervals of length at most `M\le c`, and arbitrary complex coefficients, they prove a nontrivial bound for

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c).
\tag{4.1}
\]

In the critical square-root range the paper records a power saving over the two classical critical bounds; the abstract states a `c^{-1/32}` saving in that range.

This is exceptionally strong for G726's desired purpose: a fixed power saving would be vastly more than the required fixed logarithm.

There is also a seductive scale match. If two hard primes are combined,

\[
c=pq\asymp P^2,
\qquad \sqrt c\asymp P.
\tag{4.2}
\]

However (3.3)--(3.5) show that the literal G726 cross-hard-prime kernel is **not** (4.1). Its complete CRT kernel is additive/Ramanujan, while (4.1) requires

\[
S(am,n;c)=\sum_{v\bmod c}^{*}e_c(amv+n\overline v).
\tag{4.3}
\]

The missing inverse `\bar v` is not a cosmetic detail; it is the arithmetic source of the Kloosterman cancellation.

One could try to manufacture (4.3) by a further Poisson/completion/reciprocity transform in a physical slope or semiprime variable. G726 did not find an exact transformation that simultaneously satisfies all of the following:

1. produces a **single common unit variable** `v` with both `v` and `\bar v` in the phase;
2. keeps the deterministic `J=7` one-count and modulus-dependent physical coefficients rather than replacing them by arbitrary independent boxes after a destructive triangle inequality;
3. retains the fixed adversarial Goldbach target;
4. separates the zero frequency without discarding the affine singular-series arithmetic main;
5. restores the physical hard-prime/slope families with only logarithmic, not polynomial, loss.

Therefore Blomer--Pascadi 2026 is classified here as a **high-value near-match / successor source**, not a theorem used positively.

The scale coincidence (4.2) is worth preserving for future work, but it is not yet a legal attachment.

---

## 5. Exact arithmetic-main commutation with hard characters

The task specifically requires retaining the nonuniform affine local main.

On a nonzero-shift affine cell, after the material gcd descent,

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad (a_1,a_2)=1,
\qquad c_0=k/e\ne0,
\tag{5.1}
\]

and the prime-residual geometry is

\[
A p_1-Bp_2=c_0 n,
\qquad
A=a_2r_1,
\quad B=a_1r_2.
\tag{5.2}
\]

The hostile-certified singular series has a divisor/Ramanujan expansion whose nontrivial low modes include

\[
\frac{\mu^2(d)c_d(c_0n)}{\phi(d)^2}.
\tag{5.3}
\]

For every fixed low `d<n` with `(d,n)=1`, multiplication by the hard prime does not change the Ramanujan gcd:

\[
(c_0n,d)=(c_0,d),
\]

hence

\[
\boxed{c_d(c_0n)=c_d(c_0).}
\tag{5.4}
\]

Thus the low arithmetic mode is coherent across the hard-prime family.

More sharply, Route359 gives the exact finite low-prime constant material projection

\[
\boxed{
\mathfrak A_{\mathcal P}(c_0)
=2
\prod_{\substack{\ell\in\mathcal P\\\ell\mid c_0}}
\frac\ell{\ell-1}
\prod_{\substack{\ell\in\mathcal P\\\ell\nmid c_0}}
\frac{\ell^2}{\ell^2-1}.
}
\tag{5.5}
\]

Stage A contains

\[
\boxed{
\sum_{c_0}
\bigl(\mathfrak A_{\mathcal P}(c_0)-1\bigr)X_{c_0}.
}
\tag{5.6}
\]

Since `\mathfrak A_{\mathcal P}(c_0)` has no hard-character variable, the character transform and the low-prime constant projector **commute**: hard-modulus Fourier analysis may rewrite `X_{c_0}`, but it cannot algebraically delete the prefactor in (5.6).

Consequently a character large sieve that controls only nonprincipal hard-character modes is insufficient even if it were perfect. It must be supplemented by a genuine signed estimate for the physical zero mode `X_{c_0}` or by an exact opposite physical component.

This is the G726 form of the Route359 obstruction.

Classification: (5.4) **proved elementary identity**; (5.5)--(5.6) hostile-certified input; commutation conclusion **proved algebraic reduction**.

---

## 6. Why ordinary and asymptotic large-sieve interfaces do not give the extra log

Conrey--Iwaniec--Soundararajan, *Asymptotic Large Sieve* (arXiv:1105.1176), recalls the classical primitive-character large sieve in the form

\[
\sum_{q\le Q}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum_{m\le M}a_m\chi(m)\right|^2
\le (Q^2+M)\sum_{m\le M}|a_m|^2,
\tag{6.1}
\]

and its bilinear consequence after Cauchy/Mellin separation.

This is exactly the kind of **positive independent-modulus** interface which Route335 already records as critical for `J=7`.

There are two G726-specific reasons it does not become a new signed theorem merely by changing vocabulary to an asymptotic large sieve:

1. the physical slope sequence is not a single modulus-independent coefficient sequence `a_m`; the exact aggregate `B_n(x)` changes with hard modulus `n` through one-count/gcd/localizer and fixed-target support;
2. applying (6.1) requires the absolute square. Once that positive direct-sum norm is formed, the cross-`n` phase/sign information G726 is trying to exploit has already been erased.

The asymptotic large sieve can be dramatically sharper for special fixed arithmetic sequences, but no checked theorem in that framework accepts the literal modulus-dependent prescribed-`J=7` slope family with the affine local main and yields a coefficient-specific negative covariance of the required size.

Therefore G726 does not import an asymptotic-large-sieve theorem positively. The source is a theorem-interface comparison only.

---

## 7. Relation to the exact phase-collapse warning

G706 proves that on a **same-hard-prime live affine incidence**

\[
h_2q_1-h_1q_2=kn
\tag{7.1}
\]

the two physical reciprocal phases collapse to

\[
\boxed{e\!\left(-\frac{Nk}{q_1q_2}\right),}
\tag{7.2}
\]

a slow phase independent of the hard prime `n`.

This prevents a false interpretation of G726's cross-modulus calculation.

- Before imposing the same-`n` affine incidence, distinct-modulus root-number kernels tensorize as in Section 3.
- After imposing the same-`n` affine incidence, the hard-prime reciprocal phase disappears as a high-frequency source by (7.2).

Thus there is no hidden stage at which the existing reciprocal phase can simply be counted twice: first as cross-modulus character oscillation and again as an affine Kloosterman oscillation.

Any successful future theorem must create a genuinely new coupled transform of the **remaining coefficient geometry**, not reuse the already-spent reciprocal/root-number phase.

Classification: hostile-certified G706 input plus chronology audit.

---

## 8. What a successful theorem must now look like

G726 does not prove that cross-hard-prime cancellation is impossible. It proves that the most immediate character-algebra mechanisms do not generate it.

A sufficient successor theorem may take one of three forms.

### 8.1 Direct signed hard-modulus covariance

For the exact physical prescribed-seven-window packet, prove for some fixed `\sigma>0`

\[
\boxed{
\left|
\sum_{n\asymp P\atop n\ {m prime}}
\lambda_n
\sum_{x\in\mathbb F_n^\times}
B_n^\circ(x)e_n(-Nx)
\right|
\le
L^{-\sigma}	imes
(\text{Route335 restored baseline}),
}
\tag{8.1}
\]

with the actual hard-prime weight `\lambda_n`, one-count, slope and fixed-target dependence retained.

This theorem must exploit arithmetic correlation of the **modulus-dependent** family `B_n`, not just character orthogonality.

### 8.2 Legal Kloosterman lift

Construct an exact transform of the physical two-hard-prime/slope packet into a bilinear Kloosterman form to which Blomer--Pascadi 2026 applies, with restoration cost only `L^{O(1)}`. The transform must display and separately handle its zero frequency. If the nonzero modes receive the source's fixed-power saving, that would be far more than enough for `J=7`.

The unresolved issue is the algebraic construction of the Kloosterman inverse variable, not theorem strength.

### 8.3 Arithmetic-main + fluctuation joint theorem

Prove simultaneously that

\[
\sum_{c_0}(\mathfrak A_{\mathcal P}(c_0)-1)X_{c_0}
\]

and the singular-series-centered remainder have a fixed-log gain, possibly by a common signed transform before either component is separated into a positive norm.

A theorem which only treats nonconstant character/Kloosterman modes is not enough because (5.6) survives.

---

## 9. Exact finite diagnostics

`outputs/G726/check_g726.py` verifies for many small prime pairs and targets:

1. the exact one-modulus Gauss/root-number reassembly;
2. the CRT identity (3.4);
3. the full four-term centered cross-kernel identity (3.3);
4. complete unit summation of the additive-additive term equals the Ramanujan sum `c_{pq}(N(p-q))`;
5. the low-mode coherence identity `c_d(c_0n)=c_d(c_0)` whenever `(d,n)=1`;
6. the scale identity `\sqrt{P^2}=P` used only for the Blomer--Pascadi near-match comparison.

The diagnostic is finite evidence only. Sections 2, 3 and 5 are algebraic proofs.

---

## 10. Source and provenance ledger

### Frozen / hostile-certified project inputs

- `00_RESEARCH_PROTOCOL.md` — fixed-target/no-average/sign chronology protocol.
- `synthesis/PARENT_ROUTE_335_hostile_certified_U1_linear_and_literal_diagonal_barriers.md` — `J=7` linear threshold and exact root-number reassembly frontier.
- `synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md` — exact arithmetic-main / singular-series-centered split.
- `synthesis/PARENT_ROUTE_359_hostile_certified_U1_stageA_constant_projection.md` — nonzero constant material projection.
- `outputs/G646/RESULT.md` — affine singular-series arithmetic-main obstruction.
- `outputs/G688/RESULT.md` — explicit low-prime constant projection and coherence.
- `outputs/G706/RESULT.md` — exact same-modulus reciprocal phase collapse.
- `outputs/G707/RESULT.md` — exact one-sided positive slope-prime diagonal.

### Provisional planning evidence only

- `outputs/G687/checker.py` and `fs2011.txt` were inspected only as provisional Wave30 evidence. No G726 promoted conclusion depends on unfinished G687.

### Primary literature read directly

1. V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026), especially Theorem 1.1 and the square-root-range discussion. Used **only as a no-match / successor comparison**, not as a positive input.
2. J. B. Conrey, H. Iwaniec, K. Soundararajan, *Asymptotic Large Sieve*, arXiv:1105.1176 (2011), introduction equations (1.4)--(1.9). Used **only as a large-sieve interface comparison**.
3. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), especially Theorem 3.3, read from the local primary-source copy `outputs/G687/fs2011.txt`. Used **only as provisional comparison context**; no positive G726 step imports it.

No withdrawn/corrected result is used positively. No GRH input. No target averaging. No Lean/lake. No push.

---

## 11. Claim classification

| Claim | G726 status |
|---|---|
| `J=7` needs any fixed extra `L^{-sigma}`, `sigma>0` | **hostile-certified input** |
| exact one-modulus root-number reassembly | **inherited exact / rechecked** |
| distinct-modulus root-number kernel tensorizes | **new proved exact lemma** |
| CRT additive-additive term equals `e_{pq}(N(p-q)u)` | **new proved exact lemma** |
| complete literal CRT kernel is Kloosterman | **NO; it is additive/Ramanujan** |
| CRT character relabeling alone creates cross-modulus orthogonality | **NO; exact tensor basis** |
| low affine Ramanujan modes oscillate with hard prime | **NO for `d<n`; `c_d(c_0n)=c_d(c_0)`** |
| constant material projection is removed by hard-character centering | **NO; commutes and survives** |
| positive independent-modulus large sieve supplies new `J=7` log | **NO / inherited critical interface** |
| Blomer--Pascadi 2026 theorem has enough strength if legally attached | **YES, overwhelmingly; comparison only** |
| literal G726 packet already satisfies Blomer--Pascadi Theorem 1.1 interface | **NO** |
| legal extra transform producing a Kloosterman inverse variable with cheap restoration | **OPEN** |
| fixed-log signed hard-modulus/slope covariance theorem | **OPEN** |
| Stage-A `X_{c_0}` fixed-log bound | **OPEN** |
| prescribed `J=7` U1 deletion | **OPEN** |
| whole U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Parent-facing conclusion

G726 narrows the `J=7` character route substantially.

The exact cross-hard-prime character/root-number kernel is not hiding a ready-made critical Kloosterman form. For `p\ne q`, CRT gives

\[
\boxed{
 e_p(-Nu)e_q(Nu)=e_{pq}(N(p-q)u),
}
\]

so the mixed kernel is a tensorized centered **linear additive** character, and complete summation gives Ramanujan sums. The strongest new 2026 Kloosterman bilinear theorem therefore cannot be attached merely by pairing two hard moduli, despite the attractive `pq\asymp P^2` square-root scale.

At the same time the nonuniform affine arithmetic main remains coherent in the hard-prime family:

\[
\boxed{c_d(c_0n)=c_d(c_0)\quad(d<n),}
\]

and its constant material projection survives every hard-character centering step.

So the missing `J=7` logarithm must come from **genuine arithmetic covariance of the physical modulus-dependent slope coefficients**, or from a new exact transform that manufactures a nonseparable Kloosterman kernel and handles its zero/local-main frequency correctly. Character tensorization, ordinary/asymptotic positive large sieve, and local-mode centering do not by themselves supply it.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
