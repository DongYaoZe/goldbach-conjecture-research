# G126 RESULT — exact pre-Cauchy four-product reformulation; current dispersion tools still miss the prime quotient

Date: 2026-08-29  
Durable child: `goldbach-g126-260829`  
Logical session: `s_a80186ca3c87a8a12d41340d`

## Executive verdict

**No current Bettin--Chandee / Deshouillers--Iwaniec / Assing--Blomer--Li / Wright / Milićević--Qin--Wu theorem checked here closes the reflected rough Möbius packet before the first large Cauchy step.**

There is, however, a clean exact reformulation which sharpens the missing theorem substantially.

For the squarefree least-prime packet, the shortest sign-preserving identity is

\[
\boxed{
\mu(r)=-\frac1{\log r}\sum_{cd=r}\mu(c)\Lambda(d).
}
\tag{1}
\]

Because `r` is squarefree, every nonzero `Lambda(d)` in (1) comes from a **prime divisor** `d|r`, and

\[
-\mu(c)\frac{\log d}{\log r}
=\mu(r)\frac{\log d}{\log r}.
\tag{2}
\]

Thus every prime-peel term carries the **same Möbius sign as the original `r`**, and the normalized weights add to one. This expansion does not itself create cancellation; it transfers the parity obstruction to a shorter Möbius factor `mu(c)` and a **second von Mangoldt factor `Lambda(d)`**.

Applying the exact four-piece Vaughan identity to the reflected prime `Lambda(N-pcd)` turns every nonboundary term into

\[
\boxed{ab+pcd=N,}
\tag{3}
\]

with explicit Vaughan coefficients on `a,b`, the least-prime/rough Möbius coefficient on `p,c`, and a prime coefficient on `d`.

The first exact illegal step in every attempted standard AP reduction is now visible. Taking

\[
q=pc
\]

gives

\[
ab\equiv N\pmod q,
\qquad
\boxed{d=\frac{N-ab}{q}},
\tag{4}
\]

so the AP sum carries the essential reflected quotient weight

\[
\boxed{
\Lambda\!\left(\frac{N-ab}{q}\right).
}
\tag{5}
\]

Wright-type product-AP theorems control the same congruence only **after (5) is removed**. ABL PrimeAP also counts one prime in a progression but does not impose that the quotient is prime. BC/DI/MQW enter only after one has already created a Kloosterman phase by dispersion/completion; they do not estimate (3) directly while retaining both the signed `p,c` family and (5).

The weakest useful new input is therefore not a general arbitrary-coefficient four-variable theorem. It is a **special pre-Cauchy signed least-prime bilinear dispersion theorem** for

\[
\sum_q\lambda(q)
\sum_d \Lambda(d)\,\gamma(N-qd),
\tag{6}
\]

where `q=pc`, `p<=N^(1/10-epsilon)`, `p=P^-(q)`, the coefficient `lambda(q)` is exactly the signed rough-Möbius coefficient generated below, and `gamma` ranges only over the three nonboundary Vaughan classes. The theorem must include its diagonal/main term and be uniform in the fixed Goldbach target `N`.

**Goldbach remains open.**

---

## 1. Exact packet being audited

The full-centered Route064 unique-small-prime coefficient for squarefree

\[
m=pr,\qquad p\le \alpha<P^-(r),
\]

is

\[
-\log p-\mathfrak S(N)\mu(r)
+O_A((\log N)^{-A}).
\tag{7}
\]

Hence the genuine centered parity term is a rough shifted Möbius-prime correlation

\[
\sum_{p,r}\mu(r)\Lambda(N-pr)
\tag{8}
\]

(up to the common local factor `mathfrak S(N)` and the exact support), while the physical `-log p` term is separate. G112/G114 also use a harder derivative-weighted stress-test with an outer `log p`.

To cover both exact variants, write

\[
\mathcal T_\Xi(N)
=
\sum_{p\le\alpha}\omega_p
\sum_{r<N/p}
\mu(r)\,\Xi_{p,N}(r)\,\Lambda(N-pr),
\tag{9}
\]

