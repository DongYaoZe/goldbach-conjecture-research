# G566 RESULT — primitive and small-proper-quotient M2 are exact gcd strata of one common top-frequency product incidence

Date: 2026-08-31
Durable child: `goldbach-g566-260831`

## Verdict

**POSITIVE EXACT STRUCTURAL UNIFICATION / SHARPER SINGLE THEOREM TARGET; NO NEW UNCONDITIONAL M2 DELETION. Goldbach remains OPEN.**

Route237 leaves the primitive M2 face `m=1` and the proper-projector quotients

\[
2\le m\le (\log N)^B
\]

as apparently separate critical families. G566 proves that, before any separate positive moment, they are not different fixed-power geometries.

On the balanced M2 scales

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P=N^{\beta/2},\qquad
U=P^2=QH,
\qquad \frac47<\beta<\frac7{12},
\]

put

\[
\boxed{J:=\frac QH=N^{1-\beta}.}
\]

For one squarefree quotient `m`, Route201/237 gives the exact projector face

\[
\mathcal C_m=
\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp Q/m}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{dm,h}(u)e_d\!\left(Nh\overline{mu}\right),
\tag{1}
\]

with the inherited unit, squarefree, smooth and fixed-target restrictions.
The `m=1` face is literally the original primitive physical M2 reciprocal packet. The nonprimitive conductor-lift aggregate is the **negative** of the sum of the proper faces `m>1`; G566 does not count this already-known exact reassembly as analytic cancellation.

On the primitive-numerator main layer, smooth Poisson summation in `h` gives a dual variable

\[
k\asymp \frac{Q}{mH}=\frac Jm
\]

and the exact top-frequency incidence

\[
\boxed{d\mid N-mku.}
\tag{2}
\]

Now make the elementary but decisive change of variable

\[
\boxed{j:=mk.}
\tag{3}
\]

Then **every quotient has the same top dual-frequency scale**

\[
\boxed{j\asymp J=Q/H,}
\tag{4}
\]

and (2) becomes

\[
\boxed{d\mid N-ju,\qquad u=p_1p_2.}
\tag{5}
\]

The quotient `m` survives only through:

1. the divisibility mask `m|j`;
2. the modulus scale `d\asymp Q/m`;
3. the exact coefficient `mu(m)/phi(m)`;
4. inherited smooth/local coprimality masks.

No fixed power of `N` is changed for `m<=log^B N`.

Even more strongly, writing the physical squarefree projector modulus as

\[
q=dm,
\]

the primitive-numerator support forces `(d,j)=1`. Hence

\[
\boxed{m=(q,j).}
\tag{6}
\]

Thus the primitive face and every small proper quotient are **exact gcd strata of one common `(q,j)` incidence**:

\[
\boxed{
\frac{q}{(q,j)}\mid N-jp_1p_2.
}
\tag{7}
\]

In particular

\[
\boxed{m=1\iff(q,j)=1.}
\tag{8}
\]

This is the main G566 structural lemma.

The same transform also survives exact numerator-gcd descent. If

\[
g=(Nh,d),\qquad a=(g,N),\qquad t=g/a,
\qquad d=atr,\qquad h=th_0,
\]

then G547's exact descent gives

\[
e_d(Nh\bar v)=e_r\!\left((N/a)h_0\bar v\right).
\]
Poisson in `h_0` has dual length `J/(am)`. Setting

\[
\boxed{j:=amk}
\]
again gives `j\asymp J`, and the descended incidence is

\[
\boxed{ar\mid N-ju.}
\tag{9}
\]

On exact support

\[
\boxed{(q/t,j)=am.}
\tag{10}
\]

So the target divisor `a|N` merely enlarges the gcd stratum explicitly, while the `t`-lift remains outside as the already-audited numerator-descent family. The fixed adversarial target is never averaged.

The common-frequency transform also unifies the exceptional modes:

- `k=0` is simply `j=0`; on the primitive numerator layer it forces the reduced modulus to divide the fixed target and is lower-dimensional;
- the exact G551 resonance
  \[
  N=mku
  \]
  becomes the **same equation for every quotient**,
  \[
  \boxed{N=ju,}
  \tag{11}
  \]
  and remains power-small by the inherited divisor/factorization ledger.

No quotient-specific principal main appears at `m=1`.

---

## 1. Exact common-frequency derivation

Start with (1) on the primitive-numerator/unit layer. As in G551, retain `(h,d)=1` exactly and first look at the main gcd layer. Smooth Poisson summation gives

\[
H\sum_{k}\widehat W\!\left(\frac{Hk}{d}\right)
1_{k\equiv N\overline{mu}\pmod d}.
\]
The Fourier tail is arbitrary-power small outside

