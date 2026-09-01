# G778 RESULT — same-arc endpoint becomes an exact centered fibre covariance; present relative-trace / ALS technology still misses Q^2=P

Date: 2026-09-01  
Durable child: `goldbach-g778-260901`  
Logical session: `s_ca7dda5aca3b72c579bc8066`

## Verdict

**SHARPENED NEGATIVE / NEW CENTERED-COVARIANCE NORMAL FORM + ASYMPTOTIC-LARGE-SIEVE ENDPOINT CERTIFICATE.**

G778 does not prove the missing U1 Stage-B fixed-log saving. It does sharpen G723 in two useful ways.

First, after the hostile-certified Route342 centering is performed **before positivity**, the binding same-arc object should not be represented by the raw positive energy `sum |R|^2`. The exact object is the hard-prime-fibre covariance

\[
\boxed{\mathcal E_{\rm cent}=\sum_{n\asymp P}\left|R_n-M_n\right|^2,}
\tag{778.1}
\]

with the complete physical two-slope coefficient, Möbius/kappa layers when present, root-number phases, gcd/conditioning factors, smooth selectors and one-count structure retained inside `R_n-M_n` until the square is taken. Opening (778.1) keeps the indispensable mixed covariance

\[
-2\Re\sum_n R_n\overline{M_n}.
\tag{778.2}
\]

Dropping this term by an early positive majorant returns exactly the G723 endpoint wall. Thus the legitimate possible source of the missing logarithm is now isolated: **concentration of the physical two-slope representation function around the exact conditioned singular-series model**, not cancellation of a cross-arc Kloosterman mode.

Second, the closest classical architecture that explicitly avoids duality/early positivity — Conrey--Iwaniec--Soundararajan's asymptotic large sieve — has a genuine endpoint mismatch. Their direct bilinear method is designed to preserve special coefficient structure, but the theorems used to cross the large-sieve transition require a fixed power margin below length `Q^2`; the conductor-switching ledger contains the stronger diagnostic condition

\[
N\ll Q^2 C^{-2}.
\tag{778.3}
\]

At the G723 same-arc endpoint `N=P=Q^2`, any growing choice `C\to\infty` — even a power of `log N` — violates (778.3). Taking `C=O(1)` leaves no conductor-lowering budget from which a fixed logarithm can be extracted. Moreover their coefficient class is built from degree at most three L-function coefficients and mollifier convolutions, not the moving anisotropic U1 two-slope physical packet. Therefore CIS is a highly relevant design model but **not a positive attachment** to G778.

The 2026 generalized PGL(2) Petersson/Bruggeman--Kuznetsov relative-trace framework of Hu--Petrow--Young likewise proves an optimal spectral large-sieve inequality for its automorphic families; it does not state an asymptotic centered covariance theorem for the arithmetic fibre (778.1). On G723's zero-determinant branch the particular reciprocal Kloosterman frequency `u'-u` has already vanished. A successful relative-trace attack must therefore create a new signed correlation **before** this identity-orbit/same-arc collapse; merely rewriting (778.1) spectrally cannot by itself restore the disappeared transverse mode.

So the sharp successor target is an **endpoint centered two-slope fibre covariance theorem** at `Q^2=P`, or a genuinely signed relative-trace identity that evaluates its mixed term (778.2) before any positive norm.

U1 Stage B remains **OPEN**. Goldbach remains **OPEN**.

---

## 1. Frozen inherited geometry

G778 uses only frozen/hash-validated G723 and G707 as route inputs, plus hostile-certified Route342.

On the strict U1 equality packet,

\[
A p_1-Bp_2=c n,
\qquad
A,B\asymp D:=P/G,
\qquad
p_1,p_2\asymp G,
\qquad
n\asymp P,
\tag{778.4}
\]

where `c` is bounded and nonzero and the Goldbach target ancestry is fixed and adversarial. The inherited strict range is

\[
\frac9{16}<\beta<\frac7{12},
\qquad
P=N^\beta,
\qquad
G=N^{3/2-2\beta},
\qquad
D=P/G.
\tag{778.5}
\]

G707 proves that a one-sided positive `(A,p)` norm is exactly diagonal, while fixing `A,B` and applying circle Cauchy gives

\[
p_1-p_1'=Bt,
\qquad
p_2-p_2'=At,
\qquad
|t|\ll T:=G^2/P<G^{1/2}.
\tag{778.6}
\]

G723 instead preserves both slopes jointly. Its two-DFI-delta dispersion has root conductor

\[
\boxed{Q=P^{1/2+o(1)},\qquad Q^2=P}
\tag{778.7}
\]

and splits into:

- `Delta != 0`: cross-arc modes with a genuine reciprocal phase of frequency `u'-u`;
- `Delta = 0`: same rational arc, where that transverse reciprocal frequency vanishes.