where `Xi` retains all exact squarefree, rough, gcd, dyadic and endpoint restrictions, and

- `omega_p=1` for the centered Möbius packet;
- `omega_p=log p` for the derivative-weighted hostile stress test.

For the clean unique-small-prime packet, `Xi` contains `P^-(r)>alpha`; for the canonical least-prime form it contains `P^-(r)>p`.

Nothing below requires replacing either selector by an easier one.

---

## 2. Exact sign-preserving Möbius peel

The Dirichlet-convolution identity

\[
\mu*\Lambda=-\mu\log
\]

gives, for every `r>1`,

\[
\mu(r)
=-\frac{1}{\log r}
\sum_{cd=r}\mu(c)\Lambda(d).
\tag{10}
\]

On squarefree support, `d` is prime and `(c,d)=1`. If `r=cd` with `d` prime, then `mu(c)=-mu(r)`, so

\[
-\mu(c)\frac{\Lambda(d)}{\log r}
=\mu(r)\frac{\log d}{\log r}.
\tag{11}
\]

Moreover

\[
\sum_{d\mid r\atop d\ {
m prime}}
\frac{\log d}{\log r}=1.
\tag{12}
\]

Therefore the peel has three exact properties which matter for dispersion:

1. it preserves the original Möbius sign term by term;
2. it has total normalized prime-divisor mass exactly one;
3. it creates a second prime weight `Lambda(d)` rather than removing parity.

Substitution into (9) yields

\[
\boxed{
\mathcal T_\Xi(N)
=-\sum_{p,c,d}
\omega_p\frac{\mu(c)\Lambda(d)}{\log(cd)}
\Xi_{p,N}(cd)\Lambda(N-pcd).
}
\tag{13}
\]

For the canonical least-prime support this includes

\[
p<P^-(c),\qquad d>p,\qquad (c,d)=1,
\tag{14}
\]

and for the clean unique-small-prime packet the two lower bounds are strengthened from `p` to `alpha`.

A finite check of (10)--(12) on squarefree `r<=200` gave zero sign failures. A second finite check of the combined additive-product expansion at `N=50,80,100,140` agreed with the original packet to numerical error below `3\cdot10^{-14}`.

---

## 3. The `1/log(cd)` factor separates exactly

The denominator in (13) is not a hidden coefficient-hypothesis obstruction. For `cd>1`,

\[
\boxed{
\frac1{\log(cd)}
=\int_0^\infty c^{-t}d^{-t}\,dt.
}
\tag{15}
\]

On `cd\asymp R`, put `t=\tau/\log R`. Then

\[
\frac1{\log(cd)}
=
\frac1{\log R}
\int_0^\infty
c^{-\tau/\log R}d^{-\tau/\log R}\,d\tau.
\tag{16}
\]

Since `(cd)^{-\tau/\log R}` decays exponentially in `tau`, arbitrary-log estimates only need uniformity for `tau=O(loglog N)` after an exponentially small tail.

Thus the logarithmic denominator can be separated **exactly**, without absolute values and without losing the Möbius sign.

---

## 4. Exact Vaughan expansion and the four-product equation

Use the standard exact four-piece Vaughan identity. For `U,V>1`, set

\[
c_V(k)=\sum_{e\mid k\atop e\le V}\mu(e).
\]

Then

\[
\Lambda(n)=a_1(n)+a_2(n)+a_3(n)+a_4(n),
\tag{17}
\]

where

\[
a_1(n)=\Lambda(n)1_{n\le U},
\]

\[
a_2(n)=
-\sum_{meh=n\atop m\le U,e\le V}
\Lambda(m)\mu(e),
\]

\[
a_3(n)=
\sum_{eh=n\atop e\le V}\mu(e)\log h,
\]

\[
a_4(n)=
-\sum_{mk=n\atop m>U,k>1}
\Lambda(m)c_V(k),
\tag{18}
\]

with `a4` effectively supported on `k>V`.

Taking for concreteness `U=V=N^(1/3)` makes the `a1` boundary power-small in a genuine least-prime parametrization:

