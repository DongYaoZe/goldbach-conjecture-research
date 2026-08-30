# G237 TRACE — hostile audit of G230 giant-prime theorem-interface no-go

- durable child: `goldbach-g237-260830`
- logical LWS session: `s_af14ef91425c1899bcc8d437`
- session run: `r_1c72b88f0a2e78f1179df61a`
- mode: adversarial / independent theorem-interface audit
- write boundary: `outputs/G237` only
- Goldbach status: **OPEN**

## 0. Executive verdict

The **actual theorem-interface no-go of G230 survives** on the clean central double-giant ordinary boundary. No cached theorem among classical BV, Maynard III, Yang 2026, Fouvry–Radziwill, Wright 2026, or Runbo Li v6 legally controls the required central block on a relative-open box.

Two adversarial corrections to G230's argument are important:

1. A legal FR/Wright regrouping was not explicitly enumerated there: aggregate `p_1 b` into the long arbitrary coefficient and use the Route106 cutoff multiplier `m_1<=R` as an ultra-short convolution factor. This does not create a quotient-prime condition. It still fails because both FR and Wright hit the exact endpoint `17/33` as the short-factor exponent tends to zero, while the clean central interval is strictly above `17/33`.
2. Runbo Li v6 contains exact two-factor prime-distribution regions (`t47`, `t413`, `case4`) that superficially look as if they cover `q=p*m` for a thin strip below `29/56` if one normalizes by the Goldbach target `N`. That is a false positive: those results distribute primes of size `x`. If the theorem prime is `p_1~N^{t_1}`, then the outer modulus `p_2m_2~N^{t_2}` has exponent `t_2/t_1 >= 289/297` relative to the theorem scale, far beyond `29/56` or `9/17`. If one instead sets theorem scale `x=N`, then the Goldbach-scale object `p_1m_1b` is composite, not the theorem prime.

So G230's final negative conclusion is retained, but its proof should explicitly contain these two checks.

---

## 1. Source ledger

### Project/protocol sources read independently

| file | SHA-256 |
|---|---|
| `00_RESEARCH_PROTOCOL.md` | `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3` |
| `tasks/G237.md` | `5CF34592008B9721DCDB3EA4409291F7A12A6E1C7C015EA27C990D570EE970A9` |
| `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md` | `D89A9B65A7F34300E2E72EC0B47D1223D9246E8C5581CE3CB955A2FA14477261` |
| `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md` | `91C0448B3447AA8A3D3CB367A470A5A2F592809C5DB8C93FB8FCA1339DC6BE87` |
| `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md` | `912C325A9E33186F21C328A507FD771755E53AF23EDEDA3A20FCBB2112002AAB` |
| `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md` | `81C3A9C53F595003F64712D7792D07BFA390F88C3C745A328D43629E51A3C8B0` |
| `synthesis/PARENT_ROUTE_110_earned_reciprocal_radical_truncation.md` | `E8FB8F9D237E2B807BF4ACFEA8AF3A2E9FD186FCE67C6C9C1081F6C0AFD8A03C` |
| `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md` | `FD13A3E30755E0222C2B477323A76A60B358BCEDA04FF275AE018334FA1E85EA` |
| `outputs/G197/RESULT.md` | `66751B5A18465CD92E6294D7A05F05BA31AB111425A7C022B6229299AE604C02` |
| `outputs/G221/RESULT.md` | `F1ABA6D6E6A22CB25542EE8AD0071A7C074FF25B5748CCD926B9E509AFB42126` |
| `outputs/G226/RESULT.md` | `E4192B750BB013773331DF0E6502F305FDE1BB741DB23F522835FD3ADFA29593` |
| `outputs/G230/RESULT.md` | `ECE40A1396BC4555A037111DA0B2354AD4A3C9CAC9A20DB926F49A22F34E864B` |

`G230/TRACE.md` was consulted only after independent reconstruction, as a comparison target rather than as authority for exponent translations.

### Cached primary sources

