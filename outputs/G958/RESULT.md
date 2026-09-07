# G958 RESULT — hostile source/interface audit of G901

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N`.
Audited candidate: current unfinished `outputs/G901/RESULT.md`, SHA-256 `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`.
Goldbach status: **OPEN**.

## Executive verdict

\[
\boxed{\textbf{REPAIR — NOT PASS VERBATIM, NOT FAIL}}
\]

G901's current writeup is not source-legal as written. Three hostile defects are real:

1. its claimed **"complete exact"** multi-Buchstab source polytope is false: the displayed parametrization allows residual well-factorable mass only in `Q_1,Q_3`, and misses literal legal Lichtman cells in which a residual factor is combined with an exposed prime inside `Q_2`;
2. the second Buchstab layer is physically `S(A_{\ell p},p)`, so the residual upper-sieve coefficient depends on the moving prime `p`; G901 applies Lichtman Proposition 5.2 before freezing that dependence;
3. its statement that the old level `vartheta(s)` covers the full second-Buchstab family over the whole useful first-layer range ignores the fixed source epsilon shrink near the open endpoint `s=19/96`, where the principal margin `vartheta(s)-3s` tends to zero.

None of these defects kills the actual numerical improvement.

The repair is local and explicit:

- downgrade G901's finite polytope from a claimed complete legal set to a **sufficient legal sub-union**;
- apply the second Buchstab identity only on the compact first-prime cells used for the gain; all other first-layer cells retain the frozen G856 one-stage estimate;
- split the moving second prime into logarithmically short multiplicative packets, freeze its residual sieve cutoff downward and the residual level at the packet top, and pay an arbitrary-log error;
- use a fixed literal source level shrink
  \[
  \vartheta^- = \vartheta-10^{-8}
  \]
  corresponding to source epsilon `5*10^-10`;
- replace G901's endpoint-touching triangle by a strict rational compact core with inward margin `10^-7`.

A self-contained directed interval certificate on that repaired core proves

\[
E_{2,\mathrm{repair}}
>9.7896522434271348\times10^{-6}.
\]

Frozen G856 gives

\[
K_{856}(1.7510548)-1.9728
<9.1399187671\times10^{-6}
<9.14\times10^{-6}.
\]

Hence even against the simpler exact rational cap `9.14e-6`,

\[
\boxed{
E_{2,\mathrm{repair}}-9.14\times10^{-6}
>6.496522434271348\times10^{-7}>0.
}
\]

Therefore the hostile conclusion is:

> **G901 itself requires repair, but Proposition `(1+1.7510548)` survives after the explicit repairs below from the stated frozen project inputs and the literal primary-source interfaces.**

This is a repaired project theorem, not a certification of every statement in G901 and not a proof of binary Goldbach.

---

## 1. Evidence gate and provenance

G958 is not STRICT BLIND; its task explicitly requires auditing G901.

At the final G958 gate the audited G901 file remains unfinished:

- SHA-256: `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`;
- Windows attributes: `Archive`, not read-only;
- no `outputs/G901/RESULT.sha256` sidecar.

Thus G901 is treated as the **candidate under audit**, not as a frozen dependency.

Frozen/hash-valid positive project inputs re-read or re-hashed by G958 are:

- G851 repaired Proposition 4.5^R: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G854 fixed-target deweighting/terminal cleanup: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`;
- G855 scalar/count/sign/normalization gate: `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`;
- G856 full-support old coefficient theorem: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G894 endpoint/support hostile repair: `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`.

No unfinished sibling is promoted.

---

## 2. Primary/current source gate

### 2.1 Lichtman

Primary archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The main member `primesAPGold2.tex` was read directly. The load-bearing convolution proposition is the source proposition labelled `proposition:MainProp` (compiled Proposition 5.2). In exponent notation, with source-convolution short exponent `nu`, modulus exponents `(A,B,C)`, and spectral exponent

\[
\kappa=\frac7{32},
\]

its four principal conditions are

\[
A<\nu,
\tag{L1}
\]

\[
2\nu+B+2C<1,
\tag{L2}
\]

\[
\kappa+\nu+A+5B+2C<2,
\tag{L3}
\]

\[
2\kappa(\nu+C-B)+\nu+A+5B+2C<2.
\tag{L4}
\]

The statement itself is uniform in the residue through

