# G997 RESULT — M2 top-collar wildcard: ultra-high-factor-count deletion and central factor-entropy reduction

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g997-260901`  
Logical session: `s_be7f9719b9a380e73fbc0de8`

## Verdict

\[
\boxed{
\textbf{NEW ULTRA-HIGH-}\omega\textbf{ LARGE-DIVISOR DELETION}
+
\textbf{INDEPENDENT POLYLOG-COMPLEMENT LOCALIZATION}
}
\]

and hence

\[
\boxed{
\textbf{M2 TOP SURVIVOR REDUCED TO A CENTRAL FACTOR-ENTROPY BAND;}
\quad
\textbf{NO WHOLE M2 LOG THEOREM.}
}
\]

Work at one fixed sufficiently large adversarial even target `N`. Put

\[
L=\log N,\qquad Q=N^{1/2},\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},
\qquad \frac47<\beta<\frac7{12},
\tag{0.1}
\]
so that
\[
P^2=QH.
\tag{0.2}
\]

The frozen hostile-certified G868 large-divisor packet gives, on each legal separated pre-`h`-Poisson cell and for every large divisor shell
\[
d>C_*HP,
\tag{0.3}
\]
with exact complementary coordinate
\[
r=vd,\qquad (v,d)=1,
\tag{0.4}
\]
the local bound
\[
\boxed{
|S_d|\ll \frac{P\sqrt{Hd}}{\log P}.
}
\tag{0.5}
\]
The positive shell coefficient is `1/phi(v)`, and the outer inducing-lift restoration is `H^{-1}\sum_s1/phi(s)`.  G997 does not invoke any new external theorem positively; all new deductions below are elementary consequences of (0.5) and exact one-count shell bookkeeping.

The main conclusions are as follows.

### 1. Independent polylogarithmic complementary-divisor localization

For every `V>=1`, the large-`d` contribution with `v>V` satisfies
\[
\boxed{
\mathcal B_{v>V}^{\rm clean}
\ll
\frac{Q^2}{\log P}V^{-1/2}.
}
\tag{0.6}
\]
Indeed, for fixed `(s,v)` with `d\asymp X\asymp Q/(sv)`, trivially
\[
\sum_{d\asymp X}\sqrt d\ll X^{3/2},
\tag{0.7}
\]
and therefore
\[
\begin{aligned}
\mathcal B_{v>V}^{\rm clean}
&\ll
\frac{P}{\sqrt H\log P}
\sum_s\frac1{\phi(s)}
\sum_{v>V}\frac1{\phi(v)}
\left(\frac{Q}{sv}\right)^{3/2}\\
&=
\frac{Q^2}{\log P}
\left(\sum_s\frac1{s^{3/2}\phi(s)}\right)
\left(\sum_{v>V}\frac1{v^{3/2}\phi(v)}\right)\\
&\ll \frac{Q^2}{\log P}V^{-1/2},
\end{aligned}
\tag{0.8}
\]
using `P/sqrt(H)=sqrt(Q)` and only `phi(v)>=1`.

Let `L^{C_rest}` denote the fixed remaining tensor/Fourier/Mellin/endpoint/cell restoration budget after the explicit Route125 macroscopic factor has been separated. Since Route125 contributes `asymp L` and `log P\asymp L`, (0.6) yields
\[
\mathcal B_{v>V}^{\rm full}
\ll Q^2L^{C_{rest}}V^{-1/2}.
\tag{0.9}
\]
Thus for every prescribed fixed `R>0`, choosing a fixed `B_R` with
\[
\boxed{
\frac{B_R}{2}>C_{rest}+R
}
\tag{0.10}
\]
and `V=L^{B_R}` gives
\[
\boxed{
v>L^{B_R}
\Longrightarrow
O_R(Q^2L^{-R}).
}
\tag{0.11}
\]

This conclusion is independent of the contemporaneous G925 draft.  At the G997 evidence gate G925 was writable and had no hash sidecar, so its stronger proposed `V^{-3/2}` tail is not used positively here.

### 2. New ultra-high-factor-count deletion

For every squarefree integer `n`,
\[
\tau(n)=2^{\omega(n)}.
\tag{0.12}
\]
Also, elementarily,
\[
\sum_{n\le X}\tau(n)
=\#\{(a,b):ab\le X\}
\le X\sum_{a\le X}\frac1a
\le X(1+\log X).
\tag{0.13}
\]

Fix a constant `a>0`.  On a dyadic shell `d\asymp X<=Q`, Markov's inequality on the exact squarefree support gives
\[
\begin{aligned}
\#\{d\asymp X:\mu(d)^2=1,\ \omega(d)\ge a\log L\}
&\le
2^{-a\log L}\sum_{d\le2X}\tau(d)\\
&\ll X L^{1-a\log2}.
\end{aligned}
\tag{0.14}
\]
Hence
\[
\sum_{\substack{d\asymp X\\\omega(d)\ge a\log L}}
\sqrt d
\ll X^{3/2}L^{1-a\log2}.
\tag{0.15}
\]

Insert this directly into the exact G868 `(s,v,d)` shell restoration. Since both Euler-type sums
\[
\sum_s\frac1{s^{3/2}\phi(s)},
\qquad
\sum_v\frac1{v^{3/2}\phi(v)}
\tag{0.16}
\]
converge absolutely, the entire large-divisor component with ultra-high factor count satisfies
\[
\boxed{
\mathcal B_{\omega(d)\ge a\log L}^{\rm clean}
\ll
\frac{Q^2}{\log P}L^{1-a\log2}.
}
\tag{0.17}
\]
After Route125's `+L` and the fixed remaining `L^{C_rest}` budget,
\[
\boxed{
\mathcal B_{\omega(d)\ge a\log L}^{\rm full}
\ll
Q^2L^{C_{rest}+1-a\log2}.
}
\tag{0.18}
\]
Therefore, for every prescribed fixed `R>0`, choosing a fixed `a_R` with
\[
\boxed{
a_R\log2>C_{rest}+R+1
}
\tag{0.19}
\]
gives
\[
\boxed{
\omega(d)\ge a_R\log\log N
\Longrightarrow
O_R(Q^2(\log N)^{-R}).
}
\tag{0.20}
\]
This is a genuine new arbitrary-fixed-log component deletion.  It uses no prime number theorem, Sathe--Selberg theorem, probabilistic normal-order statement, target average, or external analytic cancellation theorem.

### 3. Combined central-band survivor

Frozen G868 already makes the small-divisor branch `d<=C_*HP` fixed-power negligible, hence arbitrary-log negligible after every fixed legal restoration. Combining that with (0.11) and (0.20), for every requested fixed `R` the full G997 survivor may be restricted to
\[
\boxed{
\begin{aligned}
&d>C_*HP,\\
&v\le L^{B_R},\\
&\omega(d)<a_R\log L,
\end{aligned}}
\tag{0.21}
\]
with all omitted states contributing `O_R(Q^2L^{-R})`.

Because the physical conductor is squarefree and `r=vd` with `(v,d)=1`,
\[
\omega(r)=\omega(v)+\omega(d).
\tag{0.22}
\]
Moreover
\[
\omega(v)\le\frac{\log v}{\log2}
\le\frac{B_R}{\log2}\log L.
\tag{0.23}
\]
Thus every G997 survivor satisfies
\[
\boxed{
\omega(r)
\le
\left(a_R+\frac{B_R}{\log2}\right)\log L
=O_R(\log\log N).
}
\tag{0.24}
\]

This is the main structural sharpening: the maintained M2 top obstruction is **not an arbitrarily high factor-count population**.  The truly ultra-high-`omega` tail is already deletable by a positive one-count argument.  What remains is a central factor-entropy band with at most constant-times `log log N` conductor factors.

### 4. Every surviving large divisor contains a super-polylogarithmic prime factor

On the large shell,
\[
d>C_*HP,
\qquad
HP=Q^{3\beta-1}.
\tag{0.25}
\]
Since `beta>4/7`,
\[
3\beta-1>5/7,
\tag{0.26}
\]
so uniformly on every compact strict M2 cell,
\[
d\ge Q^{5/7-o(1)}.
\tag{0.27}
\]
For squarefree `d`,
\[
P^+(d)^{\omega(d)}\ge d.
\tag{0.28}
\]
Using `omega(d)<a_R\log L` on the survivor and `\log Q=L/2`,
\[
\log P^+(d)
\ge
\frac{\log d}{\omega(d)}
\ge
\left(\frac{5}{14a_R}+o(1)\right)\frac{L}{\log L}.
\tag{0.29}
\]
Therefore there is a fixed `c_R>0` such that
\[
\boxed{
P^+(d)
\ge
\exp\!\left(c_R\frac{\log N}{\log\log N}\right)
}
\tag{0.30}
\]
for every sufficiently large surviving large-`d` state.

This prime is much larger than every fixed power of `log N`, but it may still be `N^{o(1)}`.  Thus G997 does **not** manufacture the fixed-positive-power designated conductor prime needed by existing prescribed-factor component theorems.  Instead it identifies the precise intermediate scale on which a new factor-entropy or signed covariance theorem would have to work.

### 5. Relation to bounded-omega and prescribed-factor components

Frozen G986 independently proves that every fixed bounded-factor-count top slice has one genuine conductor-density logarithm at the clean physical level.  Frozen G700 proves stronger logarithmic deletion on much narrower cells where several conductor-prime factors lie in prescribed positive-power windows.  G997 uses neither theorem to obtain (0.20); they are consistency/context inputs only.

The new G997 result sits between those two facts:

- fixed `omega`: already has one support-density log, but current full deletion is not automatic;
- prescribed positive-power factor scales: strong component deletion exists;
- ultra-high `omega(d)>=a log log N`: now arbitrary-log deleted by G997;
- remaining central band `omega(r)=O(loglog N)`: still unresolved because its factor sizes may be spread over subpower scales and current positive factor-block or levelwise spectral architectures do not provide the missing signed/restricted-Parseval logarithm.

The contemporaneous G985 hostile audit was writable/no-sidecar at the G997 gate and is therefore only provisional comparison evidence, not positive proof input.

### 6. Successor theorem after G997

A complete M2 theorem now only needs to attack the central band (0.21)--(0.24).  Three natural exact targets are:

1. **Centered restricted-Parseval / matrix covariance on the central band.**  Retain the physical cross-level Möbius sign, root-number/kappa data, both prime variables and material variable before positive level norming, and gain at least one fixed negative logarithm after the declared restoration budget.
2. **One-count factor-entropy decomposition.**  Partition every conductor with `omega(r)=O(loglog N)` into either a sufficiently small low-entropy exceptional set or theorem-legal positive-power factor blocks, with all factor-scale integration and anti-concentration costs explicitly paid.
3. **Subpower designated-prime theorem.**  Build a reciprocal-prime/large-sieve/covariance theorem that can use a guaranteed modulus prime only of size
   \[
   \exp(c\log N/\log\log N)
   \]
   while keeping the exact physical M2 coefficient structure and winning a logarithm before positivity.

No such theorem is proved here.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence discipline and dependency gate

G997 has no STRICT BLIND fence. The following project inputs were checked frozen/read-only/hash-valid before positive use:

```text
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
6aa667726e660e526e0b575c84d3d49a1611d2c7133cfe0c3bf900d20c3bc7d1  outputs/G986/RESULT.md   [context only]
d5e881a5a9b7bcdbacc7f4acebbacf38e8ca0b5b113a4012215d5feb1c8eaecc  outputs/G700/RESULT.md   [context only]
```

Protocol/task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
4c9b4bc28f23cc6d508ecf62b976c94bc1db7b6436656f8df01dac6a6f89b61e  tasks/G997.md
6ebfb0606d10ede55ac4229b2e4ccbe318b0536ba6d476929365526549ed8fad  tasks/BATCH_28_G957_G1020_MANIFEST.md
```

