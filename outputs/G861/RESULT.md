# G861 RESULT — exact extraction of the Stage-B `w_n` moving discrete family

**Verdict: the G813 moving-discrete-family blocker is discharged at the coefficient-interface level. On a generic prime-residual Stage-B cell the genuinely discrete hard-`n` family is empty; before exceptional deletion the only literal discontinuous hard-`n` coordinate is `1_{n|N}`, supported on at most one hard prime. The remaining nonexceptional `n` dependence is the intended `Lambda(n)` prime coordinate times controlled smooth/BV localizers. Goldbach remains OPEN.**

## 1. Scope and dependency gate

G861 starts from frozen G813/G814 and addresses only their residual Stage-B coefficient-interface question. It does not reopen the already-certified reciprocal-phase collapse.

At dispatch G824 and G830 were explicitly unfinished. At the G861 dependency gate, G824 had become read-only/hash-valid but is unrelated to this Stage-B coefficient extraction and is not used positively. G830 still has no `RESULT.sha256`, is provisional only, and is not used.

The derivation below was made from the exact pre-black-box ancestry (`Gamma_{n,h}` packet, one-count geometry, hard-prime Vaughan reassembly and G724/G752 coefficient criteria), then cross-checked against frozen/hash-valid G812, G815, G816 and G817. In particular, the conclusion is not obtained by merely trusting G776's previously rejected assertion that `w_n` is harmless.

## 2. Why the old `w_n` notation looked worse than the physical packet

The maintained Gram notation was deliberately conservative:

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p).
\tag{2.1}
\]

G813 correctly observed that (2.1), by itself, does not imply any projective regularity in `n`: the symbol `w_n` had been allowed to retain one-count, support/localizer, gcd/numerator and fixed-target data.

Returning one step earlier gives the actual structured packet

\[
\frac1H\sum_h c_h\sum_{n\asymp P}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\,\mathrm{prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})e\!\left(\frac{Nh}{rpn}\right).
\tag{2.2}
\]

Here the ancestry explicitly identifies `Gamma` as the exact deterministic one-count selector, controlled smooth localizers and exact gcd restrictions. The fast reciprocal phase is already displayed outside `Gamma`. At equality, the hard grouped coefficient is reassembled to the genuine von Mangoldt/prime family `Lambda(n)` plus fixed-power-negligible pieces.

Thus the broad `w_n` type was a safety envelope. G861's job is to audit which allowed dependencies actually occur.

## 3. Exact Stage-B geometry before G724

Fix one adversarial even `N`. On a compact strict prime-residual equality cell put

\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]
\[
R=H^2=N^{2\beta-1},\quad
G=N^{3/2-2\beta},\quad
D=H^3=N^{3\beta-3/2}=P/G.
\tag{3.1}
\]

After material gcd descent write

\[
h_i=e a_i,\qquad(a_1,a_2)=1,\qquad c=k/e\ne0,
\]

and

\[
A=a_2r_1,\qquad B=a_1r_2.
\tag{3.2}
\]

The affine-prime equation to which G724 is applied is

\[
\boxed{A p_1-B p_2=c n},
\qquad p_1,p_2\asymp G,\quad n\asymp P\text{ prime}.
\tag{3.3}
\]

Equation (3.3) is the incidence kernel, not a hidden moving coefficient.

## 4. Complete discrete hard-`n` inventory

### A. Physical one-count is `n`-independent

Because

\[
R^2>D
\quad\Longleftrightarrow\quad
2(2\beta-1)>3\beta-\frac32
\quad\Longleftrightarrow\quad
\beta>\frac12,
\tag{4.1}
\]

a slope `A\asymp D` cannot contain two distinct residual primes `r,r'\asymp R`. Therefore each populated slope has at most one physical residual-prime representation.

Let `J_A(A)` and `J_B(B)` be the exact one-count/window selectors. The physical one-count mask is exactly

\[
\boxed{J_A(A)J_B(B)},
\tag{4.2}
\]

and contains no `n`.

### B. Hard-prime unit conditions are automatic

All supported `h,r,p,A,B` are below `n\asymp P` by a fixed power on the strict cell. Hence for prime `n`, all corresponding unit conditions are automatic unless `n` divides the fixed target. In particular

\[
n\mid Nh\Longrightarrow n\mid N.
\tag{4.3}
\]

Since `P>N^{1/2}`, a fixed `N` has at most one prime divisor in the hard box. Define

\[
E_N(n)=1_{n\mid N}.
\tag{4.4}
\]

Then

\[
\boxed{|\operatorname{supp}E_N\cap[n\asymp P]|\le1.}
\tag{4.5}
\]

