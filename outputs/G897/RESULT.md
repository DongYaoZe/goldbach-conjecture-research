# G897 RESULT — independent reconstructed proof of `(1+1.768)` without G856

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Parameter: `a=221/125=1.768`.  
Mode: independent end-to-end reconstruction of the repaired Route407 chain; **G856 is not used**.  
Verdict: **PASS for the internally reconstructed repaired `(1+1.768)` theorem.**  
Original Bado preprint: **REPAIR as written / not promoted verbatim.**  
Binary Goldbach: **OPEN**.

## 1. Executive conclusion

G897 rebuilt the repaired `(1+1.768)` argument from the fixed-target counting bridge, the repaired Bado/Lichtman distribution modules, the exact coefficient calculation, and Runbo Li's published lower bound. The reconstruction deliberately did not use G856's later support extension or optimization.

The decisive observation is that the endpoint needed for `a=221/125` already lies strictly inside the original repaired Proposition 4.5 range:

\[
\tau(a)=\frac{a-1}{a}=\frac{96}{221},
\qquad
\frac{96}{221}-\frac{21}{50}=\frac{159}{11050}>0.
\tag{1.1}
\]

Hence no support enlargement beyond

\[
\frac{21}{50}<\rho<\frac12
\tag{1.2}
\]

is needed to cover the bad-semiprime corridor relevant to `a=221/125`.

After reconstructing the distribution transfer and cleanup, the repaired bad-semiprime count satisfies

\[
B_{221/125}(N)
\le
\left(
\frac{182658044}{92726625}+o(1)
\right)
C(N)\frac{N}{(\log N)^2}.
\tag{1.3}
\]

Runbo Li's published theorem gives, for every sufficiently large even fixed `N`,

\[
D_{1,2}(N)
\ge
\frac{1233}{625}
C(N)\frac{N}{(\log N)^2}.
\tag{1.4}
\]

The exact coefficient gap is

\[
\frac{1233}{625}
-
\frac{182658044}{92726625}
=
\boxed{\frac{1365209}{463633125}}>0.
\tag{1.5}
\]

After the at-most-one `N-p=1` endpoint and the repaired `o(C(N)N/log^2N)` cleanup terms are included, (1.5) forces a representation counted by `D_{1,2}` which is not bad. Therefore, for every sufficiently large even `N`,

\[
N=p+rq,
\qquad p,q\in\mathbb P,
\qquad r=1\text{ or }r\in\mathbb P,
\qquad r\le q^{96/125}.
\tag{1.6}
\]

This is Proposition `(1+221/125)=(1+1.768)`.

The conclusion is an **internal theorem about the repaired reconstruction**, not a declaration that Idriss Olivier Bado's August-2026 preprint is correct verbatim or peer reviewed. The preprint contains genuine local gaps identified by the earlier hostile audits; Route407 uses repaired lemmas instead.

Proposition `(1+1.768)` is strictly weaker than binary Goldbach, so **Goldbach remains OPEN**.

---

## 2. Evidence boundary and no-G856 firewall

The positive repaired modules rechecked by G897 are:

- `G850`: repaired Proposition 4.5^R;
- `G851`: hostile duplicate of Proposition 4.5^R;
- `G852`: exact two-Heath--Brown-log removal;
- `G853`: small-`nu` Type-II endpoint repair;
- `G854`: AP-specific proper-prime-power deweighting and terminal-sieve survivor cleanup;
- `G803`: exact rational numerical certificate;
- `G855`: fixed-target scalar endgame, used only after its previously absent premises are now supplied.

Every one of these `RESULT.md` files was independently checked by G897 to be read-only with a matching `RESULT.sha256` sidecar.

G897 additionally searched these positive-chain files and Route407 for the literal string `G856`; the result was

`NO_G856_REFERENCE_IN_POSITIVE_CHAIN=PASS`.

Thus the theorem proved here does not depend on G856 either logically or by hidden citation.

G856 may be useful for later support optimization, but it is irrelevant to the literal endpoint `a=221/125` because of the strict margin (1.1).

---

## 3. Fixed-target counting bridge

Define the cleaned Chen count