\[
\sup_{0<|a|<x^{1+\varepsilon}},
\]

so the fixed growing Goldbach residue is literal when local `x=N^{1+o(1)}`.

The source anatomy function is

\[
\vartheta_\alpha(t)
=\min\left\{
\frac{1+t}{2},
\frac{1-(3/2-2\theta)t}{1+\theta},
1-\frac{\alpha\theta+3t}{2}
\right\}.
\]

At `alpha=1`, `theta=7/32`,

\[
\boxed{
\vartheta(t)=
\min\left\{
\frac{1+t}{2},
\frac{32-34t}{39},
\frac{57}{64}-\frac{3t}{2}
\right\}.}
\tag{2.1}
\]

The source also states that the modified Iwaniec upper/lower linear-sieve weights have the same sieve bounds and are well-factorable.

### 2.2 Maynard and the two-large fallback

Primary preserved text:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

The proof of Maynard Proposition 5.2 was read directly. It truncates divisor-bounded coefficients, separates both large variables into arbitrary intervals, and introduces separate smooth factors. The source's displayed one-log variant therefore extends by the same two-variable Abel/smooth-factor step to the two physical Heath--Brown logarithms used in frozen G851.

### 2.3 Linear-sieve functions

Primary published text:

`outputs/G900/sources/matomaki_zuniga_2405.19063.txt`

SHA-256:

