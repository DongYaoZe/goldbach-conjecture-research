# G140 RESULT — a dual null direction blocks the current signed Buchstab/Chen LP

Date: 2026-08-29  
Durable child: `goldbach-g140-260829`  
Logical session: `s_21b304a5b10b7796600c7e6d`

## Verdict

**NEGATIVE for the current published-input architecture.** I do not find a legal finite signed Buchstab/Chen LP that proves the exact `eta=1/3` Route006 lower bound from the currently cited Wu/Runbo/weighted-switching/nonnegative-sieve inequalities.

The obstruction is not merely that a known numerical constant is too small. There is a genuine **dual null direction**.

For every compact exponent band

\[
0<u_0<u<u_1<\kappa_1:=\frac1{11.49},
\]

a main-scale semiprime

\[
m=pq,\qquad p=N^{u+o(1)},\quad q=N^{1-u+o(1)}
\]
has exact Route006 centered coefficient

\[
\boxed{
C_{N,N^{1/3}}(pq)=\mathfrak S(N)-\log p+o(1)
=-u\log N+o(\log N)<0.
}
\tag{1}
\]

But direct evaluation of **Wu 2008, Lemma 2.2** gives coefficient

\[
\boxed{w_{\rm Wu}(p,q)=0}
\tag{2}
\]

on the entire right-hand Chen certificate. Runbo Li 2026 uses exactly this combinatorial certificate with `kappa_1=1/11.49`, `kappa_2=1/6.18`; his later analytic estimates do not restore a signed term on (2).

Therefore any lower-bound LP assembled with nonnegative multipliers from the current lower rows has a nonnegative/zero coefficient on this coordinate while the desired Route006 row has a negative coefficient. **Farkas coefficientwise domination fails.** The only legal ways out are:

1. add an upper-bound row for the blind band, or
2. add a genuinely signed cross-cell inequality before the source proofs discard sign.

The first repair is too expensive with current positive sieve technology. A standard two-linear-form upper sieve on one fixed blind power shell, after restoring `Lambda(N-pq)` and the Route006 `log p` derivative, has the safe scale

\[
\boxed{
|\mathcal P_{\rm blind}(N)|
\ll_u \mathfrak S(N)\frac N{\log N}.
}
\tag{3}
\]

The sharp Route010 reserve is only

\[
\boxed{
(e^\gamma+o(1))\frac N{\log N}.
}
\tag{4}
\]

On the extremizing even primorial targets,

\[
\mathfrak S(N)\sim e^\gamma\log\log N,
\]

so using (3) termwise loses a diverging `log log N` factor relative to (4). No optimization of fixed constants inside the same sign-blind upper-sieve architecture can close that gap.

There is also a second exact null coordinate. If

\[
p_1=N^{x+o(1)},\quad p_2=N^{y+o(1)},\quad
0<x<y<\kappa_1,\quad x+y<\frac13,
\]

and

\[
q=N^{1-x-y+o(1)},\qquad m=p_1p_2q,
\]

then the smooth core `a=p1p2<=N^(1/3)` is squarefree composite, so its physical coefficient vanishes while parity remains:

\[
\boxed{
C_{N,N^{1/3}}(p_1p_2q)=-\mathfrak S(N)+o(1).
}
\tag{5}
\]

Every Wu right-hand term is again zero on this state. It is a pure centered-parity child. Matomaki--Zuniga Alterman's published switching cannot rescue its sign because their useful switched bad term is explicitly rewritten using

\[
W^+(n)=\max(W(n),0),\qquad |\mu(n)|W^+(n).
\]

Thus the obstruction survives both the requested Wu-blind semiprime band and the smooth-core parity ladder.

This is a **method/source-cone no-go**, not a proof that no future signed sieve or dispersion theorem can work. A new signed inequality on the blind/rough quotient geometry could invalidate the obstruction. Goldbach remains open.

---

## 1. Exact `eta=1/3` Route006 state

Put

\[
\alpha=N^{1/3}.
\]

For primitive squarefree composite `m`, factor uniquely

\[
m=a r,
\]

where every prime factor of `a` is at most `alpha` and every prime factor of `r` is strictly greater than `alpha`. Let

\[
B_\alpha(a)
:=\sum_{\substack{d\mid a\\d\le\alpha}}\mu(d)\log d.
\]

The exact primitive centered coefficient is

\[
C_{N,\alpha}(a,r)
=B_\alpha(a)-\mu(a)\mu(r)J_N(ar).
\tag{6}
\]

On the macroscopic fixed-power bulk, the complete centered mean satisfies

\[
J_N(m)=-\mathfrak S(N)+o(1),
\]