\[
D^*_{1,2}(N)
:=
\#\{p\in\mathbb P:p<N,\ 2\le N-p,\ \Omega(N-p)\le2\}.
\tag{3.1}
\]

With the standard convention `Omega(1)=0`, the only possible difference from the convenient literal `Omega(N-p)<=2` count is `p=N-1`; therefore

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\tag{3.2}
\]

For `1<a<2`, define the physical bad set

\[
B_a(N)
:=
\#\{(p,r,q):
N=p+rq,
\ p,r,q\in\mathbb P,
\ r\le q,
\ r>q^{a-1}\}.
\tag{3.3}
\]

The orientation `r<=q` is canonical. A nonsquare semiprime has exactly one retained orientation, and a square `r=q` is still counted exactly once. Hence there is no hidden factor two.

Every element of `D^*_{1,2}` is either:

1. a prime complement `N-p=q`, which already gives (1.6) with `r=1`; or
2. a semiprime complement `N-p=rq`, canonically oriented by `r<=q`.

If the latter is not in `B_a`, then `r<=q^{a-1}` and again gives the target representation. Therefore the exact implication is

\[
B_a(N)<D^*_{1,2}(N)
\Longrightarrow
\text{Proposition }(1+a)\text{ for this fixed }N.
\tag{3.4}
\]

This is pure counting algebra. No target average, sieve theorem, or analytic sign is involved.

---

## 4. Primary external inputs

### 4.1 Runbo Li

Primary published source:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, `Mathematical Reports` 28(78) (2026), nos. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Local published PDF:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

The primary text fixes a sufficiently large even integer `N`, defines `P_r` as an integer with at most `r` prime factors counted with multiplicity, defines

\[
D_{1,2}(N)=|\{p:p\le N,\ N-p=P_2\}|,
\]

and Theorem 1.1 gives exactly (1.4), with

\[
C(N)=
\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\tag{4.1}
\]

The current 2026 journal record remains available; no correction or retraction affecting Theorem 1.1 surfaced in G897's status check.

Classification: `literature`.

### 4.2 Jared Duker Lichtman

Primary source:

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

Local source:

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`

SHA-256:

`8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

G897 directly re-read the source interfaces used by the repaired theorem:

- Proposition 3.2: divisor-function discrepancy, uniform over `a!=0`, with
  \[
  N_1,N_2\ge x^{3\epsilon},\qquad
  Q\le(x/M)^{2/3-3\epsilon};
  \tag{4.2}
  \]
- Proposition 5.2: 1-bounded convolution estimate with rough Siegel--Walfisz short coefficient and
  \[
  Q_1<Nx^{-\epsilon},
  \tag{4.3}
  \]
  \[
  N^2Q_2Q_3^2<x^{1-8\epsilon},
  \tag{4.4}
  \]
  \[
  |a|^\theta NQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
  \tag{4.5}
  \]
  \[
  (NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\epsilon};
  \tag{4.6}
  \]
- crucially, Proposition 5.2 itself takes
  \[
  \sup_{0<|a|<x^{1+\epsilon}},
  \tag{4.7}
  \]
  so the growing fixed Goldbach residue `a=N_target` is a literal legal substitution once the local product scale satisfies `x=N_target^{1+o(1)}`;
- Lemma 4.1 supplies divisor-function progression bounds used for coefficient-tail deletion;
- Lemma 4.2 separates finitely many coupled monomial inequalities into independent intervals, uniformly in the residue;
- Lemma 4.3 preserves Siegel--Walfisz after divisor-value truncation; it is not itself the tail estimate;
- the proof of the well-factorable proposition explicitly performs the tail deletion first and then invokes the SW-maintenance lemma;
- Section 6 states that modified Iwaniec upper/lower linear-sieve weights have the same sieve bounds and the required well-factorability.

The current arXiv record still exposes the same 2023 manuscript; no withdrawal/correction replacing these positively used statements surfaced in the status check.

Classification: `literature`.

### 4.3 James Maynard

Primary paper:

James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, now `Memoirs of the AMS` 306 (2025), no. 1543.

Local primary-text extraction:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

G897 re-read the proof of Maynard Proposition 5.2. The proof first deletes the large divisor-bounded coefficient tail, then explicitly reduces to arbitrary intervals

