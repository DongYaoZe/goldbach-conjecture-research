# G612 TRACE — direct H4 punctured-intermediate-tau Type-II attack

Date: 2026-08-31
Durable child: `goldbach-g612-260831`
Logical session: `s_4ab0dc42425418bace968214`
Write boundary: only `outputs/G612/`.

No Lean/lake. No push. Fixed adversarial even Goldbach target throughout. No target averaging is used positively.

## T00 — task, independence, sources

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G612.md` before substantive mathematical work. G612 has no blind-sibling fence, but the task instructs treating Route272 only as a candidate and independently rederiving any reduction actually used.

Project context read:

- candidate `synthesis/PARENT_ROUTE_272_candidate_H4_punctured_tau_reduction.md`;
- hostile-certified Routes250, 251, 261;
- maintained outer H4 map Route219;
- G595 RESULT/TRACE as the one-child ancestry of Route272;
- selected q=1 centering/restoration passages in G581/G586/G587;
- neighboring G610--G617 task packets only for scope separation.

Primary theorem sources read directly and preserved under `outputs/G612/sources/`:

1. M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, especially Proposition 3 (the Siebert--Wolke maximal Möbius Bombieri--Vinogradov theorem). Project PDF SHA-256
   `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.
2. Terence Tao and Joni Teräväinen, arXiv:2107.02158 source `orthogonality.tex`, especially the explicit Vaughan decomposition / Type-I / Type-II interface. Preserved TeX SHA-256
   `053E2EB33641DB6B8A6C115AF44413BC5A42ACF999F90C048E1A631562CB38EB`.

No external analytic theorem beyond the source-checked Möbius BV theorem is used positively below. The new target-gcd reductions are elementary exact identities/counts.

The durable child was successfully bound to this logical session.

---

## T01 — independently rederived punctured-frequency reduction

For the primitive q=1 projector

\[
\mathcal P_1^{(\tau)}(m)
=\sum_{kE=m}\mu(E)(\log k)(k/E)^{i\tau},
\]
write one legal ratio cell in coordinates

\[
m=kE,\qquad z=\log(k/E),
\]
and let `F_m(z)` be its smooth localizer. With

\[
\widehat F_m(\tau)=\frac1{2\pi}\int F_m(z)e^{-i\tau z}\,dz,
\]
Fourier inversion gives exactly

\[
\boxed{
\mathcal P_{1,\mathrm{cell}}(m)
=\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)\,d\tau.
}
\tag{T01.1}
\]

There is no `1/tau` singularity. If fixed-order z-seminorms are at most fixed powers of `L=log N`, then

\[
|\widehat F_m(\tau)|\ll L^{C_0},
\qquad
|\widehat F_m(\tau)|\ll_R L^{C_R}(1+|\tau|)^{-R}.
\tag{T01.2}
\]
Also

\[
|\mathcal P_1^{(\tau)}(m)|
\le \tau(m)\log m.
\tag{T01.3}
\]

For one primitive affine row `m=c-an>0`, `(a,c)=1`, the elementary divisor hyperbola gives

\[
\sum_{n\asymp Y}\tau(c-an)
\ll Y\log(2c)+\sqrt c.
\tag{T01.4}
\]
Indeed a divisor `d` sharing a prime with a gives no solution, while otherwise the congruence has one residue class mod d.

Consequently the frequency slice `|tau|<=delta` costs

\[
\ll \delta L^{C_0}
\bigl(YL^2+\sqrt c L\bigr)
\tag{T01.5}
\]
per row. On the maintained heavy H4 bulk, `c\asymp aY` with `a=N^{o(1)}` and Y macroscopic, so the square-root term is fixed-power smaller. The deterministic outer u one-count restores only its natural X family. Taking `delta=L^{-J}` with J sufficiently large gives arbitrary-log physical saving.

Likewise (T01.2) with fixed large R,D makes `|tau|>L^D` arbitrary-log negligible after the same divisor first moment.

Thus Route272's basic puncturing mechanism is independently reproduced:

\[
\boxed{L^{-J}\le |\tau|\le L^D}
\tag{T01.6}
\]
is the only frequency band needing a new theorem after choosing fixed J,D for the requested log budget.

