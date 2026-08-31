# G604 RESULT — hostile duplicate of the U1 equality prime-residual component

Date: 2026-08-31  
Durable child: `goldbach-g604-260831`  
Logical session: `s_c8206d8d1e723520c84c21c1`

## Verdict

**REPAIR.**

G604 independently confirms the entire **prime-residual geometry and raw support gain** claimed by G597:

\[
\boxed{
\mathcal I_{n,k}^{r\text{-prime},\ne0}
\ll_k
P\,L^{-4}\,\log\log N,
\qquad L=\log N,
}
\]
for one normalized compact equality cell, fixed prime `n~P`, and fixed nonzero bounded shift `k`. It also independently proves that on the prime-residual component the full `k=0` proportional Gram collapses to the literal diagonal.

Thus the arithmetic mechanism is real:

- two giant-prime linear forms contribute the dimension-two Selberg factor `L^{-2}`;
- the two energy copies of the physical residual restriction `r~R prime` contribute another `L^{-2}`;
- no residual prime-density logarithm is canceled by the singular series;
- the exact one-count restriction has no factorization multiplicity;
- after positivity the prime residual Möbius signs are constants and no sign cancellation is reused.

However G604 does **not** certify G597's stronger final sentence that the fully restored physical component is already deleted. Route262/G591 explicitly classify the `L^{-2}` two-prime sieve factor as a **raw/per-cell support gain** and warn that full Route125 equality restoration carries fixed logarithmic costs which are not numerically frozen at this interface. Parameterizing the total additional **energy-level** restoration cost by

\[
L^{B_{\rm rest}},
\]
G604 obtains the exact threshold

\[
\boxed{B_{\rm rest}<2}
\]
for the prime-residual component to be `o(N/L)` after the inherited equality energy-to-linear square root.

Indeed

\[
\mathcal E_{\rm prime}^{cent}
\ll Q_0P\,L^{-4+B_{\rm rest}+o(1)}
\]
implies

\[
|\mathcal U_{\rm prime}|
\ll N\,L^{-2+B_{\rm rest}/2+o(1)},
\]
and this is `o(N/L)` exactly when `B_rest<2` by a fixed margin (or by an equivalent stronger little-oh statement at the boundary).

The permitted hostile-certified Routes253/262 do not numerically prove `B_rest<2`. This is also consistent with Route265, which labels the G597 deletion a **candidate requiring a full restoration/energy-to-linear audit**, and with Route274, which says the complete equality log normalization has not yet been duplicated for this component.

Therefore G604's final classification is:

\[
\boxed{
\text{G597 raw }L^{-4}\text{ mechanism: PASS;}
\qquad
\text{unconditional normalized deletion: REPAIR / pending }B_{rest}<2.
}
\]

The general squarefree-residual equality nucleus remains open. Binary Goldbach remains **OPEN**.

---

## 1. Equality geometry

Work on one fixed adversarial even `N` and one compact strict cell

\[
\frac9{16}<\beta<\frac7{12},
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\qquad
H=N^{\beta-1/2}.
\]
At exact U1 equality,

\[
R=N^{2\beta-1}=H^2,
\qquad
G=N^{3/2-2\beta},
\]
and

\[
\boxed{R=H^2},\qquad
\boxed{RG=Q_0},\qquad
\boxed{HRG=P}.
\tag{1.1}
\]
The useful fixed-power separations include

\[
R>H,\qquad G>H,\qquad G>HR
\tag{1.2}
\]
throughout every compact strict substrip.

Routes253/262 give the centered bounded-shift incidence

\[
\boxed{
h_2r_1p_1-h_1r_2p_2=kn,
}
\tag{1.3}
\]
where `n~P` is prime, `p_i~G` are the giant primes, `r_i~R` are the physical residuals, and actual compact support has `k=O(1)`.

G604 restricts the physical residual component to

\[
\boxed{r\asymp R\text{ prime}.}
\tag{1.4}
\]
Both energy copies therefore have prime residuals `r_1,r_2`.

---

## 2. Zero shift is exactly literal diagonal

Set `k=0` in (1.3):

\[
h_2r_1p_1=h_1r_2p_2.
\]
Because `G>HR`, the standard Route253 argument forces

\[
p_1=p_2.
\]
Hence

\[
h_2r_1=h_1r_2.
\tag{2.1}
\]
Now `r_i~R=H^2>H>=|h_j|`. If `r_1\ne r_2`, the prime `r_1` divides `h_1r_2`; since it is distinct from `r_2`, it would divide `h_1`, impossible by size. Thus