\[
I_M\subset[M,2M],\quad
I_1\subset[N_1,2N_1],\quad
I_2\subset[N_2,2N_2].
\tag{4.8}
\]

This interval-uniform endpoint is exactly what the G852 two-log layer-cake removal needs. The AMS current record confirms the 2025 Memoirs publication.

Classification: `literature`.

### 4.4 Bado status boundary

Idriss Olivier Bado's *Restricted almost-prime representations in the binary Goldbach problem* is still surfaced in the current source check as an August-2026 **preprint**. G897 does not import its Proposition 4.5 as literature. Its formulas are reconstruction targets; the actual distribution theorem used below is the repaired project theorem G850/G851 assembled from the primary Lichtman/Maynard inputs.

---

## 5. Reconstructed repaired distribution theorem

Let the local prime-product scale satisfy

\[
\frac{N}{(\log N)^K}\ll x\ll N,
\tag{5.1}
\]

and write

\[
r\asymp x^\rho,\qquad q\asymp x^{1-\rho},\qquad \ell\asymp x^s.
\tag{5.2}
\]

For compact subranges of

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,1-2\rho\}<s<\frac{19}{96},
\tag{5.3}
\]

the repaired transfer reaches

\[
\ell d\le x^{\vartheta(s)-\eta_0},
\tag{5.4}
\]

for every fixed reserve `eta_0>0`, where at `theta=7/32`

\[
\boxed{
\vartheta(s)=
\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.}
\tag{5.5}
\]

G897 independently checked that (5.5) is exactly the result of substituting `theta=7/32` into Lichtman's three principal Proposition-5.2 facets. Its maximum is

\[
\boxed{\max_s\vartheta(s)=\frac{153}{256}},
\tag{5.6}
\]

at the balance point `s=25/128`.

The complementary two-large-variable branch therefore has the fixed raw reserve

\[
\boxed{
\frac23-\frac{153}{256}=\frac{53}{768}>0.}
\tag{5.7}
\]

This prevents the fallback from becoming an endpoint equality.

The repaired proof uses a two-margin hierarchy, not the defective same-epsilon split. For example G853's exact choice `delta=10^-4`, medium threshold `eta=4 delta`, and lowered level `vartheta_*=vartheta-50 delta` gives:

- `Q1` exponent at least `2 delta>0`;
- third modulus exponent at least `581/10000`;
- no-medium fallback reserve `1420899/20000000>0`.

The task-owned exact checker independently verifies these values.

Classification: `proved project theorem`, hostilely duplicated by G850/G851 and independently exponent-checked here.

---

## 6. Two logarithms, coefficient classes, and sign firewall

Applying the `k=3` Heath--Brown identity separately to the two prime variables creates two distinguished logarithms in a generic box. The repaired proof does not pretend one is absent.

G852's exact identity is

\[
(\log u)(\log v)
=
\log^2(2x)
\int_0^1\!\int_0^1
\mathbf1_{u>(2x)^t}\mathbf1_{v>(2x)^w}\,dt\,dw.
\tag{6.1}
\]

This is pointwise for every original Heath--Brown tuple. It removes both logarithms before grouping and replaces them only by tail-subinterval restrictions. Because the primary Lichtman/Maynard proofs are uniform over arbitrary factor intervals, the source coefficient class is unchanged and the cost is exactly two fixed logarithmic powers, absorbed by the arbitrary-`A` saving.

The chronology is:

1. the physical Buchstab identity is exact, with `initial - positive layers`;
2. the initial layer receives an upper sieve;
3. every globally subtracted layer receives a lower sieve;
4. modified lower-sieve and Heath--Brown/Mobius signs remain algebraic through the decomposition;
5. once a cell reaches an absolute discrepancy theorem, its internal signs are erased and never reused for a favorable physical main term;
6. the final negative correction comes only from the still-visible outer Buchstab minus sign acting on an improved positive lower-sieve main term.

For a frozen moving cutoff `Y<ell`, the exact sign is

\[
-S(A_\ell,\ell)
=
-S(A_\ell,Y)+E_{\ell,Y},
\qquad E_{\ell,Y}\ge0,
\tag{6.2}
\]