The second branch is binding.

**Classification:** inherited proved/hostile-certified geometry. No new proof claim is made here.

---

## 2. Route342 says where centering must occur

For each legal physical cell `omega`, Route342 gives the exact pre-positivity decomposition

\[
\sum_\omega W_\omega(\mathcal I_\omega-\mathcal V_{E,\omega})
=
\mathcal M_{\rm arith}^{E}+\mathcal R_{SS}^{E},
\tag{778.8}
\]

where

\[
\mathcal R_{SS}^{E}
=
\sum_\omega W_\omega
\left(\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}\right).
\tag{778.9}
\]

Put

\[
X_\omega:=\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}.
\tag{778.10}
\]

This is the actual Stage-B centered quantity. In particular, the singular-series model cannot be subtracted *after* a norm has already erased physical signs.

Now split the finitely many bounded `c`-states and all other exact conditioning states needed to make the hard-prime coordinate unambiguous. For each physical hard prime `n`, define

\[
\boxed{
E_n:=\sum_{\omega:\,n(\omega)=n}W_\omega X_\omega.
}
\tag{778.11}
\]

Then, tautologically and **before positivity**,

\[
\boxed{\mathcal R_{SS}^{E}=\sum_{n\asymp P}E_n.}
\tag{778.12}
\]

All physical signs/phases are still inside `E_n`.

**Classification:** exact algebraic regrouping of hostile-certified Route342.

---

## 3. First legal hard-prime norm gives a centered covariance, not a raw variance

Apply the first positive norm only after (778.11). Up to the exact positive hard-prime/smooth normalization already absorbed in `E_n`, Cauchy gives

\[
|\mathcal R_{SS}^{E}|^2
\le
\#\{n\asymp P\}\sum_{n\asymp P}|E_n|^2.
\tag{778.13}
\]

Write the fibre incidence and exact conditioned model as

\[
R_n:=\sum_{\omega:n(\omega)=n}W_\omega\mathcal I_\omega,
\qquad
M_n:=\sum_{\omega:n(\omega)=n}W_\omega
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}.
\tag{778.14}
\]

Then (778.11) is exactly

\[
E_n=R_n-M_n,
\tag{778.15}
\]

and therefore

\[
\boxed{
\sum_n|E_n|^2
=
\sum_n|R_n|^2
-2\Re\sum_nR_n\overline{M_n}
+\sum_n|M_n|^2.
}
\tag{778.16}
\]

Equation (778.16) is the main new normal form of G778.

The raw G723 same-arc energy is the first term. The last two terms are **not bookkeeping errors**: together they encode exactly the covariance created by arithmetic centering. Any argument which bounds

\[
|R_n-M_n|^2\le 2|R_n|^2+2|M_n|^2
\tag{778.17}
\]

has discarded the mixed term and has intentionally abandoned the only cancellation that centering can provide. It then falls back to the endpoint large-sieve scale.

Thus a future theorem does not need to beat the raw positive collision count directly; it may instead prove that `R_n` tracks `M_n` sufficiently well in aggregate.

**Classification:** proved exact identity / structural sharpening.

---

## 4. Opening the raw term recovers G723 exactly

On a legal refinement, put

\[
u_\xi=A p_1-Bp_2
\tag{778.18}
\]

and absorb the complete physical coefficient into `z_xi`. Since a fixed `c`-state has

\[
u_\xi=cn,
\tag{778.19}
\]

one may write

\[
R_n=\sum_{\xi:u_\xi=cn}z_\xi.
\tag{778.20}
\]

Then