\[
\mathcal T_{a_1}\ll N^{1/3}(\log N)^{O(1)}
=o(N/\log N).
\tag{19}
\]

The three nonboundary pieces are exact two-factor convolutions `n=ab`:

\[
\alpha_2(a)
=-\sum_{me=a\atop m\le U,e\le V}\Lambda(m)\mu(e),
\qquad \beta_2(b)=1,
\tag{20}
\]

\[
\alpha_3(a)=\mu(a)1_{a\le V},
\qquad \beta_3(b)=\log b,
\tag{21}
\]

\[
\alpha_4(a)=-\Lambda(a)1_{a>U},
\qquad \beta_4(b)=c_V(b)1_{b>V}.
\tag{22}
\]

Substituting (17)--(22) into (13) gives, for `j=2,3,4`,

\[
\boxed{
\mathcal T_j
= -\!\sum_{ab+pcd=N}
\omega_p\,\alpha_j(a)\beta_j(b)
\frac{\mu(c)\Lambda(d)}{\log(cd)}
\Xi_{p,N}(cd).
}
\tag{23}
\]

This is the exact G126 pre-Cauchy additive-product packet.

A higher-order Heath--Brown identity only refines the prime-side coefficient into more factors. It does not remove the second `Lambda(d)` created by (10), so Vaughan is the shorter theorem-facing decomposition here.

---

## 5. Dyadic geometry and coefficient norms

Let

\[
p\asymp P,\quad a\asymp A,\quad b\asymp B,\quad
c\asymp C,\quad d\asymp D.
\]

After also localizing

\[
ab\asymp X,\qquad pcd\asymp Y,
\]

the actual values `x=ab` and `y=pcd` satisfy `x+y=N`, while the dyadic scales obey

\[
AB\asymp X,\qquad PCD\asymp Y.
\tag{24}
\]

Thus `X,Y` are scale parameters rather than exact summands; the exact additive relation remains `ab+pcd=N`.

The prioritized cutoff is

\[
\boxed{P\le \alpha=N^{1/10-\varepsilon_0}.}
\tag{25}
\]

In any macroscopic complement block `Y\asymp N`,

\[
CD\asymp \frac NP
\ge N^{9/10+\varepsilon_0},
\tag{26}
\]

hence

\[
\boxed{
\max(C,D)\ge N^{9/20+\varepsilon_0/2}.
}
\tag{27}
\]

So the exact Möbius peel does not create two short quotient variables.

Let `L=log N`. Safe dyadic `L^2` bounds are

\[
\|\alpha_2\|_2\ll A^{1/2}L,
\qquad
\|\beta_2\|_2\ll B^{1/2},
\tag{28}
\]

because `|alpha_2(a)|<=sum_{m|a}Lambda(m)<=log a`;

\[
\|\alpha_3\|_2\le A^{1/2},
\qquad
\|\beta_3\|_2\ll B^{1/2}L;
\tag{29}
\]

\[
\|\alpha_4\|_2\ll A^{1/2}L,
\qquad
\|\beta_4\|_2\ll B^{1/2}L^{3/2};
\tag{30}
\]

and on the quotient side

\[
\|\mu(c)\|_2\le C^{1/2},
\tag{31}
\]

\[
\left\|\frac{\Lambda(d)}{\log(CD)}\right\|_2
\ll
\frac{(D\log D)^{1/2}}{\log(CD)}
\tag{32}
\]

on prime `d` support. Finally

\[
\|1_{p\asymp P}\|_2\ll(P/\log P)^{1/2},
\qquad
\|\log p\|_2\ll(P\log P)^{1/2}.
\tag{33}
\]

These norms are fully compatible with modern `L^2` Kloosterman bounds **once an appropriate Kloosterman kernel exists**. The obstruction is not coefficient size; it is obtaining that kernel without first deleting the reflected quotient or squaring away the signed family.

---

## 6. Full global normalization

Route065/G114 gives the correct scale before claiming any local power saving.

### 6.1 Centered unit-weight Möbius packet

For the clean alpha-rough packet,