hence

\[
\boxed{
C_{N,\alpha}(a,r)
=B_\alpha(a)+\mathfrak S(N)\mu(a)\mu(r)+o(1).
}
\tag{7}
\]

Endpoint geometry is exact:

\[
\Omega(r)\le2,
\]

because three factors strictly larger than `N^(1/3)` would have product greater than `N`. If `a<=alpha`, every divisor of `a` is low and

\[
B_\alpha(a)=-\Lambda(a).
\tag{8}
\]

The G140 audit never replaces (7) by a factor-restricted recentering.

---

## 2. Primary-source sign verification

The source directions were reopened independently before consulting the live G139 probe.

### 2.1 Wu 2008

Primary local copy:

`outputs/G128/wu_0709.3764.pdf` / `.txt`.

Wu Lemma 2.2 states

\[
4D_{1,2}(N)\ge
3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4
+\Upsilon_5+\Upsilon_6-2\Upsilon_7-\Upsilon_8-\Upsilon_9
-\Upsilon_{10}-\Upsilon_{11}+O(N^{1-\kappa_1}).
\tag{9}
\]

The proof is not an exact signed identity. Immediately after equation (2.3), Wu explicitly states that an `S4` term is **dropped by non-negativity**. Later terms are again compared one-sidedly before (9) is obtained.

Thus (9) can be used only in its printed direction. Multiplying its terms by a sign-changing Route006 coefficient is illegal.

### 2.2 Matomaki--Zuniga Alterman 2025

Primary local copy:

`outputs/G128/matomaki_zuniga_2405.19063.pdf` / `.txt`.

Their source writes, before switching,

\[
W^+(n)=\max\{W(n),0\},
\]

and then replaces the switched bad sum by one containing

\[
|\mu(n)|W^+(n).
\]

This is explicit parity loss, not a presentation choice. Their theorem is excellent for positive almost-prime detection, but it supplies no signed Mobius row for (5).

Their linear-sieve definition also gives

\[
f(s)=0\qquad(0<s\le2).
\tag{10}
\]

### 2.3 Runbo Li 2026

Primary local copy:

`outputs/G128/runbo_li_chen_2026.pdf` / `.txt`.

Runbo states a maximum Goldbach distribution level

\[
\theta_{\max}=\frac{19101}{32000}\approx0.5969.
\]

His Lemma 3.1 is Wu Lemma 2.2 with

\[
\kappa_1=\frac1{11.49},\qquad
\kappa_2=\frac1{6.18}.
\]

The later Chen-switch and Harman steps remain one-sided: for example `S11` is switched and then upper-bounded, and equation (32) enlarges a sifted set monotonically because `p_3>p_4`. The final result is

\[
4D_{1,2}(N)\ge7.8912\,C(N)\frac N{(\log N)^2}.
\tag{11}
\]

There is no source step that converts (11) into a lower bound for the Route006 signed functional.

---

## 3. The exact Wu-blind semiprime coordinate

Take

\[
0<u<\kappa_1=1/11.49
\]

away from endpoints and

\[
p=N^{u+o(1)},\qquad q=N^{1-u+o(1)},\qquad pq\asymp cN<N.
\]

In Route006, `a=p`, `r=q`. By (8),

\[
B_\alpha(p)=-\log p,
\]

and since `mu(pq)=+1`, (7) gives (1).

Now use the **literal ranges printed in Wu Lemma 2.2**:

- `Upsilon_1,Upsilon_2` sieve at `N^kappa1,N^kappa2`, so the factor `p<N^kappa1` kills both;
- every extracted factor in `Upsilon_3,...,Upsilon_9` starts at `N^kappa1`; `p` is too small and `q` is much larger than the printed extraction upper ranges;
- `Upsilon_10,Upsilon_11` require four extracted primes.

Hence every `Upsilon_i` is zero on this atom and (2) follows.

This has an important directional consequence. The left side of (9) **does** count the semiprime, so this atom contributes

\[
4\quad\text{to }4D_{1,2},\qquad0\quad\text{to the right side}.
\]

It therefore makes Wu's combinatorial inequality easier to satisfy. The published Chen lower certificate has no mechanism penalizing blind-band mass.

This is stronger than saying “Wu has a bad constant”: the relevant coordinate is absent from the certificate RHS altogether.

---

## 4. Farkas obstruction for lower rows

Let `x_j>=0` denote Buchstab cell masses after any exact finite subdivision. Suppose the legal analytic rows are written as

\[
A_i x\ge b_i.
\]

A nonnegative combination with multipliers `lambda_i>=0` gives

\[
(\lambda A)x\ge\lambda b.
\]