At the G997 evidence gate, G925 and G985 were writable and had no `RESULT.sha256`; no final positive inference depends on them.  G987--G996 were mostly unfinished and no unfinished sibling theorem is promoted.

No external theorem is imported positively in the new G997 argument. The Bourgain--Garaev arbitrary-modulus factor-block statement was inspected only as a negative/interface comparison; it is not needed for any theorem claimed above.

---

## 2. Exact sign, physical one-count, and chronology audit

1. `N` is fixed and adversarial throughout; there is no target averaging.
2. The partition by `v=r/d` and by `omega(d)` is inserted linearly into the exact physical shell family before final shell positivity.
3. For every physical divisor state there is exactly one pair `(v,d)` with `r=vd`; no factorization multiplicity is introduced.
4. The fixed-`d` G868 one-Cauchy/Parseval estimate spends exactly the local prime/material phases used there.
5. G997 then takes absolute values only on the components being deleted.  At that point `mu(r)=mu(v)mu(d)` and any still-linear root-number/kappa phase are spent and never reused.
6. Dropping squarefreeness, `(v,d)=1`, unit masks, or other restrictions occurs only inside a nonnegative upper bound and can only enlarge the support.
7. No post-`h`-Poisson descendant family is multiplied on top of the pre-Poisson shell restoration; doing so would double count the same physical packet.
8. The small-`d` branch is inherited from G868 as a separate fixed-power deletion and is not credited with the new high-`omega` saving.

