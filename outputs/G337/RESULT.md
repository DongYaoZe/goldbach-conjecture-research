# G337 RESULT — prime-lift Route125 exterior with the exact prime-AP main term

Date: 2026-08-30  
Durable child: `goldbach-g337-260830`  
Logical session: `s_b87ba57ddff1b1362d1876b4`

## Verdict

**RESTRICTED POSITIVE MECHANISM / candidate lemma, not a full H5 closure. Goldbach remains OPEN.**

On the **current** fixed-target H1 / Route125 exterior, use the exact alternative lift
\[
\mu(y)=-\frac1{\log y}\sum_{rt=y}\mu(r)\Lambda(t),\qquad y>1.
\tag{1}
\]
For a central smooth dyadic H1 box this gives exactly
\[
\boxed{
\mathcal P_{A,B,R,T}(N)
=-\!\sum_{ab+rt=N}
\mu(a)\mu(r)\Lambda(t)
\frac{\log b}{\log(rt)}W(a,b,r,t),
}
\tag{2}
\]
with
\[
A\asymp N^{1/2}(\log N)^{O(1)},\qquad AB\asymp RT\asymp N
\tag{3}
\]
inside fixed macroscopic additive-share supports. This is the current Route125/H1 packet, **not** the older rough least-prime packet of G126.

There is a genuine theorem attachment on a restricted modulus anatomy. Fix
\[
0<\delta_0<1/1000
\]
and a fixed positive margin. Suppose the `r`-scale satisfies
\[
\boxed{
\exp\!\big(C(\log\log N)^2\big)\le R,
\qquad
A\le T^{1/2+\delta_0-\eta},
}
\tag{4}
\]
for fixed `eta>0` and sufficiently large fixed `C`, and restrict after the exact gcd reduction to reduced moduli which admit one selected factorization in the parameter ranges of Maynard, *Primes in arithmetic progressions to large moduli III*, Theorem 1.2.

Then the complete contribution of that **Maynard-factorable reduced-modulus anatomy**, including

- the prime-AP discrepancy,
- the **mandatory prime-AP principal term**,
- all gcd layers,
- the `Lambda` prime-power terms,
- smooth/dyadic restoration and fixed-share endpoints,

satisfies
\[
\boxed{
\mathcal P^{\rm May}_{A,B,R,T}(N)
\ll_J N(\log N)^{-J}
+N^{1/2}R^{1/2}N^{o(1)}
}
\tag{5}
\]
for every fixed `J`, after requesting enough logarithmic strength from Maynard and from the already proved project Lemma G323.A. In particular, for every fixed `rho_*<1`, the condition
\[
R\le N^{\rho_*}
\]
makes the second term in (5) power-small; in the actual Maynard range below it is extremely small.

At the vertical root scale `A\asymp N^{1/2}`, put
\[
R=N^\rho,\qquad T=N^{1-\rho}.
\]
The scale condition needed to place the reduced modulus below Maynard's level is
\[
\frac12<(1-\rho)\left(\frac12+\delta_0\right),
\]
i.e.
\[
\rho<\frac{2\delta_0}{1+2\delta_0}.
\tag{6}
\]
Since Maynard Theorem 1.2 requires `delta_0<1/1000`, its strict limiting exponent is
\[
\boxed{
\rho<\frac1{501}.
}
\tag{7}
\]
Thus, for every fixed `epsilon>0`, the Maynard-factorable anatomy is deleted throughout the new prime-lift band
\[
\boxed{
\exp\!\big(C(\log\log N)^2\big)
\lesssim R\le N^{1/501-\epsilon},
\qquad
T\gtrsim N^{500/501+\epsilon}.
}
\tag{8}
\]
The natural project subpower scale
\[
R=\exp((\log\log N)^3)
\]
is comfortably inside the lower/upper scale conditions for large `N`.