This is the only literal discontinuous hard-`n` target mask found. In the maintained nonprincipal centered packet it is already zero/fixed-power-small; if retained it is a singleton error term, not a long vector family.

### C. `(AB,cn)=1` loses the hard prime

Since `A,B<n`,

\[
\boxed{(AB,cn)=1\iff(AB,c)=1.}
\tag{4.6}
\]

The right side depends only on bounded `c` and splits into `O_c(1)` local side components.

### D. Cross-slope coprimality has an exact `n`-free projector

Use, before arc separation,

\[
\boxed{
1_{(A,B)=1}=\sum_{d\ge1}\mu(d)1_{d\mid A}1_{d\mid B}.
}
\tag{4.7}
\]

G752's exact `L^2` ledger gives

\[
\|F_{A,d}\|_2^2,\ \|F_{B,d}\|_2^2
\ll \frac Pd L^{O(1)},
\qquad L=\log N.
\tag{4.8}
\]

Therefore its absolute projective cost is only

\[
\sum_{d\le D}\frac Pd L^{O(1)}
\ll P L^{O(1)}.
\tag{4.9}
\]

No Mobius cancellation is used. The incidence-only finite `d|c` identity is not substituted into separately estimated arc pieces.

### E. Fixed-target divisor/numerator-gcd layers are not moving in `n`

Residual/giant divisibility conditions involving the fixed target are side conditions or fixed-power-sparse target faces. Irving-style numerator-gcd layers depend on the fixed numerator `Nh` and reciprocal pair variables, not on the running hard modulus. Their certified reciprocal divisor weights are absolutely summable.

### F. Prime diagonal is absent on the exact shell

If `p_1=p_2=p`, then (3.3) gives `p(A-B)=cn`. For large `N`, `p<n`, `(p,n)=1` and `p>|c|`, impossible. Thus no diagonal membership predicate creates a moving `n` mask.

### G. Signs/root numbers do not create a new coordinate

The residual prime pair has physical product sign `mu(r_1)mu(r_2)=+1` only after the two-copy Gram is formed; no cancellation is claimed from it. Root-number arithmetic has already been spent in the exact centered/reciprocal chronology and is not reused.

## 5. The smallest genuinely moving discrete family

The preceding list exhausts the discrete layers explicitly present in the physical packet. Hence

\[
\boxed{
\textbf{on the generic prime-residual Stage-B cell, the nonexceptional discrete hard-}n\textbf{ family is empty.}
}
\tag{5.1}
\]

If exceptional deletion is postponed, the smallest genuinely moving discrete vector family is the one-coordinate singleton

\[
\boxed{E_N(n)=1_{n\mid N}},
\tag{5.2}
\]

supported at at most one hard prime. No new vector-valued hard-prime theorem is required to control it.

This is the precise resolution of G813's blocker. G813's hostile verdict was correct relative to the evidence available there: the equality packet had not proved that its broad `w_n` container was exhausted by harmless pieces. G861 supplies that missing dependency audit and finds no positive-density discrete `n`-moving mask.

Frozen G812, G815 and G817 independently corroborate exactly this inventory. Frozen G816 supplies a still more general bounded-variation Irving interface, but it is not needed to control a nonexistent generic discrete mask.

## 6. Explicit theorem-facing coefficient after discrete extraction

Up to the at-most-one-prime exceptional layer and other already-certified fixed-power-sparse pieces, the coefficient before G724 can be written in dependency-explicit form as

\[
\begin{aligned}
W_{\rm gen}(A,p_1;B,p_2;n)
={}&\Lambda(n)\omega_P(n)
J_A(A)J_B(B)
T_A(N;A,p_1)T_B(N;B,p_2)\\
&\times 1_{(A,B)=1}1_{(AB,c)=1}
C_A(A,p_1)C_B(B,p_2)\\
&\times\Psi\!\left(\frac AD,\frac{p_1}G;\frac BD,\frac{p_2}G;\frac nP\right).
\end{aligned}
\tag{6.1}
\]

`T_A,T_B` contain the exact fixed-target/window side restrictions. `C_A,C_B` contain the recovered material weights. The genuinely joint remainder `Psi` contains only the inherited fixed-dimensional smooth/localizer data (including any already-certified slow factor); G861 does not redo the reciprocal-phase collapse.

The only long hard-prime arithmetic factor in (6.1) is therefore the intended

\[
\boxed{\Lambda(n)\omega_P(n)\times\text{smooth function of }n/P.}
\tag{6.2}
\]

## 7. Exact/projective separation and norm

The discrete part of (6.1) is already exact-projective: side selectors are `n`-free, bounded-`c` exclusions cost `O_c(1)`, and `(A,B)=1` uses (4.7) with only logarithmic absolute restoration.