No sign or physical family is used twice.

---

## 3. Diagnostics

`outputs/G997/check_g997.py` and `check_g997.txt` independently check the finite algebra/exponent bookkeeping.  The recorded run reports:

```text
squarefree tau=2^omega cases: 12160
divisor-moment finite checks: 20000
largest-prime product-bound cases: 12159
squarefree r=v*d omega-additivity cases: 6503
high-omega Markov exponent: delta(a)=a*log(2)-1
full-restoration threshold: a*log(2)>C_rest+R+1
crude complement tail: sum_{v>V} v^(-3/2)/phi(v) = O(V^(-1/2))
polylog collar threshold: B>2(C_rest+R)
G997 CHECK PASS
```

These computations are diagnostics only.  The analytic proof is the exact shell normalization plus the elementary estimates (0.7), (0.12)--(0.15), and absolutely convergent restoration sums.

---

## Claim ledger

| Claim | G997 status |
|---|---|
| G868 full `H`-power repair and clean shell bound | frozen hostile-certified input |
| large-`d` exact complement `r=vd` with coefficient `1/phi(v)` | exact frozen shell reparameterization |
| independent `v>V` tail `<<Q^2 V^-1/2/log P` | **NEW PROVED COMPONENT** |
| `v>L^B` arbitrary-fixed-log negligible for suitable fixed `B(R)` | **NEW PROVED COMPONENT** |
| squarefree identity `tau(d)=2^omega(d)` | exact elementary |
| `sum_{n<=X} tau(n)<=X(1+log X)` | **PROVED elementary** |
| high-`omega(d)` support `<<X L^(1-a log2)` | **NEW PROVED LEMMA** |
| `omega(d)>=a_R loglog N` arbitrary-fixed-log negligible | **NEW PROVED COMPONENT** |
| small-`d` branch negligible | frozen G868 fixed-power input |
| full survivor may be restricted to `v<=L^B`, `omega(d)=O(loglog N)` | **PROVED COMBINED REDUCTION** |
| surviving full conductor has `omega(r)=O(loglog N)` | **PROVED** |
| survivor has `P^+(d)>=exp(c log N/loglog N)` | **NEW PROVED DETERMINISTIC CONSEQUENCE** |
| survivor necessarily has a fixed-positive-power conductor prime | **NO** |
| G925 stronger complement exponent used positively | **NO; provisional at gate** |
| G985 hostile restoration conclusion used positively | **NO; provisional at gate** |
| current literature/factor-block theorem closes central band | **NO / OPEN** |
| whole M2 deletion | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing reusable statement

