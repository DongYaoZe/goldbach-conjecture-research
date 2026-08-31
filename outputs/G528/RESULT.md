# G528 RESULT — G509 prime-sensitive logarithmic collar survives only after a nonprimitive-numerator repair

Date: 2026-08-31  
Durable child: `goldbach-g528-260831`  
Logical session: `s_c63f77141768cf779652e624`

## Executive verdict

\[
\boxed{\textbf{REPAIR — the fixed-polylog conclusion survives, but G509's proof is not source-correct as written.}}
\]

The central G509 claim can be made source-legal:

> On every fixed compact
> \[
> K_\beta\Subset(9/16,7/12),
> \]
> in the Route205 transition anatomy
> \[
> q=pr,\qquad
> P=N^\beta,\quad R=N^\rho,\quad G=N^{1/2-\rho},
> \]
> with
> \[
> \lambda=2\beta-1,\qquad \rho=\lambda+\delta,
> \qquad Z=N^\delta=R/N^\lambda,
> \]
> there exists a **fixed finite** exponent `C_0`, independent of `N`, `delta`, and the material frequency, such that the fully restored selected transition packet satisfies
> \[
> \boxed{
> \mathcal T_{\rm collar}(Z)
> \ll
> N Z^{-1/4}(\log N)^{C_0}
> +N^{1-c_\beta},
> }
> \tag{0.1}
> \]
> for some fixed `c_beta>0` on the compact beta set, provided the structural transition collar itself is source-legal.

Consequently the **weakest explicit asymptotic condition furnished by this bound** for

\[
\mathcal T_{\rm collar}=o(N/\log N)
\]
is

\[
\boxed{
\frac{Z^{1/4}}{(\log N)^{C_0+1}}\longrightarrow\infty,
}
\tag{0.2}
\]

equivalently

\[
\boxed{
\frac{Z}{(\log N)^{4(C_0+1)}}\longrightarrow\infty.
}
\tag{0.3}
\]

Thus if `Z=(log N)^C`, every fixed

\[
\boxed{C>4(C_0+1)}
\tag{0.4}
\]
works. G509's convenient choice `C_1=4(C_0+2)` is safe but is not the weakest condition.

The repair is necessary because one sentence in G509 is false: the Route205 material numerator is **not automatically primitive**. G484 explicitly warns that additive reciprocity does not require `(K,q)=1` and that nonprimitive material numerator layers must be retained. G509's claim that Irving's final `a=uvc` support-removal step “disappears” cannot be promoted.

The good news is that this does **not** force the G488 subpower `exp(C log N/loglog N)` overhead. In the prime-sensitive transition geometry, Irving's exact support-removal can be redone with reciprocal divisor weights. The large reciprocal variable is prime; after separating the `O(1)` primes dividing the fixed material numerator, the remaining gcd states cost only

\[
\sigma_{-1}(K)\ll\log\log |K|
\]

in the first branch and

\[
\sigma_{-5/4}(K)\le\zeta(5/4)
\]

in the critical branch. This is a genuine fixed-polylog repair, pointwise in the material numerator.

A second clarification is also required. Irving's `q^epsilon` in Lemma 2.1 hides not only divisor factors but an exact Fouvry--Shparlinski completion logarithm and totient ratios. These are still only fixed logarithmic losses after the actual `r`-average, so they can be absorbed in `C_0`; but the prose “the prime logarithm cancels the Route125 lift” should be read **after** these positive source logs have been included in `C_0`, not as a log-exact identity for the raw theorem.

No numerical value of `C_0` is certified here. The inherited Vaughan/smooth/divisor weights are recorded only as fixed-order divisor/log-bounded objects. What is certified is the existence of one fixed exponent.

The equality line `Z=1` and any collar failing (0.2) remain open. Goldbach remains open.

---

## 1. Exact transition geometry

Work on the hostile-certified Route205/216 residual-free U1 off-zero packet. Let

\[
Q_{\rm phys}=N^{1/2},
\qquad
P=N^\beta,
\qquad
\frac9{16}<\beta<\frac7{12},
\]

and put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\tag{1.1}
\]

The structural complement to the strict Route205 divisor window is giant-prime times tiny cofactor. In the lower transition family G509 writes

\[
q=pr,
\qquad
p\asymp G=N^{1/2-\rho},
\qquad
r\asymp R=N^\rho,
\tag{1.2}
\]

with `p` a unique actual prime and

\[
\rho=\lambda+\delta,
\qquad
0\le\delta\le w(N),
\qquad
Z=N^\delta.
\tag{1.3}
\]

The Route205 reciprocity orientation sets Irving's variables to

\[
L=R,
\qquad
M=G,
\qquad
Q_{\rm Irving}=P.
\tag{1.4}
\]

The two restored power exponents are

\[
E_1
=\beta+\frac14+\frac\rho2,
\tag{1.5}
\]

\[
E_2
=\frac\beta2+\frac34-\frac\rho4.
\tag{1.6}
\]

At `rho=lambda+delta`,

\[
\boxed{
E_2=1-\frac\delta4,
}
\tag{1.7}
\]

while

\[
E_1
=2\beta-\frac14+\frac\delta2.
\tag{1.8}
\]

Hence only the second Irving branch is logarithmically critical near the lower equality line. The critical power gain is exactly

\[
N^{-\delta/4}=Z^{-1/4}.
\tag{1.9}
\]

This algebra is unchanged by the source repair below.

---

## 2. What Irving actually prints

Primary source:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, cached text

`outputs/G483/sources/irving1301.6372.txt`

SHA-256

`2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100`.

For bounded reciprocal-variable coefficients, Irving Lemma 3.2 states

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac a{LMQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}L^{5/4}M^{3/2}
\right)(aQ)^\varepsilon.
\tag{2.1}
\]

