# G437 RESULT — independent hostile duplicate PASSes the Irving fixed-cofactor Route119 closure

Date: 2026-08-30
Durable child: `goldbach-g437-260830`
Logical session: `s_2675a3087c5ba40bc6c6b050`

## Final classification

\[
\boxed{\textbf{PASS.}}
\]

G437 independently reproduces and hostile-audits the full Route119 Irving fixed-cofactor closure. The complete blind derivation was written to `TRACE.md` and the blind verdict was frozen in `PROVISIONAL.md` **before** G437 read `outputs/G427/*` or Route181.

Frozen blind `PROVISIONAL.md` SHA-256:

`3b7f0558a1f7ddf41d6f7ec89180c29c71a771be9610d07896039257abaa1e2e`.

After unblinding, G427/Route181 agreed with the independently derived mechanism and exponent ledger. No hidden polynomial family loss, source-range mismatch, modulus-dependent Type-II coefficient, conductor failure, or CRT-sign error was found.

The conclusion is:

\[
\boxed{
\text{the entire ordinary-central Route119 residual is deletable at }o(N/\log N).
}
\tag{437.1}
\]

The worst nonzero-frequency exponent is

\[
\boxed{\frac{135}{136}<1.}
\tag{437.2}
\]

This is a project-level local closure only. **Goldbach remains OPEN.**

---

## 1. Starting hostile-certified geometry

Route115/G239 gives the fixed-share ordinary giant-boundary packet with

\[
\frac{17}{33}<S\le T<\frac9{17},
\]

and already deletes

\[
T+\frac{11}{12}S<1.
\]

Thus Route119 is precisely

\[
\boxed{
\frac{17}{33}<S\le T<\frac9{17},
\qquad
T+\frac{11}{12}S\ge1.
}
\tag{437.3}
\]

After distinct-giant-prime gcd extraction and the small nonprimitive phase cancellation, a fixed nonzero Poisson packet has primitive phase

\[
\boxed{
e_q(A\overline{cp}),
}
\tag{437.4}
\]

where

\[
q\asymp Q=N^{T+o(1)},
\qquad
p\asymp x=N^{S+o(1)},
\]

`c=N^{o(1)}` is a fixed small cofactor, and for a fixed material-frequency packet `A` is one literal integer. The fixed Goldbach target `N` is never averaged.

The material frequency range is

\[
H=N^{T+S-1+o(1)},
\]

and Route115's Poisson factor is `H^{-1}`, so restoring all material frequencies changes no fixed power.

---

## 2. Primary Irving source audit

G437 independently inspected A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, primary PDF SHA-256

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

The exact inputs are:

### Theorem 1.1, physical PDF p.2

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\epsilon
\left(
Q^{5/4}x^{5/8}
+Qx^{9/10}
+Q^{7/6}x^{13/18}
\right)Q^\epsilon
\tag{437.5}
\]

for

\[
Q^{2/3}\le x\le Q^{3/2}.
\]

### Lemma 3.2, physical PDF p.6

For arbitrary bounded complex Type-II coefficients and fixed integer `a>0`, for all `L,M,Q>=1`,

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(
QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}
\right)(aQ)^\epsilon.
\tag{437.6}
\]

The primary proof explicitly removes coefficient coprimality with `a` by gcd factorisation at `a^epsilon` cost.

### Lemma 3.4, physical PDF p.10

For Type I (`beta_m=1`),

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\epsilon(LM+Q^{3/2}L)Q^\epsilon.
\tag{437.7}
\]

Irving's Section 4 also explicitly:

- permits divisor-bounded Vaughan coefficients via the epsilon factor;
- uses `U=V<=x^{1/3}`;
- reduces to Type I `L<=U` and Type II `U<=L<=x/U` with `LM\asymp x`;
- removes the Type-II product cutoff by Fourier analysis;
- removes `log p` by partial summation;
- treats prime powers as `O(x^{1/2+epsilon})` before the outer modulus sum.

These are exactly the proof-level properties required below.

---