| source | cached file | SHA-256 |
|---|---|---|
| Maynard III | `outputs/G127/sources/maynard_III/Uniform.tex` | `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1` |
| Yang 2026 | `outputs/G191/sources/recent2.tex` | `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A` |
| Fouvry–Radziwill | `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex` | `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7` |
| Wright 2026 | `literature/wright_2604.25177/b-c_with_fixed_R_4.tex` | `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F` |
| Runbo Li v6 | `literature/runbo_li_2602.20917v6.tar`, `main.tex` inside | `B0FC912E5FA29B6D14A6D17DE487E67C703A9CAD87888AB39E9464A3D97AE392` |

No web summaries were used as theorem evidence.

---

## 2. Independent reconstruction of Route106 central boundary

Set

\[
R=\exp((\log\log N)^3)=N^{o(1)}.
\]

Route106 gives, for each macroscopic crossing `c>R^2`, exactly one crossing prime and hence

\[
c=P^+(c)m=p\,m,
\qquad p>R,
\qquad m\le R,
\]

with the multiple-crossing collar contained in `c<=R^2`. I do not use the older false slogan that a prime `>R` must be the first prime factor.

For the clean central corridor

\[
I:=\left(\frac{17}{33},\frac9{17}\right),
\]

write `c_i~N^{t_i}`, `t_i in I`. Then

\[
p_i=N^{t_i+o(1)},
\qquad
b_i=N^{1-t_i+o(1)},
\qquad
1-t_i\in\left(\frac8{17},\frac{16}{33}\right).
\]

The first Route106 branch is

\[
A_R(p,z)=-\sum_{m\le R}\mu(m)\sum_{z=mb}\log b.
\]

Thus the ordinary clean double-central block has structural form

\[
\mathcal A=
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{\substack{p_i\ {m prime}\\p_im_i\sim C_i}}
\sum_{\substack{b\sim B_1,\,d\sim B_2\\p_1m_1b+p_2m_2d=N}}
\log b\log d,
\]

where `C_i=N^{t_i+o(1)}` and `B_i=N^{1-t_i+o(1)}`.

Useful exact margins are

\[
2\frac{17}{33}=\frac{34}{33}>1,
\qquad
4\frac{17}{33}=\frac{68}{33}>2,
\qquad
\frac{17/33}{9/17}=\frac{289}{297}=0.97306\ldots .
\]

### Exhaustive orientation principle

For an outer shell `q=p_2m_2`:

- exactly one modulus factor contains the indivisible giant prime `p_2`, with exponent `t_2+o(1)`;
- all remaining modulus factors made from `m_2` are `N^{o(1)}`;
- for any two-factor decomposition of `p_1m_1b~N`, the polynomial exponent of one factor is among
  \[
  0,\ t_1,\ 1-t_1,\ 1,
  \]
  because the cutoff multiplier is subpower;
- the opposite Goldbach side gives the symmetric orientations.

These are the orientations tested below.

---

## 3. Classical Bombieri–Vinogradov

If `p_1` is the distributed prime, its theorem scale is `P_1=N^{t_1+o(1)}` while the opposite modulus is `q=p_2m_2=N^{t_2+o(1)}`. BV requires `q<=P_1^{1/2}` up to logarithms, hence `t_2<t_1/2`. But

\[
t_2-\frac{t_1}{2}>rac{17}{33}-\frac9{34}=rac{281}{1122}>0.
\]

Swapping `p_1,p_2` is identical.

If the distributed object is the composite `n=p_1m_1b~N`, classical BV only reaches moduli `N^{1/2}` while `t_2>17/33>1/2`. If one tries the dense variable `b` alone, its square-root scale would demand `t_2<(1-t_1)/2<=8/33`, also impossible. Using only the subpower `m_2` as modulus fails to impose the congruence modulo the giant `p_2`.

BV uses a max/sup over primitive residue classes, so a moving/growing residue is not the BV obstruction here; the modulus-length inequality already fails by a fixed power.

---

## 4. Maynard III

For Maynard's convolution propositions the natural scale is `x~N`, since `p_1m_1b~N`. Write

\[
s=t_2,
\qquad
\delta=s-\tfrac12\in(1/66,1/34).
\]

### 4.1 `MainProp`

The primary statement requires `QR=x^{1/2+delta}` and