The main new point is not merely the AP error. **The prime-AP main term is retained exactly and is itself negligible on this anatomy.** After writing
\[
g=(a,r),\qquad a=gq,\qquad r=gs,\qquad n=N/g,
\tag{9}
\]
the equation becomes
\[
qb+st=n,\qquad (q,s)=1,
\tag{10}
\]
and the sign becomes exactly
\[
\mu(a)\mu(r)=\mu(q)\mu(s).
\tag{11}
\]
For prime `t`, Maynard supplies
\[
\sum_{t\equiv n\bar s\ (q)}\log t\,F_{g,q,s}(t)
=
\frac1{\phi(q)}\int F_{g,q,s}(x)\,dx
+\text{AP error}.
\tag{12}
\]
The principal term is **not discarded**. Make the exact change
\[
u=\frac{s x}{n}.
\tag{13}
\]
Then
\[
\boxed{gsx=Nu,\qquad \log(rt)=\log(Nu),}
\tag{14}
\]
and the principal contribution for one gcd layer is of the form
\[
\boxed{
\mathcal M_g
=-\frac Ng\int
\sum_{q\in\mathcal Q^{\rm May}_g}
\frac{\mu(q)}{\phi(q)}
\sum_s\frac{\mu(s)}s
1_{(s,gq)=1}
V_{g,q,u}(s/(R/g))\,du.
}
\tag{15}
\]
Here `V` is a uniformly smooth dyadic family with only polylogarithmic derivative loss. For the small-gcd range `g<sqrt(R)`, its `s`-length is at least `sqrt(R)`. Lemma G323.A therefore gives, uniformly in the squarefree multiplier `gq`,
\[
\sum_s\frac{\mu(s)}s1_{(s,gq)=1}V(s/S)
\ll_J (\log N)^{-J}.
\tag{16}
\]
Since
\[
\sum_{q\asymp Q}\frac1{\phi(q)}\ll\log\log N,
\tag{17}
\]
(15) is arbitrary-logarithmically small after summing `g|N`. Therefore this principal term does **not** need to be silently removed or borrowed from an unknown future global recombination: on the certified anatomy it contributes zero at the `N/log N` closure scale by its own retained Möbius sign.

This repairs the same main-term guardrail that blocked Route138, but only on this **alternative prime-lift anatomy**. It does **not** solve Route138 or all of H5: the prime lift is a different exact coordinate on the same H1 residual and only deletes the anatomy described above.

The first remaining obstruction is now precise:

1. **modulus-anatomy completion:** reduced squarefree `q` not admitting the Maynard Theorem 1.2 factorization are untouched;
2. **larger cofactor scales:** `R` beyond the strict `1/501` scale ceiling are beyond this Maynard attachment;
3. **very short `r` scales:** if `R` is too short for Lemma G323.A, the factorable AP principal term no longer has a certified long `mu(s)/s` cancellation (the extreme `r=1` slice is the clean witness);
4. no current Baker/Yang/Kloosterman theorem checked here supplies the missing whole-family continuation.

So G337 yields a **new nonempty deletion sector of the current H1 exterior**, not a new Bettin--Chandee `beta` polygon and not a proof of Goldbach.

---

## 1. Exact current prime lift

The identity
\[
\mu*\Lambda=-\mu\log
\]
gives (1) for every `y>1`. Substituting it into the current centered affine two-Möbius box
\[
\sum_{ab+y=N}\mu(a)\mu(y)\log b\,W
\]
gives (2) exactly. No least-prime selector, roughness condition, derivative prime `p`, or older Route064/G126 packet is inserted.

The finite checker `outputs/G337/prime_lift_maynard_check.py` verifies (1) for every `2<=y<=500` to floating error below `9e-16` and checks the gcd/sign identities below on finite squarefree examples.

The factor `1/log(rt)` is harmless on the central/macroscopic support because `rt\asymp N`; fixed-share endpoint smoothing keeps it uniformly `asymp1/log N` and `Lambda(1)=0` removes `rt=1`.

---

## 2. Exact gcd reduction and primitive prime residue

On the support of `mu(a)mu(r)`, both `a,r` are squarefree. Put (9). Then `g,q,s` are pairwise coprime and a solution exists only if `g|N`. Dividing by `g` gives (10), while squarefreeness gives (11).

For prime `t=p`, (10) gives
\[
\boxed{p\equiv n\bar s\pmod q.}
\tag{18}
\]
If `(n,q)>1`, every prime divisor of `(n,q)` divides `p`, so `p|q`. In the new band,
\[
p\asymp T\gg A/g\asymp q,
\]
which is impossible. Thus all prime terms automatically lie in the primitive residue strata
\[
(n,q)=1,\qquad (n\bar s,q)=1.
\tag{19}
\]
No nonprimitive prime-AP main is hidden.