G483 correctly hostile-certified the proof-level extension from separated coefficients `alpha_l beta_m` to an arbitrary bounded pair mask `gamma_{l,m}`. G528 finds no problem with that extension.

However, the printed `(aQ)^epsilon` cannot be used in a shrinking collar by choosing `epsilon=epsilon(N)`. G488 is correct: the implied constant is not uniform in such a choice.

To obtain a logarithmic collar one must reopen the proof and replace each suppressed factor by an actual fixed-logarithmic estimate in the special prime-sensitive geometry.

---

## 3. Exact sources of the epsilon losses

The full Irving proof gives three relevant sources.

### 3.1 Short Kloosterman estimate

Irving Lemma 2.1 is explicitly described as a weakening of Fouvry--Shparlinski obtained by inserting crude estimates for `phi` and `tau`.

The underlying primary Fouvry--Shparlinski source is

`outputs/G362/sources/fouvry_shparlinski_2011.txt`

SHA-256

`EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`.

Their exact short Kloosterman--Ramanujan bound retains:

- a Ramanujan term with the exact gcd and `phi` ratios;
- a square-root term
  \[
  \boxed{
  \tau(c)\tau((b,c))\log(2c)c^{1/2}.
  }
  \tag{3.1}
  \]

Thus Irving's `c^epsilon` hides a genuine completion logarithm in addition to divisor/totient factors.

### 3.2 Gcd-difference sum

Irving later uses

\[
\sum_{h\le H}(h,n)
\ll H\tau(n)
\ll_\varepsilon Hn^\varepsilon.
\tag{3.2}
\]

The first inequality is already explicit. The second is only a convenience and can be replaced by divisor moments after summing the cofactor family.

### 3.3 Removing coefficient support coprime to the numerator

Irving initially assumes the reciprocal-variable coefficients are supported on integers coprime to the fixed numerator `a`. He removes this by writing

\[
(l,a)=u,
\quad a=bu,
\quad l=ku,
\]

then

\[
(m,b)=v,
\quad m=vj,
\quad b=cv,
\]

so

\[
\boxed{a=uvc.}
\tag{3.3}
\]

The paper then bounds the number of such factorizations by `O(a^epsilon)`.

This is the delicate source step that G509 incorrectly deletes.

---

## 4. Grouped Vaughan coefficient on the averaged-modulus variable

G509 places a nontrivial grouped coefficient on Irving's **averaged modulus**:

\[
\sum_{n\sim P}|\eta_n|
\left|
\sum_{r\sim R}
\sum_{p\sim G}^{p\ {m prime}}
\gamma_{r,p}
 e_n(A\overline{rp})
\right|.
\tag{4.1}
\]

This is not literally the printed Lemma 3.2, which has an unweighted modulus sum. Nevertheless the extension is legal.