`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

It gives

\[
(sF(s))'=f(s-1),\qquad
(sf(s))'=F(s-1),
\]

with

\[
f(s)=\frac{2e^\gamma}{s}\log(s-1)
\qquad(2\le s\le4).
\]

Thus for

\[
\phi=f/(2e^\gamma),\qquad \Phi=F/(2e^\gamma),
\]

one has

\[
(u\phi(u))'=\Phi(u-1),
\]

and for `3<u<=5`,

\[
\boxed{
\Phi(u)=
\frac{1+\displaystyle\int_2^{u-1}\frac{\log(t-1)}t\,dt}{u}.}
\tag{2.2}
\]

### 2.4 Runbo Li

The published 2026 Mathematical Reports theorem is used only through the already-audited frozen chain:

\[
D_{1,2}(N)
\ge1.9728\,C(N)\frac{N}{(\log N)^2}
\]

for every sufficiently large fixed even `N`.

Targeted current-status checks on 2026-09-01 found the Lichtman arXiv record, Maynard Memoirs AMS 306 (2025), Matomäki--Zuniga Alterman MPCPS 179 (2025), and Runbo Li Mathematical Reports 28(78) (2026) records current. No correction/withdrawal affecting the imported interfaces surfaced. This is a targeted public-status check, not a claim about unpublished private corrections.

---

## 3. Exact hostile failure of G901's claimed complete polytope

G901 defines a multi-Buchstab polytope by assigning exposed primes to `Q_1,Q_2,Q_3` while splitting all residual well-factorable exponent only between `Q_1` and `Q_3`. That construction is source-legal as a sufficient family, but it is not complete.

There is a counterexample inside the physical first-prime range.

Take

\[
s=\frac{14}{125}=0.112,
\qquad
\Theta=\frac{1+s}{2}=\frac{139}{250},
\qquad
\nu=\frac1{50}.
\tag{3.1}
\]

The residual exponent is

\[
R=\Theta-s=\frac{111}{250}.
\]

Well-factor the residual modified sieve modulus as

\[
d=d_2d_3,
\qquad
\log_x d_2=\frac1{20},
\qquad
\log_x d_3=\frac{197}{500}.
\]

Put the exposed prime together with `d_2` into `Q_2`, and put `d_3` in `Q_3`. Then

\[
A=0,
\qquad
B=\frac{81}{500},
\qquad
C=\frac{197}{500},
\qquad
A+B+C=\Theta.
\tag{3.2}
\]

All four conditions (L1)--(L4) are strict. In particular

\[
2\nu+B+2C
=\frac{99}{100}<1.
\]

The remaining two left sides are also strictly below `2` (checked exactly in `checker.py`). The coefficient remains 1-bounded: after cutoff freezing, every prime of `d_2` is below the exposed prime, so the exposed prime is uniquely recovered as the largest prime factor of the combined `Q_2` factor.

Now test G901's restricted parametrization.

- If the exposed prime is in `Q_1`, then `A>=s>nu`, violating (L1).
- If it is in `Q_2`, write residual `Q_1` exponent as `r`. Then (L1) gives `r<nu`, but (L2) gives
  \[
  r>\frac{2\nu+s+2R-1}{2}=\nu,
  \]
  impossible.
- If it is in `Q_3`, (L1) again gives `r<nu`, while (L2) gives
  \[
  r>\frac{2\nu+2(R+s)-1}{2}
  =\frac{19}{250}>\nu,
  \]
  impossible.

Therefore

\[
\boxed{\text{G901's claimed complete legal polytope equality is false.}}
\tag{3.3}
\]

This is a **statement-level repair**, not a fatal obstruction. The actual gain uses a particular legal assignment with `Q_2=ell p` and residual factors in `Q_1,Q_3`; that cell is contained in G901's sufficient sub-union.

---

## 4. Actual strong two-prime facet: PASS

Let

\[
t=s+v,
\qquad
Q_2=\ell p\asymp x^t.
\]

At principal-exponent level use

\[
A=\nu,
\qquad
B=t,
\qquad
C=\Theta-t-\nu.
\tag{4.1}
\]

Substitution into (L2) gives

\[
2\Theta-t<1
\iff
\Theta<\frac{1+t}{2}.
\]

Substitution into (L3) gives

\[
\kappa+3t+2\Theta<2
\iff
\Theta<\frac{57}{64}-\frac{3t}{2}.
\]

Finally (L4) gives

\[
2(1+\kappa)\Theta+(3-4\kappa)t<2,
\]

hence with `kappa=7/32`,

\[
\Theta<\frac{32-34t}{39}.
\]

Thus the literal principal source boundary is exactly

\[
\boxed{\Theta<\vartheta(t).}
\tag{4.2}
\]

So G901's key structural observation survives hostile re-derivation: on a source-legal two-prime cell, the product `ell p` may indeed exploit the stronger anatomy level `vartheta(s+v)`.

---

## 5. Literal source epsilon and strong-cell margins

Use the same repaired hierarchy as frozen G851, now with the explicit choices

\[
\lambda:=10^{-8},
\qquad
\varepsilon:=\frac{\lambda}{20}=5\times10^{-10},
\qquad
\Theta^-:=\vartheta(t)-\lambda.
\tag{5.1}
\]

Take a medium Heath--Brown variable `x^nu` and set

\[
Q_1=x^{\nu-2\varepsilon},
\qquad
Q_2\asymp x^t,
\qquad
Q_3=x^{\Theta^- -t-\nu+2\varepsilon}.
\tag{5.2}
\]

The frozen G851 algebra applies literally with `s` replaced by `t`:

- (L1) has a fixed epsilon margin;
- (L2) has `28 epsilon` reserve relative to the source requirement;
- (L3) has `22 epsilon` reserve;
- (L4) has `(23+36*7/32) epsilon` reserve.

On the repaired core below,

\[
t\le\frac{25}{128}-10^{-7},
\]

so the residual `Q_3` positivity margin at the worst medium exponent is larger than `0.069` (`checker.py`).

The no-medium fallback is at least as easy: the total modulus is below the anatomy maximum

\[
\frac{153}{256},
\]

while the two-large-variable source threshold has the raw reserve

\[
\boxed{
\frac23-\frac{153}{256}
=\frac{53}{768}>0.}
\tag{5.3}
\]

Hence the actual strong source cell and its no-medium complement PASS with literal fixed source margins.

---

## 6. Second moving cutoff: real gap and exact repair

The physical second Buchstab identity contains

\[
S(A_{\ell p},p).
\]

Before repair, the residual upper linear-sieve coefficient is supported on primes below the moving `p`. Therefore that coefficient depends on the same `p` that G901 places into a Lichtman source modulus factor. Proposition 5.2 does not literally state an estimate for such a coupled coefficient.

### 6.1 Packet freeze

Partition every second-prime dyadic range into multiplicative packets

\[
Y<p\le Y(1+\eta_B),
\qquad
\eta_B=(\log x)^{-B}.
\tag{6.1}
\]

Then

\[
S(A_{\ell p},p)\le S(A_{\ell p},Y),
\tag{6.2}
\]

which is the correct direction because the positive second layer is to be **upper**-bounded before subtraction.

Freeze the residual sieve level at the packet top as well. The resulting residual coefficient is independent of the running `p`, while every residual prime is

\[
r<Y<p<\ell.
\]

Thus:

- `ell,p` are uniquely recoverable from `ell p d` as the two largest physical prime factors;
- if `p` is combined with a residual well-factorable factor in `Q_1` or `Q_3`, it is uniquely recoverable as that source factor's largest prime;
- all resulting source coefficient arrays are 1-bounded.

### 6.2 Freezing error

Buchstab gives the exact nonnegative difference

\[
S(A_{\ell p},Y)-S(A_{\ell p},p)
=
\sum_{Y\le r<p}S(A_{\ell p r},r).
\tag{6.3}
\]

Discard the final sifting condition by positivity. The same fixed-box counting used in frozen G851 gives

\[
\#A_{\ell p r}
\ll \frac{x}{\ell p r}+1.
\tag{6.4}
\]

Within one packet, summing the first term of (6.4) costs `O(eta_B^2 x)`; the `+1` term costs

\[
O(\eta_B^2 x^{s+2v}).
\]

There are `O(eta_B^{-1})` packets per dyadic second-prime range. On the gain core `v<s` and `s<0.115`, hence

\[
s+2v<3s<0.35.
\]

After all fixed/polylogarithmic restoration,

\[
E_{p\text{-freeze}}
\ll
\eta_B x(\log x)^{O(1)}
+x^{0.35+o(1)}.
\tag{6.5}
\]

Choosing `B` after the requested error exponent gives

\[
\boxed{E_{p\text{-freeze}}=O_A(x(\log x)^{-A}).}
\tag{6.6}
\]

The packet-top level shift is `O(eta_B/log x)` in exponent coordinates. On the strict compact core the upper-sieve functions are uniformly continuous, so this contributes `o(1)` to the normalized coefficient.

Therefore the missing moving-`p` interface is completely repairable and costs no fixed main coefficient.

---

## 7. Old-level second-stage coverage: repair the quantifier

For a first exposed prime `ell~x^s`, the old total level is `vartheta(s)`. G901 says it covers all physical second primes throughout the full useful first-layer range because

\[
\vartheta(s)-s>2v.
\tag{7.1}
\]

At principal level this follows from `v<s` and `vartheta(s)>3s`. But at the open endpoint `s=19/96`, the margin tends to zero; a literal fixed source shrink cannot be ignored uniformly there.

The numerical improvement does not need this global statement.

**Repair:** second-Buchstab-expand only the compact first-prime cells used for the new gain. Every other first-layer cell remains exactly at the frozen G856 one-stage estimate.

On those compact cells, even allowing every physical second prime `v<s`, the worst old-level margin after the literal source shrink is

\[
\vartheta(s)-s-2v-10^{-8}
>
\vartheta(s)-3s-10^{-8}.
\]

At the largest repaired `s`, `checker.py` gives the exact lower bound

\[
\boxed{
\vartheta(s)-3s-10^{-8}
\ge\frac{42578273}{200000000}
=0.212891365.}
\tag{7.2}
\]

So every second prime occurring in the Buchstab identity of every **expanded** first-layer cell has an old-level upper transfer with enormous fixed room.

This is exactly the consistency needed for the recurrence: no second-prime subfamily is discarded in a cell where the second Buchstab identity is used.

---

## 8. Sign-safe nested coefficient: PASS

For a positive first Buchstab layer,

\[
S(A_\ell,\ell)
=
S(A_\ell,z)
-
\sum_{z\le p<\ell}S(A_{\ell p},p).
\tag{8.1}
\]

To lower-bound the first layer:

1. lower-sieve `S(A_ell,z)`;
2. upper-sieve every positive second term;
3. subtract those upper bounds.

A stronger two-prime source level lowers the second-stage upper-sieve function, so it increases the first-layer lower bound. The whole first layer is globally subtracted in the bad-semiprime upper bound, so the final coefficient decreases.

The packet freeze (6.2) merely replaces a second term by a slightly larger positive upper target before that subtraction; the extra loss is the positive error (6.3), which is explicitly bounded in (6.6).

No Möbius/Heath--Brown sign erased inside a positive discrepancy norm is reused afterwards.

**Verdict on nested signs:** PASS after the explicit packet-freeze sentence.

---

## 9. Exact coefficient recurrence

With

\[
d_s=\vartheta(s)-s,
\qquad
H(v)=\frac{\phi(d_s/v)}v,
\]

(2.2) gives

\[
H'(v)
=-\frac1{v^2}
\Phi\left(\frac{d_s-v}{v}\right).
\tag{9.1}
\]

Thus the old second-stage upper terms reassemble the direct one-stage lower-sieve coefficient on every expanded first-layer cell.

Define, before source shrink,

\[
u_0(s,v)
=\frac{\vartheta(s)-s-v}{v},
\qquad
u_1(s,v)
=\frac{\vartheta(s+v)-s-v}{v}.
\tag{9.2}
\]

The incremental gain density is

\[
\boxed{
\frac{\Phi(u_0)-\Phi(u_1)}{s v^2}.}
\tag{9.3}
\]

On the first anatomy branch,

\[
\vartheta(s)=\frac{1+s}{2},
\qquad
\vartheta(s+v)=\frac{1+s+v}{2},
\]

so

\[
u_1=u_0+\frac12.
\tag{9.4}
\]

With the literal common total-level shrink `lambda=10^-8`, both arguments are shifted by exactly `-lambda/v`; their separation remains `1/2`.

---

## 10. Strict repaired compact core

Set

\[
\delta=10^{-7},
\qquad
s_0=\frac19,
\qquad
s_*=\frac{147}{1280},
\qquad
T_0=\frac{25}{128}.
\]

G958 uses only the strict subregion

\[
\boxed{
\begin{aligned}
&s_0+\delta\le s\le s_*-3\delta,\\
&\frac{1-s}{11}+\delta
\le v\le
T_0-s-\delta.
\end{aligned}}
\tag{10.1}
\]

The directed rectangle certificate discards the tiny final triangular tip when a whole rectangle spanning an `s` strip does not fit.

Exact rational checks give:

- the retained core is nonempty;
- `v<s` throughout;
- `s+v<=25/128-delta`, so the first anatomy branch is strict;
- all expanded first-layer cells satisfy the all-second-prime old-level margin (7.2);
- the residual strong source factor has margin `>0.069` at the worst medium exponent;
- for
  \[
  a=\frac{4377637}{2500000}=1.7510548,
  \]
  one has
  \[
  \frac1a<\frac{29}{50}
  \]
  with exact margin approximately `0.00891565`, so the G894 compact endpoint repair is far away;
- the outer `L` break `2/a-1` lies above the retained `s` core.

No source equality face is used.

---

## 11. Independent compact interval certificate

`outputs/G958/cert_compact.py` is self-contained with respect to unfinished G901. It independently implements the elementary formula (2.2), directed composite Simpson integration with an explicit fourth-derivative remainder, and a 64-subinterval proof that `Phi'(u)<0` on `[4,5]`.

