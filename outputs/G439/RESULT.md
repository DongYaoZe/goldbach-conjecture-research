# G439 RESULT — Route119 closure integrator after frozen G437/G438

Date: 2026-08-30  
Durable child: `goldbach-g439-260830`  
Logical session: `s_9aa05763789f63e58572c2b9`

## Verdict

There are two different status statements, and they must be kept separate.

### Route119 itself

\[
\boxed{\textbf{FULLY CLOSED on its hostile-certified strict domain.}}
\]

For
\[
\boxed{
\frac{17}{33}<S\le T<\frac9{17},
\qquad
T+\frac{11}{12}S\ge1,
}
\tag{1}
\]
all ordinary-central Route119 packets are `o(N/log N)` after combining:

1. the already hostile-certified Route115/G239 zero mode;
2. direct Irving Theorem 1.1 where it applies with a power margin;
3. the frozen G437 hostile PASS for the fixed-small-cofactor Irving hybrid on the remaining nonzero frequencies;
4. the frozen G438 source-level PASS for the critical reciprocity / Lemma 3.2 / Lemma 3.4 interface.

The worst hybrid nonzero exponent on the formal closed top corner is
\[
\boxed{\frac{135}{136}<1.}
\tag{2}
\]
Thus the old Route119 request for a new `Q^{-1/36}`-type reciprocal theorem is obsolete in the strict Route119 corridor.

### The surrounding closed exponent envelope

If one insists on adjoining the nominal route-definition collars
\[
\boxed{S=17/33\quad\text{or}\quad T=9/17,}
\tag{3}
\]
then G439 does **not** promote those collars as closed, because the hostile-certified Route115/G239 packet normalization used by every imported result was stated only for
\[
17/33<t_i<9/17.
\]

This is not an Irving exponent obstruction. The hybrid has a fixed power margin even on the formal collars. What is missing is only an independently certified **endpoint-collar transfer/normalization lemma** showing that the exact Route115 primitive phase, material-frequency ledger, small-cofactor packets, exceptional cases, and corrected zero-mode formula remain valid at those equality/logarithmic transition collars.

Therefore:

- **Route119 strict domain:** fully closed;
- **closed ordinary-central envelope including the two nominal endpoint collars:** only the collars remain unpromoted;
- **Goldbach conjecture:** OPEN.

---

## 1. Promotion gate and frozen inputs

G439 was required to use only frozen child results from G427/G437/G438.

At integration time:

- `outputs/G437/RESULT.md` was frozen read-only with SHA-256
  `e1f7ccb567ee56849902212285566860f5b67c52ff28dce29493dcad3f310d00`;
- `outputs/G438/RESULT.md` was frozen read-only with SHA-256
  `67c8913305b2c24f68a5499eea8fef0fd10a7c8a575aa10e3d788f10badeaa61`;
- G427 remained unfinished/unfrozen and was **not promoted**. At the initial gate it had no checksum file; by G439's final pre-freeze gate a `RESULT.sha256` file had appeared, but `RESULT.md` was still writable rather than frozen read-only, so G439 continued to exclude it.

This matters because G437 unblinded against G427 only after its blind `PROVISIONAL.md` had already been frozen. G439 relies on G437's independent blind PASS plus G438's independent narrow source audit, not on unfinished G427.

The certified parent baseline imported directly is Route115/G239 plus Route119.

---

## 2. Baseline Route115/Route119 map

Route115/G239 treats a fixed ordinary giant-boundary packet with
\[
\frac{17}{33}<S\le T<\frac9{17}.
\tag{4}
\]
Its nonzero Baker region is
\[
\boxed{
T+\frac{11}{12}S<1.
}
\tag{5}
\]
The complementary Route119 residual is therefore exactly (1).