## 3. Direct Irving Theorem 1.1 genuinely improves Baker

In (437.4),

\[
e_q(A\overline{cp})=e_q((A\bar c)\bar p).
\]

The effective numerator may vary with `q`, but Theorem 1.1 takes a maximum over all primitive numerators. Its range is source-legal throughout Route119 because

\[
\frac ST>
\frac{17/33}{9/17}
=\frac{289}{297}>rac23.
\]

The three restored exponents are

\[
D_1=\frac54T+\frac58S,
\qquad
D_2=T+\frac9{10}S,
\qquad
D_3=\frac76T+\frac{13}{18}S.
\tag{437.8}
\]

Since

\[
\frac ST>\frac{289}{297}>rac{10}{11},\frac{15}{16},
\]

`D2` dominates throughout the corridor. Hence direct Irving deletes

\[
\boxed{T+\frac9{10}S<1.}
\tag{437.9}
\]

The diagonal frontier improves from Baker's `12/23` to

\[
\boxed{10/19}.
\]

At the formal top corner `S=T=9/17`, however,

\[
D_1=135/136,
\qquad
D_2=171/170,
\qquad
D_3=1,
\]

so Theorem 1.1 alone does not close Route119.

---

## 4. Exact fixed-cofactor reciprocity transfer

For a Type-II factorisation `p=lm`, with `(lm,cq)=1`, G437 independently derives

\[
\boxed{
 e_q(A\overline{c lm})
 =e_{cq}(A\overline{lm})
  e_c(-A\bar q\,\overline{lm}).
}
\tag{437.10}
\]

This is an exact CRT identity, not an asymptotic reciprocity approximation.

A finite exact checker verified (437.10), modulo 1, on **39,264** coprime tuples. G427's independently written checker tested a different finite set of 33,120 tuples. The two independent finite checks agree.

---

## 5. Multiplicative-character separation is source-legal

Fix the small cofactor `c` and split

\[
q\equiv r\pmod c,
\qquad(r,c)=1.
\]

Then the second factor of (437.10) is a fixed function on `(Z/cZ)^*`:

\[
F_r(z)=e_c(-A\bar r\bar z).
\]

Multiplicative Fourier inversion gives

\[
F_r(lm)=
\sum_{\chi\bmod c}\widehat F_r(\chi)\chi(l)\chi(m),
\tag{437.11}
\]

with

\[
\sum_\chi|\widehat F_r(\chi)|
\le\sqrt{\varphi(c)}.
\tag{437.12}
\]

Thus residue-class splitting plus all character coefficients costs only

\[
c^{O(1)}=N^{o(1)}.
\]

The character twists preserve the magnitudes of the Vaughan coefficients. Crucially, after fixing `(c,r,chi,A)` the two Type-II coefficient arrays are independent of the varying transformed modulus.

---

## 6. Enlargement from `C=cq` to all transformed moduli loses no power

Set

\[
C=cq.
\]

The physical transformed moduli are a thin subset of `C\asymp cQ`, but after (437.11) each packet is precisely an Irving `W_{A,C}` form with fixed coefficient arrays. Therefore

\[
\sum_{C\in\mathcal C_{\rm phys}}|W_{A,C}|
\le
\sum_{C\asymp cQ}|W_{A,C}|.
\tag{437.13}
\]

There is **no density reciprocal factor**: this is simple enlargement of an `L^1` sum after absolute values.

Coprimality is preserved exactly:

\[
(lm,C)=1\iff(lm,cq)=1,
\]

which is already required for the CRT transfer.

The transformed numerator `A` can share factors with `c`; this is not a problem because Lemma 3.2 has no `(A,C)=1` hypothesis and its proof explicitly handles noncoprime fixed numerators.

---

## 7. The fixed-target conductor is exactly the material-frequency ratio

For one Route115 packet,

\[
A=\frac{n|h|}{s},
\qquad
Q\asymp q_1/s,
\qquad
LM\asymp x.
\]

The transformed modulus scale is `cQ`. Since the physical Poisson length is