\[
|k|\ll \frac dH N^\varepsilon.
\]
For `d\asymp Q/m` this is `J/m`.
The congruence is equivalent to

\[
d\mid N-mku.
\]

After `j=mk`, the top band is `j\asymp J` and the incidence is (5).

Suppose a prime `\ell` divides both `d` and `j`. Since `d|N-ju`, then `ell|N`. But the primitive-numerator layer has `(N,d)=1`; contradiction. Therefore `(d,j)=1`.
Because the physical squarefree decomposition has `(d,m)=1` and `m|j`,

\[
(q,j)=(dm,j)=m(d,j)=m.
\]
This proves (6).

Conversely, if `q` is squarefree, `m=(q,j)`, `d=q/m`, and `d|N-ju`, then `m|j`, `(d,m)=1`, and the fixed-m incidence is recovered by `k=j/m`. Thus the transform is bijective on the exact support, not merely an exponent heuristic.

`outputs/G566/check_g566.py` checks this bijection on more than 36 million finite tuples.

---

## 2. Product-difference form

For `N\ne ju`, write

\[
\ell=\frac{N-ju}{d}.
\]
Then the live top-frequency incidence is equivalently the fixed-target product-difference equation

\[
\boxed{
jp_1p_2+d\ell=N.}
\tag{12}
\]

The common factor scales are

\[
j\asymp J=N^{1-\beta},\qquad
p_1,p_2\asymp P=N^{\beta/2},
\]
so

\[
\boxed{JP^2=N.}
\tag{13}
\]

For quotient `m`, `d\asymp Q/m`; the complementary quotient `ell` has ambient size at most `O(Qm)` on the separated packet, with smaller dyadic subranges retained separately. Thus for every `m<=log^B N` the fixed-power geometry is the same nearly balanced `Q x Q` complementary product geometry. `m=1` is the exactly balanced member.

The exact resonance `ell=0` is (11) and is already power-small; it is not a new main term.

This is a useful spectral/incidence target because it retains simultaneously:

- the common material-dual frequency `j`;
- both genuine M2 prime factors;
- the signed squarefree divisor `mu(d)`;
- the fixed adversarial target `N`;
- the small quotient only as a gcd/divisibility stratum.

---

## 3. Spectral form: fixed `m` is literally a unit twist

Before the `h`-Poisson transform, exact multiplicative Fourier inversion on the unit layer gives

\[
e_d(Nh\overline{mp_1p_2})
=
\frac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)
\overline{\chi(N)}\,\overline{\chi(h)}
\chi(m)\chi(p_1)\chi(p_2).
\tag{14}
\]

Therefore one separated tensor of (1) is exactly

\[
\boxed{
\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp Q/m}^{sf}
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\overline{\chi(N)}
\chi(m)H_\chi P_{1,\chi}P_{2,\chi}.
}
\tag{15}
\]

Thus, for fixed `m`, the only new character factor is

\[
\boxed{\chi(m),\qquad |\chi(m)|=1}
\tag{16}
\]

on the exact unit support. For `m=1`, this is simply `1`.

The conductor scale changes from `Q` to `Q/m`. When `m<=log^B N`, this is only a polylogarithmic scale change. Hence **any theorem whose hypotheses and gain are uniform under bounded unary twists and moduli between `Q/log^B N` and `Q` automatically sees all these faces at the same fixed-power geometry.**

This is the precise sense in which fixed/small `m` changes only a bounded/polylog twist.

It is not enough for a future theorem to be stated only for one rigid coefficient sequence: the inherited smooth localizer and the `m|j` mask must remain legal. But no new fixed-power exponent is required.

---

## 4. The primitive face does not lose a principal term

The exact all-character expansion (14) includes the principal character. For squarefree `d` and primitive numerator `(Nh,d)=1`,

\[
\boxed{\tau_d(\chi_0;Nh)=\mu(d).}
\tag{17}
\]

Hence the outer `mu(d)` cancels it exactly. The principal contribution to one quotient satisfies

\[
\mathcal P_m
\ll
\frac{HU}{\phi(m)}(\log N)^C.
\tag{18}
\]

Since `U=QH`, after the exact Route125 `H^{-1}` normalization,

\[
\boxed{
H^{-1}\mathcal P_m
\ll
\frac{QH}{\phi(m)}(\log N)^C
\ll
N^{\beta+o(1)}.
}
\tag{19}
\]

Uniformly for `1<=m<=log^B N`, this is fixed-power smaller than `N/log N` because `beta<7/12`.