and the positive error is retained and bounded. No sign is resurrected after positivity.

No spectral root-number or `kappa` sign crosses a theorem boundary into the physical main term.

Classification: exact algebra + proved repaired modules.

---

## 7. Cleanup needed to return to physical prime pairs

The repaired distribution estimate is initially convenient with von Mangoldt weights. The generic assertion that proper prime powers are negligible for an arbitrary bounded discrepancy kernel is false because it may lose the outer modulus sum.

G854 proves the needed application-specific statement for the actual discrepancy

\[
\mathcal E_m(u,v;N)
=
\mathbf1_{uv\equiv N\pmod m}
-
\frac{\mathbf1_{(uv,m)=1}}{\varphi(m)}.
\tag{7.1}
\]

For `uv!=N`, the congruence part forces `m|(uv-N)`, so the full modulus weight is divisor-controlled; the expected part is controlled by reciprocal-`phi` sums. The exceptional equality `uv=N` is separated and paid for with the genuine subcritical modulus level. Consequently all proper-prime-power contamination is power-saving and hence

\[
E_{\rm pp}(N)=o_A(N(\log N)^{-A})
\tag{7.2}
\]

for every fixed `A` after restoring the fixed-polylogarithmic family of boxes.

At the terminal sieve, primes dividing `N` are omitted from `P_N`. If a positive composite `m=N-rq` survives sifting to `N^{1/2}`, its least prime divisor `t<\sqrt N` must divide `N`; because `t|N-rq`, it also divides `rq`, and hence

\[
t=r\quad\text{or}\quad t=q.
\tag{7.3}
\]

Thus all false composite survivors lie in `r|N or q|N`. Their total is power-saving on the repaired transferred range. The endpoints `N-p=1` and `N-rq=1` cost only `O(1)`.

Therefore all physical cleanup errors are

\[
o\left(C(N)\frac{N}{(\log N)^2}\right).
\tag{7.4}
\]

Classification: proved project lemma G854, with the elementary divisor/survivor argument rechecked here.

---

## 8. Why G856 is mathematically unnecessary at `a=221/125`

The badness condition with canonical `r<=q` gives the lower factor exponent

\[
\rho\ge \tau(a)+o(1),
\qquad
\tau(a)=\frac{a-1}{a}.
\tag{8.1}
\]

At `a=221/125`,

\[
\tau(a)=\frac{96}{221}.
\]

The original repaired transfer begins at `rho>21/50`. The exact gap (1.1) is positive. The `o(1)` shift caused by the small-product cutoff is smaller than half this fixed gap once `N` is sufficiently large. Hence every non-negligible bad block needed for the theorem belongs to the already-certified G850/G851 range.

Near `rho=1/2`, use the standard order of limits: fix a small diagonal width, use the repaired transfer on the compact interval below `1/2`, upper-bound the remaining diagonal band by `O(delta C(N)N/log^2N)+o(main)`, send `N` to infinity, and then `delta` to zero.

Therefore neither lower-end nor upper-end support requires G856.

This is the sharp answer to G897's main audit question:

\[
\boxed{\text{Route407 at }a=221/125\text{ is support-complete without G856.}}
\tag{8.2}
\]

---

## 9. Reconstructed bad-semiprime coefficient

The local upper-sieve normalization is in units of the same singular factor `C(N)` as Li's theorem. With smaller-prime exponent `rho` and `L=1-rho`, the baseline local coefficient is `4/L`. The repaired one-Buchstab lower-sieve layer improves this to

\[
\frac4L-\Delta(L),
\qquad \Delta(L)\ge0,
\tag{9.1}
\]

because the improved lower bound occurs inside a globally subtracted positive layer.

The global coefficient is therefore

\[
K(a)
=
\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho.
\tag{9.2}
\]

The baseline part integrates exactly to

\[
K_0(a)
=4\int_{\tau(a)}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2}
=
4(2-a-\log(a-1)).
\tag{9.3}
\]

The repaired transfer just proved is precisely the analytic input needed to make the positive correction in (9.1) source-legal on the two certified rectangles used in the numerical certificate. No G856 range is used.

---