Classification: **proved component reduction**, independent elementary Fourier/divisor argument. This does not by itself certify every bookkeeping assertion in Route272 and does not close H4.

---

## T02 — exact q=1 factorization and centered object

For `Re(s)>1`, direct separation gives

\[
\sum_{m\ge1}\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
\tag{T02.1}
\]
Define

\[
\Lambda_\tau(n)=\Lambda(n)n^{i\tau}
\]
and `h_tau` by

\[
\sum_n h_\tau(n)n^{-s}
=\frac{\zeta(s-i\tau)}{\zeta(s+i\tau)}.
\]
Then coefficientwise

\[
\boxed{\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,}
\tag{T02.2}
\]
with

\[
\boxed{
h_\tau(n)=n^{i\tau}\sum_{d|n}\mu(d)d^{-2i\tau}
=n^{i\tau}\prod_{p|n}(1-p^{-2i\tau}).
}
\tag{T02.3}
\]
Therefore

\[
|h_\tau(n)|\le\tau(n),
\tag{T02.4}
\]
and for `n>1`, using `|1-e^{-2i tau log p}|<=2|tau|log p`,

\[
|h_\tau(n)|\ll |\tau|\log n\,\tau(n).
\tag{T02.5}
\]

Crucially `h_tau(1)=1`, so the convolution contains the exact face

\[
\boxed{\Lambda_\tau(m)=\Lambda(m)m^{i\tau}}
\tag{T02.6}
\]
with coefficient one for every real tau.

After the already-hostile-certified ordinary center is globally transported to q=1 (Route261), the centered primitive coefficient is

\[
\mathcal R_1^{(\tau)}(m)
=\mathcal P_1^{(\tau)}(m)-\mathfrak p_\tau(m).
\tag{T02.7}
\]
The principal density is a smooth one-dimensional term; the balanced Type-II problem lies in the projector part. No exceptional-character main is deleted in G612; the exceptional channel belongs to G610/G611/G613.

Classification: (T02.1)--(T02.6) **proved exact**; use of the globally transported center is an inherited hostile-certified structural input from Route261.

`CHECKER.py` independently verifies (T02.2) in 720 finite `(m,tau)` cases, maximum error below `1e-14`.

---

## T03 — first no-go: the pointwise tau phase is a smooth gauge

Take the live dyadic Type-II block

\[
T_\tau[W]
=\sum_{\substack{k\asymp K,E\asymp E_0,n\asymp Y\\kE+an=c}}
\mu(E)\mu(n)(\log k)(k/E)^{i\tau}W(k,E,n).
\tag{T03.1}
\]

Define

\[
W_\tau(k,E,n):=(k/E)^{i\tau}W(k,E,n).
\]
Then tautologically

\[
\boxed{T_\tau[W]=T_0[W_\tau].}
\tag{T03.2}
\]

On dyadic k,E boxes, every normalized derivative of `(k/E)^{i tau}` of fixed order j is `O_j((1+|tau|)^j)`. Hence for

\[
|\tau|\le L^D
\]
multiplication by this phase maps the class of legal smooth localizers into itself with only a fixed-polylog seminorm enlargement. The inverse map is multiplication by `(k/E)^{-i tau}`.

Therefore:

> **Pointwise tau-gauge lemma.** Any arbitrary-log estimate stated uniformly for **all** legal smooth weights on the punctured tau Type-II class is, up to a fixed change in the localizer log budget, equivalent to the corresponding tau=0 estimate.

The same applies to the prime face `(c-an)^{i tau}` because on the physical support `c-an\asymp c` and `aY/c\asymp1`, its normalized n-derivatives cost only `(1+|tau|)^j`.

Thus nonzero tau does **not** provide free pointwise cancellation. Any genuine use of puncturing must exploit the *specific coupled Fourier kernel* `widehat F_m(tau)` or an integrated tau statement, not a coefficient-uniform pointwise theorem.

Classification: **proved algebraic/smooth no-go**. Finite gauge checks pass in `CHECKER.py`.

---

## T04 — low punctured tau: the nontrivial h_tau tail is small, but the prime face survives

Directly from the divisor definition,

