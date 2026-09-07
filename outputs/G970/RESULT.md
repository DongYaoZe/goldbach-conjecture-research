# G970 RESULT — restricted-Goldbach wildcard below the repaired sieve wall

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g970-260901`  
Logical session: `s_3119b6aae7cc74af9a87ccd9`

## Verdict

\[
\boxed{\textbf{NO NEW UNCONDITIONAL }(1+a)\textbf{ POINT BELOW THE CURRENT FRONTIER}}
\]

but G970 proves a new exact obstruction which rules out a large class of apparent weighted/double-sieve improvements, and isolates a very small non-nested successor theorem.

The decisive structural statement is:

\[
\boxed{
\textbf{Among all source-legal nonnegative mixtures of the nested repaired bad-set rows }B_a,
\textbf{ the direct row }B_{a_0}\textbf{ is minimax-optimal for proving }(1+a_0).
}
\tag{970.1}
\]

Consequently, if the direct repaired coefficient at `a_0` is not below the fixed-target lower constant `1.9728`, then **no amount of reweighting, averaging over several thresholds, or fractional use of the same nested upper rows can prove Proposition `(1+a_0)`**.

This obstruction applies to the maintained Route417 family immediately. It also applies, mutatis mutandis, to any future promoted two-Buchstab family which still consists only of nested upper bounds for the same physical bad sets `B_a` with a decreasing coefficient function. Thus merely mixing the current/two-Buchstab threshold rows cannot move below their own direct crossing.

The escape must be a genuinely new non-nested row: for example a thin shape-shell upper theorem, a reverse-sequence double-sieve row, a switched row, or a signed parity covariance before positivity.

G970 isolates the following particularly small exact successor target. Let

\[
B_a(N)
:=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\},
\tag{970.2}
\]

and for `a_0<b` define the once-counted shell

\[
\boxed{
S_{a_0,b}(N):=B_{a_0}(N)-B_b(N)
=\#\{N=p+rq:\ q^{a_0-1}<r\le q^{b-1},\ r\le q\}.
}
\tag{970.3}
\]

Frozen G856 certifies at the safe anchor `b=1.752`

\[
K(1.752)
<1.9641848641430192047376827280564041\ldots,
\tag{970.4}
\]

hence

\[
\boxed{
1.9728-K(1.752)
>0.0086151358569807952623172719435959\ldots.
}
\tag{970.5}
\]

Therefore the following conditional theorem is exact:

> **Thin-shell successor TS970.** If, for one fixed `a_0<1.752`, a source-legal fixed-target theorem proves
> \[
> S_{a_0,1.752}(N)
> \le(0.0086+o(1))\,C(N)\frac{N}{\log^2N},
> \tag{970.6}
> \]
> then Proposition `(1+a_0)` holds for every sufficiently large even fixed `N`.

Indeed

\[
B_{a_0}=B_{1.752}+S_{a_0,1.752}
\]

exactly, so (970.4) and (970.6) give

\[
B_{a_0}
<(1.97278486414302+o(1))
C(N)\frac{N}{\log^2N},
\tag{970.7}
\]

leaving a fixed positive margin against the frozen `1.9728` lower row.

At `a_0=1.751`, the new theorem would concern only

\[
0.751<\frac{\log r}{\log q}\le0.752,
\tag{970.8}
\]

or, in the usual semiprime exponent variable

\[
\rho=\frac{\log r}{\log(rq)},
\]

the narrow interval

\[
\boxed{
\frac{751}{1751}<\rho\le\frac{94}{219},
\qquad
\Delta\rho\approx0.000325971590924.
}
\tag{970.9}
\]

At `a_0=1.7509` its width is still only

\[
\Delta\rho\approx0.000358589229127.
\tag{970.10}
\]

Thus G970 converts “beat the whole repaired sieve below 1.751” into a very localized theorem target. No current frozen theorem supplies (970.6).

\[
\boxed{\textbf{Restricted Goldbach below the frontier remains OPEN; binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate

G970 used only frozen/hash-valid project inputs positively:

- G856: repaired fixed-target bad-semiprime theorem, monotone coefficient `K(a)`, certified root and safe point `a=1.752`;
- G900: reverse-sequence double-sieve obstruction/target, used only for comparison with the successor class;
- G902: exact signed perturbation cone and blind-core theorem;
- G903: cellwise interpretation of the repaired coefficient and hybrid no-improvement result;
- Route417: maintained hostile-certified restricted-Goldbach theorem;
- Route425: maintained Wave36 frontier/status.

At the G970 gate, `outputs/G901/RESULT.md` existed but had no `RESULT.sha256` and was not read-only. Route425 records it only as the candidate second-Buchstab point `(1+1.7510548)`. G970 therefore treats G901 as **provisional/candidate only** and does not use it positively.

G960--G969 had no usable `RESULT.md` artifacts at the gate and are not premises of this result.

No new external theorem is imported directly by G970. The positive analytic content is encapsulated in frozen G856/Route417; G970's new statements are exact algebra/convexity consequences of those project theorems. No target averaging is introduced.

---

## 2. Fixed physical state and nested bad sets

Fix one adversarial sufficiently large even integer `N`. After the already-certified complement-1 and endpoint cleanups, every relevant semiprime complement is written exactly once as

\[
N-p=rq,
\qquad r\le q,
\tag{970.11}
\]

with `p,r,q` prime.

Define the shape

\[
\eta(r,q):=\frac{\log r}{\log q}\in(0,1].
\tag{970.12}
\]

Then

\[
r>q^{a-1}\iff\eta>a-1.
\tag{970.13}
\]

Hence the physical bad sets are exactly nested:

\[
a_1<a_2
\quad\Longrightarrow\quad
B_{a_2}\subset B_{a_1}.
\tag{970.14}
\]

Frozen G856 proves for every legal fixed `a>50/29`

\[
\boxed{
B_a(N)
\le (K(a)+o_a(1))X_N,
\qquad
X_N:=C(N)\frac{N}{\log^2N},
}
\tag{970.15}
\]

and proves that `K(a)>0` is strictly decreasing on the legal interval.

The fixed-target total prime-plus-`P_2` lower row carried by the same frozen chain is

\[
D^*_{1,2}(N)\ge(1.9728-o(1))X_N.
\tag{970.16}
\]

G970 never opens any internal Mobius/Heath--Brown/root-number sign behind these frozen inequalities.

---

## 3. The nested-row minimax theorem

### Theorem G970-A

Fix a legal target `a_0>50/29`. Consider any finite source-legal lower functional obtained only by subtracting nonnegative multiples of the repaired nested upper rows:

\[
\mathcal F(N)
:=D^*_{1,2}(N)-\sum_{j=1}^m t_j B_{a_j}(N),
\qquad t_j\ge0.
\tag{970.17}
\]

Suppose positivity of `F` is intended to certify an `(1+a_0)` representation **coefficientwise**, i.e. every `a_0`-bad semiprime must have coefficient at most zero in `F`. Then necessarily

\[
\boxed{
\sum_j t_jK(a_j)\ge K(a_0).
}
\tag{970.18}
\]

Equality is attained by the direct choice `m=1`, `a_1=a_0`, `t_1=1`.

Therefore the best main coefficient obtainable from the complete nested-row cone is exactly

\[
\boxed{1.9728-K(a_0),}
\tag{970.19}
\]

the same direct comparison already used by Route417.

### Proof

A semiprime of shape `eta` has coefficient

\[
w(\eta)=1-\sum_{j:\eta>a_j-1}t_j.
\tag{970.20}
\]

For `F>0` to force an `(1+a_0)`-good state, all `eta>a_0-1` states must have `w(eta)<=0`; otherwise the positive value of `F` could be supported entirely on bad semiprimes.

Let `eta` decrease to `a_0-1` from above. Then only thresholds satisfying `a_j<=a_0` are active in the limit, so necessarily

\[
\sum_{j:a_j\le a_0}t_j\ge1.
\tag{970.21}
\]

Because `K` is decreasing,

\[
a_j\le a_0\Longrightarrow K(a_j)\ge K(a_0).
\]

Thus

\[
\sum_jt_jK(a_j)
\ge
\sum_{a_j\le a_0}t_jK(a_j)
\ge
K(a_0)\sum_{a_j\le a_0}t_j
\ge K(a_0),
\]

which is (970.18).

No analytic estimate is used in this proof beyond the already-frozen monotonic row costs.

**Classification:** `proved_lemma / exact source-cone minimax theorem`.

---

## 4. Continuous weights and why they do not escape

The same proof applies to a positive finite measure `nu` on legal thresholds:

\[
\mathcal F_\nu
=D^*_{1,2}-\int B_a\,d\nu(a).
\tag{970.22}
\]

The bad-state coefficient is

\[
w_\nu(\eta)
=1-\nu\{a:a<1+\eta\}.
\tag{970.23}
\]

To kill all `eta>a_0-1`, right-continuity forces

\[
\nu((50/29,a_0])\ge1.
\tag{970.24}
\]

Monotonicity of `K` gives

\[
\int K(a)d\nu(a)\ge K(a_0).
\tag{970.25}
\]

Thus smoothing the threshold, using many fractional rows, or optimizing a continuous weight cannot beat the direct row.

This also explains why one may not obtain a shell upper bound by subtracting two bad-set upper bounds. From

\[
B_{a_0}=B_b+S_{a_0,b},
\tag{970.26}
\]

and the two inequalities `B_{a_0}<=...`, `B_b<=...`, there is no legal deduction

\[
S_{a_0,b}\le (K(a_0)-K(b))X_N,
\]

because subtracting an **upper** bound for `B_b` has the wrong inequality direction. A direct shell row or a lower bound for `B_b` is genuinely new information.

---

## 5. Consequence for the maintained and two-Buchstab frontiers

Frozen G856/Route417 certifies a unique direct crossing

\[
1.7510558011<a_*<1.7510558012.
\tag{970.27}
\]

For every legal `a_0<a_*`, monotonicity gives

\[
K(a_0)>1.9728.
\]

Theorem G970-A therefore proves:

\[
\boxed{
\text{No nonnegative mixture of the frozen repaired threshold rows can prove }(1+a_0)
\text{ for any }a_0<a_*.
}
\tag{970.28}
\]

At the equality crossing itself the limiting main coefficient is zero, so the unknown-sign `o(1)` remainder still prevents an endpoint theorem.

Route425 records G901's second-Buchstab `(1+1.7510548)` only as candidate. G970 does not assume it. However the minimax theorem is architecture-independent in the following sense: if a future hostile audit promotes a decreasing two-Buchstab upper coefficient `K_2(a)` for the same nested physical sets `B_a`, then every positive mixture of those improved rows is again bounded below by the direct cost `K_2(a_0)`. Thus **below whatever direct two-Buchstab crossing is eventually certified, another threshold mixture still cannot help.**

This is the main answer to the G970 wildcard: the next gain must alter the geometry of the source row, not merely its threshold weights.

---

## 6. Exact thin-shell successor theorem

For any `a_0<b`, nestedness gives the exact disjoint decomposition

\[
\boxed{B_{a_0}=B_b\sqcup S_{a_0,b},}
\tag{970.29}
\]

where (970.3) defines `S`.

Suppose a new source-legal theorem proves

\[
S_{a_0,b}(N)\le(U_{a_0,b}+o(1))X_N.
\tag{970.30}
\]

Combining it with the frozen row at `b` gives

\[
B_{a_0}(N)
\le(K(b)+U_{a_0,b}+o(1))X_N.
\tag{970.31}
\]

Therefore the exact critical shell condition is

\[
\boxed{U_{a_0,b}<1.9728-K(b).}
\tag{970.32}
\]

This is a direct theorem implication, with no sign ambiguity and no double count.

For the convenient safe anchor

\[
b=1.752=219/125,
\]

G856's preserved interval certificate is

\[
K(1.752)\in
[1.96418486414285710125\ldots,
 1.96418486414301920474\ldots].
\tag{970.33}
\]

Hence the exact available shell budget satisfies (970.5). Choosing the round constant `0.0086` leaves at least

\[
0.008615135856980795\ldots-0.0086
>1.5\times10^{-5}
\tag{970.34}
\]

of fixed main-coefficient margin.

This proves TS970.

**Classification:** `proved conditional reduction`; the new shell estimate itself is `OPEN`.

---

## 7. How small is the required new shell?

### Target `a_0=1.751`

In `eta=log r/log q`, the shell is simply

\[
0.751<\eta\le0.752.
\tag{970.35}
\]

In `rho=log r/log(rq)`,

\[
\rho=\frac\eta{1+\eta},
\]

so

\[
\tau(1.751)=\frac{751}{1751}=0.4288977727013\ldots,
\]

\[
\tau(1.752)=\frac{94}{219}=0.4292237442922\ldots.
\]

The power-width is only (970.9).

The uncorrected classical local coefficient on exactly this shell is

\[
K_0(1.751)-K_0(1.752)
=0.0093226887428203209\ldots,
\tag{970.36}
\]

where

\[
K_0(a)=4(2-a-\log(a-1)).
\]

Thus, relative to that classical shell benchmark, reaching the **critical** shell budget (970.5) would require only about

\[
7.5896\% 
\tag{970.37}
\]

reduction; the clean `0.0086` target requires about

\[
7.7519\%.
\tag{970.38}
\]

These percentages are diagnostics of scale, not imported analytic theorems.

### Target `a_0=1.7509`

The shape shell is

\[
0.7509<\eta\le0.752,
\]

with rho-width (970.10). Its classical shell coefficient is

\[
0.0102553473760064108\ldots.
\tag{970.39}
\]

The clean `0.0086` target corresponds to about a `16.14%` reduction of that classical shell benchmark.

This gives a concrete research choice:

- a global reverse-sequence saving as in G900; or
- a substantially stronger but extremely localized saving on the narrow shell (970.35).

Both are genuinely new rows and therefore evade Theorem G970-A.

---

## 8. Relation to the repaired blind core

G902 proves that the current repaired threshold rows are completely blind on

\[
r\le q^{21/29}
\quad\Longleftrightarrow\quad
\rho\le21/50.
\tag{970.40}
\]

G970's thin shell near `a=1.751` lies at

\[
\rho\approx0.429>0.42,
\]

so it is **not** an attempt to penetrate the structural G902 core. It is a nearer-term target: beat the present numerical crossing while staying inside the already source-visible outer band.

This separates two goals which should not be conflated:

1. **beat 1.751 / the current two-Buchstab numerical frontier:** a new non-nested outer-band shell row can suffice;
2. **move deeply toward binary Goldbach:** eventually one must also create information on the G902 core or replace the first-stage geometry entirely.

Thus TS970 is a realistic local successor, not a parity solution.

---

## 9. Why the main obvious alternatives do not already supply TS970

Frozen G900 shows that Wu's direct Chen double-sieve placement is far worse than the repaired Bado local density, while the potentially useful reverse-Bado double-sieve requires a new sequence-specific theorem. Its clean sufficient target `H_B>=10^-3` at `a=1.7509` is therefore another valid non-nested successor, not an available result.

Frozen G903 proves that simply taking the pointwise minimum of classical BV and repaired switching does not improve the current crossing; the repaired density is already strictly better wherever both are legal.

G902's signed perturbation cone permits fractional subtraction of outer bad sets, but Theorem G970-A proves that such fractional threshold mixing cannot certify a sharper **hard cutoff** `a_0` unless a genuinely new row is added.

The generalized-von-Mangoldt positive projector of G908 is also a new-coordinate route, but its required weighted prime-product theorem remains open. G970 does not use it positively.

No existing frozen result therefore implies (970.6).

---

## 10. Sign and one-count chronology

1. Every physical semiprime has the canonical orientation `r<=q` and is counted once.
2. `B_a` is a physical nonnegative count. Its frozen upper bound may be multiplied by `-t` only for `t>=0` when building a lower functional. This is why the minimax cone has nonnegative coefficients.
3. Negative `t` would require a lower bound for `B_a`; an upper bound cannot be subtracted in the opposite direction. G970 never performs that illegal operation.
4. The shell identity `B_{a_0}=B_b+S_{a_0,b}` is an exact disjoint partition of physical states, formed before any positivity.
5. G970 never reopens or reuses the internal Mobius/Heath--Brown/kappa/root-number signs already spent in frozen G856/G900/G902/G903.
6. No average over `N` is used.

---

## 11. Diagnostics

`outputs/G970/CHECKER.py` uses only Python's standard library. It verifies:

- exact rational `rho` endpoints for `a=1.751`, `1.7509`, `1.752`;
- the preserved G856 interval margin at `a=1.752` and the strict safety of the clean `0.0086` shell constant;
- classical shell coefficient benchmarks and the quoted reduction percentages;
- a finite family of monotone-cost instances of the minimax inequality.

Preserved successful output includes

```text
TAU 1.751 751/1751 0.4288977727013135
TAU 1.7509 7509/17509 0.4288651550631104
TAU 1.752 94/219 0.4292237442922374
RHO_WIDTH_1.751_TO_1.752 0.0003259715909239078
RHO_WIDTH_1.7509_TO_1.752 0.00035858922912704257
CERTIFIED_K752_MARGIN_LO 0.0086151358569807952623172719435959649...
G970_DIAGNOSTICS_PASS
```

Finite computations are diagnostic only. The minimax and shell-reduction theorems are exact arguments in the text.

---

## 12. Claim ledger

| Claim | G970 status |
|---|---|
| fixed-target once-counted nested bad sets `B_a` | **exact / frozen physical geometry** |
| repaired row `B_a<=(K(a)+o)X_N` | **frozen G856 theorem** |
| `K(a)` strictly decreasing | **frozen G856 proved lemma** |
| nested-row minimax inequality (970.18) | **NEW PROVED LEMMA** |
| continuous weighted threshold mixtures also cannot beat direct row | **NEW PROVED LEMMA** |
| subtracting two upper bounds gives a shell upper bound | **NO / wrong inequality direction** |
| maintained repaired threshold can be beaten by threshold reweighting alone | **NO** |
| future promoted nested two-Buchstab rows can be beaten below their own crossing by mixing alone | **NO, under the same monotone nested-row hypotheses** |
| exact shell decomposition (970.29) | **PROVED exact** |
| critical shell condition (970.32) | **PROVED** |
| clean TS970 constant `0.0086` with anchor `1.752` | **PROVED conditional reduction** |
| source-legal theorem proving TS970 shell bound | **OPEN** |
| current frozen theorem proves any new `a<1.751` point | **NO** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
49351913d5370ab2558f07c1a85054a2f7046c324605ee211104048ab7bcaff1  tasks/G970.md
a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5  outputs/G856/RESULT.md
2e14631bd7ebf1df08aab299ff99a62f075f17f7f0af78568d581691f3c08e96  outputs/G900/RESULT.md
ba8852ca0285e9e0ee40897bbc1b33ba16919f9b10b084052381f951b9a1d5f5  outputs/G902/RESULT.md
437502ed4e5578ed60c4223df65fdf3e202dfdd1049bbe5b218555c68d0f637a  outputs/G903/RESULT.md
557a90ecd99faf02f3a0fb20d11babed9d74206da97b1c0f3e519436901a9389  synthesis/PARENT_ROUTE_417_hostile_certified_repaired_threshold_1p7510558.md
63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce  synthesis/PARENT_ROUTE_425_wave36_maintained_frontier.md
0ad906b2f5012db339f4ba15430545c6afa3674dffa3a1fac5e487bbf21fcde6  outputs/G856/interval_certificate.txt
```