\[
D\asymp\frac{n}{xc},
\qquad
H=\frac{q_1}{D},
\]

one gets

\[
\boxed{
\frac{A}{LM\,cQ}
\asymp\frac{|h|}{H}.
}
\tag{437.14}
\]

Thus Irving Lemma 3.2's conductor factor is uniformly harmless over the whole material-frequency range. The small Fourier truncation cushion and `(A cQ)^epsilon` cost can be chosen far below the final fixed margin `1/136`.

This is pointwise in the adversarial fixed `N`; no target averaging is hidden.

---

## 8. Hybrid Vaughan: transform only Type II

A wholesale transformed Theorem 1.3 would twist the Type-I `beta_m=1` structure. G437 therefore confirms the more precise hybrid architecture.

### Type II

Use (437.10)--(437.13) and Lemma 3.2 at modulus scale `cQ`. For `LM\asymp x`, after interchanging the two Type-II variables so that `L>=x^{1/2}`,

\[
\text{Type II}
\ll
N^{o(1)}\left(
 cQxU^{-1/2}
 +(cQ)^{1/2}x^{11/8}
\right).
\tag{437.15}
\]

### Type I

Leave Type I in the original modulus. The varying effective numerator `A\bar c mod q` is absorbed by Lemma 3.4's maximum:

\[
\text{Type I}
\ll
N^{o(1)}(x+Q^{3/2}U).
\tag{437.16}
\]

### Vaughan parameter

The exact cofactor-aware choice is

\[
\boxed{
U=\min\left(x^{1/3},c^{2/3}Q^{-1/3}x^{2/3}\right).
}
\tag{437.17}
\]

At the fixed-power level the second candidate has exponent

\[
\frac{2S-T}{3},
\]

which is positive and at most `S/3` because `S<=T`. At the diagonal the possible `c^{2/3}` subpower factor simply activates the `x^{1/3}` cap; it does not worsen the exponent.

The result is

\[
\boxed{
N^{o(1)}\left(
Q^{1/2}x^{11/8}
+Q^{7/6}x^{2/3}
\right).
}
\tag{437.18}
\]

This reproduces the two useful power terms from Irving's fixed-numerator proof, without making the illegal claim that the entire original prime sum has one fixed numerator modulo `q`.

---

## 9. Hostile exponent audit: `135/136` survives

With

\[
Q=N^T,
\qquad x=N^S,
\]

(437.18) gives

\[
\boxed{
J_1=\frac12T+\frac{11}{8}S,
\qquad
J_2=\frac76T+\frac23S.
}
\tag{437.19}
\]

Moreover

\[
J_1-J_2=\frac{17S-16T}{24}>0
\]

throughout the corridor because

\[
\frac ST>\frac{289}{297}>rac{16}{17}.
\]

Thus `J1` is always the binding exponent. It increases in both variables, so at the formal closed top corner

\[
S=T=\frac9{17}
\]

one gets exactly

\[
\boxed{
J_1=\frac{135}{136}=1-\frac1{136},
\qquad
J_2=\frac{33}{34}=1-\frac1{34}.
}
\tag{437.20}
\]

Hence even the formal top edge has a fixed power margin. The actual Route106 support has `S,T<9/17`, so it is strictly better.

This was independently checked with exact rational arithmetic before unblinding G427.

---

## 10. Full restoration ledger

The following do not alter (437.20):

### Vaughan divisor coefficients and character twists

Irving explicitly absorbs divisor-bounded Vaughan coefficients into the epsilon factor. Fixed Dirichlet-character twists preserve coefficient magnitude.

### Smooth/tensor weights

Route115/G239 already certifies fixed/polylog normalized smooth variation. A standard finite Fourier/Mellin tensor separation on each normalized dyadic compact box makes the Type-II coefficient arrays modulus-independent with total `N^{o(1)}` mass. Prime-only smooth factors are removed by partial summation, exactly as in Irving's proof.

### Prime powers

After the modulus sum their crude size is

\[
Qx^{1/2+\epsilon},
\]