\[
\mathcal P_1^{(\tau)}(m)-\Lambda(m)
=\sum_{kE=m}\mu(E)(\log k)
\left((k/E)^{i\tau}-1\right).
\]
Using `|e^{i tau z}-1|<=|tau z|`,

\[
\boxed{
|\mathcal P_1^{(\tau)}(m)-\Lambda(m)|
\ll |\tau|(\log m)^2\tau(m).
}
\tag{T04.1}
\]

A sharper decomposition-specific form comes from (T02.2):

\[
\mathcal P_1^{(\tau)}(m)-\Lambda_\tau(m)
=\sum_{ab=m,\ b>1}\Lambda(a)a^{i\tau}h_\tau(b),
\]
so

\[
\boxed{
|\mathcal P_1^{(\tau)}(m)-\Lambda_\tau(m)|
\ll |\tau|(\log m)^2\tau_3(m).
}
\tag{T04.2}
\]

For `(a,c)=1`, an elementary three-divisor hyperbola gives

\[
\boxed{
\sum_{n\asymp Y}\tau_3(c-an)
\ll Y(\log c)^2+c^{2/3}(\log c)^{O(1)}.
}
\tag{T04.3}
\]
One proof: every ordered factor triple has a coordinate `d<=c^{1/3}`; after fixing d, parameterize the selected n-class modulo d and apply the ordinary divisor hyperbola to `(c-an)/d`. Summing `sqrt(c/d)` over `d<=c^{1/3}` gives `O(c^{2/3})`.

Thus on a low punctured subband `|tau|<=L^{-M}`,

\[
\sum_{n\asymp Y}
|\mathcal P_1^{(\tau)}(c-an)-\Lambda_\tau(c-an)|
\ll
L^{-M}\bigl(YL^4+c^{2/3}L^{O(1)}\bigr).
\tag{T04.4}
\]
Since `c\asymp aY`, `a=N^{o(1)}`, and Y is macroscopic, the `c^{2/3}` term is power-smaller than Y. Choosing fixed M with enough spare logs makes the **nontrivial h_tau tail** arbitrary-log negligible. If J>M, this removes that component on the genuinely nonempty punctured subband

\[
L^{-J}\le|\tau|\le L^{-M}.
\tag{T04.5}
\]

But the remaining face is exactly the twisted reflected prime-Möbius coefficient `Lambda(c-an)(c-an)^{i tau}`, together with the ordinary center. By T03 its pointwise twist is a smooth gauge. Hence (T04.5) is a component simplification, **not a frequency deletion** and not a solution of Type II.

Classification: **proved component simplification + hardness transfer**.

---

## T05 — source-legal Type-I theorem retained exactly

Murty--Vatwani Proposition 3, directly read from the primary PDF, states that for every fixed A there exists B such that