The `p^k`, `k>=2`, terms of `Lambda(t)` are treated separately in Section 7 and never passed to a prime theorem.

---

## 3. Exact Maynard residue-class match

Primary input: James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250, **Theorem 1.2**, PDF p.3.

For fixed
\[
0<\delta_0<1/1000,
\]
Maynard takes
\[
Q_1Q_2Q_3=x^{1/2+\delta_0}
\tag{20}
\]
with
\[
x^{40\delta_0}<Q_2<x^{1/20-7\delta_0},
\tag{21}
\]
\[
\frac{x^{1/10+12\delta_0}}{Q_2}
<Q_3<
\frac{x^{1/10-4\delta_0}}{Q_2^{3/5}},
\tag{22}
\]
and proves, for every fixed `K`,
\[
\sum_{q_1\le Q_1}\sum_{q_2\le Q_2}
\sup_{(b,q_1q_2)=1}
\sum_{q_3\le Q_3}
\sup_{\substack{(c,q_1q_2q_3)=1\\c\equiv b\ (q_1q_2)}}
\left|\pi(x;q_1q_2q_3,c)-\frac{\pi(x)}{\phi(q_1q_2q_3)}\right|
\ll_{K,\delta_0}\frac{x}{(\log x)^K}.
\tag{23}
\]

Now fix `g,s`. If a reduced squarefree modulus is written
\[
q=q_1q_2q_3,
\tag{24}
\]
then the G337 residue is
\[
c_{q,s}=n\bar s\pmod q.
\tag{25}
\]
Its reduction modulo `q_1q_2` is
\[
\boxed{b_{q_1,q_2,s}=n\bar s\pmod{q_1q_2},}
\tag{26}
\]
which is independent of `q_3`. This is **exactly** Maynard's unusual residue-class hypothesis in (23).

Define `Q_g^May` to be any subset of the reduced `q` family for which one factorization (24) has been selected inside fixed-margin versions of (20)--(22). If a modulus has several factorizations, choose one canonically. The selected error sum is bounded by Maynard's full positive triple sum, so no multiplicity or sign claim is needed.

Crucially, `N` is fixed adversarially. The theorem is uniform in the residue classes themselves; there is no average over `N`.

---

## 4. Smooth `Lambda`-weighted AP error

For fixed `(g,q,s)`, write the inherited prime weight as
\[
F_{g,q,s}(x)
=
\frac{\log((n-sx)/q)}{\log(gsx)}
W\!\left(gq,\frac{n-sx}{q},gs,x\right),
\tag{27}
\]
with normalized scale arguments suppressed. On a central box,
\[
|F|\ll (\log N)^{O(1)},
\qquad
T|F'|\ll(\log N)^{O(1)}.
\tag{28}
\]

Partial summation against (23) gives
\[
\sum_{q\in\mathcal Q_g^{\rm May}}
\left|
\sum_{p\equiv n\bar s\ (q)}(\log p)F_{g,q,s}(p)
-rac1{\phi(q)}\int F_{g,q,s}(x)\,dx
\right|
\ll_K T(\log N)^{-K},
\tag{29}
\]
after requesting spare logarithms in (23). The main is exactly the displayed integral because
\[
(\log x)\,d\operatorname{Li}(x)=dx.
\tag{30}
\]

This is where the prime-AP main is explicitly kept.

Restoring `s\asymp R/g` costs only its physical family length:
\[
\frac Rg\,T\asymp\frac Ng.
\tag{31}
\]
Therefore the complete discrepancy contribution is
\[
\ll_K
N(\log N)^{-K}
\sum_{g\mid N\atop g\ {
m squarefree}}\frac1g
\ll_K N(\log N)^{-K+O(1)},
\tag{32}
\]
using
\[
\sum_{g\mid N\atop g\ {
m squarefree}}\frac1g
=\prod_{p\mid N}(1+1/p)\ll\log\log N.
\tag{33}
\]
No Cauchy-first step is used; `mu(q)mu(s)` is lost only inside the legal absolute AP-discrepancy theorem.

---

## 5. The exact AP principal term and why it cancels

Use (13). Then
\[
x=\frac{nu}{s},
\qquad
b=\frac{n(1-u)}q,
\qquad
dx=\frac n{s}\,du,
\tag{34}
\]
and (14) holds exactly. All remaining box factors become a smooth function of
\[
q/(A/g),\qquad s/(R/g),\qquad u.
\]
Hence the principal term is exactly of the form (15), up to the harmless finite separated smooth family inherited from the dyadic box.