For fixed `r`, Irving's proof begins with Cauchy over the averaged modulus. Replace

\[
P^{1/2}
\left(\sum_{n\sim P}|S_r(n)|^2\right)^{1/2}
\]

by the exact weighted Cauchy inequality

\[
\left(\sum_{n\sim P}|\eta_n|^2\right)^{1/2}
\left(\sum_{n\sim P}|S_r(n)|^2\right)^{1/2}.
\tag{4.2}
\]

The second factor is unchanged from Irving's proof.

For the complete asymmetric-Vaughan `B` packet, grouping at fixed product gives a fixed-order divisor/log coefficient. Thus for fixed integers `J,B`,

\[
|\eta_n|\ll \tau_J(n)(\log N)^B.
\tag{4.3}
\]

Standard fixed divisor moments imply

\[
\boxed{
\sum_{n\sim P}|\eta_n|^2
\ll
P(\log N)^{C_\eta}
}
\tag{4.4}
\]

for a fixed exponent `C_eta` depending only on the frozen decomposition.

Therefore the modulus weight changes Irving's estimate by only a fixed logarithmic power. No `N^epsilon` is needed here, and there is no polynomial restoration of the `d ell k=n` representation family.

**G509 conclusion: survives, but the weighted Cauchy step should be stated explicitly.**

---

## 5. The forced prime really gives the critical `1/log G`

The prime restriction is structural, not an artificial sieve weight. In the transition anatomy the large factor is a unique actual prime.

### 5.1 Diagonal branch

For the diagonal `p_1=p_2`,

\[
\#\{p\sim G:p\text{ prime}\}
\ll G/\log G.
\]

After Cauchy this gives

\[
\boxed{
\frac{P R G^{1/2}}{(\log G)^{1/2}}
}
\tag{5.1}
\]

up to fixed positive logarithmic factors.

### 5.2 Critical square-root branch

For distinct primes there are

\[
\ll G^2/(\log G)^2
\]

ordered pairs. The Kloosterman modulus is

\[
c=r p_1p_2\asymp RG^2.
\]

The square-root part of Fouvry--Shparlinski therefore contributes, before Cauchy and ignoring only the explicitly fixed divisor/log factors,

\[
(RG^2)^{1/2}\frac{G^2}{(\log G)^2}
=
R^{1/2}\frac{G^3}{(\log G)^2}.
\]

After the averaged-modulus Cauchy and the outer `r` sum one gets

\[
\boxed{
\frac{P^{1/2}R^{5/4}G^{3/2}}{\log G}
}
\tag{5.2}
\]

up to a fixed power of `log N`.

This is exactly the critical Route213/509 branch. Thus the full `1/log G` prime cardinality gain survives source audit.

No distribution theorem for prime pairs is being claimed: it is only the trivial upper bound on the number of two prime variables.

---

## 6. The exact divisor/phi factors remain polylogarithmic

On the coprime-to-numerator part of the source proof, for distinct `p_1,p_2` one has

\[
(b,c)=(p_1-p_2,r),
\qquad
c=r p_1p_2.
\tag{6.1}
\]

The squarefree physical support gives

\[
\tau(c)\ll\tau(r),
\qquad
\tau((b,c))\le\tau(r).
\tag{6.2}
\]

Every fixed moment of `tau(r)` over `r~R` is

\[
R(\log R)^{O(1)}.
\tag{6.3}
\]

The exact totient ratios satisfy

\[
\frac n{\phi(n)}\ll\log\log(3n),
\tag{6.4}
\]

so they also cost only iterated logarithms.

The explicit source factor `log(2c)` in (3.1) is a real positive logarithm. After the final square root and `r`-moment summation it remains a fixed positive log power. It therefore belongs in `C_0`.

This is the first clarification to G509's wording:

\[
\boxed{
\text{prime density gives }1/\log G\text{ in the critical branch, but the raw source also carries fixed positive logs.}
}
\tag{6.5}
\]

The existence of a fixed `C_0` is unaffected.

---

## 7. The Ramanujan/gcd branch is not critical

The exact source also has the non-square-root Ramanujan term. No prime-pair theorem is needed to control it.

For fixed `p_1`, enlarge the second prime variable to all differences and use

\[
\sum_{|h|\ll G}(h,r)
\ll G\tau(r).
\]