\[
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{r\bmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv r\ (q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\tag{T05.1}
\]

The maximum is over all residue classes and all endpoints. On a primitive H4 row, `E|c-an` forces `(E,a)=1`, so n is in one residue class mod E. The Mellin phase and legal localizers have only fixed-polylog variation for `|tau|<=L^D`. Abel summation therefore gives the maintained arbitrary-log deletion whenever

\[
\boxed{E\le Y^{1/2}L^{-B(A,D)}.}
\tag{T05.2}
\]

No second Möbius sign is reused after the positive theorem norm. This is the source-checked starting Type-I deletion; G612 now uses it a second time after an exact target-gcd descent below.

Classification: **literature-dependent proved component theorem**, primary-source verified.

---

## T06 — new exact two-stage fixed-target gcd descent inside Type II

This is the main new G612 structural reduction.

Start on nonzero Möbius support with

\[
\boxed{kE+an=c,\qquad (a,c)=1.}
\tag{T06.1}
\]

### Stage 1: target gcd carried by E

Set

\[
d=(E,c).
\tag{T06.2}
\]
Since `d|E,c`, equation (T06.1) gives `d|an`; because `(a,c)=1`, also `(a,d)=1`, hence

\[
\boxed{d|n.}
\tag{T06.3}
\]

Both E and n are squarefree on nonzero Möbius support, so d is squarefree. Write

\[
E=dE_1,\qquad n=dn_1,\qquad c=dc_1.
\tag{T06.4}
\]
Exactness of d as a gcd and squarefreeness give

\[
(d,E_1n_1)=1,
\qquad
(E_1,c_1)=1,
\tag{T06.5}
\]
and

\[
\boxed{kE_1+an_1=c_1.}
\tag{T06.6}
\]
The two d-Möbius signs cancel:

\[
\boxed{\mu(E)\mu(n)=\mu(E_1)\mu(n_1).}
\tag{T06.7}
\]
The Mellin phase becomes

\[
(k/E)^{i\tau}=d^{-i\tau}(k/E_1)^{i\tau}.
\tag{T06.8}
\]

### Stage 2: residual target gcd carried by k

Now set

\[
e=(k,c_1).
\tag{T06.9}
\]
A populated fiber automatically has `(a,k)=1`; hence `(a,e)=1`. Equation (T06.6) gives `e|n_1`. Because `n_1` is squarefree, e is squarefree. Moreover

\[
\boxed{(d,e)=1.}
\tag{T06.10}
\]
Indeed if `p|d,e`, then `p|c_1,k`, and (T06.6) forces `p|n_1`, contradicting `(d,n_1)=1`.

Write

\[
k=e k_2,\qquad n_1=e n_2,\qquad c_1=e c_2.
\tag{T06.11}
\]
Then

\[
\boxed{k_2E_1+an_2=c_2,}
\tag{T06.12}
\]
and the final primitive-target conditions are

\[
\boxed{
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
}
\tag{T06.13}
\]
with

\[
(de,E_1n_2)=1.
\tag{T06.14}
\]

The exact sign/phase transformation is

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\tag{T06.15}
\]

Thus d disappears entirely from the Möbius sign, while e remains as a **single physical Möbius sign**; `(e/d)^{i tau}` is a unit-modulus target-divisor phase. No sign has been discarded or reused.

The partition is one-count: d and e are deterministic gcds of each original tuple.

`CHECKER.py` verifies all identities and gcd assertions in (T06.2)--(T06.15) on 18,739 populated finite tuples, including complex phase checks.

Classification: **new proved exact structural lemma**.

---

## T07 — new unconditional deletion: large target-gcd product packets

Suppose the original block is balanced at the live H4 scale:

\[
K E_0\asymp aY\asymp c.
\tag{T07.1}
\]

Fix a target-gcd state `(d,e)` from T06. Its descended lengths are

\[
\boxed{
K'=K/e,\qquad E'=E_0/d,\qquad Y'=Y/(de),\qquad c'=c/(de),
}
\tag{T07.2}
\]
and balance is preserved:

\[
K'E'\asymp aY'\asymp c'.
\tag{T07.3}
\]

For a fixed descended k2, all solutions are

\[
E_1=E_{1,*}+at,
\qquad
n_2=n_{2,*}-k_2t,
\tag{T07.4}
\]
with interval length

\[
\boxed{
T_{d,e}\asymp
\min(E_0/(ad),\,Y/(dK)).
}
\tag{T07.5}
\]
Notice that stage 1 shortens the fiber by d; stage 2 shortens the k-family and n-scale by the same e and therefore does not introduce an additional t-length factor.

There are `O(K/e)` k2-values. Hence even absolutely, with the inherited logarithmic/smooth weights,

\[
\boxed{
|T_{\tau;d,e}|
\ll \frac{Y}{de}L^{O(1)}.
}
\tag{T07.6}
\]

The possible `(d,e)` states are drawn from the prime factors of the fixed target c and are one-count. Crude cardinality is at most `tau(c)^2=N^{o(1)}`. Therefore for every fixed `eta>0`,

\[
\sum_{de\ge Y^\eta}|T_{\tau;d,e}|
\ll
Y^{1-\eta}N^{o(1)}.
\tag{T07.7}
\]

Because Y is macroscopic in the maintained heavy-H4 bulk, this is a fixed N-power saving. Paying the physical outer u-family absolutely at its one-count size X preserves the power saving:

\[
\boxed{
\text{all packets with }de\ge Y^\eta
\text{ are unconditionally fixed-power negligible.}
}
\tag{T07.8}
\]

This deletion is uniform in the entire material range `|tau|<=L^D`, uses no analytic theorem, and does not spend either surviving Möbius sign through a positive norm.

Classification: **new proved unconditional component deletion**. It does not mean every row contains such a packet; it deletes that parameter subfamily whenever it occurs.

---

## T08 — new Type-I re-entry after target-gcd descent

The descent can do more than sparse counting. Apply the primary Möbius-BV theorem T05 to the **descended** modulus E1 and Möbius variable n2 in (T06.12).

For fixed `(d,e)`, the relevant modulus and Möbius lengths are

\[
E_1\asymp E_0/d,
\qquad
n_2\asymp Y/(de).
\]
All target/coprimality conditions are source-legal, and for fixed E1 the remaining n2-weight contains

\[
\log(e k_2)(k_2/E_1)^{i\tau},
\qquad
k_2=(c_2-an_2)/E_1,
\]
which has fixed-polylog variation for `|tau|<=L^D` on a legal tensor cell. The packet-level coefficient

\[
\mu(e)(e/d)^{i\tau}\mu(E_1)E_1^{-i\tau}
\]
has modulus at most one.

Thus, for fixed `(d,e)`, the primary theorem gives an error of natural size `Y/(de)` times an arbitrarily large negative power of `L`, whenever

\[
\boxed{
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}L^{-B}.
}
\tag{T08.1}
\]
Equivalently,

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}\,L^{2B}.
}
\tag{T08.2}
\]