For `g<sqrt R`, set
\[
S_g=R/g\ge\sqrt R.
\]
Take `R` large enough that `S_g>=E_J` in G323.A. Because `gq` is squarefree,
\[
\mu(gqs)=\mu(gq)\mu(s)1_{(s,gq)=1},
\]
so G323.A applies directly and gives (16), uniformly in `g,q,u`.

After (17) and (33),
\[
\boxed{
\sum_{g<\sqrt R\atop g\mid N}|\mathcal M_g|
\ll_J N(\log N)^{-J}.
}
\tag{35}
\]
Thus the prime-AP principal term is not thrown away. It is estimated with the surviving `mu(s)` sign **before** positive aggregation in `q`.

This is the core positive G337 mechanism.

---

## 6. Large gcd layers

For `g>=sqrt R`, do not invoke Maynard or the principal-term decomposition. Bound the original exact packet.

For fixed `(s,t)`, equation (10) says
\[
qb=n-st.
\]
The number of possible factor pairs `(q,b)` is at most `tau(n-st)=N^{o(1)}`. Hence one gcd layer contributes
\[
\ll \frac Ng(\log N)^{O(1)}.
\tag{36}
\]
Do not bound the number of divisors of `N` crudely. With
\[
\eta_1=1/(4\log\log N),
\]
Rankin gives
\[
\sum_{g\mid N\atop g\ge\sqrt R}\frac1g
\le
R^{-\eta_1/2}
\prod_{p\mid N}(1+p^{-1+\eta_1})
\ll
R^{-1/(8\log\log N)}(\log\log N)^{O(1)}.
\tag{37}
\]
Therefore if
\[
\log R\ge C_J(\log\log N)^2,
\]
the entire large-gcd range is
\[
\boxed{\ll_J N(\log N)^{-J}.}
\tag{38}
\]
This is why the lower condition in (4) is natural and why a crude `tau(N)` restoration must not be used.

---

## 7. Prime powers in `Lambda(t)`

For `t=p^k`, `k>=2`, use no prime-AP theorem. The number of such `t\asymp T` is `O(T^{1/2}\log T)`. For fixed `(g,s,t)`, again `qb=n-st` has at most `N^{o(1)}` factor pairs. Summing squarefree gcd layers with (33) gives
\[
\boxed{
\mathcal P_{\rm pp}
\ll R T^{1/2}N^{o(1)}
= N^{1/2}R^{1/2}N^{o(1)}.
}
\tag{39}
\]
For every fixed `rho<1/501`, this is
\[
N^{(1+\rho)/2+o(1)}=o(N/\log N).
\]
It is also power-negligible at the natural subpower `R=exp((loglog N)^3)`.

---

## 8. Exact exponent ceiling

At `g=1`, the reduced modulus has scale
\[
q\asymp A\asymp N^{1/2},
\]
while Maynard's prime parameter is
\[
x\asymp T\asymp N^{1-\rho}.
\]
The total modulus level in Theorem 1.2 is `x^(1/2+delta_0)`. Thus a necessary scale condition is
\[
N^{1/2}\le N^{(1-\rho)(1/2+\delta_0)},
\]
which is (6).

The exact checker verifies
\[
\frac{2(1/1000)}{1+2(1/1000)}=\frac1{501}.
\]
The endpoint is not included because Maynard requires strict `delta_0<1/1000` and all applications here retain a fixed positive margin.

The theorem's factor windows are genuinely nonempty near its limiting parameter. At `delta=1/1000`, the formal `Q_2` exponent interval is
\[
\left(\frac1{25},\frac{43}{1000}\right),
\]
and choosing its midpoint `83/2000` gives the formal `Q_3` exponent interval
\[
\left(\frac{141}{2000},\frac{711}{10000}\right).
\]
These rational checks are recorded in `prime_lift_maynard_check.py`; the theorem itself is used only with a strict interior `delta_0<1/1000`.

---

## 9. Why three nearby theorem families do not remove the complement

### Maynard Theorem 1.1: error too weak