\[
r_1=r_2,
\]
and (2.1) gives

\[
h_1=h_2.
\]
Therefore

\[
\boxed{
(k=0,\ r_i\text{ prime})
\Longrightarrow
(h_1,r_1,p_1)=(h_2,r_2,p_2).
}
\tag{2.2}
\]

This is stronger than the general Route253 proportional classification. The geometric zero-shift projector on the prime-residual component is precisely the literal second-moment diagonal.

**Classification:** `proved_lemma`.

---

## 3. Nonzero shift gcd collapse sharpens to the material gcd

Let `k\ne0` and define

\[
g=(h_2r_1,h_1r_2).
\tag{3.1}
\]
Route262 proves

\[
g\mid k.
\tag{3.2}
\]
Because `r_i~R` are much larger than bounded `k`, (3.2) rules out

\[
r_1=r_2;
\]
otherwise their common prime would divide `g` and hence `k`. Thus

\[
\boxed{r_1\ne r_2.}
\tag{3.3}
\]
Since each prime residual exceeds both material frequencies, `r_1` cannot divide `h_1` or `h_2`, and similarly for `r_2`. For distinct prime residuals this gives the exact identity

\[
\boxed{
(h_2r_1,h_1r_2)=(h_1,h_2)=g,
\qquad g\mid k.
}
\tag{3.4}
\]

Divide (1.3) by `g` and write

\[
A=\frac{h_2r_1}{g},
\qquad
B=\frac{h_1r_2}{g},
\qquad
C=\frac{k}{g}n.
\]
Then

\[
\boxed{Ap_1-Bp_2=C},\qquad (A,B)=1.
\tag{3.5}
\]
On nonempty support the standard local argument also gives

\[
\boxed{(AB,C)=1.}
\tag{3.6}
\]
The two giant primes are distinct for `k\ne0`.

**Classification:** `proved_lemma`.

---

## 4. Two-linear-form Selberg sieve

Given one integer solution to (3.5), all solutions have the form

\[
p_1=u+Bt,
\qquad
p_2=v+At.
\tag{4.1}
\]
Keeping the prime coordinate with the larger slope and enlarging the other physical interval gives a containing `t` interval of length

\[
T\ll
\frac{Gg}{R\max(|h_1|,|h_2|)}.
\tag{4.2}
\]
The shortest scale remains a fixed power because

\[
\frac{G}{HR}=N^{3-5\beta}
\ge N^{1/12+o(1)}
\tag{4.3}
\]
at the hostile top.

### Primary source

The positive sieve input was read directly from:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

Relevant source points inspected directly from the cached PDF:

- Theorem 1 (Selberg), source page 101;
- the twin-prime dimension-two calculation, pp.128--151;
- the prime-in-short-interval/AP upper-bound discussion, p.121, whose `q=1` case gives the needed dyadic prime upper count.

Cached primary PDF SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

### Exact local factor

For a sieve prime `ell`, the two affine forms have two distinct roots generically and one root when `ell|ABC`. Hence the dimension-two singular product is

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2},
}
\tag{4.4}
\]
so

\[
\mathfrak S(A,B,C)\ll\log\log N.
\tag{4.5}
\]
The large residual primes `r_1,r_2` merely contribute local multipliers `1+O(1/R)` and do not consume a factor `L`.

Therefore, for fixed `h_i,r_i,n,k`,

\[
\#\{(p_1,p_2)\}
\ll
\frac{Gg}{R\max(|h_1|,|h_2|)}
\frac{\log\log N}{L^2}.
\tag{4.6}
\]

**Classification:** `literature-dependent upper sieve` plus `proved_lemma` local verification.

---

## 5. The two residual prime-density logarithms really survive

For the prime-residual component,

\[
\#\{r\asymp R:r\text{ prime}\}
\ll \frac{R}{\log R}
\asymp \frac RL
\tag{5.1}
\]
uniformly on compact beta cells because

\[
\log R=(2\beta-1)L
\]
with fixed positive upper/lower constants.

The residual restriction is physical one-count support. There is no factorization multiplicity for `J=1`. Also

\[
\mu(r_1)\mu(r_2)=(-1)(-1)=1
\]
after opening the positive energy, so G604 claims **no** residual Möbius cancellation after this point.