The zero mode is **not** part of the reciprocal-prime estimate. The corrected hostile-certified Route115 theorem is
\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}),
\tag{6}
\]
so
\[
\boxed{Z_0(N)=o(N/L).}
\tag{7}
\]
The surviving mixed `K11` singular-series contribution is retained inside (6); no false arbitrary-log zero-mode cancellation is used.

Hence every later theorem in G439 acts only on `h!=0`.

---

## 3. Direct Irving Theorem 1.1 subpolygon

G439 independently inspected A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, primary PDF SHA-256

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

Theorem 1.1, physical PDF p.2, gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\epsilon
\left(
Q^{5/4}x^{5/8}
+Qx^{9/10}
+Q^{7/6}x^{13/18}
\right)Q^\epsilon
\tag{8}
\]
for
\[
Q^{2/3}\le x\le Q^{3/2}.
\tag{9}
\]

In Route119,
\[
Q=N^{T+o(1)},\qquad x=N^{S+o(1)}.
\]
The source range is uniformly legal because
\[
\frac ST>\frac{17/33}{9/17}=\frac{289}{297}>\frac23,
\qquad S\le T.
\tag{10}
\]

The three fixed-power exponents are
\[
D_1=\frac54T+\frac58S,
\qquad
D_2=T+\frac9{10}S,
\qquad
D_3=\frac76T+\frac{13}{18}S.
\tag{11}
\]
On this near-balanced rectangle `D2` dominates both `D1` and `D3`. Thus direct Irving deletes
\[
\boxed{
T+\frac9{10}S<1.
}
\tag{12}
\]

Inside the old Route119 residual, the genuinely new direct-Irving strip is
\[
\boxed{
1-\frac{11}{12}S\le T<1-\frac9{10}S,
}
\tag{13}
\]
intersected with (4).

On the diagonal, Baker's frontier `12/23` is moved to
\[
\boxed{10/19.}
\tag{14}

At the formal top corner `S=T=9/17`, direct Theorem 1.1 has
\[
D_1=\frac{135}{136},
\qquad
D_2=\frac{171}{170}>1,
\qquad
D_3=1,
\tag{15}
\]
so direct Irving alone does not close the whole corridor.

---

## 4. Frozen G437/G438 fixed-cofactor hybrid

The hostile-certified Route115 nonzero packet has primitive phase
\[
\boxed{e_q(A\overline{cp}),}
\tag{16}
\]
where
\[
q\asymp N^{T+o(1)},
\qquad p\asymp N^{S+o(1)},
\qquad c=N^{o(1)},
\tag{17}
\]
and for each fixed small-data/material-frequency packet `A` is one literal fixed integer.

G437 gives a full blind hostile PASS. G438 independently source-audits the critical theorem interface and also PASSes it.

### Exact Type-II transfer

For `(c,q)=1` and `(p,cq)=1`,
\[
\boxed{
 e_q(A\overline{cp})
 =e_{cq}(A\bar p)e_c(-A\bar q\bar p).
}
\tag{18}
\]
After fixing `q mod c`, the second factor is multiplicatively Fourier-expanded modulo `c`. The character twists factor over Vaughan Type-II variables and have only `c^{O(1)}=N^{o(1)}` total loss.

With transformed modulus
\[
C=cq,
\tag{19}
\]
the physical subset can be enlarged monotonically to all `C\asymp cQ`. The Type-II coefficient arrays are then genuinely independent of `C`.

### Irving Lemma 3.2

G439 independently inspected physical PDF p.6. For fixed integer `a>0`, Irving proves
\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
\tag{20}
\]

For the transformed packet the literal conductor is
\[
\frac{|A|}{LM\,cQ}\asymp\frac{|h|}{H},
\tag{21}
\]
so it is uniformly harmless over the full material-frequency range. This remains pointwise in the fixed adversarial target `N`.

### Type I remains untransformed

G439 independently inspected Irving Lemma 3.4, physical PDF p.10:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\epsilon (LM+Q^{3/2}L)Q^\epsilon
\tag{22}
\]
for Type I (`beta_m=1`). Thus the varying effective numerator `A\bar c mod q` is absorbed by the maximum. Type I is deliberately **not** character-twisted.