In particular the primitive `m=1` face is included **without dropping or inventing a principal main**. This agrees with the exact Route477/G547 conductor-one bookkeeping: the principal character is a centered/uniform term, not the M2 wall.

The finite checker independently verifies the squarefree Ramanujan/Gauss identity (17).

---

## 5. Exact nonprimitive-numerator extension

G566 also checked that the common-frequency coordinate is compatible with G547's exact numerator descent, rather than silently assuming `(Nh,d)=1` globally.

Let

\[
g=(Nh,d),\qquad a=(g,N),\qquad t=g/a,
\]
so `t|h`, write

\[
h=th_0,\qquad d=atr.
\]
G547 proves exactly

\[
\boxed{
e_d(Nh\bar v)
=e_r\!\left((N/a)h_0\bar v\right),
\qquad ((N/a)h_0,r)=1.
}
\tag{20}
\]

For `v=mp_1p_2`, Poisson in `h_0` produces

\[
k\asymp \frac{r}{H/t}
\asymp \frac{Q}{amH}
=\frac{J}{am}
\]

and

\[
r\mid N/a-mku.
\]
Setting

\[
j=amk
\]
again gives `j\asymp J`, and multiplication by `a` gives (9):

\[
ar\mid N-ju.
\]

On the exact support `(r,k)=1`, while squarefreeness gives `(r,am)=1`, hence

\[
(q/t,j)=(amr,j)=am.
\]

The `t`-family is therefore an inducing/descent layer outside the common reduced gcd stratum, while `a|N` is an explicit target factor inside it. There is no target average and no hidden nonunit main.

This is an algebraic compatibility result. G566 does **not** claim that a theorem proved only on the primitive-numerator layer automatically controls all `(a,t)` descendants; the future theorem must be uniform enough to restore the exact G547 descent ledger.

---

## 6. Unified scale ledger and why ordinary positive moments still saturate

For fixed `m`, write

\[
D_m=Q/m,\qquad K_m=D_m/H=J/m.
\]
Then

\[
\boxed{K_mP^2=\frac{Q^2}{m},}
\qquad
\boxed{D_m^2=\frac{Q^2}{m^2},}
\]
so

\[
\boxed{\frac{K_mP^2}{D_m^2}=m.}
\tag{21}
\]

For `m<=log^B N`, the departure from exact conductor-square balance is only polylogarithmic. At fixed-power resolution every small quotient therefore lies on the **same conductor-square wall** as `m=1`.

Equivalently, in the common `j` coordinate the ambient product length is

\[
JP^2=Q^2=N,
\]
while the mask `m|j` has density `1/m` and the exact projector coefficient contains `1/phi(m)`.

This explains both facts simultaneously:

1. summing polylogarithmically many small quotients creates no new fixed-power family loss;
2. it creates no fixed-power gain either, because the exact `m=1` stratum is still present.

Thus a proof based only on averaging over `m`, the factor `1/phi(m)`, or separate positive character moments cannot solve the unified family. In particular, G518's all-separated same-character saturation remains relevant: the small quotient contributes only the bounded twist `chi(m)` and a polylog conductor rescaling, so separating `K_chi`, `P1_chi`, `P2_chi` into independent positive moments still returns the critical scale up to logarithms.

The fixed-small-quotient problem and primitive problem are therefore **one covariance/incidence theorem at fixed-power scale**, not two different exponent problems.

---

## 7. A single parent-facing theorem target

Let

\[
M_0=(\log N)^B,
\qquad J=Q/H.
\]
On the primitive-numerator main layer define the signed unified incidence

\[
\boxed{
\begin{aligned}
\mathcal T_B(N):={}&
\sum_{\substack{1\le m\le M_0\\m\ sf}}
\frac{\mu(m)}{\phi(m)}
\sum_{\substack{j\asymp J\\m\mid j}}
\sum_{p_1,p_2\asymp P}
\alpha_{m,j,p_1,p_2}\\
&\times
\sum_{\substack{d\asymp Q/m\\d\ sf\\(d,mjp_1p_2)=1\\d\mid N-jp_1p_2}}
\mu(d)\,W_{m,d,j,p_1,p_2},
\end{aligned}}
\tag{22}
\]

where the coefficients/weights are exactly from a legal separated Route125 packet and are uniformly bounded with the inherited fixed logarithmic variation budget.

Equivalently, on the c=1 primitive-numerator support it may be written with `q=dm` as a one-count gcd-stratified sum

\[
\boxed{
\sum_{q\asymp Q}^{sf}\mu(q)
\sum_{\substack{j\asymp J\\(q,j)\le M_0}}
\frac{1}{\phi((q,j))}
\sum_{p_1,p_2}
\alpha\,
1_{q/(q,j)\mid N-jp_1p_2},
}
\tag{23}
\]