\[
\sum_n|R_n|^2
=
\sum_{\substack{\xi,\xi'\\u_\xi=u_{\xi'}}}
 z_\xi\overline{z_{\xi'}}
\tag{778.21}
\]

and the collision condition is precisely

\[
\boxed{A p_1-Bp_2=A'p_1'-B'p_2'.}
\tag{778.22}
\]

So G778 has not changed the G723 geometry; it has identified the exact **centered completion** of that geometry. The new information is that the theorem target is (778.16), not just an upper bound for (778.21).

`outputs/G778/checker.py` verifies (778.21) and (778.16) on finite complex-weight examples. These checks are diagnostic only; the displayed identities are elementary algebra.

---

## 5. Physical sign ledger

The task specifically forbids reusing a sign after positivity. G778 obeys this by construction.

1. Every physical coefficient remains inside `W_omega`, hence inside `R_n` and `M_n`, until (778.16) is formed.
2. G707's explicit prime-residual U1 packet has the factor `mu(r_1)mu(r_2)=+1` on literal prime residuals; no Möbius saving is credited there.
3. Any kappa layer present in a more refined physical packet is likewise retained inside `W_omega`; G778 does not replace it by its absolute value before (778.16), but also does not assume it cancels.
4. Root-number phases are retained until the exact conjugate pairing in the same-fibre Gram object. Once a phase cancels with its conjugate or a norm is taken, it is never credited again.
5. The one-count structure is part of the fibre coefficient and is not enlarged to an arbitrary multiplicity before the covariance identity.

Hence (778.16) is the maximal sign-preserving positive formulation available after choosing the common hard-prime fibre. Any additional gain must come from actual cancellation inside `R_n-M_n` or from delaying this common-fibre norm further.

**Classification:** exact bookkeeping consequence of the project protocol and inherited U1 packet.

---

## 6. Why the same-arc relative trace has an identity-orbit problem

G723 proves that the two DFI arcs have determinant `Delta=0` on the binding branch. After the bounded-state split the two reduced rational frequencies are the same. Consequently the cross-arc reciprocity phase whose nonzero frequency was

\[
a=u'-u
\tag{778.23}
\]

has

\[
\boxed{a=0}
\tag{778.24}
\]

on this branch.

This does **not** prove that every imaginable relative trace formula is useless. It proves something narrower and operationally important:

> Applying a trace transformation only after the G723 same-arc collapse cannot claim the previously available `u'-u` Kloosterman oscillation, because that mode is algebraically zero. Any successful trace formula must expose a different signed orbit/correlation before this identity branch is made positive.

In particular, a Kuznetsov/PBK rewriting of the already-positive same-arc square is not by itself a fixed-log estimate. One still needs a theorem that evaluates or cancels the centered identity-orbit covariance (778.16).

This is the correct safe interpretation of the “relative trace” option in G778.

**Classification:** proved structural consequence of the G723 determinant reduction; not an impossibility theorem for new trace formulas.

---

## 7. Conrey--Iwaniec--Soundararajan: closest design match, exact-endpoint miss

Primary source inspected directly:

Brian Conrey, Henryk Iwaniec, Kannan Soundararajan, *Asymptotic Large Sieve*, arXiv:1105.1176; J. reine angew. Math. 2012.

The conceptual match is unusually close. CIS explicitly explain that ordinary large-sieve duality loses access to special features of the coefficient sequence and that their asymptotic method therefore treats the bilinear form directly rather than letting positivity dominate the argument from the start. This is exactly the philosophy demanded by G778.

However there are two hard attachment failures.

### 7.1 Length endpoint

The CIS asymptotic theorems used for structured coefficients are stated with sequence length strictly below the square of the conductor family, of the form

\[
N\le Q^{2-\varepsilon}
\quad\text{or}\quad
N\le Q^{2-\delta}
\tag{778.25}
\]

with fixed positive margin. Their conductor-switching stage contains the diagnostic restriction

\[
\boxed{N\ll Q^2C^{-2}.}
\tag{778.26}
\]

The G723 same-arc branch has instead

\[
\boxed{N=P=Q^2.}
\tag{778.27}
\]

At (778.27), (778.26) becomes

\[
1\ll C^{-2}.
\tag{778.28}
\]

Thus no parameter `C` tending to infinity is available. In particular choosing `C=(log N)^B` loses by `(log N)^{2B}` rather than supplying a logarithmic saving. The endpoint has used up the conductor-lowering room.

This is a mechanism-level explanation for why “apply the asymptotic large sieve” is not enough here.

### 7.2 Coefficient mismatch

CIS ultimately exploit coefficients built from degree `g<=3` L-function coefficients convolved with a short mollifier. The exact U1 fibre coefficient includes moving slope-prime products, conditioning, smooth/material selectors, one-count constraints and the physical signed/complex layers. G778 has not proved that this coefficient belongs to the CIS class.

Therefore CIS is used here as a **primary-source no-attachment comparison**, not as a positive theorem input.

---

## 8. 2026 generalized PBK relative trace: optimal inequality is still not the needed covariance

Current source inspected:

Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman--Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, DOI 10.1017/fms.2026.10176.

The paper develops generalized PBK formulas with specified local components using an adelic relative-trace-function framework. Its first stated application is an optimal large-sieve inequality for suitable automorphic families, of the expected `family size + coefficient length` shape.

This is important evidence that a flexible modern relative-trace framework exists, but it still does not furnish G778's desired theorem:

- the G778 fibre is an arithmetic two-slope prime representation covariance, not a family of Hecke-eigenvalue linear forms already covered by the PBK hypotheses;
- an optimal positive large-sieve inequality at a transition point gives the natural scale, not automatically a fixed-log improvement over the centered scale;
- on the binding G723 branch the specific transverse Kloosterman mode has value zero.

So the 2026 PBK machinery is a possible **architecture to reopen before positivity**, not a black-box solution of (778.16).

**Classification:** current primary-framework comparison; no positive attachment claimed.

---

## 9. Signed prime-error moments show that signs can matter, but in a different regime

Primary current comparison:

Tomos Parry, *Primes in arithmetic progressions on average I*, Bull. London Math. Soc. 58 (2026), e70387; arXiv:2406.06450.

Parry studies a **signed third moment** of prime-progressions errors averaged over moduli and residue classes and obtains power-saving cancellation for large `Q` close to `x`. This is useful qualitative evidence that retaining signs before a positive moment can materially outperform a variance-style bound.

It does not attach to G778:

- the moment is cubic/signed rather than the centered second moment (778.16);
- the modulus regime is `Q` close to `x`, not the exact square-root transition `Q^2=x`;
- the theorem averages moduli/residue classes and is not the fixed-adversarial-Goldbach-target, moving-two-slope physical packet.

Thus it supports the *strategy* “do not erase signs too early” but supplies no G778 estimate.

---

## 10. Heuristic size: why centering could in principle be much stronger

This subsection is explicitly **heuristic**, not a proof input.

G723's coefficient-blind one-side family size is

\[
M_{\rm side}\asymp P/L^2,
\qquad L=\log N.
\tag{778.29}
\]

The two-slope representation mass is therefore about `M_side^2` spread over an interval of `P` possible values of `u`. A uniform model has mean fibre size

\[
\lambda\asymp M_{\rm side}^2/P\asymp P/L^4.
\tag{778.30}
\]

The squared mean contributes order

\[
P\lambda^2\asymp P^3/L^8
\tag{778.31}
\]

to a raw second moment, whereas a Poisson-like centered variance would be only

\[
P\lambda\asymp P^2/L^4.
\tag{778.32}
\]

So, in a random model, exact centering would remove far more than the single logarithm Stage B needs. This explains why (778.16) is worth attacking despite the raw endpoint wall.

But the U1 representation values are strongly arithmetic and weighted by complex physical coefficients. Nothing in G778 proves Poisson statistics or even a power-saving variance. Equations (778.30)--(778.32) are motivation only.

---

## 11. Sharp successor theorem

A sufficient theorem can now be stated without ambiguity.

### Endpoint centered two-slope fibre covariance theorem

For every compact strict U1 equality cell and fixed adversarial even target ancestry, after the exact Route342 conditioning/centering and with bounded nonzero `c`, prove for some fixed `delta>0` that

\[
\boxed{
\sum_{n\asymp P}
\left|
\sum_{\omega:n(\omega)=n}
W_\omega
\left(
\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}
\right)
\right|^2
\le
\mathcal E_{\rm nat}L^{-\delta},
}
\tag{778.33}
\]