\[
x^{6\delta}(\log x)^C\le R\le x^{1/10-3\delta}(\log x)^{-C}.
\]

The exponent window is already empty because

\[
6\delta>1/10-3\delta
\iff \delta>1/90,
\]

and central `delta>1/66`. Independently, `p_2m_2` has only one giant factor and subpower factors, no required middle factor.

### 4.2 `SecondProp`

The three-slot factorization `Q_1Q_2Q_3=x^{1/2+delta}` requires a genuine positive-power middle/small factor, e.g. a lower bound `Q_3 >= Q_2 x^{6delta+O(epsilon)}` while `Q_3` stays near `x^{1/10}`. Placing the unique giant in any `Q_i` leaves another required polynomial slot that `m_2=N^{o(1)}` cannot fill; placing the giant in the small slot violates its upper bound.

### 4.3 `Zhang`

The key hypotheses are

\[
Q_1Q_2=x^{1/2+\delta},
\qquad Q_1^7Q_2^{12}<x^{4-O(\varepsilon)},
\]

and for the chosen convolution factor `M`,

\[
Q_1x^{2\delta+O(\varepsilon)}<M<x^{1-O(\varepsilon)}/Q_1.
\]

All assignments fail:

- giant in `Q_2`: `12s<4`, impossible;
- giant in `Q_1`, `M` exponent `t_1`: upper bound gives `t_1<1-s`, contradicting `t_1+s>34/33`;
- giant in `Q_1`, `M` exponent `1-t_1`: lower bound gives
  \[
  3s-1<1-t_1\iff t_1+3s<2,
  \]
  but the left side is `>68/33`;
- `M` subpower: lower exponent `3s-1` is bounded positively away from zero;
- `M` exponent `1`: violates the upper bound.

Thus every factor exponent `0,t_1,1-t_1,1` fails.

### 4.4 `Triple`

A decisive hypothesis is

\[
M<\min(Rx^{-4\delta},Q^{1/2}x^{-2\delta})
\]

with `QR=x^{1/2+delta}`. If `R` is subpower then `Rx^{-4delta}<1`; if `R` contains the giant then `Q` is subpower and `Q^{1/2}x^{-2delta}<1`. No nonempty dyadic `M` survives. The separate triple-divisor lemma similarly demands a modulus factor near `x^{1/10}`, absent from `p*m`.

### 4.5 `ExtendedTypeII`

The primary lemma has one small modulus factor below about `x^{1/16}` and another around `x^{1/10}`. The giant cannot occupy either bounded slot, while putting it in the remaining slot leaves the required polynomial `x^{~1/10}` factor absent because every divisor of `m_2` is subpower.

### 4.6 `DoubleDivisor` and divisor/product variants

`DoubleDivisor` reaches moduli up to `x^{2/3-epsilon}`, but its summand is a two-divisor convolution and does not preserve the giant-prime condition. Maynard's derived prime theorem instead requires the modulus to contain a divisor roughly in

\[
x^{2/5+\delta}\lesssim d\lesssim x^{3/7}.
\]

Every divisor of `p_2m_2` is either subpower or contains `p_2` and hence has exponent above `1/2+o(1)`. No such medium divisor exists.

Maynard's relevant discrepancy formulas use sup/max over residues, so the growing Goldbach residue is not a separate Maynard obstacle; factor geometry fails first.

---

## 5. Runbo Li v6

### 5.1 Direct prime theorem `t11`

The top theorem has conditions including

\[
Q_1^2Q_2<x^{1-\varepsilon},
\quad Q_1^7Q_2^{12}<x^{4-\varepsilon},
\quad Q_1^{19}Q_2^{20}<x^{10-\varepsilon}.
\]

If the distributed prime is `p_1`, then the theorem scale is `x=P_1=N^{t_1+o(1)}`, not the Goldbach target. Giant in `Q_1` forces `2t_2<t_1`; giant in `Q_2` forces `3t_2<t_1`. Both are impossible. Swapping sides is symmetric.

### 5.2 The `t47/t413/case4` scale trap

Li Section 4 constructs factorized-modulus prime majorants/minorants. `t47` and `t413` have exact regions, including one with