\[
\sum_{p\le\alpha}|T_p|
\lesssim
N\frac{\log\log\alpha}{\log\alpha}
\tag{34}
\]

at the upper-sieve scale. With

\[
\alpha=N^{1/10-\varepsilon_0},
\]

this is

\[
\asymp
\frac{N\log\log N}{\log N}.
\tag{35}
\]

The parent closure margin is only

\[
\boxed{N/\log N.}
\tag{36}
\]

Hence the unit-weight reflected packet still needs an iterated-log amount of **genuine signed** cancellation.

### 6.2 `log p` stress-test packet

After summing the prime family with `log p`, the absolute envelope is of order

\[
O(N),
\tag{37}
\]

so the same global target needs roughly a full `1/log N` relative gain.

### 6.3 Why the subpower cutoff is not better here

At `alpha=exp((loglog N)^3)`, Route065's required gain over the unit-weight absolute scale grows like

\[
\frac{\log N\,\log\log\log N}{(\log\log N)^3},
\tag{38}
\]

which is much worse. Therefore the fixed-power cutoff near `N^(1/10)` is the correct first theorem-facing regime unless a subpower choice is required by a genuinely stronger input.

### 6.4 Dyadic and decomposition cost

A crude dyadic split in `(p,a,b,c,d)` uses `O(L^5)` blocks. Therefore a convenient sufficient local black box would give `N/L^7` per block, summing to `O(N/L^2)`. This is stronger than logically necessary: the true requirement is only

\[
\boxed{
\text{all recombined block errors}=o(N/\log N).
}
\tag{39}
\]

No hidden power is lost in the prime-divisor peel itself because of (12).

---

## 7. The exact first obstruction to ordinary AP dispersion

Fix `p,c` and put

\[
q=pc.
\]

Equation (23) implies

\[
ab\equiv N\pmod q,
\tag{40}
\]

but the equality also forces

\[
\boxed{
d=\frac{N-ab}{q}.}
\tag{41}
\]

Therefore a Vaughan block is not the ordinary product-AP discrepancy

\[
\sum_{ab\equiv N\pmod q}\alpha(a)\beta(b).
\]

It is

\[
\boxed{
\sum_{ab\equiv N\pmod q}
\alpha(a)\beta(b)
\Lambda\!\left(\frac{N-ab}{q}\right)
\frac{1}{\log\!\left(c(N-ab)/q\right)}
\Xi\!\left(q,\frac{N-ab}{q}\right).
}
\tag{42}
\]

The reflected quotient in (42) is exactly the parity-bearing information produced by (10). Removing it changes the problem.

This is the first precise illegal equation in every direct Wright/AP attempted map.

---

## 8. Audit of current theorem families

### 8.1 Bettin--Chandee

BC estimates a trilinear Kloosterman-fraction sum

\[
\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\tag{43}
\]

with separated `L^2` coefficients. The additive equality (23) has no inverse phase before dispersion/completion.

To create one, one must first convert (23) to a congruence and complete a variable, or square/cross-correlate a dispersion sum. With `q=pc`, (42) remains. BC has no slot for the quotient-prime condition depending jointly on `(a,b,q)`.

**Verdict: downstream engine only; no direct pre-Cauchy closure.**

### 8.2 Deshouillers--Iwaniec / ABL spectral Kloosterman theorem

ABL's Kloosterman theorem likewise starts from a structured oscillatory sum after Kuznetsov/Poisson transformations. It does not estimate (23) as an additive equation.

ABL's large-shift Titchmarsh and PrimeAP theorems show that the size of the Goldbach residue itself is not the decisive problem here. The mismatch is the coefficient:

- before (10), `n==N (mod p)` carries `mu((N-n)/p)`;
- after (10), `ab==N (mod pc)` carries the prime quotient (41).

ABL handles `tau` / fixed character convolutions or one prime in an AP, not this reflected prime quotient.

**Verdict: no direct pre-Cauchy closure.**

### 8.3 Wright 2026

Wright's product-AP dispersion controls centered two-sequence convolutions after the congruence is formed. Formula (42) is strictly stronger than that input because of the quotient prime.