Define the original root-excess parameter

\[
\Theta:=E_0^2/Y.
\tag{T08.3}
\]
Then a target gcd concentrated sufficiently more strongly in E than in k pushes the descendant **back below its own square-root BV boundary**.

Restoring all such target-divisor states does not cost `tau(c)^2` against the logarithmic estimate. Since `d|c` and `e|c/d`,
\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le \left(\sum_{r|c}r^{-1}\right)^2
\le (1+\log c)^2.
\tag{T08.3a}
\]
Hence the fixed-state `Y/(de)L^{-A'}` errors sum to `YL^{-A}` after reserving finitely many logarithms in `A'`. This makes the descended-BV deletion a genuine restored component theorem rather than a rowwise statement only.

This is especially meaningful in the original root-plus/minus-log collar, where `Theta` is only polylogarithmic: packets with only polylogarithmic target-gcd imbalance can re-enter Type I, even though `de` is far below every fixed power and T07 does not apply.

Combining T07 and T08, for any fixed eta the genuinely hard descended Type-II packets may be restricted to

\[
\boxed{
 de<Y^\eta,
\qquad
 d/e<\Theta L^{2B},
}
\tag{T08.4}
\]
with the primitive target conditions (T06.13). Since eta may be chosen arbitrarily small at the cost of changing the fixed power margin, the conceptual hard anatomy has `de=Y^{o(1)}`.

Classification: **new literature-dependent proved component deletion**, using the directly audited primary Möbius-BV theorem after the exact G612 descent.

---

## T09 — Vaughan/Heath-Brown regrouping does not remove the surviving core

The Tao--Teräväinen primary source records the explicit Vaughan decomposition

\[
\Lambda(n)=
\Lambda(n)1_{n\le N^{1/3}}
-\sum_{d\le N^{2/3}}a_d1_{d|n}
+\sum_{d\le N^{1/3}}\mu(d)1_{d|n}\log(n/d)
+\sum_{d,w>N^{1/3}}\Lambda(d)b_w1_{dw=n},
\tag{T09.1}
\]
with divisor-bounded coefficients, and an analogous Möbius decomposition.

For G612 this is used only as an exact decomposition interface:

- every exposed modulus which lands under the *current descendant* root-minus-log threshold is already deleted by T05/T08;
- multiplying by Mellin powers changes only legal smooth coefficients;
- the exact h=1 face T02.6 survives any opening of `Lambda_tau*h_tau`;
- after the Type-I pieces are removed, a genuine two-Möbius Type-II packet with fixed target remains.

No Tao--Teräväinen nilsequence/Gowers theorem is imported as an H4 cancellation theorem. An early positive Cauchy would erase the same Möbius signs the desired Type-II theorem must exploit.

Classification: **source-verified structural no-go / no positive Type-II theorem claimed**.

---

## T10 — ordinary dispersion/positive second moments remain critical

For the original E-oriented block, define