Then

\[
\sum_{p_1\sim G}^{p_1\ {m prime}}
\sum_{p_2\sim G}^{p_2\ {m prime}}
(p_1-p_2,r)
\ll
\frac{G^2}{\log G}\tau(r).
\tag{7.1}
\]

After the exact `phi` ratios, weighted modulus Cauchy, and `r` sum, the resulting sizes are bounded by fixed logarithmic multiples of

\[
P^{1/2}RG,
\qquad
PR^{1/2}.
\tag{7.2}
\]

Their power exponents are

\[
\frac\beta2+\frac12,
\qquad
\beta+\frac\rho2,
\tag{7.3}
\]

respectively. Both are uniformly below one throughout the Route205 strip. Hence even deliberately crude logarithmic treatment of this branch cannot control the collar threshold.

---

## 8. Fatal sentence in G509: the material numerator is not automatically primitive

G509 says:

> “For the primitive Route205 transition packet the third source disappears: both physical reciprocal factors divide the primitive physical modulus, so they are already coprime to the material numerator before Irving is invoked.”

This is false as an inherited Route205 statement.

G484's hostile end-to-end audit explicitly says:

\[
\boxed{
\text{Additive reciprocity does not require }(K,q)=1;
\text{ Irving Lemma 3.2 permits arbitrary integer numerator.}
}
\tag{8.1}
\]

It then keeps numerator gcd layers rather than pretending every material frequency is primitive.

G405 independently performs an explicit descent with

\[
D=(K_j,q).
\]

Therefore the G509 proof cannot simply erase Irving's final support-removal step.

This makes the assigned verdict **REPAIR**, not unconditional PASS.

---

## 9. Repair: split the primes dividing the material numerator

Let `A!=0` be one fixed material numerator. On the Route125 material range,

\[
|A|=N^{O(1)}.
\tag{9.1}
\]

Split the large-prime variable into

\[
\mathcal P_A
=\{p\sim G:p\mid A\}
\]

and its complement.

Since `G=N^{c+o(1)}` with fixed `c>0` on a compact beta strip,

\[
\boxed{
\#\mathcal P_A
\le\frac{\log|A|}{\log G}=O(1).
}
\tag{9.2}
\]

This agrees with G489's independently audited exceptional-prime ledger. In the physical material parametrization `A=Nh`, the giant prime is longer than the frequency, so `p|h` is impossible; a giant prime dividing `A` must come from the fixed target and there are only `O(1)` such factors.

Even without using that stronger interpretation, (9.2) is enough.

Replaying the Cauchy calculation with only `O(1)` values of the `p` variable gives fixed-power-smaller branches of shapes

\[
PR,
\qquad
P^{1/2}R^{5/4}G^{1/2},
\tag{9.3}
\]

up to fixed logarithms. At the equality scale `rho=lambda`, their exponents are

\[
3\beta-1
\le\frac34,
\tag{9.4}
\]

and

\[
2\beta-\frac12
\le\frac23
\tag{9.5}
\]

at the hostile top. On a shrinking collar they remain fixed-power below one. Therefore the entire `p|A` sector is irrelevant to the logarithmic threshold.

---

## 10. Repair: sum the remaining numerator gcd states with reciprocal powers

Now assume `p\nmid A`.

Irving's exact final decomposition starts with

\[
u=(r,A),
\qquad
r=uk,
\qquad
A=ub.
\tag{10.1}
\]

The second source gcd is

\[
v=(p,b).
\]

Since `p` is prime and `p\nmid A`,

\[
\boxed{v=1.}
\tag{10.2}
\]

Thus the source's crude count of all triples `A=uvc` is unnecessary.

For each `u|A`, the transformed Irving parameters are

\[
L_u=R/u,
\qquad
M_u=G,
\qquad
Q_u=P,
\qquad
A_u=A/u.
\tag{10.3}
\]

The conductor ratio is exactly invariant:

\[
\boxed{
\frac{A_u}{L_uM_uQ_u}
=
\frac A{RGP}.
}
\tag{10.4}
\]

The first Irving branch scales by

\[
u^{-1},
\]

while the critical second branch scales by

\[
u^{-5/4}.
\]

Therefore summing every possible material-numerator gcd state costs only