From (4.6), summing the residual primes and material frequencies yields

\[
\sum_{h_1,h_2}rac1{\max(|h_1|,|h_2|)}\ll H,
\tag{5.2}
\]
therefore

\[
\begin{aligned}
\mathcal I_{n,k}^{r\text{-prime},\ne0}
&\ll_k
\frac{G\log\log N}{R L^2}
\left(\frac RL\right)^2
H\\
&=
\frac{GHR\log\log N}{L^4}\\
&=
\boxed{
\frac{P\log\log N}{L^4}.
}
\tag{5.3}
\end{aligned}
\]

Thus the raw arithmetic incidence has the exact four-log density architecture:

\[
\boxed{
L^{-2}_{p_1,p_2}
\times
L^{-1}_{r_1}
\times
L^{-1}_{r_2}
=
L^{-4}.
}
\tag{5.4}
\]

No singular-series factor or one-count multiplicity destroys either residual density logarithm.

**Classification:** `proved component support bound` conditional only on the cited classical upper-sieve input.

---

## 6. Energy-to-linear conversion and the exact missing normalization condition

The inherited equality conversion has the critical scale

\[
|\mathcal U|
\ll
\frac{Q_0}{\sqrt H}\,\mathcal E^{1/2},
\tag{6.1}
\]
with baseline

\[
\mathcal E\asymp Q_0P
\tag{6.2}
\]
returning

\[
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=Q_0^2=N.
\tag{6.3}
\]

If (5.3) transfers to the completely restored centered energy with no fixed logarithmic loss beyond `L^{o(1)}`, then

\[
\mathcal E_{\rm prime}^{cent}
\ll Q_0P L^{-4+o(1)}
\tag{6.4}
\]
and (6.1) gives

\[
|\mathcal U_{\rm prime}|
\ll N L^{-2+o(1)}=o(N/L).
\tag{6.5}
\]
This is the mechanism asserted by G597.

But Route262/G591 explicitly warns that its Selberg factor is a raw/per-cell support gain and that complete equality restoration contains fixed logarithmic budgets. Introduce one exact bookkeeping parameter:

\[
\boxed{
\text{complete energy-level restoration overhead}=L^{B_{\rm rest}+o(1)}.
}
\tag{6.6}
\]
Then the rigorously justified implication from the raw support is only

\[
\mathcal E_{\rm prime}^{cent}
\ll
Q_0P L^{-4+B_{\rm rest}+o(1)},
\tag{6.7}
\]
so

\[
\boxed{
|\mathcal U_{\rm prime}|
\ll
N L^{-2+B_{\rm rest}/2+o(1)}.
}
\tag{6.8}
\]

Consequently

\[
\boxed{
|\mathcal U_{\rm prime}|=o(N/L)
\quad\text{is certified whenever}\quad
B_{\rm rest}<2
}
\tag{6.9}
\]
by a fixed positive margin. Equivalently, Route253's energy target

\[
Q_0P L^{-2-2\eta}
\]
is reached if

\[
B_{\rm rest}\le 2-2\eta
\]
for some fixed `eta>0`.

The Routes253/262 input record does not freeze `B_rest` numerically below `2`. Therefore (6.4), and hence the unconditional physical deletion claim, is not yet a theorem from those inputs alone.

**Classification:** exact normalization ledger; unconditional deletion remains `open` pending restoration audit.

---

## 7. Deliberate post-provisional comparison with G597 / Route265 / Route274

Before deliberate unblinding G604 froze `PROVISIONAL.md` read-only at

`2d0582537327457206986d6190f8df15e5467b1acf322a20be4b5997afd4d3de`.

There was one blindness defect: an earlier over-broad synthesis search accidentally printed a **single Route270 status line** mentioning the G597 headline. No proof details or G597 artifact were opened then. Because that contamination occurred before the provisional, G604 does not claim a perfect strict-blind certificate. The complete independent derivation was nevertheless written before deliberate opening of G597/Route265/Route274.

After the freeze:

- G597 RESULT SHA-256 `8e1d235a6b8aa27aa40972a5338ee6eab21d3745f18f9a0f7f5408060875983e` was opened;
- Route265 SHA-256 `b7d7070bb97fbb84d27c4589735a896716bba757f6092ce6b3bd5a101f0ecd70` was opened;
- Route274 SHA-256 `e3af2b4e85b44af08e161d70c5473b6041d1981b812741eb5aba79f58a01f4a5` was opened.