\[
S_E=\sum_{n\asymp Y\atop E|c-an}\mu(n)F_E(n).
\]
Cauchy gives

\[
|T|^2\le E_0\sum_{E\asymp E_0}|S_E|^2.
\tag{T10.1}
\]
Even the elementary congruence-pair count has the scale

\[
\sum_E|S_E|^2
\ll L^{O(1)}
\left(\frac{Y^2}{E_0}+Y+E_0\right).
\tag{T10.2}
\]
Near `E_0\asymp sqrt Y`, (T10.1) returns `Y^2L^{O(1)}` before taking the square root, i.e. a critical `YL^{O(1)}` bound. After this positive norm no later cancellation from `mu(E)` may be credited.

In the fixed-k affine coordinate

\[
A_k=\sum_{t\in I_k}
\mu(E_*+at)\mu(n_*-kt)V_{k,\tau}(t),
\qquad |I_k|\asymp Y/K,
\tag{T10.3}
\]
the trivial second moment is

\[
\sum_{k\asymp K}|A_k|^2
\ll K(Y/K)^2L^{O(1)}
=Y^2K^{-1}L^{O(1)},
\tag{T10.4}
\]
and Cauchy over k again gives only critical Y-scale.

For a descended `(d,e)` packet, replace

\[
K\mapsto K/e,\qquad
Y/K\mapsto Y/(dK).
\]
A sufficient nontrivial theorem is therefore a signed fixed-target mean square saving over the critical level, not an ordinary divisor-incidence second moment.

Classification: **proved scale/no-go calculation**, not a lower bound on the actual signed sum.

---

## T11 — sharpened survivor and exact theorem target

After the independently rederived puncturing, inherited/reaudited Type-I deletion, and the new G612 target-gcd reductions, the live primitive Type-II state can be stated as follows.

For fixed adversarial reduced target c2, fixed coprime slope a, target-gcd state `(d,e)` satisfying

\[
(d,e)=1,\quad d,e\text{ squarefree},\quad
de<Y^\eta,\quad d/e<\Theta L^{2B},
\tag{T11.1}
\]
use

\[
K'=K/e,\qquad E'=E_0/d,\qquad Y'=Y/(de),
\]
with

\[
K'E'\asymp aY'\asymp c_2,
\]
and exact support

\[
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\qquad(de,E_1n_2)=1.
\tag{T11.2}
\]
The signed pointwise packet is

\[
\boxed{
T_{\tau;d,e}
=
\mu(e)(e/d)^{i\tau}
\sum_{\substack{k_2\asymp K',E_1\asymp E',n_2\asymp Y'\\
k_2E_1+an_2=c_2}}
\mu(E_1)\mu(n_2)
\log(e k_2)
(k_2/E_1)^{i\tau}
W_{d,e,\tau}.
}
\tag{T11.3}
\]

A pointwise theorem uniform over arbitrary legal weights and tau cannot exploit puncturing, by T03. The **weakest natural punctured-tau target** should instead retain the actual ratio-Fourier kernel and the physical outer u family:

\[
\boxed{
\sum_{u\asymp X}\mu(u)\mu(g_u)
\int_{L^{-J}\le|\tau|\le L^D}
g_u^{-i\tau}\widehat F_{u,\bullet}(\tau)
\sum_{(d,e)\in\mathcal H_u}
T_{\tau;d,e}
\,d\tau
\ll_A XY L^{-A},
}
\tag{T11.4}
\]
where `H_u` consists only of the hard states (T11.1)--(T11.2), and every one-count/localizer selector is retained.

Equation (T11.4) is deliberately integrated: only at this level is the tau phase not a removable smooth gauge.

A stronger but cleaner rowwise alternative is the affine signed mean-square target. With

\[
A_{k_2}^{d,e}
=
\sum_{t\in I_{d,e}}
\mu(E_{1,*}+at)
\mu(n_{2,*}-k_2t)V(t),
\qquad
|I_{d,e}|\asymp Y/(dK),
\]
a sufficient arbitrary-log estimate is

\[
\boxed{
\sum_{k_2\asymp K/e}|A_{k_2}^{d,e}|^2
\ll_A
\frac{Y^2}{d^2 eK}L^{-2A-C},
}
\tag{T11.5}
\]
with enough spare C for outer Cauchy/localizers. The right-hand scale is the trivial second moment `(#k2)*(fiber length)^2` times the requested saving; a random/diagonal-scale bound would be much stronger.