Irving p.10 also explicitly permits divisor-bounded Vaughan coefficients, `U=V\le x^{1/3}`, Type I / Type II decomposition, Fourier removal of the Type-II product cutoff, partial summation, and separate prime-power disposal.

### Vaughan optimization

Irving p.13 gives the source optimizer. With the fixed cofactor restored, G437's exact packet choice is
\[
U=\min\left(x^{1/3},c^{2/3}Q^{-1/3}x^{2/3}\right).
\tag{23}
\]
Since `c=N^{o(1)}`, it does not change fixed-power exponents.

The final hybrid exponents are
\[
\boxed{
J_1=\frac12T+\frac{11}{8}S,
\qquad
J_2=\frac76T+\frac23S.
}
\tag{24}
\]
Throughout the whole closed exponent rectangle
\[
\frac{17}{33}\le S\le T\le\frac9{17},
\tag{25}
\]
`J1>=J2`, and both increase with `S,T`. Therefore
\[
\boxed{
J_1\le J_1(9/17,9/17)=\frac{135}{136},
}
\tag{26}
\]
\[
\boxed{
J_2\le J_2(9/17,9/17)=\frac{33}{34}.
}
\tag{27}
\]

Hence every strict Route119 nonzero-frequency packet satisfies
\[
E_{\ne0}\ll N^{135/136+o(1)}=o(N/L).
\tag{28}
\]
After restoring all small factors, residue classes, characters, tensor packets, frequencies and prime powers, only `N^{o(1)}` is lost. The Route115 Poisson frequency count cancels its Fourier prefactor at fixed-power scale.

Combining (28) with (7) proves the strict Route119 closure.

---

## 5. Theorem equality surfaces

The equality surfaces must be recorded separately because a theorem with a `Q^epsilon` loss does not itself give little-o at its equality line.

### Baker equality

On
\[
T+\frac{11}{12}S=1,
\tag{29}
\]
direct Irving has
\[
D_2=T+\frac9{10}S
=1-\frac{S}{60}<1.
\tag{30}
\]
Therefore the entire Baker equality surface inside the strict corridor is already deleted by direct Irving with a fixed power margin.

### Direct Irving equality

On
\[
T+\frac9{10}S=1,
\tag{31}
\]
Theorem 1.1 itself has `D2=1` and cannot supply the required little-o. The segment inside the formal closed rectangle runs from
\[
(S,T)=\left(\frac{80}{153},\frac9{17}\right)
\quad\text{to}\quad
\left(\frac{10}{19},\frac{10}{19}\right).
\tag{32}
\]
The hybrid gives there
\[
J_1\le\frac{75}{76}<1,
\tag{33}
\]
and in fact the other endpoint has
\[
J_1=\frac{301}{306}<1.
\]
Also
\[
J_2\le\frac{887}{918}<1.
\tag{34}
\]
Thus the direct-Irving equality surface is safely deleted by the hybrid.

### Hybrid equality

There is no `J1=1` or `J2=1` surface intersecting the closed rectangle (25), because (26)-(27) have uniform fixed margins.

Therefore **no internal theorem equality surface survives** Route119 integration.

---

## 6. Boundary collars `S=17/33` and `T=9/17`

These are different from the internal theorem equality surfaces.

The hostile-certified Route115/G239 input was stated with strict inequalities
\[
17/33<t_i<9/17.
\tag{35}
\]
G437's reusable closure lemma inherits the same strict packet hypothesis. G438 certifies the theorem interface once such a packet exists, but does not re-prove the parent packet normalization at the route endpoints.

Therefore G439 does **not** silently close (35)'s equality collars by continuity.

Nevertheless the exact exponent ledger shows that no stronger Irving theorem is needed there.

### Lower collar `S=17/33`