where `E_nat` is the exact natural centered scale required by the inherited Stage-B Cauchy ledger, and all slope families and physical signs are retained inside the inner sum.

Equivalent stronger formulations include:

1. a signed relative-trace formula which evaluates the mixed covariance `sum R_n conjugate(M_n)` before the same-arc identity orbit becomes positive;
2. an endpoint asymptotic large sieve **at the literal transition `N=Q^2`** for this two-slope physical coefficient, including its secondary/near-diagonal terms;
3. after fixing slopes, the already-known equivalent sub-square-root singular-series-centered prime-pair energy over `|t|<=G^2/P`, but without enlarging the sparse dilated shifts by positivity.

A theorem only for `N<=Q^{2-epsilon}`, only for arbitrary positive norms at `N=Q^2`, or only for nonzero Kloosterman frequency does not meet (778.33).

---

## 12. Claim classification

| Claim | G778 status |
|---|---|
| Route342 centering occurs before positivity | **hostile-certified inherited exact normalization** |
| regrouping `R_SS^E=sum_n E_n` | **proved exact** |
| `E_n=R_n-M_n` with all physical signs inside the fibre | **proved exact** |
| centered square identity (778.16) | **proved exact** |
| raw term opens to G723 collision equality (778.22) | **proved exact** |
| mixed covariance is lost by replacing the centered square with separate positive bounds | **proved algebraic consequence** |
| G723 same-arc branch has transverse reciprocal frequency zero | **frozen inherited proved reduction** |
| a trace formula can resurrect that same vanished `u'-u` mode after the collapse | **NO** |
| every possible new relative trace formula is impossible | **NO; not claimed** |
| CIS philosophy preserves coefficient structure before positivity | **primary-source verified** |
| CIS published asymptotic interface covers literal `N=Q^2` with a fixed-log gain | **NO; fixed power margin / conductor-switch endpoint mismatch** |
| exact U1 physical coefficient is proved to satisfy CIS coefficient hypotheses | **NO** |
| Hu--Petrow--Young 2026 optimal PBK large sieve directly estimates (778.33) | **NO** |
| Parry signed third moment directly estimates (778.33) | **NO; comparison only** |
| random/Poisson variance ledger | **heuristic only** |
| fixed `L^-delta` Stage-B gain | **OPEN / not proved** |
| U1 equality closure | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 13. Provenance