The h=1 prime face shows that any successful theorem must in particular control the corresponding fixed-target reflected prime-Möbius packet, unless it uses cancellation jointly across h-faces before separating them.

Classification: (T11.3) **proved exact survivor**; (T11.4)--(T11.5) **open theorem targets**.

---

## T12 — finite diagnostics

`outputs/G612/CHECKER.py` is stdlib-only. It reports:

```text
PASS P1 convolution checks=720 maxerr=9.607e-15
PASS small-tau inequalities=716
PASS two-stage target-gcd descent tuples=18739
PASS gauge tuple contributions=152
```

The checker is diagnostic only; the general statements are proved algebraically/analytically above.

---

## T13 — mathematical verdict before finalization

G612 does **not** close the punctured H4 Type-II core. It does obtain two real unconditional advances and one important no-go:

1. **new target-gcd product deletion:** every fixed-power-large `de=(E,c)*(k,c/(E,c))` packet is fixed-power negligible by exact one-count sparsity;
2. **new descended BV re-entry:** packets with `d/e` large relative to the original root excess `Theta=E_0^2/Y` return below their *descended* Möbius-BV square root and are arbitrary-log negligible;
3. **tau-gauge no-go:** a coefficient-uniform pointwise theorem on punctured tau is not easier than tau=0; only the actual integrated Fourier kernel can make puncturing analytically useful.

The hard survivor is therefore more primitive than G595/Route272 stated: both product variables are coprime to a reduced fixed target, all polynomial target-gcd mass is gone, root-reentering gcd imbalance is gone, and the theorem should retain the actual tau integration rather than demand an all-weight pointwise tau estimate.

Goldbach remains OPEN.





## T14 ? final hostile text audit and freeze

A continuation-stage byte audit found two purely typographic control-character escapes in the pre-freeze `RESULT.md`: one intended `\frac` and one intended `\bigl`. They were repaired before hashing, together with five trailing-space markdown line endings. The mathematical formulas and verdict were unchanged. The redundant PDF text-extraction helper was removed; the original Murty--Vatwani primary PDF and the original Tao--Ter?v?inen source TeX remain preserved under `outputs/G612/sources/`.

A second mathematical ledger repair was made before freeze: the descended M?bius-BV estimate for fixed `(d,e)` has natural error scale `Y/(de)`, and restoration over all target-divisor states is controlled by the elementary reciprocal-divisor bound

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le \left(\sum_{r|c}\frac1r\right)^2
\le (1+\log c)^2.
\]

Thus arbitrary-log deletion survives full `(d,e)` restoration without charging an `N^{o(1)}` multiplicity against a logarithmic theorem. The physical outer primitive-collapse phase `g_u^{-i\tau}` was also restored explicitly in the integrated successor target.

Final pre-freeze checks:

- `CHECKER.py`: PASS (`720` projector-convolution cases, `716` small-tau inequalities, `18,739` target-gcd descent tuples, `152` gauge contributions);
- authored `RESULT.md`, `TRACE.md`, and `CHECKER.py`: strict UTF-8, zero forbidden control/replacement characters, zero trailing whitespace;
- display-math delimiters balanced in RESULT/TRACE;
- task-local native secret scan: zero findings;
- `git diff --check -- outputs/G612`: clean;
- scoped Git status: only `?? outputs/G612/` for this child;
- no Lean/lake and no push.

The copied Tao--Ter?v?inen primary TeX retains 13 source-original trailing-space lines; it is a provenance copy, not an authored artifact, and was deliberately not normalized.

`RESULT.md` was then frozen read-only. Frozen SHA-256:

`6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe`

`RESULT.sha256` contains the same digest. RESULT is not modified after this checkpoint.

## T15 ? durable completion

`child-spawn-status goldbach-g612-260831 --json` returned `[]`.

LWS durable completion succeeded with completion reference

`file:outputs/G612/RESULT.md#sha256=6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe`.

Registry response:

- child task: `goldbach-g612-260831`;
- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`.

Goldbach remains OPEN.