\[
\theta_1+3\theta_2<1,
\quad
\theta_1+\theta_2<29/56,
\quad
\theta_2<\max\left(\frac{1-2\theta_1}{2},\frac{2-2\theta_1}{5}\right),
\]

and `case4` gives actual prime distribution in another region with total modulus exponent at most about `9/17`.

A wrong normalization `x=N` makes `q=p_2m_2` look like `(theta_1,theta_2)=(t_2,o(1))` and seems to give a thin central strip. But `f(n)=1_p(n)` is distributed at scale `x`, so theorem prime `p_1` forces `x~N^{t_1}`. Then

\[
\frac{\log q}{\log x}=rac{t_2}{t_1}+o(1)
>rac{17/33}{9/17}
=rac{289}{297},
\]

far above `29/56` and `9/17`. Taking `x=N` instead makes the Goldbach-scale object `p_1m_1b`, which is not prime.

### 5.3 Generic convolution lemmas at global scale

For the composite inner product `p_1m_1b~N`, the generic lemmas `l33,l34,l35,l42,l43,l44,l45,l52` do have correct scale `x~N`.

I exhaustively scanned:

- the giant in either `Q_1,Q_2` (and each `Q_i` for `l52`);
- all inner polynomial factor exponents `M_2 in {0,t_1,1-t_1,1}`;
- the full closed central endpoint box after dropping epsilon margins.

No candidate survived `l33,l34,l35,l42,l43`; `l44/l45` additionally require both convolution factors `>x^epsilon`, directly excluding the cutoff-factor grouping, and their ordinary central assignments fail too.

Representative blockers:

- `l33`: `Q_1^2Q_2^3M_2^6<x^2` and `Q_2x^epsilon<M_2`;
- `l34`: `Q_1Q_2^2<M_2x` and `Q_1^8Q_2^7M_2^6<x^4`; giant `Q_1` with ultra-short `M_2` alone gives `8t_2<4`;
- `l35`: `Q_1^7Q_2^{12}<x^4` and `Q_1x^epsilon<M_2<Q_1^{-1}x^{1-O(epsilon)}`, reproducing the Zhang obstruction;
- `l42`: all five high-degree alternatives failed on the exponent scan even before enforcing `M_2>=x^epsilon`;
- `l43`: `Q_1x^epsilon<M_2` and `Q_1^4Q_2^8M_2^6<x^5` have no central orientation;
- `l52`: `Q_1^7Q_2^{12}Q_3^{10}<x^4`, `Q_2<Q_1Q_3^3`, and `Q_1x^epsilon<M_2<Q_1^{-1}Q_3^{-2}x^{1-O(epsilon)}`. A giant `Q_2` violates the comparison, giant `Q_3` forces `10t_2<4`, and giant `Q_1` would require simultaneously `M_2>t_2` and `M_2<1-t_2`.

Li globally declares from its introduction that `a` is fixed. Thus growing Goldbach residue uniformity is an additional independent gap, though it is not needed for the exponent no-go.

---

## 6. Yang 2026

Yang's relevant prime-times-`l` theorem uses global scale `x~N` with

\[
L=x^\nu,
\qquad D=x^\theta,
\qquad 0<\theta<\nu-\varepsilon,
\]

where `d~D` is an arbitrary modulus factor and the other slot is well-factorable.

Preserving primality requires theorem prime `p=p_1` and `l=m_1b`, so `nu=1-t_1+o(1)`.

All outer assignments reduce to two failures:

1. giant in arbitrary `d`: `theta=t_2`, so Yang requires `t_2<1-t_1`, contradicting `t_1+t_2>34/33`;
2. giant in the well-factorable slot: impossible structurally, because a weight supported on `p_2m_2` with `p_2=Q^{1-o(1)}` cannot factor for every balanced split `Q=Q_1Q_2` into factors supported below `Q_i`.

Putting only `m_2` in `d`, putting the whole shell in `d`, or reversing the two slots reduces to the same two obstructions. Swapping Goldbach sides is symmetric. Treating dense `b` as the theorem prime is illegal; decomposing it to expose a prime leaves an unresolved quotient/rough condition.