\[
\boxed{
\sum_{u|A}u^{-1}
=\sigma_{-1}(A)\ll\log\log(3|A|),
}
\tag{10.5}
\]

and

\[
\boxed{
\sum_{u|A}u^{-5/4}
\le\zeta(5/4).
}
\tag{10.6}
\]

This is a pointwise-in-`A` proof. It uses no target average, no cancellation in the physical Möbius sign, and no choice `epsilon=epsilon(N)`.

The nonprimitive numerator problem is therefore **fully repairable at fixed polylog cost** in this prime-sensitive transition geometry.

This is the main new G528 observation beyond G509/G488.

---

## 11. Smooth reciprocity factor and material-frequency family

After additive reciprocity the Archimedean factor is

\[
e(A/(rpn)).
\tag{11.1}
\]

On `r~R`, `p~G`, `n~P`, its normalized variation is measured by

\[
\kappa_A=\frac{|A|}{RGP}.
\tag{11.2}
\]

For material `A=Nh` and Route125 frequency length

\[
H\asymp Q_{\rm phys}P/N,
\]

one has

\[
\kappa_A\asymp |h|/H.
\tag{11.3}
\]

On a standard enlarged material range `|h|<=H(log N)^B`, every fixed normalized derivative is bounded by a fixed power of `log N`; beyond it the smooth Fourier tail is arbitrary-power small.

Hence this factor may be removed by ordinary one-/two-dimensional Abel summation at fixed polylog cost. A generic `N^{o(1)}` tensor restoration is not forced at collar resolution.

The Poisson prefactor `H^{-1}` and the complete material-frequency mass cancel at power scale, as already audited in Route205/G483. This gives no negative logarithm but also no polynomial loss. Any fixed material/smooth logarithms are absorbed in `C_0`.

The `h=0` mode is not part of this proof. It remains globally deleted by Route135 before the Route205 physical-modulus partition. G528 makes no sectorwise zero-mode claim.

---

## 12. Route125 logarithmic lift and net prime density

The Route125 lifted coefficient contains

\[
\frac{\log b\log f}{\log(mf)}
\asymp\log N
\tag{12.1}
\]

on the macroscopic Route205 cells.

The critical prime-sensitive Irving branch supplies

\[
1/\log G.
\tag{12.2}
\]

On a fixed compact beta strip and a shrinking transition collar,

\[
\log G\asymp\log N.
\tag{12.3}
\]

Thus the **leading** prime-density logarithm cancels the Route125 lift up to a fixed constant.

But after source audit the correct statement is

\[
\boxed{
\text{lift }L
\times
\text{prime density }L^{-1}
\times
\text{source/divisor/smooth logs }L^{C_*}
=L^{C_0}.
}
\tag{12.4}
\]

The exponent `C_0` includes:

- the explicit Fouvry--Shparlinski completion log;
- fixed `tau` moments;
- totient-ratio `loglog` costs;
- the grouped `eta_n` second moment;
- the first-branch `sigma_{-1}(A)` factor;
- smooth/Abel/material-frequency enlargement;
- fixed dyadic/Vaughan family counts.

All are fixed logarithmic powers or smaller.

The proof does **not** determine a numerical minimal `C_0`, because the inherited grouped/smooth weights are specified only by fixed-order divisor/log bounds. A numerical constant would require freezing and expanding every such exponent. The existence of some fixed exponent is source-legal.

---

## 13. Full corrected source-level estimate before power normalization

The preceding proof gives, schematically but with every omitted factor bounded by a fixed logarithmic power,

\[
\begin{aligned}
\mathcal S(A;P,R,G)
\ll (\log N)^C\Bigg(&
\frac{PRG^{1/2}}{(\log G)^{1/2}}
+
\frac{P^{1/2}R^{5/4}G^{3/2}}{\log G}
\\
&+P^{1/2}RG
+PR^{1/2}
+PR
+P^{1/2}R^{5/4}G^{1/2}
\Bigg).
\end{aligned}
\tag{13.1}
\]

The first two terms are the prime-restricted Irving branches. The next two cover the exact Ramanujan/gcd side at deliberately crude logarithmic precision. The final two cover the sparse `p|A` sector.

At

\[
\rho=\lambda+\delta
\]

all terms except the second have a fixed positive power margin on every compact beta strip. The second has exactly