Theorem 1.1 of the same paper (PDF p.3) gives a two-factor modulus result with error
\[
\delta\pi(x)+\frac{x(\log\log x)^2}{(\log x)^2}.
\tag{40}
\]
After conversion to the `Lambda` weight and restoration of `s`, the first term is `asymp delta N`; for fixed `delta` this is far above `N/log N`. Even its second term becomes roughly
\[
\frac{N(\log\log N)^2}{\log N},
\]
which still misses the required little-o scale. It therefore does not provide an anatomy-completion theorem for G337.

### Baker 2012 Theorem 2: wrong prime/modulus geometry

Roger C. Baker, *Kloosterman sums with prime variable*, Theorem 2, printed p.352, proves a prime-inverse exponential-sum estimate only for
\[
Q^{1/2}\le x\le2Q.
\]
Here
\[
x\asymp T\gg q\asymp A/g
\]
throughout the small-`R` prime-lift band, so this theorem does not attach directly to the prime variable.

### Yang 2026: wrong whole-family modulus coefficient/residue interface

Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, Theorems 1.1--1.2, PDF pp.3--4, gives strong convolution/AP levels for **well-factorable modulus weights** and fixed AP residue data. The full G337 reduced-modulus coefficient is `mu(q)` and the residue is the moving fixed-target value `n*inverse(s) mod q`. Replacing that family by Yang's well-factorable weight changes the object. Yang can motivate further selected anatomy work, but it is not a theorem for the complement left by G337.

Maynard's own primary introduction explicitly contrasts his uniform-residue theorem with older Bombieri--Friedlander--Iwaniec-style large-modulus results in which the residue was restricted to one fixed small integer. That older fixed-residue interface likewise does not match (25).

The withdrawn Dong--Robles--Zeindler v1 claim is not used.

---

## 10. Relation to Route125 zero mode and Route138

The present argument is **pre-Poisson in the H1 core**. The prime-AP principal term in (12) is not Route125's Poisson `h=0` mode. Route135 already closes that Poisson zero mode; G337 neither reopens nor contradicts it.

Route138 found a Maynard-type discrepancy theorem on a factorable modulus anatomy of the `kappa=mu*mu` logarithmic lift but correctly refused to delete the box because the partial AP principal term had not been recombined. G337 uses the alternative exact `mu*Lambda` lift. Its extra signed factor `mu(s)` survives the AP theorem, and (15)--(35) show that the principal term on the G337 anatomy is itself arbitrary-logarithmically small. This is a real improvement in **main-term bookkeeping**, but the two lifts have different auxiliary coordinates and their positive regions should not be conflated.

In particular, G337 does **not** claim a new value of the Route125 BC variable `beta`; it claims a nonempty prime-factor anatomy deletion of the same underlying H1 residual.

---

## 11. Reusable lemma

> **G337 prime-lift / Maynard-factorable anatomy lemma.**  
> Fix a smooth central fixed-target H1 box (2) with `A=N^(1/2) log^{O(1)}N`, `AB,RT asymp N`. Fix `0<delta_0<1/1000` and a positive scale margin. Assume `R>=exp(C_J(loglog N)^2)` and `A<=T^(1/2+delta_0-eta)`. After writing `a=gq,r=gs`, restrict the prime part to reduced squarefree moduli `q` for which one canonical factorization `q=q1q2q3` lies inside fixed-margin Maynard Theorem 1.2 parameter boxes. Then, for every fixed even `N`, the full selected contribution, including Maynard's prime-AP main term, all gcd layers, and `Lambda` prime powers, is
> \[
> O_J(N(\log N)^{-J})+O(N^{1/2}R^{1/2}N^{o(1)}).
> \]
> In the vertical root geometry this yields a strict new sector for every fixed `rho<1/501`. No average over the Goldbach target is used.

This lemma is a **new candidate positive mechanism** from G337 and should receive an independent hostile duplicate before parent promotion.

---

## 12. Exact first obstruction

The positive result stops for a structural, not cosmetic, reason.

- Maynard Theorem 1.2 controls only moduli possessing a suitable three-factor anatomy. No theorem checked here controls the signed complement with the same moving fixed-target residue.
- When `R` exceeds the `1/501` ceiling at `A~sqrt N`, the reduced modulus is beyond Maynard's published uniform-residue level relative to the prime length.
- When `R` is too short, especially `r=1`, the AP principal term has no long `mu(s)/s` variable. The factorable-subset main then cannot be declared small from Maynard's discrepancy theorem alone.