> **G997 top-collar wildcard.** Starting only from frozen G868, keep the exact large-divisor coordinates `r=vd`, `(v,d)=1` and the local Parseval bound `|S_d|<<P sqrt(Hd)/log P`.  First, without using provisional G925, positive restoration gives `B_{v>V}<<Q^2 V^(-1/2)/log P`; after Route125 and a fixed `L^C_rest` budget, any `v>L^B` is arbitrary-fixed-log negligible once `B/2>C_rest+R`.  Second, on squarefree `d`, `tau(d)=2^omega(d)` and the elementary divisor moment `sum_{n<=X}tau(n)<=X(1+log X)` imply `#\{d~X:omega(d)>=a log L\}<<X L^(1-a log2)`.  Inserting this into the exact shell weight and summing the `s,v` families absolutely gives `B_highomega^full<<Q^2L^(C_rest+1-a log2)`.  Hence for every requested `R`, choosing `a log2>C_rest+R+1` deletes all `omega(d)>=a loglog N` to `O_R(Q^2L^-R)`.  Together with frozen G868's small-`d` fixed-power deletion, the M2 top survivor may therefore be restricted to `d>C_*HP`, `v<=L^B`, `omega(d)<a log L`; consequently the full squarefree conductor has only `O(loglog N)` prime factors.  Since `d>HP=Q^(3beta-1)>Q^(5/7)` and `P^+(d)^omega(d)>=d`, every survivor also has a modulus prime `P^+(d)>=exp(c log N/loglog N)`, super-polylogarithmic but potentially subpower.  Thus the maintained wall is no longer an unrestricted high-factor-count population; it is a central factor-entropy band where factor sizes may be spread across `O(loglog N)` subpower scales.  A successor needs a signed restricted-Parseval/cross-level theorem, a one-count factor-entropy decomposition with exact scale restoration, or a theorem using a designated modulus prime only at `exp(c log N/loglog N)` scale.  M2 and Goldbach remain open.