## 10. Exact rational coefficient certificate

At

\[
a=\frac{221}{125},
\]

the two certified correction rectangles give the strict lower bounds

\[
E_1>\frac4{615},
\qquad
E_2>\frac{1152}{150775}.
\tag{10.1}
\]

The elementary logarithm certificates give

\[
\log\frac{125}{96}<\frac{33}{125}.
\tag{10.2}
\]

Hence

\[
4(2-a-\log(a-1))
=
4\left(\frac{29}{125}+\log\frac{125}{96}\right)
<\frac{248}{125}.
\tag{10.3}
\]

Subtracting the two certified corrections yields

\[
K\left(\frac{221}{125}\right)
<
\frac{248}{125}
-
\frac4{615}
-
\frac{1152}{150775}
=
\boxed{\frac{182658044}{92726625}}.
\tag{10.4}
\]

Against Li's exact constant,

\[
\frac{1233}{625}
-
\frac{182658044}{92726625}
=
\boxed{\frac{1365209}{463633125}}>0.
\tag{10.5}
\]

`outputs/G897/check_g897.py` independently verifies all load-bearing rational values in this section and the main exponent margins. Its output is frozen in `checker.txt` and ends with

`G897_EXACT_CHECK=PASS`.

Classification: `proved_lemma`; computation is diagnostic confirmation, not the proof.

---

## 11. End-to-end theorem

We can now state the reconstructed theorem without any G856 premise.

### Theorem G897

For every sufficiently large even integer `N`, there exist primes `p,q` and an integer `r` which is either `1` or prime such that

\[
N=p+rq,
\qquad
r\le q^{96/125}.
\tag{11.1}
\]

Equivalently, Proposition `(1+221/125)=(1+1.768)` holds for every sufficiently large even `N`.

### Proof

Fix one arbitrary sufficiently large even `N`.

1. By Li's published fixed-target theorem,
   \[
   D_{1,2}(N)\ge\frac{1233}{625}C(N)N/(\log N)^2.
   \]
2. By (3.2), cleaning the isolated `N-p=1` value loses at most `1`.
3. Sections 5--9 reconstruct the repaired fixed-target bad-semiprime upper theorem on the complete support required for `a=221/125`, with no use of G856:
   \[
   B_{221/125}(N)
   \le
   \left(
   \frac{182658044}{92726625}+o(1)
   \right)
   C(N)N/(\log N)^2.
   \]
   All proper-prime-power, terminal-survivor, small-product, freezing, and diagonal errors are `o(C(N)N/log^2N)` or `O(1)` with the correct sign.
4. The exact coefficient gap is the positive rational (10.5). Since `C(N)` is bounded below by the positive base Euler product, the gap times `C(N)N/log^2N` tends to infinity. Therefore, for sufficiently large `N`,
   \[
   B_{221/125}(N)<D^*_{1,2}(N).
   \]
5. Apply the exact counting implication (3.4). This yields (11.1).

`QED`.

No averaging over Goldbach targets appears in any step. `N` remains the same adversarial fixed even integer from beginning to end.

---

## 12. Promotion verdict

### PASS / internally promoted

- fixed-target one-count bridge;
- common `C(N)N/log^2N` normalization;
- repaired Proposition 4.5 distribution range and source interfaces;
- two-log removal;
- lower Type-II endpoint repair;
- divisor-tail/SW chronology;
- physical modulus coprimality;
- moving-cutoff sign;
- AP-specific proper-prime-power removal;
- terminal false-survivor cleanup;
- exact rational endpoint support;
- exact coefficient inequality;
- complete `(1+1.768)` implication for sufficiently large fixed even `N`;
- explicit nondependence on G856.

### Not promoted

- Bado's August-2026 preprint **verbatim**: it remains `REPAIR` because the repaired theorem contains details absent or misstated in the manuscript;
- any theorem for all even `N>=4` without a finite-range computation/reduction;
- binary Goldbach `(1+1)`.

Thus Route407's wording

> internally certified repaired theorem; original preprint remains repair as written; binary Goldbach open

is logically justified by the reconstructed chain.

\[
\boxed{\textbf{G897: PASS — Route407 is complete without G856.}}
\]

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