### Agreement

G597 and G604 agree on:

- `k=0` becoming literal diagonal;
- `k\ne0` forcing distinct residual primes;
- the exact gcd simplification to `(h_1,h_2)|k`;
- the two-linear-form Selberg sieve;
- two residual prime-density factors;
- raw `P L^{-4+o(1)}` centered support.

### Repair

G597 then states

\[
\mathcal E_{h,r\text{-prime}}^{cent}\ll Q_0P L^{-4+o(1)}
\]
as a normalized consequence and classifies the physical component as deleted.

Route265 is more cautious: it explicitly says the claim remains a candidate until a **full restoration/energy-to-linear audit** verifies that no pre-existing equality log budget spends the two extra residual-density logarithms. Route274 repeats that the complete equality log normalization has not yet been duplicated for this component.

G604 agrees with the parent caution and therefore repairs G597's final classification:

\[
\boxed{
\text{raw/support claim PASS; normalized deletion requires proving }B_{rest}<2.
}
\tag{7.1}
\]

---

## 8. Exact diagnostics

`outputs/G604/CHECKER.py` verifies only finite algebraic diagnostics:

- equality exponent identities;
- 181,344 toy zero-shift tuples under prime-residual size hypotheses, all literal diagonal;
- 66,120 exact identities
  \[
  (h_2r_1,h_1r_2)=(h_1,h_2)
  \]
  for distinct prime residual toy states;
- the logarithmic equivalence
  \[
  -2+B_{rest}/2<-1\iff B_{rest}<2.
  \]

Finite checks are diagnostic only and are not evidence for the infinite sieve estimate.

---

## 9. Provenance

Pre-provisional / permitted project inputs:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G604 task: `a427afc025dbe351e62d85be3aab520111972e59a8456d7603048e31f3da068b`;
- Route253: `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route262: `2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e`;
- G562: `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G575: `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G590: `11d181f22644922f59e59010e1d6b5e0e5f179dfc03c63a18c0d7e1b2fd5007e`;
- G591: `5442ffed8ca0111cd1e8699f32968a9f980e473e4dbaf05897c0886bb8a381d0`.

Primary positive source, read directly:

- Vaughan Selberg-sieve PDF: `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Post-provisional comparison:

- G597 RESULT: `8e1d235a6b8aa27aa40972a5338ee6eab21d3745f18f9a0f7f5408060875983e`;
- Route265: `b7d7070bb97fbb84d27c4589735a896716bba757f6092ce6b3bd5a101f0ecd70`;
- Route274: `e3af2b4e85b44af08e161d70c5473b6041d1981b812741eb5aba79f58a01f4a5`.

No withdrawn/corrected source is used positively. No target average is introduced. No Lean/lake command was run. No push was performed.

---

## 10. Final classification table

| Claim | G604 verdict |
|---|---|
| prime-residual zero shift is literal diagonal | **PROVED / PASS** |
| nonzero residual primes are distinct | **PROVED / PASS** |
| `g=(h_1,h_2)|k` | **PROVED / PASS** |
| arbitrary-slope two-linear-form local sieve geometry | **PROVED / PASS** |
| dimension-two giant-prime factor `L^-2` | **LITERATURE / PASS** |
| both residual prime-density factors survive | **PROVED SUPPORT LEDGER / PASS** |
| singular factor consumes a residual prime log | **NO** |
| raw centered support `P L^-4+o(1)` | **PROVED COMPONENT SUPPORT / PASS** |
| G597's normalized `Q_0P L^-4+o(1)` follows automatically | **NO / REPAIR** |
| exact sufficient restoration condition | **`B_rest<2`** |
| current Routes253/262 certify `B_rest<2` | **NO** |
| physical prime-residual equality deletion | **CONDITIONAL / PENDING FULL NORMALIZATION AUDIT** |
| arbitrary squarefree equality residual | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The prime-residual idea is mathematically substantive and survives hostile replay at the exact point where it is strongest:

\[
\boxed{
\text{prime residual on both energy copies}
+\text{two giant-prime Selberg sieve}
\Longrightarrow
P L^{-4+o(1)}\text{ raw centered support}.
}
\]

What remains to promote it from a strong candidate component deletion to a proved physical deletion is not new number theory; it is a **complete equality restoration audit proving that the energy-level logarithmic overhead is strictly less than two powers of `L`**, or an equivalent directly normalized derivation.

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]
