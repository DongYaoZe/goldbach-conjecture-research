# G1002 RESULT — matched short-v low-complexity core

Date: 2026-09-01  
Durable child: `goldbach-g1002-260901`  
Durable logical session: `s_9b1f78748cee6177f5117bfc`

## Verdict

\[
\boxed{
\textbf{NEW EXACT PARALLEL-LINE / TARGET-DEPHASED NORMAL FORM,}
\quad
\textbf{BUT NO ARBITRARY-LOG DELETION OF THE LOW-COMPLEXITY CORE.}
}
\]

G1002 continues the frozen G941 middle/upper matched-short survivor. Fix one sufficiently large adversarial even target \(N\), put
\[
L=\log N,\qquad \ell=\log L,
\]
and, for a requested final accuracy \(A>0\), retain G941's exact survivor
\[
h<H:=\exp(D\ell^2),\qquad D_H(z)\le T_A:=L^{O_A(1)},\qquad z=hvn=un.
\tag{1002.1}
\]
The G881 deep collar \(h\ge H\) and G941 high-complexity collar \(D_H(z)>T_A\) are already \(O_A(XY L^{-A})\). G1002 studies only (1002.1).

Let \(d=(B,C)\). Frozen G832 gives
\[
e=e_0(z)f,\quad f\mid T(z),\qquad a=A_2(z)b,\quad b\mid A_1(z),\qquad h=ea,
\tag{1002.2}
\]
with disjoint supports and, on every nonzero primitive row,
\[
g_h=(Bh,C)=de,\qquad t_h=d/a.
\tag{1002.3}
\]

For fixed physically base-admissible \(z\), define the truncated shared-state aggregate
\[
\boxed{
\mathcal B_{H,e;\lambda,\tau}(z)
:=\sum_{\substack{b\mid A_1(z)\\eA_2(z)b<H}}
\widetilde{\mathcal A}^{\rm sh}_{eA_2(z)b,\lambda,\tau}
\!\left(\frac{z}{eA_2(z)b}\right).
}
\tag{1002.4}
\]
Every original selector and one-count factor remains in the zero-extended physical amplitude.

The exact G941 low-\(h\) coefficient is therefore
\[
\boxed{
\begin{aligned}
\mathcal C^{\rm core}_{\lambda,\tau}(z)
={}&1_{\rm phys\text{-}base}(z)1_{D_H(z)\le T_A}\lambda(z)\\
&\times\sum_{\substack{e=e_0(z)f,\ f\mid T(z)\\eA_2(z)<H}}
\sigma(r_{de})\mu(de)(de)^{1-\beta_*}
\chi_*\!\left(-\frac{Bz}{de}\right)\\
&\hspace{11mm}\times1_{(R(z)/(de),de)=1}\,
\mathcal B_{H,e;\lambda,\tau}(z),
\end{aligned}}
\tag{1002.5}
\]
where \(R(z)=C-Bz\) and \(\lambda\) is Liouville. This is an exact regrouping: the shared-simple choice \(b\) changes the physical amplitude but not \(g_h\), the primitive mask scalar, or the bare character scalar.