To deduce a target lower bound

\[
cx\ge B
\]

from such rows and nonnegativity alone, after eliminating exact equality variables one needs the target coefficient to dominate the combined coefficient on every free nonnegative leaf:

\[
c_j\ge(\lambda A)_j.
\tag{12}
\]

On the blind coordinate `B`, the desired Route006 coefficient is negative by (1). The current lower rows give:

- Wu RHS: `0`;
- `4D-W`: positive coefficient `4`;
- ordinary lower beta sieve at `z=N^(1/3)`: no positive main term, see Section 5;
- Runbo's numerical lower certificate: inherits the same Wu blind coordinate;
- MZA switched rows: no Mobius-signed coefficient.

Thus

\[
c_B<0\le(\lambda A)_B
\]

for every combination of those lower rows, contradicting (12).

So a current-source LP **must** introduce a negative coefficient through an upper row

\[
-x_B\ge-U_B
\]

or through a new signed cross-cell theorem. There is no third linear-programming escape.

Exact Buchstab identities do not change this. They may copy the blind atom into more bookkeeping variables, but evaluating an exact identity on a genuine atom always preserves the identity. An equality is not a new one-sided estimate on the leaf.

---

## 5. The ordinary lower sieve is exactly dead at the endpoint

At

\[
z=N^{1/3}
\]

and Runbo's maximum stated distribution level,

\[
s=\frac{\log N^{\theta_{\max}}}{\log z}
=3\theta_{\max}
=\frac{57303}{32000}
=1.79071875<2.
\]

By the literal source formula (10),

\[
\boxed{f(s)=0.}
\tag{13}
\]

This matters for the dual question. A legal LP cannot compensate for the blind negative leaf by quietly inserting a positive ordinary lower-sieve main term for the rough parent at `N^(1/3)`: the published lower function is exactly zero there.

A direct ordinary lower sieve would need `s>2`, equivalently distribution exponent greater than `2/3`, well beyond the stated `19101/32000` input.

---

## 6. Why paying the blind coordinate by an upper sieve exceeds the sharp reserve

Fix a compact blind shell

\[
P<p\le2P,\qquad P=N^u,\qquad0<u<\kappa_1.
\]

For fixed `p`, the conditions that both

\[
q\quad\text{and}\quad N-pq
\]

are prime form a standard dimension-two upper-sieve problem in `q` of length `asymp N/p`. A positive Selberg/linear upper sieve gives the natural safe estimate

\[
\#\{q:\ q,N-pq\text{ prime}\}
\ll_u
\mathfrak S(N)\frac{N/p}{(\log N)^2},
\tag{14}
\]

with harmless primitive-shell local factors.

The Route006 blind contribution carries both

\[
\Lambda(N-pq)\ll\log N,
\qquad
\log p\asymp u\log N.
\]

These two logarithms cancel the two prime-density denominators in (14). Summing over `p` in the shell uses

\[
\sum_{P<p\le2P}\frac1p\asymp\frac1{\log P}\asymp\frac1{u\log N}.
\]

Consequently the current termwise-safe lower treatment is only

\[
\boxed{
\mathcal P_{\rm blind}(N)
\ge -K_u\mathfrak S(N)\frac N{\log N}
}
\tag{15}
\]

for some fixed shell constant `K_u>0`.

Route010 shows that the worst target has only the reserve (4). Along the exact extremizing primorial family,

\[
\mathfrak S(N)\sim e^\gamma\log\log N.
\]

Therefore (15) is weaker than the required uniform margin by a factor growing like `log log N`.

This is why “just upper-sieve the negative cell” is not a legal closure. It is legal as an inequality, but quantitatively far too expensive on precisely the targets where the parent margin is sharp.

The conclusion is deliberately scoped: this does **not** prove the blind shell actually has size (15). It proves that the current positive upper bound inserted into a rigorous lower-bound LP does not certify the needed margin. A future theorem giving a genuinely smaller or signed estimate would be new input.

---

## 7. A second dual coordinate: smooth-core parity

The blind semiprime is derivative-negative. There is also an exact negative state with **zero physical derivative**.

Choose

\[
0<x<y<\kappa_1,\qquad x+y<1/3,
\]

and

\[
p_1=N^{x+o(1)},\quad p_2=N^{y+o(1)},\quad
q=N^{1-x-y+o(1)}.
\]

Then

\[
a=p_1p_2\le\alpha,\qquad r=q>\alpha.
\]

Because `a` is squarefree composite,

\[
B_\alpha(a)=-\Lambda(a)=0,
\]

and `mu(a r)=-1`. Hence (5).