It then applies an `8 x 8` rational rectangle lower certificate to (10.1), literally replacing both sieve parameters by their source-shrunk values.

The frozen G856 old excess has certified upper endpoint

\[
9.139918767026566\ldots\times10^{-6}.
\]

G958 deliberately replaces this by the simpler larger exact rational cap

\[
\frac{457}{50000000}=9.14\times10^{-6}.
\tag{11.1}
\]

The new certificate gives

\[
\boxed{
E_{2,\mathrm{repair}}
>9.7896522434271348386\times10^{-6}.}
\tag{11.2}
\]

Therefore

\[
\boxed{
E_{2,\mathrm{repair}}-rac{457}{50000000}
>6.4965224342713483862\times10^{-7}>0.}
\tag{11.3}
\]

The retained exact rectangle area is

\[
\frac{3733805404553}{691200000000000000}
=5.401917541309317\times10^{-6},
\]

using 56 nonempty rectangles.

The original G901 certificate was also rerun and reproduced its original positive margin, but (11.2)--(11.3), not that unfinished script, are the hostile load-bearing numerical certificate.

Thus

\[
K_{\mathrm{repair}}(1.7510548)<1.9728.
\tag{11.4}
\]

---

## 12. Fixed-target implication

Frozen G851/G854/G855/G856/G894 already supply the repaired one-Buchstab distribution theorem, fixed-target cleanup, normalization, endpoint support and old full coefficient. G958 changes only a subset of first-layer cells by a sign-safe stronger second-stage upper estimate.