with exponent

\[
T+S/2\le27/34<1.
\]

### Material frequencies

The number of material `h` is `H`, and the Route115 Poisson prefactor is `H^{-1}`. The full frequency family therefore costs no fixed power. The conductor remains controlled uniformly by (437.14).

### Small factors and repeated moduli

All `g,a,c,s`, residue classes, characters, nonprimitive gcds, orientation packets, tensor pieces, dyadic pieces and repeated transformed numerical moduli are handled packetwise at total

\[
R^{O(1)}(\log N)^{O(1)}=N^{o(1)}.
\]

### Exceptional giant primes

G239's hostile-certified conclusions remain unchanged:

- `p_1=p_2` forces a giant divisor of `N` and is power-negligible;
- a giant prime dividing `N` off diagonal gives no central solution;
- a giant prime cannot divide a nonzero material frequency because `H` is shorter than either giant-prime scale.

### Zero mode

Irving is never used for `h=0`. Route115's **corrected** hostile-certified zero theorem, including the surviving mixed `K11` term, gives

\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}),
\]

so

\[
\boxed{Z_0(N)=o(N/L).}
\tag{437.21}
\]

No local zero mode is silently discarded.

---

## 11. Independent checker and unblinding comparison

Before reading G427/Route181, G437 checked:

- **39,264** exact CRT reciprocity tuples;
- exact rational dominance inequalities throughout the corridor;
- top direct values `135/136,171/170,1`;
- top hybrid values `135/136,33/34`;
- the direct diagonal frontier `10/19` versus Baker `12/23`;
- the exact conductor cancellation `A/(LM cQ) ~ |h|/H`;
- Vaughan parameter admissibility at extremal rational cells.

Only after the blind `PROVISIONAL.md` was made read-only and hashed did G437 read Route181 and G427.

Post-unblinding comparison found the same:

- CRT sign and enlarged modulus `cq`;
- direct Irving polygon `T+9S/10<1`;
- multiplicative-character separation;
- Type-II Lemma 3.2 / original-TypeI Lemma 3.4 split;
- hybrid exponents (437.19);
- limiting `135/136` and `33/34`;
- harmless fixed-target conductor;
- zero-mode separation.

G437's independent ledger additionally keeps the cofactor factor `c^{2/3}` explicitly in the Vaughan optimizer (437.17) and reduces the conductor exactly to `|h|/H`; neither changes the fixed-power conclusion.

No correction to G427's final claim is required.

---

## 12. Reusable hostile-certified statement

### Route119 fixed-small-cofactor Irving closure lemma

On any hostile-certified Route115 ordinary-central packet with fixed target `N`, primitive nonzero phase

\[
e_q(A\overline{cp}),
\]

`c=N^{o(1)}`, `Q=N^{T+o(1)}`, `x=N^{S+o(1)}`, and

\[
17/33<S\le T<9/17,
\]

split Vaughan as follows:

1. keep Type I in modulus `q` and apply Irving Lemma 3.4 with its max over the varying primitive numerator;
2. on Type II use the exact transfer
   \[
   e_q(A\overline{clm})=e_{cq}(A\overline{lm})e_c(-A\bar q\overline{lm}),
   \]
   split `q mod c`, multiplicatively Fourier-expand the fixed `c`-periodic factor, enlarge `C=cq` to all `C~cQ`, and apply Irving Lemma 3.2 with fixed integer numerator `A`;
3. use the cofactor-aware Vaughan parameter (437.17).

Then, uniformly over all material frequencies and after restoring every small packet,

\[
\boxed{
E_{\ne0}
\ll
N^{T/2+11S/8+o(1)}
+N^{7T/6+2S/3+o(1)}
\le N^{135/136+o(1)}.
}
\tag{437.22}
\]

Combining this with Route115's already hostile-certified zero mode deletes the entire Route119 ordinary-central block at `o(N/log N)` scale.

## Goldbach status

**OPEN.** G437 closes the Route119 ordinary-central theorem interface; other centered/project residuals remain outside this child.