No Lean/lake. No push. G970 writes only under `outputs/G970`.

---

## Parent-facing reusable statement

> **G970 proves a nested-row minimax barrier and isolates a thin-shell successor.** For the once-counted bad sets `B_a={r>q^(a-1)}`, frozen G856 gives decreasing costs `K(a)`. Any source-legal lower detector formed only as `D^*_{1,2}-sum t_j B_{a_j}` with `t_j>=0` must, in order to give nonpositive weight to every `a_0`-bad semiprime, have total mass at least one on thresholds `a_j<=a_0`. Since `K` decreases, its upper-row cost is therefore at least `K(a_0)`. The direct row `B_{a_0}` is minimax-optimal; smoothing or mixing thresholds cannot cross the direct coefficient wall. The same statement will apply to any promoted two-Buchstab family that still bounds the same nested `B_a` with a decreasing cost. Hence the next improvement below the current frontier must create a non-nested row. A particularly small exact target is obtained by anchoring at the certified safe point `b=1.752`: frozen G856 gives `1.9728-K(1.752)>0.00861513585698`. Therefore any fixed-target theorem proving the direct shell bound `S_{a_0,1.752}<=0.0086 C(N)N/log^2N` implies Proposition `(1+a_0)`. For `a_0=1.751` this shell is only `0.751<log r/log q<=0.752`, equivalently rho-width about `3.26e-4`; against the classical shell benchmark, a roughly `7.75%` reduction suffices for the clean constant. No current frozen theorem proves this shell row. Restricted Goldbach below the frontier and binary Goldbach remain open.
