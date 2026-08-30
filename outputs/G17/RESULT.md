# G17 RESULT — least even counterexample to binary Goldbach

## Status

**Overall status: `open`.**

Assume there exists a least even integer `N>=4` which is not a sum of two primes. I derived a collection of rigorous structural consequences of this minimality assumption and stress-tested several natural descent routes. None yields a non-circular contradiction. **No `candidate_breakthrough` is claimed.**

The strongest reusable conclusion is an exact *alignment obstruction*: every lower Goldbach representation of `N-d` must avoid prime-gap endpoints whose gap is exactly the displacement `d`. Current prime-gap theorems control the existence/density/location of primes but do not force this required intersection with the Goldbach representation set of the specific integer `N-d`.

---

## 1. Published finite lower bound

### Claim G17.1 — `literature`
A least counterexample must satisfy

`N > 4 * 10^18`.

Source: Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, **“Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18”**, *Mathematics of Computation* 83 (2014), no. 288, 2033–2060; electronically published 2013-11-18.

- DOI: `10.1090/S0025-5718-2013-02787-1`
- AMS PDF: `https://www.ams.org/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf`
- author page: `https://sweet.ua.pt/tos/bib/4.12.html`
- computation page: `https://sweet.ua.pt/tos/goldbach.html`

The paper reports verification for every even integer through `4*10^18`. I conservatively retain this peer-reviewed bound. Later public projects/claims found in a 2026 web check were not promoted to a proof-quality bound here because this task did not establish an audit standard comparable to the 2014 computation.

---

## 2. Immediate consequences of being a counterexample

Let `x=N/2`.

### Claim G17.2 — `proved_lemma`
`x` is composite.

**Proof.** If `x` were prime, `N=x+x` would be Goldbach. ∎

### Claim G17.3 — `proved_lemma`
There is no displacement `d` such that both `x-d` and `x+d` are prime.

**Proof.** Their sum would be `N`. ∎

Thus the set of primes is anti-symmetric at the exact reflection required by `N`; nearby primes on both sides are not enough.

### Claim G17.4 — `proved_lemma`
For every odd prime `p<=N-3`, `N-p` is an odd composite integer. Hence, writing `ell=P^-(N-p)` for its least prime factor,

`ell <= sqrt(N-p) < sqrt(N)` and `p == N (mod ell)`.

If `ell|N`, then `p=ell`.

**Proof.** `N-p>=3` is odd. If it were prime, `N=p+(N-p)`. Therefore it is composite and has a least prime factor at most its square root. The congruence follows from `ell|(N-p)`. If also `ell|N`, then `ell|p`, and since `p` is prime, `p=ell`. ∎

This gives an exact sieve-cover description: every actual prime `p<=N-3` has its reflected complement captured by a prime divisor below `sqrt(N)`.

---

## 3. What minimality adds: all lower evens are Goldbach

For every even `d` with `2<=d<=N-4`, the lower even integer `N-d` is Goldbach.

Write `d=2h` and choose **any** representation

`N-2h = p+q`.

### Claim G17.5 — `proved_lemma` (full reflected-shift obstruction)
For every integer `j` with `0<=j<=h`, it is impossible that both

`p+2j` and `q+2(h-j)`

are prime.

**Proof.** If both were prime, then

`N=(p+2j)+(q+2(h-j))`,

a Goldbach representation of `N`. ∎

Important special cases:

- `p+2h` and `q+2h` are both composite.
- Every representation `N-2=p+q` has both `p+2` and `q+2` composite.
- If
  `A={j:0<=j<=h, p+2j prime}` and
  `B={k:0<=k<=h, q+2k prime}`,
  then
  `|A|+|B|<=h+1`.

The counting bound is exact but too weak for a density contradiction: ordinary prime density in two intervals of length `2h` is on the order of `h/log N`, far below the threshold `h+1`.

---

## 4. Exact prime-gap alignment obstruction

For even `d` define

`R_d = {p prime : N-d-p is prime}`,

the possible ordered first summands in Goldbach representations of `N-d`, and

`G_d = {p prime : p+d is prime}`,

the lower endpoints of prime pairs with exact gap `d`.

### Claim G17.6 — `proved_lemma`
For every even `d` with `2<=d<=N-4`,

`R_d != empty` but `R_d ∩ G_d = empty`.

**Proof.** `R_d` is nonempty by minimality. If `p` belonged to both sets, then `q=N-d-p` and `p+d` would both be prime, giving

`N=(p+d)+q`. ∎

This is the cleanest form of the failed descent.

A prime-gap theorem can show `G_d` is nonempty/large (for some `d` or in some interval), while minimality shows `R_d` is nonempty. What is needed is **intersection**, not two independent existential witnesses.

The invalid quantifier swap is:

`(exists p in R_d) and (exists r in G_d)`

⇒/⇒

`exists p in R_d ∩ G_d`.

Any proof that chooses a convenient prime-gap endpoint and then treats it as a summand of the minimality-guaranteed representation of `N-d` is circular at exactly this point.

---

## 5. Congruences do not create a finite local obstruction