At its hardest formal point `T=9/17`,
\[
J_1=\frac{397}{408}<1,
\qquad
J_2=\frac{3235}{3366}<1.
\tag{36}
\]

### Upper collar `T=9/17`

The worst point is `S=9/17`, already giving
\[
J_1=\frac{135}{136},
\qquad
J_2=\frac{33}{34}.
\tag{37}
\]

Thus, **conditional only on extending the exact hostile-certified Route115 packetization/zero-mode normalization to the equality collars**, the same frozen hybrid theorem would delete them with fixed power saving.

The weakest remaining input, if the parent wants the fully closed exponent envelope including (3), is therefore:

> **Endpoint-collar transfer lemma.** Extend the Route115/G239 exact primitive nonzero phase `e_q(A overline(cp))`, material-frequency scale, small nonprimitive gcd/cofactor restoration, exceptional giant-prime treatment and corrected signed zero-mode formula uniformly to the logarithmic/equality transition collars at `S=17/33` and `T=9/17`.

This may ultimately be only a partition/normalization lemma if the parent convention assigns equality cells to adjacent routes; G439 does not assume that assignment without a certified statement.

---

## 7. Exact survivor map after G439

For the strict ordinary-central Route115 corridor:

1. **Baker region**
   \[
   T+\frac{11}{12}S<1
   \]
   is already deleted by Route115.

2. **Direct-Irving extension**
   \[
   T+\frac{11}{12}S\ge1,
   \qquad
   T+\frac9{10}S<1
   \]
   is deleted by Irving Theorem 1.1.

3. **Post-direct residual**
   \[
   T+\frac9{10}S\ge1
   \]
   is deleted by the frozen G437/G438 fixed-cofactor hybrid.

4. **Zero mode everywhere in the strict packet** is `o(N/L)` by the corrected Route115 theorem.

Therefore
\[
\boxed{
\text{strict ordinary-central Route119 survivor set}=\varnothing.
}
\tag{38}
\]

If the nominal equality collars are appended to the parameter rectangle, the only unpromoted set is
\[
\boxed{
\{S=17/33\}\cup\{T=9/17\}
}
\tag{39}
\]
intersected with the relevant ordered ordinary-central geometry, and the obstruction is packet normalization rather than reciprocal-sum strength.

---

## 8. Exact checker

`outputs/G439/checker.py` uses exact rational arithmetic. It verifies:

- direct Irving `D2` dominates `D1,D3` throughout the closed rectangle;
- hybrid `J1` dominates `J2`;
- `J1<=135/136` and `J2<=33/34` throughout the closed rectangle;
- Baker equality is strictly inside direct Irving through `D2=1-S/60`;
- direct-Irving equality is power-saving under the hybrid;
- the exact lower/top collar values (36)-(37).

Preserved checker output reports `PASS` over 5,151 exact rational sample cells.

---

## 9. Classification

| Object | G439 status |
|---|---|
| Route115/G239 zero mode | **HOSTILE-CERTIFIED; `o(N/L)`** |
| Baker strict polygon | **closed by Route115** |
| Baker equality inside strict packet | **closed by direct Irving** |
| Direct Irving strip | **literature-dependent closed** |
| Direct Irving equality | **closed by frozen hybrid** |
| Fixed-cofactor reciprocity / Type-II Irving interface | **frozen hostile/source PASS by G437/G438** |
| Post-direct Route119 residual | **closed, worst `135/136`** |
| Strict Route119 corridor | **FULLY CLOSED** |
| `S=17/33` / `T=9/17` route-definition collars | **not promoted; endpoint normalization pending** |
| Need for a new `Q^{-1/36}` theorem in strict Route119 | **removed** |
| Goldbach conjecture | **OPEN** |

## Goldbach

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

G439 closes only the ordinary-central Route119 theorem interface. It does not address the separate centered/fixed-target residual families elsewhere in the project.