### Frozen/local inputs

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G778.md`  
  SHA-256 `e5d5b13ce6e0bad3ed742dd1f902f36395be5a9dddf01cf064705dc09bbf4b0a`
- `outputs/G723/RESULT.md`  
  SHA-256 `a23dbaefd5950b696369fda18eb0b5249877d0a4eed8a3d7369c4027fb44e111`, matched its frozen `RESULT.sha256`
- `outputs/G707/RESULT.md`  
  SHA-256 `5b4610dd40d2212c42acdeef7484939498996f1ad74e983f6867c5ca8769b045`, matched its frozen `RESULT.sha256`
- `synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md`  
  SHA-256 `a7c16bce35d6d4105d7a165fc2a2b7a4a879748606b9ccce4d67625a2a6ea30d`

### Primary/current literature inspected

1. B. Conrey, H. Iwaniec, K. Soundararajan, *Asymptotic Large Sieve*, arXiv:1105.1176. Used as a direct-method/endpoint no-attachment audit, not as a positive G778 estimate.
2. Y. Hu, I. Petrow, M. P. Young, *A generalized PGL(2) Petersson/Bruggeman--Kuznetsov formula for analytic applications*, Forum Math. Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`. Used as a current relative-trace/large-sieve scope comparison, not as a positive attachment.
3. T. Parry, *Primes in arithmetic progressions on average I*, Bull. London Math. Soc. 58 (2026), e70387; arXiv:2406.06450. Used only as a signed-moment comparison.

No withdrawn/corrected result is used positively. No unproved hypothesis is used to derive a G778 bound.

`checker.py` / `checker.txt` provide finite diagnostics for the same-arc grouping, centered covariance expansion, fixed-slope `t` parametrization, and the `N=Q^2` versus `Q^2C^{-2}` endpoint ledger. They are diagnostic only.

## Bottom line

\[
\boxed{
\begin{array}{l}
\text{G723's same-arc wall should be centered before the first positive norm;}\\
\text{the exact hard-prime object is }\sum_n|R_n-M_n|^2,\text{ not merely }\sum_n|R_n|^2;\\
\text{the mixed covariance is the only remaining place where the physical signs can pay;}\\
\text{CIS-style asymptotic large sieve loses its conductor-switch margin at }Q^2=P;\\
\text{the vanished cross-arc Kloosterman mode cannot be reclaimed after same-arc collapse;}\\
\text{a genuinely new endpoint centered covariance / pre-positivity relative trace theorem is required.}
\end{array}
}
\]

**Goldbach remains OPEN.**