\[
N^{1-\delta/4}/\log G
=N Z^{-1/4}/\log G.
\tag{13.2}
\]

After Route125 lift/frequency/smooth restoration this becomes (0.1).

---

## 14. Uniformity in the shrinking collar

Let

\[
K_\beta\Subset(9/16,7/12)
\]

be fixed. G509's structural anatomy requires

\[
3w(N)<\min\{\nu-\lambda,\nu-2\lambda\}.
\tag{14.1}
\]

On a compact beta strip the right side is bounded below by a fixed positive constant, so every `w(N)->0` satisfies (14.1) eventually.

Uniformly for

\[
0\le\delta\le w(N),
\]

all source conditions used above are stable:

1. `P,R,G` remain fixed positive powers of `N`;
2. `log G asymp log N`;
3. the temporary `LM^2<=Q^2` branch in Irving's proof is safely satisfied where needed (and the theorem itself has no external `L,M<=Q` condition);
4. the conductor ratio is uniformly polylogarithmic on the material range;
5. divisor-moment constants depend only on fixed divisor orders, not on `delta`;
6. Chebyshev/PNT upper bounds for prime counts are uniform;
7. the first Irving branch, gcd branch, and `p|A` branch retain fixed power margins.

The statement is **not** promoted to a simultaneous moving endpoint `beta(N)->7/12` unless (14.1) is separately checked. At `7/12`, the structural gap `nu-2lambda` collapses.

The equality line

\[
\delta=0,
\qquad Z=1,
\]

remains critical: no logarithmic gain is generated by the repaired source proof itself beyond the forced prime density already spent against the Route125 lift.

---

## 15. Exact family ledger

No hidden polynomial family is introduced by the repair.

- Fixed adversarial target `N`: never averaged.
- Physical squarefree modulus sign `mu(q)`: retained inside the bounded one-count pair mask; no cancellation credit is claimed from it.
- Transition representation `q=pr`: giant prime is unique in the structural anatomy.
- One-count factor selection: each selected physical `q` appears once.
- Grouped Vaughan representations: absorbed in `eta_n`; paid by one fixed second moment, not by multiplying representation counts.
- Numerator gcd states: summed with reciprocal divisor weights (10.5)--(10.6), not by `tau(A)`.
- Giant primes dividing `A`: only `O(1)` and fixed-power negligible.
- `r`-divisor/gcd factors: paid by fixed moments over the already-present `r` family.
- Material frequencies: restored against the existing Poisson normalization; no extra power.
- Zero frequency: globally Route135, not re-deleted here.
- Collar dyadic `Z` cells: `Z^{-1/4}` is geometric; a union `Z>=Z_0` is dominated by its first cell and does not require an additional full `log N` factor.
- Other smooth/Vaughan/dyadic cells: fixed polynomial in `log N`, absorbed in `C_0`.

Signed Möbius/`kappa` structure is not silently replaced by a positive theorem: the source bound takes absolute values only at the same theorem-facing Cauchy/Irving stages already present in Route205. G528 claims no new signed cancellation.

---

## 16. Weakest explicit `Z` condition

Let

\[
L=\log N.
\]

From (0.1), the critical contribution divided by the parent target `N/L` is

\[
\frac{N Z^{-1/4}L^{C_0}}{N/L}
=
\frac{L^{C_0+1}}{Z^{1/4}}.
\tag{16.1}
\]

Hence the exact condition supplied by this estimate is

\[
\boxed{
Z^{1/4}/L^{C_0+1}\to\infty.
}
\tag{16.2}
\]

Equivalently,

\[
\boxed{
Z/L^{4(C_0+1)}\to\infty.
}
\tag{16.3}
\]

Three useful calibrations follow.

1. If
   \[
   Z=L^C,
   \]
   any fixed
   \[
   C>4(C_0+1)
   \]
   suffices.
2. At
   \[
   C=4(C_0+1),
   \]
   the bound reaches only `O(N/L)`, not little-oh.
3. The genuinely weakest threshold may be written
   \[
   Z=L^{4(C_0+1)}\omega(N),
   \qquad
   \omega(N)\to\infty.
   \]

G509's

\[
C_1=4(C_0+2)
\]

is therefore a valid convenient slack choice.

---

## 17. PASS / REPAIR / FAIL table