After (6.6), all new packet/restoration errors are `o(C(N)N/(log N)^2)`. From (11.4), the bad-semiprime coefficient lies below Runbo Li's published fixed-target coefficient `1.9728` by a fixed positive amount.

Hence, for every sufficiently large fixed even `N`, the same count implication as frozen G855 yields a representation

\[
N=P+rq,
\qquad
r\le q^{a-1},
\qquad
a=1.7510548,
\]

with `P,q` prime and `r=1` or prime.

Therefore the repaired project chain establishes

\[
\boxed{\text{Proposition }(1+1.7510548).}
\tag{12.1}
\]

The exact statement accepted by G958 is the **repaired theorem above**, not G901's polytope-completeness claim or its unmodified moving-cutoff prose.

---

## 13. PASS / REPAIR / FAIL ledger

| item | G958 verdict |
|---|---|
| Lichtman four principal facets for actual `Q_2=ell p` strong cell | **PASS** |
| `vartheta(s+v)` principal strong level | **PASS** |
| G901 `complete exact legal polytope` claim | **FAIL as stated; REPAIR to sufficient legal sub-union** |
| omitted legal cell with residual mass in `Q_2` | **EXACT COUNTEREXAMPLE, Section 3** |
| second moving `p` cutoff before source theorem | **REPAIR** |
| packet-freeze direction | **PASS** |
| packet-freeze error | **PASS, arbitrary-log / power-saving** |
| old level covers all second primes on expanded compact first-layer cells | **PASS with huge fixed margin** |
| old level covers the whole open first-layer range with one fixed shrink | **overstrong; not needed** |
| no-medium Proposition-3.2 fallback | **PASS, reserve `53/768`** |
| one-count after second cutoff freeze | **PASS** |
| nested Buchstab sign chronology | **PASS** |
| source endpoint / epsilon shrink | **PASS on strict compact core** |
| original G901 interval certificate rerun | **PASS diagnostically** |
| G958 self-contained repaired compact certificate | **FINITE VERIFIED, positive margin (11.3)** |
| fixed target / normalization / terminal cleanup | **PASS from frozen chain, unchanged** |
| G901 current document verbatim | **REPAIR** |
| repaired Proposition `(1+1.7510548)` | **PASS after repair / hostilely certified in this project chain** |
| binary Goldbach | **OPEN** |