The Wu ledger is again identically zero:

- both base sifted terms are killed by primes below `N^kappa1`;
- no factor lies in any permitted small extracted range;
- the huge `q` lies above them;
- four-factor terms are impossible;
- the `D_{1,2}` left side also vanishes because this is `Omega=3`.

Thus the Wu inequality reads `0>=0` on this state.

This state is useful adversarially because its negativity comes **only** from the complete Route006 centered Mobius term. Any procedure that replaces `mu` by `|mu|` is blind to exactly the datum that distinguishes it from the opposite-parity child.

Matomaki--Zuniga Alterman's switching does precisely that before its useful switched estimates. Therefore the smooth-core parity ladder cannot be inserted into their published inequality with its Route006 sign intact.

---

## 8. Why a more elaborate finite Buchstab state space does not solve the source problem

A finite LP can certainly enumerate many more exact states:

\[
(a,r),\quad \Omega(r)\in\{0,1,2\},
\]

ordered prime exponents, moving sieve thresholds, and Chen-switched descendants. That is valid bookkeeping.

But useful analytic rows must still be imported with their **published direction**.

The source audit exposes three irreversible operations before the record constants appear:

1. **Wu:** drops a positive `S4` term by non-negativity and later makes one-sided comparisons;
2. **MZA:** replaces a sign-changing weight by `W^+`, then by `|mu|W^+`;
3. **Runbo:** after exact switching, applies one-sided upper sieves and a monotone Harman enlargement.

Once those operations have occurred, the numerical estimates no longer apply to a signed linear combination obtained by multiplying cells by (7). Re-expanding the exact combinatorics before the sign loss does not restore an analytic estimate for the newly signed leaves.

Thus a bigger LP does not by itself create a bigger theorem cone.

---

## 9. Current modern distribution inputs do not supply the missing signed row

The relevant parent audits were re-read with their primary-source conclusions in mind.

G125 identifies the stable reflected terminal

\[
\mu(w)1_{P^-(w)>z}
\]

attached to the progression step `(N-n)/Q`. Pure `mu` is not the problem; Runbo/Maynard even allow Mobius in appropriate Siegel--Walfisz coefficient slots. The problem is that the coefficient is on the **reflected quotient side**, not in the literal modulus/prime-product variables of the quoted theorems.

G131 similarly finds useful Siegel--Walfisz and Type-I/II properties for a quotient coefficient, but not the exact well-factorable / simultaneous-prime additive-product theorem needed for Route070.

Consequently current Maynard/ABL/Runbo-type distribution input cannot simply be inserted as the missing upper/signed row for (1) or (5). Doing so would change theorem variables or coefficient hypotheses.

This is independent of the Wu sign problem: even after identifying the correct leaf, the required theorem interface is absent.

---

## 10. Quantitative fragility of a sign-blind certificate

Let a favorable certificate-visible event carry centered coefficient about `+S`, where

\[
S=\mathfrak S(N),
\]

while a blind semiprime event carries

\[
S-u\log N.
\]

Ignoring their common prime `Lambda` factor, the blind/favorable event ratio required just to cancel the positive target is

\[
\frac{S}{u\log N-S}.
\tag{16}
\]

On the primorial extremizers,

\[
S\sim e^\gamma\log\log N,
\]

so

\[
\boxed{
\frac{S}{u\log N-S}\longrightarrow0.
}
\tag{17}
\]

Hence even a vanishing fraction of Wu-blind semiprime mass can overturn a configuration that looks overwhelmingly favorable to a sign-blind Chen certificate.

`outputs/G140/dual_obstruction.py` verifies the source constants and illustrates (17). For `u=kappa_1/2` it prints ratios tending rapidly to zero. The computation is corroboration only; (17) is elementary.

This is the requested adversarial configuration mechanism: the nonnegative source rows tolerate a blind direction which is asymptotically negligible in ordinary event mass but macroscopic in the signed Route006 objective because each blind event carries an extra power-sized logarithmic derivative.

---

## 11. Relation to the live G139 construction

G140 did **not** accept a G139 LP on trust.

At the start of the source audit, `outputs/G139` was absent. Later, while G140 was already deriving the obstruction, `outputs/G139/signed_lp_probe.py` and `.txt` appeared. They independently report the same values

\[
\kappa_1=1/11.49,
\quad
\kappa_2=1/6.18,
\quad
3\theta_{\max}=1.79071875,
\quad
f(3\theta_{\max})=0,
\]

and identify a parametric blind direction.

Those facts agree with G140, but G140's sign ledger was checked directly against Wu/MZA/Runbo first. At the time of this result, no completed `G139/RESULT.md` was available to audit as a claimed certificate.