Every nonzero \(e\)-aggregate contains at least one nonzero G941 \(m\)-state, hence
\[
\boxed{\#\{e:\mathcal B_{H,e;\lambda,\tau}(z)\ne0\}\le T_A.}
\tag{1002.6}
\]
Thus at each product point only fixed-polylogarithmically many primitive target states remain.

Now make the legal global change of variables
\[
\boxed{z=e y.}
\tag{1002.7}
\]
Because \(e\mid C\), \((d,e)=1\), and \(d\mid B\), one term of the full matched first-residue density satisfies
\[
\boxed{
\begin{aligned}
&R(ey)^{\beta_*-i\tau-1}\lambda(ey)\mu(de)(de)^{1-\beta_*}
\chi_*\!\left(-\frac{Bey}{de}\right)\\
&\qquad=
\mu(d)d^{1-\beta_*}e^{-i\tau}
\left(\frac Ce-By\right)^{\beta_*-i\tau-1}
\lambda(y)\chi_*\!\left(-\frac{By}{d}\right).
\end{aligned}}
\tag{1002.8}
\]
Indeed \(\lambda(e)=\mu(e)\), the integer character argument simplifies exactly as \(-Bey/(de)=-By/d\), and
\[
R(ey)=C-Bey=e\left(\frac Ce-By\right).
\]
This is the full-density version of the G733/G755 target-factor switch. It shows exactly what survives the chronology: no target-supported primitive \(\mu\chi_*\) sign remains; the positive \(e^{1-\beta_*}\) scaling cancels against the density; the only explicit target phase is the genuine Mellin factor \(e^{-i\tau}\); the target divisor changes the intercept to \(C/e\); and the remaining arithmetic direction is the quotient variable \(y\).

The affine quotient collapses simultaneously. If
\[
M:=\frac{R(z)}{g_h}=\frac{C-Bey}{de},
\]
then
\[
\boxed{M=\frac{C/e-By}{d},\qquad By+dM=\frac Ce.}
\tag{1002.9}
\]
The shared state \(b\) is absent. For fixed \(e\), every surviving \((y,M)\) point lies on one affine line; varying \(e\) gives a family of parallel lines with intercept \(C/e\).

## Cancellation audit

### Exceptional character
After (1002.8), the target factor \(\mu(e)\chi_*(e)\) is gone. On the whole-cell gate \((B/d,q_*)=1\), the remaining quotient sign is a fixed scalar times \(\lambda(y)\chi_*(y)\). Its unrestricted Dirichlet series is
\[
\boxed{
\sum_{n\ge1}\frac{\lambda(n)\chi_*(n)}{n^s}
=\prod_{p\nmid q_*}\frac1{1+\chi_*(p)p^{-s}}
=\frac{L(2s,\chi_*^2)}{L(s,\chi_*)},\qquad \Re s>1.
}
\tag{1002.10}
\]
Since the synchronized exceptional zero \(\beta_*\) is simple and \(\beta_*>1/2\), the numerator is finite and nonzero at \(2\beta_*\), while the denominator vanishes at \(\beta_*\). Thus the natural Liouville-character generating series has a simple pole there, with residue
\[
\frac{L(2\beta_*,\chi_*^2)}{L'(\beta_*,\chi_*)}.
\tag{1002.11}
\]
This is not a lower bound for the literal physical short sum. It is a rigorous obstruction to treating the exceptional character itself as a generic cancellation resource: the unlocalized exceptional direction is main-producing, not centered.

### Target divisors
G881's reciprocal-divisor saving came from \(h\ge H\). In the survivor \(h<H\), the smallest target state remains, and a legal sector with \(e=1\) has no target-divisor decay. Even for \(e>1\), (1002.8) shows that the target arithmetic sign has dephased; only \(e^{-i\tau}\), \(C/e\), and the physical amplitude vary. Low target-divisor size alone therefore cannot give arbitrary prescribed logarithmic saving uniformly.

### Primitive-g / shared support
At fixed \(z\), a primitive singleton toggle \(p\mid T(z)\) has bare multiplier
\[
-\chi_*(p)p^{1-\beta_*}.
\tag{1002.12}
\]
Its modulus is strictly larger than one, so neither Walsh factor \(1+\alpha_p\) nor \(1-\alpha_p\) vanishes. A shared-singleton toggle has arithmetic multiplier \(+1\) and changes only the physical localizer. The low-\(h\) truncation may break the full cube. Therefore the support gives compression, not a universal sign-reversing involution. The core may contain \(D_H(z)=1\), where no internal state pairing exists.

### Determinant geometry
For fixed \(e\), any three surviving points satisfy
\[
\boxed{
\det\begin{pmatrix}
1&y_1&M_1\\
1&y_2&M_2\\
1&y_3&M_3
\end{pmatrix}=0,
}
\tag{1002.13}
\]
because \(M=C/(de)-(B/d)y\). Varying \(e\) changes only the intercept. Thus the primitive target geometry is a parallel-line family, not a curved determinant surface. An unsigned incidence theorem can at best count states; G941 already reduced their multiplicity to fixed-polylog, and an unsigned count does not cancel \(\lambda(y)\chi_*(y)\). A useful determinant theorem would have to be signed and physical-localizer-aware across these lines.

### Mellin phase
The \(e^{-i\tau}\) in (1002.8) is genuine and must be preserved; it is not a reused spent fixed-\(z\) phase. But it cannot uniformly close the core because the active \(e\)-family can be a singleton, the amplitude varies with \(e\), and the \(e=1\) stratum has phase one.

Hence
\[
\boxed{
\begin{array}{c}
\text{G941 core }\Rightarrow\text{ at most }L^{O_A(1)}\text{ active primitive target states per }z;\\
\text{shared }b\text{-states aggregate exactly at fixed }(z,e);\\
 z=ey\text{ removes every target }\mu\chi_*\text{ sign exactly};\\
 By+dM=C/e\text{ is a parallel-line family};\\
\text{the quotient direction is }\lambda(y)\chi_*(y)\text{ and its natural series has an exceptional pole};\\
\textbf{the full low-complexity core remains OPEN.}
\end{array}}
\tag{1002.14}
\]

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

## Minimal successor theorem

The irreducible subfamily is
\[
\mathcal Z_{\rm iso}:=\{z:D_H(z)=1\}.
\tag{1002.15}
\]
There is no internal \(m\)-, \(e\)-, or \(b\)-pairing there. Thus a theorem only improving cancellation between target states cannot close G1002.

A minimal useful successor must control the isolated parallel-line functional itself, schematically
\[
\boxed{
\int \rho_{\rm proj}^*(\tau)
\sum_{(e,y)\in\mathcal P_{\rm iso}}
W_{e,y,\tau}e^{-i\tau}
\left(\frac Ce-By\right)^{\beta_*-i\tau-1}
\lambda(y)\chi_*(y)\frac{d\tau}{2\pi},
}
\tag{1002.16}
\]
with the literal primitive mask, one-count rule, affine positivity, and physical localizer retained in \(W\), and with \(By+dM=C/e\).

Because of (1002.10), the plausible theorem shape is
\[
\boxed{
\mathfrak S_{\rm iso}=\mathfrak M_{\rm exc,iso}+O_A(XY L^{-A}),
}
\tag{1002.17}
\]
where the explicit exceptional main is then proved zero from physical support or shown to cancel/recombine with another already-retained matched exceptional main. Setting that main to zero requires genuinely new input. This is sharper than another divisor-sparsity theorem: the remaining wall is a signed short Liouville-exceptional affine theorem or an exact exceptional-main recombination theorem.

## Diagnostic

`outputs/G1002/check_g1002.py` checks finite instances of (1002.8), (1002.9), shared-state invariance of \(g_h=de\), determinant degeneration (1002.13), nonvanishing primitive Walsh factors, and the local Euler-factor identity behind (1002.10). The diagnostics are sanity checks only.

## Dependency / provenance gate

Only frozen, hash-valid project inputs were used positively:

- G941 `655e484fbc3ca19ff9abfa167bf18f672222ebb185edca574ea06416aa9fe07d`;
- G832 `bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6`;
- G881 `63cf7afee5b55a5f0001124d78e9bd8469a4a5814518d6cb685357077d9b9002`;
- G879 `b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc`;
- G755 `19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e`;
- G709 `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`.

No unfinished sibling is used positively. G1002 invokes no new external theorem. The Euler product (1002.10), target switch (1002.8), and parallel-line geometry are elementary consequences of frozen exact interfaces, so no new primary-source status claim is introduced.

No target averaging is used. No Lean/lake command is used. No push/reset/rebase/clean is used. G1002 writes only under `outputs/G1002`.

## Claim classification

| Claim | G1002 status |
|---|---|
| G881 deep `h` collar negligible | **frozen proved input** |
| G941 high-`D_H` collar negligible | **frozen proved input** |
| truncated shared `b` aggregation | **new exact compression** |
| at most `T_A` active primitive `e` aggregates per `z` | **new proved corollary** |
| full density/sign/character switch (1002.8) | **new exact normal-form identity** |
| affine quotient `By+dM=C/e` | **new exact normal-form identity** |
| target primitive `mu chi` survives global switch | **refuted** |
| `sum lambda(n)chi(n)n^-s=L(2s,chi^2)/L(s,chi)` | **proved elementary Euler-product lemma** |
| exceptional zero makes model quotient direction main-producing | **proved consequence of frozen simple zero** |
| parallel-line determinant degeneration | **new proved algebraic lemma** |
| primitive/shared support alone deletes full core | **refuted as a free algebraic mechanism** |
| Mellin phase alone gives uniform arbitrary-log deletion | **not proved; singleton obstruction** |
| low-complexity matched-short core negligible | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

## Parent-facing theorem

> **G1002 low-complexity normal form / obstruction theorem.** After G881 and G941, the survivor has `h<H` and at most `T_A=(log N)^{O_A(1)}` raw states per product `z`. Write the exact G832 support as `h=e a`, `e=e_0(z)f`, `a=A_2(z)b`. Because `g_h=de` is independent of `b`, all truncated shared states aggregate exactly at fixed `(z,e)`, leaving at most `T_A` nonzero primitive `e` aggregates. In the complete first-residue density the global switch `z=e y` gives `R(ey)^{beta-i tau-1} lambda(ey) mu(de)(de)^{1-beta} chi(-Bey/(de)) = mu(d)d^{1-beta} e^{-i tau}(C/e-By)^{beta-i tau-1} lambda(y)chi(-By/d)`. Thus every target-factor Möbius/exceptional-character sign is spent exactly; the target survives only through the Mellin phase, the intercept `C/e`, and the literal physical amplitude. The affine quotient is `By+dM=C/e`, a family of parallel lines, while the quotient sign is Liouville-exceptional and its unrestricted series `L(2s,chi_*^2)/L(s,chi_*)` has a pole at the synchronized simple exceptional zero. Therefore exceptional character, low target divisors, primitive-g support, and unsigned determinant geometry do not by themselves delete the core. The minimal remaining theorem must control the isolated-state parallel-line functional, plausibly by extracting an explicit exceptional main and proving its physical cancellation/recombination. H4 and binary Goldbach remain open.