---

## 14. Claim-status ledger

- **refuted:** G901's statement that its residual-`Q_1,Q_3` union is the complete exact source-legal multi-Buchstab polytope.
- **proved_lemma:** the actual `Q_2=ell p` strong transfer has the exact three Lichtman anatomy facets (4.2).
- **proved_lemma:** the second moving cutoff admits the sign-safe logarithmic packet repair with arbitrary-log total error (6.6).
- **proved_lemma:** localizing second Buchstab to the compact gain cells supplies complete old-level coverage for every second prime used in those identities.
- **proved_lemma:** no-medium fallback and physical one-count survive the repairs.
- **finite_verified:** exact rational hostile checker; self-contained compact interval certificate (11.2)--(11.3).
- **literature:** Lichtman/Maynard distribution interfaces, standard published linear-sieve DDE, Runbo Li fixed-target lower theorem.
- **project-hostile-certified after repair:** Proposition `(1+1.7510548)` from the frozen repaired chain plus G958's repairs.
- **open:** optimization of the complete true multi-Buchstab legal set; third/higher Buchstab improvements; binary Goldbach.

---

## Parent-facing conclusion

G958 does **not** approve G901 verbatim. The hostile audit found a real false completeness statement and a real omitted moving-coefficient interface. Both are important enough that the correct formal verdict is **REPAIR**.

But the theorem does not collapse. The numerical improvement uses only one particular two-prime source assignment, and that assignment survives literal re-derivation from Lichtman. The moving second-prime cutoff can be frozen with arbitrary-log loss, the second Buchstab identity can be localized to compact first-prime cells where old-level coverage has more than `0.21` exponent room, and a new strict/source-shrunk interval certificate still leaves more than

\[
6.49\times10^{-7}
\]

of fixed coefficient margin below `1.9728`.

The reusable conclusion is therefore:

> **G958 verdict: REPAIR. Reject G901's “complete exact polytope” and un-frozen second-cutoff wording; accept the explicitly repaired compact two-Buchstab theorem. In the current repaired project chain this hostilely certifies Proposition `(1+1.7510548)`. Binary Goldbach remains OPEN.**