Taking modulus `p` leaves the full `(mu*Lambda)((N-ab)/p)` coefficient. Taking modulus `pcd` forces the full complement into the modulus, which is `~N` in macroscopic blocks and outside the relevant range.

There is also a secondary factor-length problem: for `U=V=N^(1/3)`, the hard Vaughan V4 block has both prime-side factors larger than `N^(1/3)`, whereas Wright's root-scale branch requires a much shorter convolution factor. But the coefficient mismatch in (42) already fails first.

**Verdict: no legal use.**

### 8.4 MQW 2025

MQW proves bilinear estimates for the fixed-modulus Kloosterman kernel `Kl_2(cmn;q)` with arbitrary `L^2` coefficients. G71 found that this improves a genuine **post-dispersion** local exponent in another endpoint.

For G126, however, no `Kl_2` kernel exists before the missing dispersion step. Fixing `q=pc` and completing only after deleting (41) is illegal; keeping (41) leaves a coefficient depending on the variables being completed. Moreover a pointwise fixed-`q` theorem does not retain cancellation across the signed least-prime `q=pc` family.

**Verdict: no pre-Cauchy transplant.**

### 8.5 Overall

The theorem table is therefore:

| theorem family | what it can see | first G126 failure |
|---|---|---|
| BC | separated trilinear inverse-phase form | no legal inverse phase before quotient-prime handling |
| DI / ABL Kloosterman | post-Poisson/Kuznetsov oscillatory family | additive packet not yet in theorem form |
| ABL PrimeAP/Titchmarsh | large residue, one prime / divisor-like shifted coefficient | reflected `mu*Lambda` or second-prime quotient absent |
| Wright | product AP convolution with independent coefficients | deleting `Lambda((N-ab)/q)` changes the packet |
| MQW | fixed-`q` bilinear `Kl_2` kernel | kernel appears only after the missing pre-Cauchy reduction |

No claimed “close theorem” survives the exact quotient audit.

---

## 9. Diagonal and family-size terms

The size bookkeeping has two qualitatively different families.

### 9.1 Prime divisor `d|r`

There is no power loss from this family: by (12) the exact normalized weights form a probability partition. A weighted Cauchy can use

\[
\left|\sum_{d\mid r}w_d X_d\right|^2
\le \sum_{d\mid r}w_d|X_d|^2,
\qquad
w_d=\frac{\log d}{\log r},
\quad \sum w_d=1.
\tag{44}
\]

But this yields no parity saving either, since every term in (11) has the same original `mu(r)` sign.

### 9.2 Signed `p,c` or `q=pc` family

This is the essential family. Taking a large Cauchy here squares `mu(c)` away on the diagonal. The diagonal becomes positive and cannot be declared smaller than the global `N/log N` margin from coefficient norms alone.

G118 supplies a concrete warning: an exact physical transition subpacket is sign-definite of order `N`. Hence a strategy that attempts to show each transition/dyadic component is individually `o(N/log N)` is false. Any useful dispersion theorem must therefore supply an **explicit main/diagonal term** and prove that the collection of mains recombines with the full Route064/Route006 centering.

This is why merely obtaining a power-saving off-diagonal Kloosterman bound is insufficient.

---

## 10. Exact regrouping to the weakest new bilinear theorem

Use (15) and group `q=pc` before absolute values. For fixed `t`, define

\[
\lambda_t(q)
=
\sum_{pc=q\atop p\le\alpha,\ p<P^-(c)}
\omega_p\mu(c)c^{-t},
\tag{45}
\]

with the exact squarefree/rough selector. Under the least-prime condition `p=P^-(q)`, so the relevant `p` is unique.

Let

\[
\gamma_j=\alpha_j*\beta_j
\]

be one of the three nonboundary Vaughan classes. Then (23) is exactly equivalent to

\[
\boxed{
\mathcal T_j
=-\int_0^\infty
\sum_q\lambda_t(q)
\sum_d\Lambda(d)d^{-t}\,
\gamma_j(N-qd)\,\Xi(q,d)\,dt.
}
\tag{46}
\]