---

## 12. What theorem would remove the obstruction?

A viable next input must be genuinely direction-sensitive. Examples include:

1. **Blind-band signed estimate.** Uniformly on a compact `0<u<1/11.49`, prove a bound for
   \[
   \sum_{p\asymp N^u}\sum_q
   (\log p-\mathfrak S(N))
   \Lambda(N-pq)\,1_{q\ \mathrm{prime}}
   \]
   with cancellation strong enough to save the `mathfrak S(N)` factor relative to (15).

2. **Reflected Mobius/Buchstab coupling.** Prove a theorem directly for
   \[
   \sum_{Q,w}
   \lambda_Q\mu(w)1_{P^-(w)>z}\Lambda(N-Qw)
   \]
   in the exact Route006/Route070 factor ranges, before absolute values.

3. **Signed Chen switching.** Establish a switching inequality whose useful analytic side retains the signed Mobius/smooth-core coefficient instead of replacing it by `W^+` or `|mu|`.

4. **A new cross-cell inequality.** Couple the blind derivative-negative semiprime band to a provably positive Route006 cell with a quantitative margin surviving the primorial `mathfrak S(N)~e^gamma loglog N` regime.

Any of these would be genuinely new information. Merely repartitioning the current Wu/Runbo/MZA terms does not supply it.

---

## 13. Classification

| statement | G140 verdict |
|---|---|
| exact `eta=1/3` semiprime coefficient is `S(N)-log p` | **proved from exact Route006 state** |
| Wu/Runbo RHS weight is zero for main-scale `0<u<1/11.49` semiprimes | **proved directly from Wu Lemma 2.2 ranges** |
| the Wu combinatorial inequality penalizes adding such blind semiprimes | **false; it becomes easier because only `D_{1,2}` increases** |
| Wu's final certificate is an exact signed arithmetic identity | **false; source drops `S4` by non-negativity** |
| MZA switching preserves Mobius parity | **false; source uses `W^+` and `|mu|`** |
| Runbo's later switching restores the lost Route006 sign | **false / no such source row found** |
| ordinary lower beta sieve at `z=N^(1/3)` and `theta=19101/32000` has positive main term | **false; `s=1.79071875<2`, so `f(s)=0`** |
| lower-row-only Farkas combination can dominate the blind negative coordinate | **no; coefficientwise impossible** |
| a positive upper sieve can legally bound the blind shell | **yes, but only at `O_u(S(N)N/log N)` scale** |
| that upper-sieve cost fits the sharp uniform Route010 reserve | **no on primorial extremizers; loses `~loglog N`** |
| smooth-core `a=P2<=alpha, r=P1` can have pure centered coefficient `-S(N)` | **proved exact** |
| the small-small-large `Omega=3` parity child is also Wu-null | **proved from source ranges** |
| enlarging the finite Buchstab state space alone creates a new signed theorem | **no** |
| current cited Maynard/ABL/Runbo distribution rows supply the missing reflected signed coordinate | **no legal literal interface found** |
| a legal current published signed LP with positive Route010 margin | **not found; source-cone obstruction above** |
| impossibility of every conceivable future signed LP | **not claimed** |
| Goldbach conjecture | **open** |

---

## Bottom line

The `eta=1/3` endpoint successfully removes negative **rough** composites, but it does not make the remaining signed functional compatible with the record Chen machinery.

The first obstruction is already an `Omega=2` semiprime:

\[
\boxed{
0<u<1/11.49,
\quad
m=pq\asymp N,
\quad
C_{Route006}=\mathfrak S(N)-u\log N<0,
\quad
w_{Wu/Runbo}=0.
}
\]

That is a literal null coordinate of the published Chen RHS. The second obstruction is a small-small-large `Omega=3` child with coefficient `-mathfrak S(N)` and the same Wu-null incidence.

A finite LP built from current one-sided rows therefore has no legal negative coefficient available on these leaves. Paying them independently with positive upper sieves costs `mathfrak S(N)N/log N`, which exceeds the sharp `e^gamma N/log N` reserve by `~loglog N` on the exact worst targets. The source-level parity losses in Wu, MZA, and Runbo prevent recovering the missing coupling after the fact.

**G140 therefore rejects the present signed Buchstab/Chen LP architecture as a closure of Route006.** The next meaningful step is not another constant optimization of the same nonnegative certificate; it is a genuinely signed theorem for the blind/reflected quotient cells, or a new cross-cell identity whose analytic estimate is obtained before sign is discarded.

No Lean/lake command was run. No push was performed. All G140-created project files are under `outputs/G140`.