Therefore the next meaningful theorem target is **uniform-residue prime AP for the nonfactorable reduced-modulus complement, with the principal term retained**, or a different exact regrouping that supplies cancellation in the very-short-`r` principal term.

---

## 13. Primary-source and project-source ledger

### Primary external sources independently checked

1. **James Maynard**, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250.  
   - Theorem 1.1 and Theorem 1.2: primary PDF p.3.  
   - Theorem 1.2 coefficient object: unweighted positive sum of AP discrepancies over `q1,q2,q3`; complete supremum in the allowed residue arrays.  
   - residue constraint: the full class modulo `q1q2q3` may depend on `q3`, but its reduction modulo `q1q2` is fixed for that `q1,q2`; exactly matched by (26).  
   - averaging: over the modulus factors only, not over `N`.  
   - coprimality: primitive residue classes.  
   - primary PDF SHA-256: `561508E19CD9B56A8CBB68BE5C238B213F58AA3973DBEC3EB201B7834AD56F4C`.  
   - primary source tar SHA-256: `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.

2. **Roger C. Baker**, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2, printed p.352 / PDF p.2.  
   - theorem range `Q^(1/2)<=x<=2Q`; does not match `T>>q`.  
   - PDF SHA-256: `2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.

3. **Zhiyuan Yang**, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, arXiv:2608.13299, Theorems 1.1--1.2, PDF pp.3--4.  
   - modulus coefficient must be well-factorable; the theorem-facing AP has fixed residue data, not the whole `mu(q)` / `n inverse(s)` family.  
   - PDF SHA-256: `3CED0559AA31273EF56F105B8C7BAB5359AB6D47B395B0AB64169208AF6D4BF5`.  
   - independently inspected source SHA-256: `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`.

### Internal proved input

- `outputs/G323/RESULT.md`, SHA-256 `FA90E7B6EE1DA4C926FA105D6B1DEF615C88118A2802CD7C676542BC54AEAFA`, Lemma G323.A: uniform squarefree-multiplier harmonic Möbius cancellation for smooth dyadic lengths `>=exp(C(loglog N)^2)`. G337 uses this already proved project lemma exactly in (16); it does not assume a new zero-mode statement.

### Current parent routes independently read

Routes125, 133, 135, 136, 138. Route136 is the direct task parent: it explicitly requests the `mu*Lambda` lift with the prime-AP main term kept. Route135 supplies the guardrail that the Route125 Poisson zero mode is already closed.

---

## Classification

| Claim | G337 status |
|---|---|
| exact `mu*Lambda` prime lift (2) | **proved exact** |
| use of older rough least-prime packet | **not used** |
| gcd/sign reduction (9)--(11) | **proved exact** |
| primitive prime residue on new band | **proved exact** |
| Maynard Theorem 1.2 residue interface | **exact match on selected factorable q anatomy** |
| fixed-N legality | **yes; no N-average** |
| prime-AP discrepancy after outer s,g restoration | **arbitrary-log small** |
| prime-AP principal term | **retained and arbitrary-log small by mu(s)/s cancellation** |
| large gcd layers | **arbitrary-log small by Rankin tail** |
| Lambda prime powers | **power-negligible** |
| strict root-scale ceiling | **rho<1/501** |
| boundary rho=1/501 | **not claimed** |
| all reduced moduli covered | **no** |
| very-short-r principal term covered | **no** |
| new Bettin--Chandee beta polygon | **no** |
| complete Route125/H1 exterior | **open** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The exact prime lift does more than merely trade one Möbius factor for a prime. On Maynard-factorable reduced moduli, the moving fixed-target prime residue satisfies Maynard's **almost-uniform residue-class condition exactly**. More importantly, the principal AP term retains a long signed `mu(s)/s` factor. After the exact `u=st/(N/g)` change of variables, that sign kills the principal term to arbitrary logarithmic order. Therefore the usual prohibition against “delete the AP error and forget the main” is fully respected here.

This produces a real, nonempty H1 anatomy deletion, reaching the ultra-large-prime sector `t>N^(500/501+epsilon)` at `A~sqrt N` for suitable factorable reduced moduli. The unresolved problem is now anatomy completion and larger/shorter cofactor regimes, not the prime-AP main term on this sector. Goldbach remains OPEN.