| G509 logarithmic-refinement item | G528 verdict |
|---|---|
| critical power `E_2=1-delta/4` | **PASS** |
| unique giant-prime transition anatomy on a compact beta strip | **accepted project input; collar margin must remain strict** |
| arbitrary bounded physical pair mask in Irving Lemma 3.2 | **PASS, source-audited by G483 and rechecked** |
| grouped `eta_n` may weight Irving's modulus sum | **REPAIR/PASS after explicit weighted Cauchy + divisor L2 moment** |
| prime diagonal gives `1/sqrt(log G)` | **PASS** |
| critical prime pair count gives `1/log G` | **PASS** |
| a prime-pair distribution theorem is needed | **NO; simple prime cardinality suffices** |
| Irving `q^epsilon` is purely a divisor-moment shorthand | **REPAIR; exact FS source also has phi ratios and a completion log** |
| those exact source factors are fixed-polylog after the `r` family | **PASS** |
| material numerator is automatically primitive | **FAIL** |
| therefore Irving's final `a=uvc` step disappears | **FAIL** |
| nonprimitive source step can nevertheless be fixed-polylog | **PASS after split `p|A` + reciprocal `u` sums** |
| `p|A` giant-prime sector | **fixed-power negligible** |
| smooth reciprocity/material-frequency restoration | **fixed-polylog with direct Abel/smooth tail** |
| Route125 lift consumes one positive `log N` | **PASS** |
| critical prime density supplies one negative `log G~log N` | **PASS** |
| one fixed finite total `C_0` exists | **PASS after repair** |
| a numerical minimal `C_0` is presently certified | **NO** |
| G509 sufficient `C_1=4(C_0+2)` | **PASS, nonminimal** |
| weakest condition from the audited bound | **`Z^(1/4)/L^(C0+1)->infinity`** |
| exact equality / bounded inner collar | **OPEN** |
| Goldbach | **OPEN** |

---

## 18. Parent-safe replacement statement

The safe replacement for G509's logarithmic-refinement lemma is:

> **Prime-sensitive Irving transition lemma, repaired source version.**  
> Fix a compact `K_beta` inside `(9/16,7/12)` and a source-legal shrinking lower Route205 transition collar. Put `rho=lambda+delta`, `Z=N^delta`, `R=N^rho`, `G=N^(1/2-rho)`, `P=N^beta`. On the complete nonzero material-frequency Route205 grouped Vaughan packet, keep the unique giant prime restriction. Then, after (i) weighted Cauchy in Irving's averaged modulus using the grouped Vaughan `L2` moment, (ii) the exact Fouvry--Shparlinski short-Kloosterman factors, (iii) splitting the `O(1)` giant primes dividing the material numerator, and (iv) summing the remaining numerator-gcd states with `sigma_-1`/`sigma_-5/4` weights, there is a fixed finite `C_0` such that
> \[
> \mathcal T_{\rm collar}(Z)
> \ll N Z^{-1/4}(\log N)^{C_0}+N^{1-c_\beta}.
> \]
> Hence every collar with
> \[
> Z^{1/4}/(\log N)^{C_0+1}\to\infty
> \]
> is `o(N/log N)` after complete Route125 logarithmic/material restoration. Equality and the remaining bounded-polylog inner collar are not deleted.

This repairs the exact point at which G509 overstated the primitive numerator and preserves its strategic conclusion: G488's coarse `1/loglog N` shoulder is not the true source barrier once the forced prime structure of the transition anatomy is used.

It does **not** close the equality packet, residual-free U1 as a whole, H5 as a whole, or Goldbach.

---

## 19. Provenance

Primary sources directly checked:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 2.1 and Lemma 3.2 proof. Cached text SHA-256:
   `2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100`.
2. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, exact short Kloosterman--Ramanujan Lemma 2.1. Cached text SHA-256:
   `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`.

Key local project audits/routes used to check inheritance and bookkeeping:

- Route125;
- Route200;
- hostile-certified Route205;
- Route213;
- Route214;
- Route216;
- G471;
- G483;
- G484;
- G488;
- G489;
- G501;
- G405;
- G509 itself only after the above source/interface checks were understood.

No Lean/lake command was used. No push was performed. G528 writes only under `outputs/G528`.

\[
\boxed{\text{Goldbach remains OPEN.}}