For the remaining genuine smooth factor, the frozen concrete `C^{12}`/Abel normalization (G583/G603, with G418/G528 in the smooth scope) gives, for every fixed `E>0`,

\[
\Psi(x,y,z)
=\sum_{\rho\le L^{C(E)}}a_\rho
u_\rho(x)v_\rho(y)t_\rho(z)
+O(L^{-E}),
\tag{7.1}
\]

with total coefficient/smooth-seminorm mass `L^{O_E(1)}` and each `t_rho` a fixed smooth function of `z=n/P`. A direct Abel/Stieltjes superposition gives an equivalent exact bounded-variation formulation.

Tensoring (7.1) with (4.7) gives

\[
W_{\rm gen}
=\sum_{d,\rho}\mu(d)a_\rho
U_{d,\rho}(A,p_1)V_{d,\rho}(B,p_2)
\Lambda(n)\omega_P(n)t_\rho(n/P)
+W_{\rm err}.
\tag{7.2}
\]

G724's injective slope-prime `L^2` identity yields

\[
\|F_{A,d,\rho}\|_2^2,
\|F_{B,d,\rho}\|_2^2
\ll \frac Pd L^{O_E(1)}.
\tag{7.3}
\]

Consequently the full projective budget satisfies

\[
\boxed{
\sum_{d,\rho}|a_\rho|\mathcal T(t_\rho)
\|F_{A,d,\rho}\|_2\|F_{B,d,\rho}\|_2
\ll P L^{C_E}
}
\tag{7.4}
\]

for a fixed `C_E`. There is no polynomial slope-rank loss.

The smooth truncation error is `O(L^{-E})` uniformly and hence is `P^2L^{-E+O(1)}` in the same two-side incidence/Parseval norm. `E` can be chosen after the fixed restoration exponent is known.

## 8. Prime-Fourier admissibility

Every scalar hard-prime coordinate in (7.2) is

\[
\boxed{\Lambda(n)\omega_P(n)t_\rho(n/P)},
\tag{8.1}
\]

not an arbitrary bounded sequence.

Primary/current sources were checked directly on 2026-09-01:

- H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252v4 (current listed version 2013-12-30), treats smoothed von-Mangoldt exponential sums and supplies the relevant strong minor-arc class for controlled smooth weights.
- H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897v4 (current listed version 2014-04-14), develops major-arc formulas for controlled smooth prime weights.

No later correction/withdrawal was indicated by the current arXiv records checked. These sources are used only for the smooth prime class (8.1), never for arbitrary coefficient sequences.

Thus the hard-prime coordinates generated by G861's decomposition satisfy the *type* of source-admissibility demanded by G752; the remaining G724/G814 major/minor and main-functional attachment is a separate integration obligation.

## 9. Consequence for the frontier

G861 proves the missing coefficient-structure statement:

\[
\boxed{
\begin{array}{c}
\text{the broad moving }w_n\text{ family contains no generic discrete hard-}n\text{ mask;}\\
\text{one-count/support/gcd/fixed-target selectors separate exactly and are }n\text{-independent;}\\
\text{the sole literal discontinuous exception }1_{n\mid N}\text{ has support }\le1;\\
\text{the remaining hard-prime coordinate is }\Lambda(n)\times\text{controlled smooth/BV data;}\\
\text{the exact/projective restoration norm is polylogarithmic at }P\text{ scale.}
\end{array}
}
\tag{9.1}
\]

So a new coefficient-blind or arbitrary-vector-valued hard-prime theorem is **not** needed for the supposed moving discrete family. The G813 blocker was an evidence/type gap rather than a discovered physical discontinuous mask, and this gap is discharged at the G861 interface.

G861 deliberately does **not** claim by itself that the entire physical Stage-B theorem is now hostile-certified: one must still attach (7.2) through the full G724/G752 major/minor argument and satisfy G814's main-functional compatibility criterion. Frozen G812 independently claims that broader integration, but that global conclusion is not used as a premise here.

**U1 Stage A remains OPEN. Whole U1 equality remains OPEN. Binary Goldbach remains OPEN.**

## 10. Diagnostic checker

`outputs/G861/CHECKER.py` verifies with exact rational exponent arithmetic that throughout the relevant strict strip:

- `R^2>D`, giving residual-prime one-count per slope;
- `H,R,G,D<P`, so the hard prime cannot divide supported non-target variables;
- `P>N^{1/2}`, so the fixed target has at most one hard prime divisor.

It returned PASS. The computation is diagnostic only.

No Lean/lake command was run. No push was performed.