with the exact localizer attached. Equation (23) is a structural identity for the **projector faces**. When one inserts the nonprimitive conductor-lift remainder, the proper `m>1` faces carry the already-certified global minus sign from Route225/237; G566 does not alter that sign algebra.

A robust sufficient new theorem is: for every fixed `A>0`, uniformly for fixed adversarial even `N`, compact M2 beta strips, legal localizers, and the exact descended nonunit layers,

\[
\boxed{
\mathcal T_B(N)
\ll_A Q^2(\log N)^{-A}.
}
\tag{24}
\]

Why this normalization is exact: the `h`-Poisson transform contributes a factor `H`, while the original Route125 physical normalization contributes `H^{-1}`. They cancel. Since

\[
Q^2=N,
\]
(24), with one spare logarithm beyond the fixed localizer budget, gives `o(N/log N)`.

A fixed-power estimate

\[
\mathcal T_B(N)\ll Q^2N^{-\eta}
\]

is much stronger than necessary and would also close every included quotient component.

The theorem may be phrased equivalently as a common-frequency same-character covariance estimate using (15), or as a fixed-target product-difference theorem using (12). The essential restriction is that the common `j`/same-character structure must remain joint; applying separate positive moments first recreates the known critical wall.

---

## 8. What G566 does and does not buy analytically

### What is genuinely gained

1. The primitive and small proper quotients are reduced to **one exact common-frequency geometry**.
2. `m=1` is not an exceptional theorem interface; it is the gcd-one stratum.
3. Fixed `m` contributes only a unit character twist and polylog scale shift.
4. The top-frequency obstruction is common: `j~Q/H` for every small quotient.
5. The exact resonance is common: `N=jp_1p_2`.
6. Principal/conductor-one terms are uniformly fixed-power smaller, including `m=1`.
7. Exact numerator-gcd descendants retain the same common `j` after `j=amk`.
8. A future theorem with the correct coefficient/twist uniformity can attack primitive and proper small quotients simultaneously rather than proving unrelated estimates for each literal `m`.

### What is not gained

1. The exact `m=1` primitive face remains present with coefficient one. Therefore no gain coming only from averaging the proper quotients can close the family.
2. Route201/204 reassembly already shows that summing primitive and nonprimitive lift coordinates can reconstruct the original physical reciprocal kernel. G566 does not relabel that identity as cancellation.
3. Generic multiplicative large sieve remains conductor-square critical up to polylogarithms by (21).
4. Fully separated positive moments remain saturated for the same reason as G518.
5. G551's current-theorem audit is unchanged at fixed-power scale: direct Fouvry--Shparlinski/Baker, Bettin--Chandee/Wright, DRZ, and routine complete-Kloosterman attachments do not supply a whole fixed-small-`m` gain after all families are restored. Since `m=1` is an exact subfamily, the unified theorem cannot be easier for any method whose saving is produced only by `m>1`.
6. No fixed-power or arbitrary-log estimate of the strength (24) is proved here.

Thus G566 is a **dimension/theorem-interface reduction**, not an M2 deletion.

---

## 9. Primary-source and project audit

The only external large-sieve fact used in the comparison is Vaughan's character large sieve. The locally cached source was inspected independently: Vaughan, *Math 571 Chapter 5: The Large Sieve*, Theorem 4, explicitly sums **primitive characters** and gives the standard `(N+Q^2)` bound. G566 therefore retains Route237/G547's exact conductor decomposition and never invokes an illegal all-character primitive-sized large sieve.

Principal Gauss normalization, character orthogonality, Poisson, the gcd-stratum algebra and numerator descent are used as exact identities. The infinite cancellation theorem (24) is left open.

Source hashes:

```text
90b65dfa7fe60e9c371cc37bf38dbb4685139dd8038ace4eac70c0c7dc5f795d  tasks/G566.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ac150cd19145b040d05a7b84b2d8e4cc2771e58e88489815327dcc62d9fa4488  PARENT_ROUTE_237_hostile_certified_repaired_M2_proper_projector_tail.md
5d48e9b9ceb25998c5d3b66f643799fb53b82e032aa773f21b16cd88cd094ba3  PARENT_ROUTE_239_wave21_direct_attack_frontier.md
9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556  PARENT_ROUTE_240_wave21_maintained_live_frontier.md
d7ff913e9e1e32b2463be5e775f2eacf7ef09c2a0fd093892d054579a579f404  PARENT_ROUTE_201_certified_M2_primitive_divisor_projector.md
72f6814c81327637c814ef99cd08c1e275a396e436037a1259d184a896f31f0f  PARENT_ROUTE_204_certified_M2_Gauss_rootnumber_reassembly_nogo.md
c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22  outputs/G551/RESULT.md
190070563f96a7a44c7508088fe54b576e0339bfdae746d64ec697e37aeefa20  outputs/G493/RESULT.md
864d35dd79065709d3a0389358b21fae251f497873930ab4ac8c2a3521120f10  outputs/G547/RESULT.md
afa23892a58a1f3564aba62e181463fb923769eb2c41f0492b62183188d572cd  outputs/G518/RESULT.md
35d4afb3260b4b1ea8134b62c3d45f8cf137d419d1908288cc47d5f3ce9ff91d  outputs/G450/sources/vaughan_large_sieve.txt
```