Let `W` be the product of any finite set of primes.

### Claim G17.7 — `proved_lemma`
There are always residue classes `a mod W` such that

`gcd(a,W)=gcd(N-a,W)=1`.

More precisely, by CRT the number of such classes is

`prod_{ell|W, ell odd, ell|N}(ell-1) * prod_{ell|W, ell odd, ell∤N}(ell-2)`,

with factor `1` at `ell=2`.

**Proof.** Modulo 2, the unique allowed class is odd. For odd `ell|N`, the only forbidden class is `a=0 mod ell`; for odd `ell∤N`, the two distinct forbidden classes are `a=0` and `a=N mod ell`. Every local factor is positive, and CRT multiplies them. ∎

So no finite collection of congruences can prohibit a Goldbach pair for an even `N`. The problem is converting locally admissible residue pairs into simultaneous primes.

Conversely, the counterexample condition says every *actual* prime `p` has a complement `N-p` caught by some divisor below `sqrt(N)`. Pushing a sieve to prove one complement has no such divisor is exactly pushing it to primality; no parity-breaking mechanism was found.

---

## 6. Explicit primes close to both sides of N/2 still do not suffice

Source: Pierre Dusart, **“Explicit estimates of some functions over primes”**, *The Ramanujan Journal* 45 (2018), 227–251.

- DOI: `10.1007/s11139-016-9839-4`
- Springer: `https://link.springer.com/article/10.1007/s11139-016-9839-4`
- **Corollary 5.5:** for every `y>=468991632`, there exists a prime
  `y<p<=y(1+1/(5000 log^2 y))`.

Because `x=N/2>2*10^18`, this theorem applies explicitly.

### Claim G17.8 — `proved_lemma` + `literature`
There exist primes `p<x<q` with

`x-p < x/(5000 log^2(x/2))`,

`q-x <= x/(5000 log^2 x)`.

**Proof sketch.** The right prime follows directly from Dusart at `x`. For the left, put

`eps=1/(5000 log^2(x/2))`, `y=x/(1+eps)`.

Then `y>x/2` and Dusart gives a prime

`y<p<=y(1+1/(5000 log^2 y))<y(1+eps)=x`.

Since `x` is composite, the resulting `p` is strictly below `x`. ∎

Set `a=x-p`, `b=q-x`. Since exact symmetry is forbidden, `a!=b`; indeed `|a-b|` is a positive even integer. We get only

`p+q=N+(b-a)`,

a Goldbach number very close to `N`.

If `b<a`, this sum is below `N`, but it is already Goldbach by the displayed pair, so minimality adds nothing. If `b>a`, it is above `N`, where minimality gives no information. Prime-gap control gives small asymmetry, not zero asymmetry.

### Claim G17.9 — `literature` with finite-threshold warning
R. C. Baker, G. Harman, J. Pintz, **“The Difference Between Consecutive Primes, II”**, *Proc. London Math. Soc.* 83 (2001), 532–562, DOI `10.1112/plms/83.3.532`, **Theorem 1**, prove that for `y>y0`, `[y-y^0.525,y]` contains a prime.

This would give a sharper asymptotic `O(x^0.525)` near-miss, but the theorem statement does not supply a numerical `y0`. Therefore `N>4*10^18` does **not** by itself justify applying it to the hypothetical least counterexample. This finite-exception issue was explicitly not swept under the rug.

---

## 7. Additive identities from minimality

### Claim G17.10 — `proved_lemma`
For every split `N=A+B` into even integers `A,B>=4`, `N` is a sum of four primes.

**Proof.** Both `A,B<N`; minimality gives `A=p1+p2`, `B=p3+p4`. ∎

### Claim G17.11 — `proved_lemma`
For every odd prime `r<=N-5`, there are primes `a,b,c,d` such that

`N-1=r+a+b`,

`N+1=r+c+d`.

**Proof.** `N-r-1` and `N-r+1` are even integers in `[4,N)`, hence Goldbach. ∎

These higher-arity decompositions do not collapse to two primes without a new primality assertion. Regrouping prime summands gives even composite candidates; reapplying minimality merely replaces one lower two-prime representation by another.

---

## 8. Pure minimality has no additive-combinatorial contradiction

### Claim G17.12 — `proved_lemma` (abstract countermodel)
There are finite sets whose pairwise sumset contains every lower even integer but omits the next endpoint.

For `N=4m`, define

`A={2} union {odd a: 3<=a<=N/2-1}`.

Then every even `E` with `4<=E<=N-2` lies in `A+A`, while `N` does not.

Thus the logical pattern

“all earlier even targets lie in `A+A`, but `N` does not”

is perfectly consistent for a general set `A`. A contradiction must use arithmetic information special to the primes; leastness alone cannot supply it.

---

## 9. A locally admissible conditional prime-gap descent

Take `d=6` and the three forms

`p`, `p+6`, `N-6-p`.

For every prime modulus, there is a residue class avoiding divisibility of all three forms: modulo 2 choose `p` odd; modulo 3 the first two forms coincide and at most two residues are excluded; modulo every prime `ell>=5`, at most three of `ell` residues are excluded.

