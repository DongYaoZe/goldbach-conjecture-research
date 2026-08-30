# G437 TRACE — blind hostile duplicate of the Route119 Irving fixed-cofactor closure

Date: 2026-08-30
Durable child: `goldbach-g437-260830`
Logical session: `s_2675a3087c5ba40bc6c6b050`

## 0. Blindness fence and scope

The derivation through Section 12 below was completed **without reading** `outputs/G427/*` or any Route181 synthesis. This is the pre-unblinding durable record required by `tasks/G437.md`.

Allowed inputs read before this checkpoint:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G437.md`;
- hostile-certified `synthesis/PARENT_ROUTE_115_Baker_Route106_boundary_sector_candidate.md`;
- `outputs/G239/RESULT.md` and `outputs/G239/TRACE.md`;
- `synthesis/PARENT_ROUTE_119_Baker_exterior_exact_gap.md`;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, primary PDF;
- adjacent task packets G436/G438/G439 only, for independence/interface boundaries, not their results.

No Lean/lake. No push. All project writes are under `outputs/G437`.

Irving primary PDF independently inspected from

`outputs/G419/sources/irving_1301.6372.pdf`

with SHA-256

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

The PDF has 14 physical pages. The theorem/lemma statements below were extracted directly from that PDF, not imported merely from prior project summaries.

## 1. Route115 / Route119 input geometry

On a fixed smooth ordinary largest-first central block, Route115 works with

\[
R=\exp((\log\log(3N))^3)=N^{o(1)},
\qquad C_i=N^{t_i+o(1)},
\qquad \frac{17}{33}<t_i<\frac9{17}.
\]

Write

\[
T=\max(t_1,t_2),\qquad S=\min(t_1,t_2).
\]

Route115/G239 already hostile-certified deletion of

\[
T+\frac{11}{12}S<1,
\]

including the separately recombined zero mode. Thus Route119's ordinary-central survivor is

\[
\boxed{
\frac{17}{33}<S\le T<\frac9{17},
\qquad T+\frac{11}{12}S\ge1.
}
\tag{437.1}
\]

For distinct giant primes, put

\[
c_1=p_1m_1,\qquad c_2=p_2m_2,
\qquad g=(m_1,m_2),
\]

write

\[
m_1=ga,\qquad m_2=gc,\qquad (a,c)=1,
\qquad n=N/g.
\]

There are no solutions unless `g|N`. After division by `g`,

\[
q_1b+q_2d=n,
\qquad q_1=p_1a,
\quad q_2=p_2c,
\qquad(q_1,q_2)=1.
\tag{437.2}
\]

Poisson in `d` gives phase

\[
e_{q_1}(nh\,\overline{p_2c}).
\]

For retained nonzero material frequencies, giant primes cannot divide `nh`. Put

\[
s=(nh,a),
\qquad q=\frac{q_1}{s}=p_1\frac as,
\qquad A=\frac{nh}{s}.
\]

Then

\[
(A,q)=1,
\qquad(c,q)=1,
\]

and the exact primitive phase is

\[
\boxed{
e_q(A\overline{cp}),
}
\tag{437.3}
\]

where `p=p_2` is prime of length

\[
x=N^{S+o(1)}
\]

and the outer reduced modulus has length

\[
Q=N^{T+o(1)}.
\]

All `g,a,c,s` packets are at most `R^{O(1)}` in total weighted complexity. G239's two-Poisson-orientation repair remains available when literal modulus/prime comparability is needed. For Irving's source ranges below, exponent margins are large enough that subpower changes cannot affect legality.

## 2. Exact Route115 frequency normalization

Let `D` be the physical length of the smooth variable Poisson-summed in the chosen orientation. At the power scale

\[
D=N^{1-S+o(1)},
\qquad
H\asymp\frac{Q}{D}=N^{T+S-1+o(1)}.
\tag{437.4}
\]

The Poisson prefactor is

\[
D/Q=H^{-1}.
\]

Thus restoring all material frequencies costs

\[
H^{-1}\cdot H=1
\tag{437.5}
\]

at the fixed-power scale. Smooth Fourier tails are arbitrary-power small. Every theorem exponent below is therefore the exponent of the modulus/prime reciprocal average itself, plus only `N^{o(1)}` restoration factors.

The fixed target `N` remains fixed throughout. No target average is introduced.

## 3. Irving primary statements used

Define, in Irving's notation,

\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p).
\]

### Theorem 1.1 — direct max-over-numerator prime reciprocal average

Irving Theorem 1.1, physical PDF p.2, states for every `epsilon>0`

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\epsilon
\left(
Q^{5/4}x^{5/8}
+Qx^{9/10}
+Q^{7/6}x^{13/18}
\right)Q^\epsilon
}
\tag{437.6}
\]

for

\[
Q^{2/3}\le x\le Q^{3/2}.
\tag{437.7}
\]

### Bilinear form

In Section 3 Irving lets `alpha_l,beta_m` be arbitrary complex coefficients bounded by 1 and defines

\[
W_{a,q}
=
\sum_{l\sim L,m\sim M\atop(lm,q)=1}
\alpha_l\beta_m e_q(a\overline{lm}).
\tag{437.8}
\]

Divisor-bounded Vaughan coefficients are explicitly admitted later in the proof of the theorems: Irving states that the divisor-function loss is absorbed into `Q^epsilon`.

### Lemma 3.2 — fixed numerator, Type II

Irving Lemma 3.2, physical PDF p.6, states for **every integer `a>0` and all `L,M,Q>=1`**

\[
\boxed{
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}L^{5/4}M^{3/2}
\right)(aQ)^\epsilon.
}
\tag{437.9}
\]

Unlike Lemma 3.1, the statement does not impose `L,M<=Q`. The proof first assumes the coefficients are supported on integers coprime to `a`, then removes that assumption by factoring gcds with `a`; the number of factorisations costs only `a^epsilon`. This is relevant after the transformed modulus acquires the fixed cofactor.

### Lemma 3.4 — Type I

Irving Lemma 3.4, physical PDF p.10, with `beta_m=1`, states

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\epsilon (LM+Q^{3/2}L)Q^\epsilon.
}
\tag{437.10}
\]

There is also a fixed-numerator version, but G437 intentionally uses the max version on the **untransformed original modulus** for Type I.

### Vaughan and prime powers

Irving Section 4, physical PDF pp.10--13, replaces prime support by `Lambda`, notes that prime powers contribute

\[
\ll x^{1/2+\epsilon}
\]

per modulus-scale treatment and are smaller than the theorem bounds, removes `log p` by partial summation, and uses Vaughan with

\[
U=V\le x^{1/3}.
\]

It suffices to estimate Type I with

\[
L\le U
\]

and Type II with

\[
U\le L\le x/U,
\qquad LM\asymp x.
\tag{437.11}
\]

The condition `lm~x` in Type II can be removed by Fourier analysis; Lemma 3.4 can accommodate it in Type I.

## 4. Direct Irving Theorem 1.1 attachment

In (437.3),

\[
e_q(A\overline{cp})=e_q((A\bar c)\bar p).
\]

The residue `A\bar c mod q` may vary with `q`, but Theorem 1.1 takes a maximum over all reduced numerators. Since `(A,q)=(c,q)=1`, the attachment is exact.

The physical moduli are a subset of all integers `q~Q`. As absolute values are already outside the prime sum,

\[
\sum_{q\in\mathcal Q_{\rm phys}}|S_q(A\bar c;x)|
\le
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|.
\]

The source range is uniform throughout the entire ordinary corridor. Indeed

\[
\frac ST
>
\frac{17/33}{9/17}
=rac{289}{297}
>rac23,
\]

and `S<=T`, so `Q^{2/3+delta}<<x<=Q` with a fixed exponent margin. Small cofactor quotients cannot erase it.

After the Route115 frequency normalization, the three direct exponents are

\[
D_1=\frac54T+\frac58S,
\qquad
D_2=T+\frac9{10}S,
\qquad
D_3=\frac76T+\frac{13}{18}S.
\tag{437.12}
\]

Their differences from `D2` are

\[
D_1-D_2=\frac{10T-11S}{40},
\qquad
D_3-D_2=\frac{15T-16S}{90}.
\]

Since

\[
\frac ST>\frac{289}{297}>rac{10}{11},\frac{15}{16},
\]

`D2` is the largest throughout the corridor. Therefore direct Irving deletes

\[
\boxed{T+\frac9{10}S<1.}
\tag{437.13}
\]

This strictly enlarges Route115's Baker polygon. On the diagonal the direct endpoint is

\[
T=S<\frac{10}{19},
\]

compared with Baker's `12/23`.

At the formal top corner `T=S=9/17`,

\[
D_1=\frac{135}{136},
\qquad
D_2=\frac{171}{170}>1,
\qquad
D_3=1.
\tag{437.14}
\]

Thus Theorem 1.1 alone does not close Route119. The remaining task is the fixed-cofactor Type-II transfer.

## 5. Exact fixed-cofactor reciprocity identity

Start from one fixed packet of the primitive phase (437.3). For a Type-II factorisation of the prime/von-Mangoldt variable, write

\[
p\rightsquigarrow lm,
\qquad(lm,cq)=1.
\]

The exact transfer is

\[
\boxed{
 e_q(A\overline{c lm})
 =
 e_{cq}(A\overline{lm})
 \,e_c(-A\bar q\,\overline{lm}).
}
\tag{437.15}
\]

This follows from CRT reciprocity. For a unit `y` modulo `cq`,

\[
e_{cq}(A\bar y)
=
 e_q(A\bar y\,\bar c)
 e_c(A\bar y\,\bar q).
\]

Taking `y=lm` and rearranging yields (437.15).

A finite exact checker tested (437.15) as an identity modulo 1 for **39,264** tuples with

- `1<=c<18`,
- `2<=q<30`, `(c,q)=1`,
- `1<=lm<35`, `(lm,cq)=1`,
- `1<=A<=8`,

and found no failure.

No approximation or target average is used in this transfer.

## 6. Character separation modulo the fixed cofactor

The obstruction in (437.15) is

\[
e_c(-A\bar q\,\overline{lm}),
\]

which still depends on `q` modulo `c`. Split the physical `q` family into its reduced residue classes

\[
q\equiv r\pmod c,
\qquad(r,c)=1.
\]

For a fixed residue `r`, `\bar q mod c=\bar r` is fixed. On the finite unit group

\[
G=(\mathbb Z/c\mathbb Z)^\times,
\]

define

\[
F_r(z)=e_c(-A\bar r\,\bar z).
\]

Multiplicative Fourier inversion gives exactly

\[
\boxed{
F_r(lm)=
\sum_{\chi\bmod c}\widehat F_r(\chi)\chi(l)\chi(m),
}
\tag{437.16}
\]

where the sum is over Dirichlet characters of the finite unit group and

\[
\widehat F_r(\chi)
=\frac1{\varphi(c)}
\sum_{z\in G}F_r(z)\overline{\chi(z)}.
\]

Parseval implies

\[
\sum_\chi|\widehat F_r(\chi)|^2=1,
\qquad
\sum_\chi|\widehat F_r(\chi)|\le\sqrt{\varphi(c)}.
\tag{437.17}
\]

Thus all residue classes and all character coefficients cost at worst

\[
c^{O(1)}=N^{o(1)}.
\]

Twisting Vaughan coefficients by `chi(l)` and `chi(m)` preserves their absolute values. Most importantly, after fixing `(c,r,chi,A)` the Type-II coefficient arrays are **independent of the varying transformed modulus**.

## 7. Transformed modulus family and subset enlargement

For Type II, set

\[
C=cq.
\]

On a fixed cofactor packet,

\[
C\asymp cQ.
\]

The transformed physical family is a thin subset of all integers in this dyadic interval: it has the special form `c` times a reduced giant-prime-times-small-factor modulus and also remembers the condition on `q mod c`.

But after (437.16), for each fixed `(c,r,chi,A)` we have an ordinary Irving bilinear form `W_{A,C}` with coefficients independent of `C`. Therefore

\[
\boxed{
\sum_{C\in\mathcal C_{\rm phys}}|W_{A,C}|
\le
\sum_{C\asymp cQ}|W_{A,C}|.
}
\tag{437.18}
\]

This enlargement costs **no density reciprocal factor**. It is monotonicity after absolute values, not an equidistribution assertion.

The coprimality condition is also exact. The original reciprocal phase requires `(lm,cq)=1`; transformed `W_{A,C}` requires `(lm,C)=1`, which is the same condition. The character decomposition is performed only on units modulo `c`.

The transformed numerator `A` need not be coprime to `c`. This causes no source mismatch: Lemma 3.2 does **not** require `(A,C)=1`; its primary proof explicitly removes coefficient coprimality to the fixed numerator by gcd factorisation at `A^epsilon` cost.

## 8. Fixed-target conductor factor

The numerator in one Poisson/gcd packet is

\[
A=\frac{n|h|}{s}>0
\]

after splitting the two signs of `h`. It is literally fixed across the `q`-family of that packet. It may depend on the adversarial fixed target `N`, but Irving Lemma 3.2 is uniform through its explicit conductor factor.

For the transformed Type-II form, `LM\asymp x` and modulus scale is `cQ`. Hence

\[
\frac{A}{LM\,cQ}
\asymp
\frac{(n|h|/s)}{x\,c\,(q_1/s)}
=
\frac{n|h|}{xcq_1}.
\tag{437.19}
\]

The physical length satisfies

\[
D\asymp\frac{n}{xc},
\qquad
H=\frac{q_1}{D}.
\]

Therefore exactly at the scale level

\[
\boxed{
\frac{A}{LM\,cQ}
\asymp\frac{|h|}{H}.
}
\tag{437.20}
\]

On the full material range `|h|<=H N^{o(1)}`, the conductor factor is `N^{o(1)}`, and on the standard material range without the harmless truncation cushion it is `O(1)`. A finite rational checker also verified the exact algebraic cancellation on sample integer scale tuples.

Thus there is no hidden fixed-target conductor loss.

## 9. Hybrid Vaughan decomposition: Type II transformed, Type I original

This is the key point. Apply Vaughan to the original prime/von-Mangoldt sum. Do **not** transform Type I.

### Type II

For Type II, use (437.15)--(437.18) and Lemma 3.2 at modulus scale

\[
Q'=cQ.
\]

With `LM\asymp x`, Lemma 3.2 gives

\[
N^{o(1)}
\left(
Q'x^{1/2}L^{1/2}
+(Q')^{1/2}x^{3/2}L^{-1/4}
\right).
\tag{437.21}
\]

By interchanging the two Type-II variables we may take `L>=x^{1/2}`. Since

\[
U\le L\le x/U,
\]

(437.21) is bounded by

\[
\boxed{
N^{o(1)}\left(
 cQxU^{-1/2}
+(cQ)^{1/2}x^{11/8}
\right).
}
\tag{437.22}
\]

The `c` factors are all subpower.

### Type I

For Type I, leave the phase at the original modulus:

\[
e_q(A\overline{c lm})=e_q((A\bar c)\overline{lm}).
\]

The effective numerator `A\bar c mod q` may vary, but Lemma 3.4 has a maximum over reduced numerators. Thus for `L<=U`,

\[
\boxed{
N^{o(1)}(x+Q^{3/2}U)
}
\tag{437.23}
\]

suffices. The `x` term is power-smaller in the present corridor.

### Vaughan parameter

Balance the first Type-II term with the Type-I term:

\[
cQxU^{-1/2}\asymp Q^{3/2}U,
\]

which gives

\[
U\asymp c^{2/3}Q^{-1/3}x^{2/3}.
\]

Impose Irving's source condition `U<=x^{1/3}` by taking

\[
\boxed{
U=\min\left(x^{1/3},\ c^{2/3}Q^{-1/3}x^{2/3}\right).
}
\tag{437.24}
\]

At the fixed-power level the second candidate has exponent

\[
u=\frac{2S-T}{3}.
\]

It is positive throughout the corridor, and because `S<=T`,

\[
u\le S/3.
\]

Hence (437.24) is source-admissible. On the diagonal, where the two exponents meet, the possible subpower `c^{2/3}` only causes the `x^{1/3}` cap to be selected and does not worsen any fixed-power exponent.

Combining (437.22)--(437.24), the complete transformed-TypeII / original-TypeI prime reciprocal average is

\[
\boxed{
N^{o(1)}\left(
Q^{1/2}x^{11/8}
+Q^{7/6}x^{2/3}
\right),
}
\tag{437.25}
\]

with all fixed-cofactor powers absorbed into `N^{o(1)}`.

This is exactly the two dominant terms from Irving's fixed-numerator Theorem 1.3 proof, but G437 does **not** apply Theorem 1.3 wholesale. Only the Type-II Lemma 3.2 mechanism is transferred to a truly fixed numerator; Type I stays in the original modulus, where the max-over-numerator Lemma 3.4 is source-legal.

## 10. Hybrid exponent ledger and the claimed 135/136

From (437.25), with `Q=N^T`, `x=N^S`, the two restored exponents are

\[
\boxed{
H_1=\frac12T+\frac{11}{8}S,
\qquad
H_2=\frac76T+\frac23S.
}
\tag{437.26}
\]

Their difference is

\[
H_1-H_2=\frac{17S-16T}{24}.
\]

Since

\[
\frac ST>\frac{289}{297}>rac{16}{17},
\]

`H1` is the larger term throughout the whole ordinary corridor.

It is increasing in both `S,T`, so the formal worst corner is

\[
S=T=\frac9{17}.
\]

There

\[
\boxed{
H_1=\frac{135}{136}=1-\frac1{136},
\qquad
H_2=\frac{33}{34}=1-\frac1{34}.
}
\tag{437.27}
\]

Thus the proposed worst exponent **survives the independent derivation**. It is not an equality at the actual open Route106 support (`T,S<9/17`), but it is the uniform limiting exponent and supplies a fixed margin of `1/136` even at the formal top corner.

An exact rational checker verified:

- `min(S/T)=289/297` over the closed exponent rectangle corner test;
- the source-range/dominance inequalities `289/297>2/3,10/11,15/16,16/17`;
- direct top exponents `135/136,171/170,1`;
- hybrid top exponents `135/136,33/34`;
- direct diagonal endpoint `10/19>12/23`;
- admissibility of the Vaughan balancing exponent on the extremal rational cells.

No exponent >=1 was found in the hybrid ledger.

## 11. Smooth/tensor weights, prime powers, and family restoration

### Smooth/tensor weights

Route115/G239 already hostile-certified the fixed-share Poisson normalization with smooth dyadic weights and partial summation. In the Irving-facing prime sum, normalized one-variable smooth weights are removed by partial summation. Any remaining smooth dependence between fixed small packets and the Type-II variables can be separated by standard Fourier/Mellin decomposition with `N^{o(1)}` total coefficient mass; this is the same kind of separation Irving invokes to remove the Type-II `lm~x` restriction.

After each separated term, the coefficient arrays are fixed independently of the transformed modulus, which is essential for (437.18).

### Character twists

Multiplication by fixed Dirichlet characters modulo `c` preserves coefficient magnitudes. Divisor-bounded Vaughan coefficients stay divisor-bounded, so Irving's explicit `Q^epsilon` allowance remains valid.

### Prime powers

Irving removes prime powers before Vaughan. Summed over `q~Q`, their crude contribution is

\[
\ll Qx^{1/2+\epsilon}.
\]

Its `N` exponent is

\[
T+S/2\le\frac32\cdot\frac9{17}=\frac{27}{34}<1,
\]

before the same subpower packet losses. Hence prime powers are power-negligible.

### Material frequencies

The `H^{-1}` Poisson factor cancels the number of material `h` values at power scale as in (437.5). The character/residue decomposition is performed separately for each fixed `h` packet. The conductor remains uniformly bounded by (437.20). No polynomial frequency family is missing.

### Small gcd/cofactor packets

The variables `g,a,c,s`, nonprimitive gcd choices, residue classes modulo `c`, character expansions, orientation partitions, dyadic/smooth pieces and repeated numerical moduli together cost at most

\[
R^{O(1)}L^{O(1)}=N^{o(1)}.
\]

The transformed subset may contain repeated numerical `C` across different small packets; G437 never merges packets before invoking Irving. Apply the theorem to each packet and sum the subpower number of estimates.

## 12. Exceptional giant primes and zero mode

### Equal giant prime

As hostile-certified by G239, `p_1=p_2=p` forces `p|N`. There is at most one giant prime divisor of `N`, and the contribution is

\[
\ll N^{16/33+o(1)},
\]

power-negligible.

### Giant prime dividing N off diagonal

If one giant prime divides `N`, the additive equation forces it to divide the opposite short physical variable, impossible in the central support because `t_1+t_2>1`. Thus there are no such solutions for large `N`.

### Giant prime dividing h

The material-frequency exponent is `T+S-1`, strictly below both giant-prime exponents. After the usual tiny truncation cushion, a nonzero material `h` is smaller than either giant prime. Hence no new giant-prime gcd occurs.

### Zero mode

**Irving is not used at `h=0`.** Route115's hostile-certified zero-mode result must be restored separately. The corrected zero-mode analysis includes the surviving mixed `K11` term and yields

\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}),
\]

hence

\[
\boxed{Z_0(N)=o(N/L).}
\tag{437.28}
\]

No local zero-frequency term is discarded before the signed cofactor shell is recombined.

## Pre-unblinding classification

The blind G437 derivation currently classifies the proposed full Route119 mechanism as

\[
\boxed{\textbf{PASS (provisional, pending G427/Route181 hostile comparison).}}
\]

Reason:

1. direct Irving Theorem 1.1 legally enlarges Baker to `T+9S/10<1`;
2. the Type-II-only exact fixed-cofactor transfer (437.15), residue-class split, multiplicative-character separation and subset enlargement make Irving Lemma 3.2 source-legal at modulus `cq`;
3. leaving Type I untransformed makes Lemma 3.4 source-legal despite the varying effective numerator;
4. the optimized hybrid exponent is uniformly at most `135/136+o(1)` on the closed formal corridor, with all restored families subpower;
5. zero mode and giant-prime exceptions are already independently hostile-certified by Route115/G239.

If no hidden dependence or source-range flaw appears after unblinding, this deletes the entire ordinary-central Route119 residual at `o(N/log N)` scale. It does **not** prove Goldbach; it closes only this ordinary-central parent interface.

## 13. PROVISIONAL freeze and post-unblinding hostile comparison

The blind `PROVISIONAL.md` was frozen read-only **before** any G427/Route181 read.

Frozen blind SHA-256:

`3b7f0558a1f7ddf41d6f7ec89180c29c71a771be9610d07896039257abaa1e2e`.

Only after that freeze did G437 read:

- `synthesis/PARENT_ROUTE_181_Irving_fixed_cofactor_Route119_closure_candidate.md`;
- `outputs/G427/RESULT.md`;
- `outputs/G427/TRACE.md`;
- `outputs/G427/checker.txt`.

The comparison found independent agreement on all theorem-facing points:

1. direct Irving Theorem 1.1 deletes `T+9S/10<1`;
2. exact CRT sign in `e_q(A overline(c lm)) = e_(cq)(A overline(lm)) e_c(-A qbar overline(lm))`;
3. q-mod-c split and multiplicative-character separation;
4. fixed coefficient arrays after the split;
5. monotone enlargement from the physical transformed subset to all `C~cQ`;
6. Type-II use of Lemma 3.2 only;
7. untransformed Type-I use of Lemma 3.4 only;
8. Vaughan optimization and the two exponents `T/2+11S/8`, `7T/6+2S/3`;
9. limiting values `135/136`, `33/34`;
10. separate Route115 zero mode.

G437's blind ledger made two details slightly more explicit than the G427 summary:

- the exact cofactor-aware balancing choice is `U=min(x^(1/3), c^(2/3)Q^(-1/3)x^(2/3))`; the extra `c^(2/3)` is subpower and at the diagonal only triggers the source cap `x^(1/3)`, leaving the same fixed-power exponent;
- the Lemma-3.2 conductor simplifies scale-exactly to `A/(LM cQ) ~ |h|/H`, making uniformity over every material frequency transparent.

Neither is a correction to G427's conclusion. No hidden family-count or source-hypothesis failure was found.

## 14. Final hostile classification

`PASS`.

The full ordinary-central Route119 residual is deleted at `o(N/log N)` using the hostile-certified Route115 zero mode plus the independently duplicated Irving fixed-cofactor nonzero estimate. The worst limiting nonzero exponent is `135/136`.

Goldbach remains OPEN.

## 15. Freeze / completion audit

Blind `PROVISIONAL.md` is frozen read-only with SHA-256:

`3b7f0558a1f7ddf41d6f7ec89180c29c71a771be9610d07896039257abaa1e2e`.

Final `RESULT.md` is frozen read-only with SHA-256:

`e1f7ccb567ee56849902212285566860f5b67c52ff28dce29493dcad3f310d00`.

No edit to either frozen file is permitted after these hashes.