---

## 10. Exact checker

`outputs/G566/check_g566.py` verifies:

1. the primitive-support bijection between fixed `m` and `m=(q,j)` gcd strata;
2. exact preservation of `d|N-mku` under `j=mk`;
3. the squarefree principal Gauss/Ramanujan identity `tau_d(chi0;A)=mu(d)`;
4. G547's exact numerator-gcd phase descent on finite squarefree moduli;
5. the scale identities `J=Q/H=N^(1-beta)` and `JP^2=N`.

The final run reports:

```text
G566 EXACT CHECKS PASS
finite primitive gcd-stratum tuples checked = 36365670
common top dual frequency: J=Q/H=N^(1-beta)
common product scale: J*P^2=N
primitive face m=1 is gcd(q,j)=1
small proper quotient m is gcd(q,j)=m on the primitive-numerator main layer
principal squarefree Gauss term verified: tau_d(chi0;A)=mu(d)
exact numerator-gcd descent phase identity verified
```

The checker proves finite algebraic identities only; it does not prove the open analytic estimate (24).

---

## 11. Classification

| Claim | G566 status |
|---|---|
| Route237 proper tail leaves only `2<=m<=polylog` | **hostile-certified input** |
| fixed-m top Poisson incidence `d|N-mku` | **G551 structural input, rederived algebraically** |
| common change `j=mk` gives `j~Q/H` for every m | **proved_lemma** |
| common incidence `d|N-ju` | **proved_lemma** |
| primitive-support identity `m=(q,j)` | **proved_lemma + finite_verified** |
| `m=1` is gcd-one stratum | **proved_lemma** |
| exact resonance becomes quotient-independent `N=ju` | **proved_lemma** |
| product-difference form `jp1p2+d ell=N` | **proved_lemma** |
| fixed m enters spectral form only by unit twist `chi(m)` + scale `Q/m` | **proved_lemma** |
| principal term becomes critical at m=1 | **NO; fixed-power smaller uniformly** |
| numerator-gcd descent preserves common `j` after `j=amk` | **proved_lemma + finite_verified phase identity** |
| ordinary separated positive moments gain a fixed power from small m | **NO; conductor-square geometry unchanged up to polylogs** |
| one theorem with coefficient/twist uniformity can cover all small m including m=1 | **proved transfer/interface statement** |
| unified estimate (24) | **OPEN** |
| primitive M2 deleted | **NO** |
| all small proper quotients deleted | **NO** |
| whole M2/H5 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

## Parent-facing reusable statement

> **G566 common-frequency small-quotient M2 lemma.**
> On the Route201/237 balanced M2 projector, let `m<=log^B N`, `d~Q/m`, and perform the legal material-frequency Poisson transform before positive moments. The top dual variable has length `k~Q/(mH)`. After the exact change `j=mk`, every quotient has the same frequency scale `j~J=Q/H` and the incidence is `d|N-jp1p2`. On primitive-numerator support, with `q=dm`, one has exactly `m=(q,j)`, so the primitive physical face is the gcd-one stratum and every small proper quotient is a higher small-gcd stratum of one common product incidence `q/(q,j)|N-jp1p2`. Spectrally, fixed `m` appears only through the unit twist `chi(m)` and the polylogarithmic modulus rescaling `Q/m`; the principal character is uniformly fixed-power smaller, including at `m=1`. Exact numerator-gcd descent preserves the same `j` after `j=amk`, with `(q/t,j)=am`. Therefore the primitive and residual proper-quotient problems may be replaced by one coefficient-uniform signed common-frequency/product-difference theorem, e.g. `T_B(N)<<_A Q^2 log^{-A}N` after the exact localizer/descent ledger. No audited current theorem proves this estimate, and the exact `m=1` subfamily prevents any argument based only on averaging the proper quotients from closing M2.

**Goldbach remains OPEN.**