Yang also has fixed-`a` dependence, an independent residue gap.

---

## 7. Fouvry–Radziwill and Wright 2026

These are convolution theorems, so the correct scale is `X~N` for products such as `p_1m_1b`.

### 7.1 Ordinary dense split

If one factor contains `p_1` and the other is the dense factor `b`, the shorter polynomial factor has exponent at least `1-t_1>8/17`, already far outside the available unbalanced windows when `Q=N^{t_2}` with `t_2>1/2`.

### 7.2 Legal ultra-short split omitted in G230

A more dangerous legal grouping is

\[
\alpha_u:=\sum_{p_1b=u}(\text{prime/dense weights}),
\qquad
\beta_{m_1}:=\mu(m_1),
\]

so `u*m_1=p_1m_1b~N`. The long coefficient is divisor-bounded and still encodes primality; this regrouping itself does not create a quotient-prime condition.

#### Fouvry–Radziwill

Their main unbalanced corollary requires

\[
\exp((\log X)^\varepsilon)
\le N_{short}
\le Q^{-11/12}X^{17/36-\varepsilon}.
\]

At `s=17/33` the upper exponent is exactly

\[
\frac{17}{36}-\frac{11}{12}\frac{17}{33}=0.
\]

For every strict central `s>17/33`, it is negative, so no nonempty short factor fits. Alternative branches require `Q<=X^{53/105-epsilon}`, but

\[
\frac{17}{33}-\frac{53}{105}=\frac4{385}>0.
\]

Moreover Route106 `R=exp((loglog X)^3)` is smaller than the stated lower threshold `exp((log X)^epsilon)` for every fixed epsilon.

FR's prime-modulus `NOS-W` variant has the same short-factor upper condition, so conditioning on `m_2` and summing only the giant prime modulus `p_2` does not help.

#### Wright

Wright's improved condition is

\[
\exp((\log X)^\varepsilon)
\le N_{short}
\le Q^{-33/28}X^{17/28-\varepsilon}.
\]

Again

\[
\frac{17}{28}-\frac{33}{28}\frac{17}{33}=0,
\]

so every strict central `s>17/33` gives a negative-power upper bound. The alternative level `Q<=X^{45/89-epsilon}` also lies below the central interval because

\[
\frac{17}{33}-\frac{45}{89}=\frac{28}{2937}>0.
\]

Wright's internal fixed parameter `R` cannot be identified with Route106's outer `m_2`: the primary proof explicitly translates Wright's `R` to the short convolution length `N_short`. The general dispersion error contains terms such as

\[
Q^{15/8}N_{short}^{11/4}
+M^{3/20}Q^{33/20}N_{short}^{51/20},
\]

and the displayed corollary is precisely the resulting endpoint.

### 7.3 Residue clauses

FR/Wright permit some polynomially growing `a`, but their stated corollaries impose explicit bounds such as `|a|<=X/12` (general FR: `X/3`). In the Goldbach congruence the common integer residue is the target `a=N_target~X`, so the literal clause does not automatically fit. Replacing it by a least residue separately for each modulus would make `a` depend on `q`, which is not the theorem. This is an additional issue; exponent geometry already fails first.

---

## 8. Residue uniformity separated from exponent geometry

| family | residue status | effect |
|---|---|---|
| classical BV | max/sup over primitive residues | exponent fails first |
| Maynard III | relevant discrepancies use sup/max | factor geometry fails first |
| Runbo Li v6 | global fixed nonzero `a` convention | additional gap |
| Yang 2026 | fixed-`a` dependence | additional gap |
| FR | growing `a` only inside explicit size windows | additional literal gap |
| Wright | same kind of explicit `a` window | additional literal gap |

A theorem for a fixed common integer `a` cannot automatically control

\[
p_1\equiv N(m_1b)^{-1}\pmod q,
\]

because the least representative varies with `q` and the dense coefficient. BV-style `max_a` can absorb that; fixed-`a` factorized theorems cannot.

---

## 9. Hostile alternative-assignment checklist

Explicitly rejected:

1. distribute either giant prime directly — opposite modulus becomes at least `x^{289/297}` relative to prime scale;
2. distribute the full composite `p_im_ib_i~N` — direct prime theorems become inapplicable, generic convolution lemmas fail;
3. distribute dense `b_i` alone — giant modulus exceeds even the variable scale;
4. use only `m_i` as modulus — giant congruence remains unenforced;
5. put the giant in every Maynard/Li/Yang modulus slot — required middle polynomial factor is absent;
6. split the inner product with exponents `0,t_i,1-t_i,1` — Li generic inequalities have no central candidate;
7. aggregate `p_ib_i` and leave `m_i` ultra-short — legal for FR/Wright but their exact endpoint is `17/33`;
8. condition on `m_2` and use FR prime-modulus variant — same `17/33` endpoint;
9. identify Wright internal `R` with Route106 outer `m_2` — contradicted by the primary proof translation;
10. normalize Li's prime theorem by Goldbach `N` — illegal scale substitution.

No overlooked legal orientation was found.

---

## 10. Weakest exact new theorem needed

One does not need universal Elliott–Halberstam. It would suffice to prove a structured beyond-square-root dispersion theorem on some relative-open rectangle

\[
J_1\times J_2\subset I^2,
\]

uniformly for even targets `\mathcal N~X`, with `R=exp((loglog X)^3)`.

Define

\[
a_{t_1}(n)=
\sum_{\substack{m_1\le R,\ p_1m_1b=n\\p_1m_1\asymp X^{t_1},\ b\asymp X^{1-t_1}}}
\mu(m_1)\log b.
\]

A sufficient missing theorem is a dispersion estimate at the **global scale `X`** for this structured coefficient, averaged over the exact outer moduli

\[
q=p_2m_2\asymp X^{t_2},
\qquad p_2\ {m prime},\quad m_2\le R,
\]

uniformly in the growing Goldbach target, with a smooth quotient weight selecting

\[
d=(\mathcal N-n)/q\asymp X^{1-t_2}
\]

and carrying the harmless `log d` weight. Schematically the needed discrepancy is

\[
\sum_{m_2\le R}
\sum_{p_2m_2\asymp X^{t_2}}
|\mu(m_2)|
\left|
\sum_{n\equiv\mathcal N\ (p_2m_2)}a_{t_1}(n)W\!\left(\frac{\mathcal N-n}{p_2m_2}\right)
-
\frac1{\varphi(p_2m_2)}\sum_{(n,p_2m_2)=1}a_{t_1}(n)W(\cdots)
\right|
\ll_A X(\log X)^{-A}.
\]

Essential features are:

- global composite scale `X`, not prime scale `P_i`;
- exact outer giant-prime-times-subpower moduli beyond `X^{17/33}`;
- the inner giant-prime-times-dense structure remains in the coefficient;
- true uniformity in the growing Goldbach target or a max/sup over residues;
- aggregation of the `m_1,m_2<=R` sums, or else a fixed power saving.

Aggregation is essential because

\[
R=\exp((\log\log X)^3)>(\log X)^A
\]

for every fixed `A` eventually. A mere `X/log^A X` estimate for each fixed pair `(m_1,m_2)` cannot be summed over `R^2` pairs. A fixed power saving `X^{1-eta}` would absorb `R^{O(1)}=X^{o(1)}`. Once the cutoff multipliers are aggregated, dyadic partitions and `log b log d` cost only fixed powers of `log X` and can be absorbed by arbitrary logarithmic saving.

---

## 11. Final disposition

- Route106 central coordinate: **validated independently**.
- Classical BV no-go: **validated**.
- Maynard no-go: **validated and strengthened** by exact slot/orientation checks.
- Runbo Li v6: **validated after eliminating a dangerous scale false positive**.
- Yang: **validated**; arbitrary-`d` exponent and well-factorability both fail.
- FR/Wright: **validated**, but G230 should explicitly add the legal `long=p_1b`, `short=m_1` grouping; it dies exactly at the `17/33` endpoint.
- Growing residue: not a BV/Maynard obstacle, but an additional Li/Yang and literal FR/Wright interface gap.
- No cached theorem controls a relative-open clean central double-boundary box.
- **Goldbach conjecture remains OPEN.**