This is a much narrower target than “prove a new general Kloosterman theorem.”

### Minimal new theorem

A sufficient pre-Cauchy theorem would say:

> Fix `epsilon_0>0` and `alpha=N^(1/10-epsilon_0)`. Uniformly for every fixed even `N`, every dyadic block `q~Q`, `d~D`, every exact least-prime/rough selector `Xi` arising from the packet, every `t=tau/log R` with `0<=tau<=C loglog N`, and every Vaughan coefficient `gamma` from (20)--(22), there exists an explicit local main `M_q` such that
> \[
> \left|
> \sum_{q\sim Q}\lambda_t(q)
> \left(
> \sum_{d\sim D}\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d)-M_q
> \right)
> \right|
> \ll_A \frac{N}{(\log N)^A}.
> \tag{47}
> \]
> The `q`-sum is taken **before** any Cauchy or absolute value that destroys `mu(c)`.

The logically necessary aggregate error is only `o(N/log N)`. With the crude `O((log N)^5)` dyadic block count, a convenient local black box with `A>=7` has ample slack.

The equivalent ungrouped version is

\[
\sum_{ab+pcd=N}
\omega_p\alpha(a)\beta(b)
\frac{\mu(c)\Lambda(d)}{\log(cd)}\Xi
=
\mathcal M+O_A(N/\log^A N),
\tag{48}
\]

jointly in `p,c,d` and with the exact main `mathcal M`.

This is the **weakest clear new theorem interface found by G126**: special least-prime coefficients only, three Vaughan classes only, fixed target `N`, and no arbitrary generality beyond what the packet actually needs.

---

## 11. Strategic consequences

1. **The exact Möbius peel is useful diagnostically but not parity-breaking.** It converts `mu(r)` into a signed rough factor times a second prime factor.
2. **The fixed-power cutoff near `1/10` remains the right first choice.** The global parity tax is only iterated-log there, whereas the promoted subpower cutoff demands much larger cancellation.
3. **The obstacle is earlier than BC/MQW.** Improving a fixed-modulus Kloosterman exponent does not help until the reflected quotient has been legally retained through the dispersion reduction.
4. **Large Goldbach residue is not the primary failure in this formulation.** ABL demonstrates that large-shift uniformity is possible; the missing piece is the special quotient-prime / signed least-prime coefficient.
5. **Do not Cauchy the `q=pc` family first.** That removes exactly the Möbius sign which the new theorem must exploit, and it leaves non-negligible diagonal/main terms.
6. **Do not aim to prove each physical transition block small.** G118 already rules that out; the theorem must include compatible mains and recombine them before the global `N/log N` comparison.

---

## Classification

- exact identity (10): **proved algebraic identity; finite-checked**;
- termwise sign preservation (11)--(12): **proved algebraic identity; finite-checked**;
- Vaughan reduction to `ab+pcd=N`: **proved exact finite decomposition**, using the already-audited standard Vaughan identity;
- exact separation (15): **elementary proved identity**;
- current BC direct applicability: **refuted** at the pre-Kloosterman quotient interface;
- current DI/ABL direct applicability: **refuted** for the reflected coefficient / second-prime quotient;
- current Wright direct applicability: **refuted**, first illegal deletion given explicitly by (42);
- current MQW direct applicability: **refuted** before a legal Kloosterman reduction;
- theorem (47)/(48): **new theorem target, not currently proved**;
- Goldbach conjecture: **open**.

## Bottom line

G126 succeeds in turning the vague phrase “reflected rough Möbius quotient” into an exact pre-Cauchy analytic object. The parity obstruction survives the expansion in the sharp form

\[
\boxed{ab+pcd=N,\qquad \mu(c)\Lambda(d),}
\]

or, after exact grouping,

\[
\boxed{
\sum_q\lambda(q)\sum_d\Lambda(d)\gamma(N-qd).
}
\]

The first missing theorem is now localized **before** the familiar Kloosterman machinery: one needs signed dispersion for the special least-prime `q=pc` family while the quotient prime and the explicit main term are still present. None of the current theorem families audited here supplies that interface.