### Claim G17.13 — `heuristic`
A Hardy–Littlewood prime-tuples heuristic predicts many `p` for which all three forms are prime when `N` is large. Any such `p` would immediately give

`N=(p+6)+(N-6-p)`.

### Claim G17.14 — `open`
No unconditional theorem used here proves such a triple-prime intersection uniformly for every sufficiently large even `N`. It includes a fixed prime-pair requirement `p,p+6` plus alignment with the Goldbach complement, and therefore lies beyond the available prime-gap input.

This is a useful diagnostic formulation, not a proof.

---

## 10. Finite diagnostics and refuted sublemmas

All computations were deliberately modest and are evidence only about proposed lemmas.

### Claim G17.15 — `refuted`
Candidate sublemma: “If every representation of `E-2` has both `+2` shifts composite, then `E` cannot be Goldbach.”

Counterexample:

`38=7+31=19+19`,

and in both representations both endpoints become composite after `+2`; nevertheless

`40=3+37=11+29=17+23`.

Further examples found: `70,82,100,124,130,148,160`.

### Claim G17.16 — `refuted`
Candidate sublemma: the full `h=2` reflected-shift obstruction for `E-4` forces `E` non-Goldbach.

Counterexample: `E=98`. Every representation of `94` obeys all complementary shift prohibitions totaling 4, yet

`98=19+79=31+67=37+61`.

### Claim G17.17 — `refuted`
Candidate monotonicity: nearby Goldbach representation counts are nondecreasing.

Small counterexamples include unordered representation-count drops

`r(10)=2 > r(12)=1`,

`r(26)=3 > r(28)=2`,

`r(66)=6 > r(68)=2`.

### Multi-neighbor diagnostic — `finite_verified`
A bounded search below 6000 found no ordinary Goldbach `E` satisfying the **full** reflected-shift obstructions simultaneously for both `h=1` and `h=2`. This is not promoted to an infinite claim. Two larger direct attempts timed out and an FFT approach was abandoned when the Local Shell Python environment lacked `numpy`; no package was installed and no heavy computation was launched.

---

## 11. Adversarial proof audit

### Parity — `open`
The complement condition is a sieve problem at level about `sqrt(N)`. No argument here distinguishes prime complements from almost-primes strongly enough to prove positivity of the binary Goldbach representation count.

### Hidden averaging — `open`
Average positivity or “almost all even integers” results do not force the single endpoint `N` to be represented. Leastness does not turn an averaged theorem into a pointwise theorem.

### Uniformity — `open`
Any circle-method/prime-tuples asymptotic used to kill `N` must have an error term uniform in the relevant `N`-dependent shifts and strong enough for every admissible `N`, not merely almost all `N`.

### Sign — `open`
A positive heuristic/main term is not enough unless the signed pointwise error is smaller than it. No such estimate is established here.

### Convergence — `proved_lemma` / `heuristic` separation
The CRT argument uses only finite products and is exact. No infinite singular product or asymptotic series is used to assert a proof. Any singular-series positivity invoked for the triple-prime route remains heuristic/conditional.

### Finite exceptions — `open`
The `4*10^18` published verification is explicit. BHP's `x^0.525` theorem has an unspecified effective threshold in its statement; the two cannot be silently concatenated.

### Circularity — `refuted` for the attempted descent
The repeated circular move is to choose a desirable prime-gap pair and then assume one endpoint appears in the Goldbach representation supplied by minimality. The exact missing theorem is the intersection `R_d∩G_d != empty`.

---

## 12. Best conclusion and unresolved blockers

### Final claim — `open`
The least-counterexample assumption yields strong **avoidance** structure but no contradiction:

1. every reflected prime complement `N-p` is composite;
2. every lower Goldbach pair `p+q=N-d` avoids every complementary prime shift totaling `d`;
3. equivalently, for each even `d`, the lower Goldbach summand set `R_d` is nonempty but disjoint from the exact-gap set `G_d`;
4. finite congruence conditions remain locally admissible;
5. explicit prime-gap theorems place primes close to both sides of `N/2` but do not force equal displacements;
6. minimality creates abundant three-/four-prime identities without a legitimate operation collapsing them to two primes.

The central unresolved blocker is **correlation/alignment**: prove that for at least one displacement `d`, a Goldbach representation of `N-d` contains a summand that can be shifted by `d` to another prime (or the two summands admit complementary prime shifts). Existing minimality and prime-gap inputs quantify over the two sets separately and do not force their intersection.

**Research verdict:** no proof or disproof of Goldbach; no surviving `candidate_breakthrough`. The route is useful mainly because it isolates the precise non-circular statement a successful descent would have to establish.

---

## Session provenance

- LSM logical session: `s_5598de07feae763aad4c2652`
- active run during research: `r_dbebcd7552529be69cb81cd3`
- Goal plan: `a9f3380245e24d8692866a2d050ef8eb`
- LWS child: `goldbach-g17-260828`
- Local Lean compilation: **not run**.
- Write scope used: `outputs/G17/` only.
- Full chronological record: `TRACE.md`.
