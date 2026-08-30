# G17 TRACE — least-counterexample route

Chronological research trace. Claim labels use the project vocabulary.

## 2026-08-28 19:26 +08 — session/bootstrap
- Started NEW durable Local Shell logical session `s_5598de07feae763aad4c2652`, active run `r_dbebcd7552529be69cb81cd3`, label `goldbach-g17-260828`.
- Started Goal plan `a9f3380245e24d8692866a2d050ef8eb`.
- Bound the session to LWS child `goldbach-g17-260828` from the LWS repo; command exited 0.
- Read only `00_RESEARCH_PROTOCOL.md` and `tasks/G17.md`. No shared source note has yet been read because no dependency on one has arisen.
- Hard constraints adopted: no edits outside `outputs/G17/`; no local Lean compilation; literature claims require primary-source provenance; finite experiments are diagnostic only; any apparent full proof must be stress-tested for hidden averaging/parity/uniformity/sign/convergence/finite-exception/circularity issues.

## 2026-08-28 19:27 +08 — setup of least counterexample
Let `N` be the least even integer `>=4` that is not a sum of two primes. Then every even `E` with `4 <= E < N` is a sum of two primes.

Initial consequences to test next:
1. `N` itself has no prime complement: for every prime `p < N`, `N-p` is not prime (except that for `p=2`, `N-2` is even and >2 once `N>4`, hence automatically composite).
2. Every nearby lower even number `N-2h >=4` has a Goldbach representation, hence `N = p_h+q_h+2h`; the key question is whether any choice of `h` lets one transform this 3-term identity into a 2-prime representation without assuming precisely what must be proved.
3. Congruence and prime-gap information can only help if it controls primality of one of the complements `N-p_h`, `N-q_h`, or after a rigorously justified shift; mere existence of primes near an endpoint is not obviously enough.

No contradiction claimed.

## 2026-08-28 19:29 +08 — rigorous shift-obstruction lemma
[proved_lemma] Fix `h>=1` with `N-2h>=4`, and let `p+q=N-2h` be **any** Goldbach representation, which exists by minimality. For every integer `j` with `0<=j<=h`, it is impossible that both `p+2j` and `q+2(h-j)` are prime, because then
`N=(p+2j)+(q+2(h-j))`
would be a Goldbach representation of the supposed counterexample.

Consequences:
- Taking `j=h` shows `p+2h` is composite (the other term is the already-prime `q`); taking `j=0` shows `q+2h` is composite.
- For `h=1`, **every** representation `N-2=p+q` has both `p+2` and `q+2` composite.
- Let `A={j in [0,h]: p+2j prime}` and `B={k in [0,h]: q+2k prime}`. Since `A` is disjoint from `{h-k:k in B}`, we have the exact necessary inequality `|A|+|B|<=h+1`.
- More generally, any argument promising a contradiction from a lower Goldbach pair must produce a split of the even displacement `2h` into two even shifts which simultaneously preserve primality. Merely knowing that each endpoint has *some* nearby prime is insufficient unless the shifts add to exactly `2h`.

Density assessment: the bound `|A|+|B|<=h+1` is far too weak for generic prime-density estimates, since two length-`2h` intervals normally contain only about `O(h/log N)` primes, much less than `h+1`. Thus a pigeonhole argument based only on ordinary prime density cannot force a forbidden reflected pair.

## 2026-08-28 19:31 +08 — finite stress test of the local descent idea
[finite_verified diagnostic; not evidence for the infinite conjecture] Ran a modest sieve to 200,000 in the G17 output working directory, looking for ordinary Goldbach even numbers `E` whose lower neighbor already satisfies the same `h=1` obstruction that a least counterexample would satisfy.

Found immediately:
- `E=40`: all representations of `38=E-2` are `(7,31)` and `(19,19)`, and in each case both `p+2,q+2` are composite; nevertheless `40=3+37=11+29=17+23`.
- Likewise `E=70,82,100,124,130,148,160` satisfy the same all-representation `h=1` obstruction while being Goldbach.
This refutes the candidate sublemma “if every representation of `E-2` has both +2 shifts composite, then `E` is non-Goldbach / a contradiction follows.” The `E` representation can be completely unrelated to those of `E-2`.

A stronger `h=2` test also found ordinary Goldbach numbers for which **every** representation of `E-4` obeys all reflected-shift prohibitions. First example: `E=98`; `94` has representations including `(5,89),(11,83),(23,71),(41,53),(47,47)`, none yields primes at a complementary shift totaling 4, yet `98=19+79=31+67=37+61`.

Also checked representation counts `r(E)`: they are not monotone in `E`; e.g. unordered counts drop from `r(10)=2` to `r(12)=1`, `r(26)=3` to `r(28)=2`, and `r(66)=6` to `r(68)=2`. Hence a descent that assumes nearby Goldbach representation counts increase or persist monotonically is false even at tiny scales.

Decision: retain the shift-obstruction lemma as a rigorous structural consequence, but reject local-neighbor propagation/monotonicity as a route to contradiction.

## 2026-08-28 19:35 +08 — basic symmetry and complement structure
[proved_lemma] Put `x=N/2`.
- `x` is composite. If `x` were prime then `N=x+x`, contradiction.
- There is no integer displacement `d` for which both `x-d` and `x+d` are prime. This is exactly the Goldbach obstruction written as reflection about `N/2`.
- For every odd prime `p<=N-3`, the odd integer `N-p>=3` is not prime and therefore is composite. Let `l=P^-(N-p)` be its least prime factor. Then `l<=sqrt(N-p)<sqrt(N)` and `p == N (mod l)`. Thus all primes `p<=N-3` are covered by residue classes `N mod l` for some odd prime `l<sqrt(N)`.
- If such an `l` divides `N`, then `p == 0 (mod l)`, and primality of `p` forces `p=l`. Hence except for the finitely structured case `p|N`, the least factor witnessing compositeness of `N-p` is a prime not dividing `N`.
This is an exact sieve-cover reformulation, not yet a contradiction.

## 2026-08-28 19:37 +08 — finite-congruence admissibility lemma
[proved_lemma] Let `W` be the product of any finite set of primes, including 2 if desired. The number of residue classes `a mod W` satisfying `gcd(a,W)=gcd(N-a,W)=1` is positive. By CRT its local factor is:
- modulo 2: exactly one allowed residue (`a=1 mod 2`) because `N` is even;
- for an odd prime `l|N`: `l-1` allowed residues (only `a=0 mod l` is forbidden, since `N-a == -a`);
- for an odd prime `l` not dividing `N`: `l-2` allowed residues (the distinct forbidden residues are `a=0` and `a=N mod l`).
Therefore
`#admissible mod W = product_{l|W,l odd,l|N}(l-1) * product_{l|W,l odd,l∤N}(l-2)`
(with the factor 1 at `l=2`), hence it is never zero.

Interpretation: no finite list of congruence obstructions can by itself forbid Goldbach for an even `N`; there are always residue pairs locally avoiding all selected small prime divisors. Passing from these admissible residue classes to an actual pair of primes is the hard global step. Conversely, the exact counterexample condition says that for every *actual* prime `p<=N-3`, the complement `N-p` acquires some prime factor below `sqrt(N)`. This is where a sieve must distinguish primes from almost-primes; no contradiction has been obtained.

## 2026-08-28 19:40 +08 — literature check: verified range and prime gaps
Primary/authoritative sources consulted:

1. [literature] Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, **“Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18”**, *Mathematics of Computation* 83 (2014), no. 288, 2033–2060; electronically published 2013-11-18. DOI `10.1090/S0025-5718-2013-02787-1`. AMS PDF URL: `https://www.ams.org/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf`; author publication page `https://sweet.ua.pt/tos/bib/4.12.html`; computation page `https://sweet.ua.pt/tos/goldbach.html`. The abstract/Section 1 (not presented as a numbered theorem) states verification for every even integer up to `4*10^18`. Therefore a least counterexample, if one exists, rigorously satisfies `N>4*10^18` relative to this published computation.

2. [literature] R. C. Baker, G. Harman, J. Pintz, **“The Difference Between Consecutive Primes, II”**, *Proceedings of the London Mathematical Society* 83 (2001), 532–562. DOI `10.1112/plms/83.3.532`; publisher URL `https://doi.org/10.1112/plms/83.3.532`. **Theorem 1:** for all `x>x0`, `[x-x^0.525,x]` contains a prime; the authors state that `x0` could be determined effectively, but the theorem as stated does not give its numerical value.

3. [literature] Pierre Dusart, **“Explicit estimates of some functions over primes”**, *The Ramanujan Journal* 45 (2018), 227–251; received 2016-03-18, accepted 2016-08-10, published online 2016-10-27. DOI `10.1007/s11139-016-9839-4`; Springer URL `https://link.springer.com/article/10.1007/s11139-016-9839-4`; author publication index `https://www.unilim.fr/pages_perso/pierre.dusart/Publications.html`. **Corollary 5.5:** for every `x>=468991632`, there is a prime `p` with `x<p<=x(1+1/(5000 log^2 x))`.

Current-record caution: a web check on 2026-08-28 also found later public/computational claims beyond `4*10^18`, including Gridbach (`https://gridbach.com/`, reporting an ongoing extension to about `4*10^18+5.1*10^14` as of July 2026) and a GPH journal article claiming `9*10^18` (`https://www.gphjournal.org/index.php/m/article/view/1155`, DOI `10.5281/zenodo.10391440`). I do **not** promote these to the rigorous lower bound used here: within this task I did not establish a peer-reviewed/reproducible audit standard comparable to Oliveira e Silva–Herzog–Pardi. Conservative claim retained: `N>4*10^18`.

## 2026-08-28 19:43 +08 — explicit nearest-prime “near miss” around N/2
Let `x=N/2`. By the published finite verification, `x>2*10^18`, hence Dusart Corollary 5.5 applies with a vast margin; also `x` is composite by the basic lemma.

[proved_lemma + literature] Right side: there is a prime `q` with
`x<q<=x(1+1/(5000 log^2 x))`, so `b=q-x <= x/(5000 log^2 x)`.

For a left-side prime, set `eps=1/(5000 log^2(x/2))` and `y=x/(1+eps)`. Then `y>x/2>10^18`, so Corollary 5.5 applies. Since `y>x/2`, `log y>log(x/2)` and thus `1/(5000 log^2 y)<eps`. It supplies a prime
`y<p<=y(1+1/(5000 log^2 y))<y(1+eps)=x`.
Therefore `a=x-p < x eps/(1+eps) < x/(5000 log^2(x/2))`.

So a least counterexample has primes on both sides of its midpoint at explicitly bounded distances `a,b`, but **never with `a=b`**. Since `p,q` are odd, `a` and `b` have the same parity, hence `|a-b|` is a nonzero even integer, at least 2. Their already-valid Goldbach sum is
`p+q = N + (b-a)`,
with
`0<|b-a| < x/(5000 log^2(x/2)) + x/(5000 log^2 x)`.
This is a rigorous near-miss statement, not a representation of `N`.

Failed descent check: if `b<a`, then `p+q<N`, but minimality adds nothing—the number `p+q` is already explicitly Goldbach by `(p,q)`. If `b>a`, then `p+q>N`, outside the range controlled by minimality. Prime-gap bounds control the *size* of the asymmetry but not its vanishing/sign, so they do not force `a=b`.

Baker–Harman–Pintz would asymptotically sharpen the scale to `O(x^0.525)` on each side (the right side follows by applying their left-interval theorem to a slightly larger endpoint), but its stated Theorem 1 leaves the threshold `x0` unspecified. It is therefore invalid to infer merely from `N>4*10^18` that `x>x0`. This is an explicit finite-exception blocker; I do not use the `x^0.525` bound unconditionally for the hypothetical least `N`.

## 2026-08-28 19:47 +08 — exact prime-gap / Goldbach-representation intersection condition
For an even `d=2h` with `2<=d<=N-4`, define
- `R_d = {p prime : N-d-p is prime}` (ordered first summands of Goldbach representations of the lower even number `N-d`), and
- `G_d = {p prime : p+d is prime}` (lower endpoints of prime pairs with gap exactly `d`).

[proved_lemma] Minimality gives `R_d != empty`, while the assumption that `N` is a counterexample forces
`R_d ∩ G_d = empty`
for every such even `d`. Indeed, if `p` lay in the intersection, then with `q=N-d-p` prime one would have `N=(p+d)+q` as a sum of two primes.

This isolates the exact missing alignment in a prime-gap descent. A prime-gap theorem proving that `G_d` is large, or even infinite, does not by itself contradict minimality: it must force an element of `G_d` to be a *Goldbach summand of the specific integer `N-d`*. Minimality supplies `exists p in R_d`; a gap theorem supplies `exists r in G_d`; replacing those two existential witnesses by one common witness is an invalid quantifier swap.

The full reflected-shift lemma is the two-sided refinement: if `p+q=N-d`, then for every even split `d=e+(d-e)` with `0<=e<=d`, the simultaneous conditions `p+e prime` and `q+(d-e) prime` are forbidden.

Concrete circularity trap: choose a prime pair `r,r+d`, then invoke Goldbach for `N-d` and silently take its representation to be `r+(N-d-r)`. This assumes `N-d-r` is prime, which is exactly the unproved alignment needed to conclude `N=(r+d)+(N-d-r)`.

## 2026-08-28 19:50 +08 — locally admissible fixed-gap conditional route
Take the fixed gap `d=6`. Consider the three affine forms in an integer variable `p`:
`p`, `p+6`, `N-6-p`.
For every prime modulus `l`, these forms have a simultaneous residue class avoiding divisibility by `l`:
- modulo 2, choose `p` odd;
- modulo 3, the first two forms coincide mod 3, so at most two residues are forbidden (`0` and `N mod 3`);
- for every `l>=5`, at most three residues are forbidden, fewer than all `l` residues.
By CRT, every finite set of local congruence tests is simultaneously passable. Thus there is no local obstruction to finding a prime `p` with all three forms prime.

[conditional / heuristic] If one had a sufficiently uniform Hardy–Littlewood-type theorem for this `N`-dependent triple of linear forms, one would expect many such `p` for large `N`; any one would give
`N=(p+6)+(N-6-p)`.
But proving this is substantially stronger than the available input: it contains the fixed prime-pair condition `p,p+6` and requires its intersection with the Goldbach complement. Hence this is not a proved descent; it restates the missing prime-correlation problem in a sharper form.

## 2026-08-28 19:53 +08 — additive identities supplied by minimality
[proved_lemma] Minimality gives many higher-arity representations but no collapse mechanism:
1. If `A,B` are even with `A,B>=4` and `A+B=N`, then each is Goldbach: `A=p1+p2`, `B=p3+p4`, so `N=p1+p2+p3+p4`. This holds for every such even split of `N`.
2. For every odd prime `r<=N-5`, both `N-r-1` and `N-r+1` are even, lie in `[4,N)`, and hence are Goldbach. Therefore there exist primes `a,b,c,d` with
   `N-1=r+a+b` and `N+1=r+c+d`.
3. Taking the special lower even `2p<N` for any prime `p<N/2`, the explicit representation `2p=p+p` plus the shift-obstruction endpoint immediately recovers that `N-p` is composite. Thus the general nearby-shift formalism contains the basic mirror-complement obstruction rather than transcending it.

Why the four-prime identities do not descend: regrouping four odd primes into sums produces even integers, normally composite; minimality can re-represent those lower even sums by two primes but does not merge two prime summands into one prime. Any proposed “collapse” must introduce a new primality statement, and that new statement is precisely where the proof burden reappears.

## 2026-08-28 19:55 +08 — abstract additive model showing minimality alone is insufficient
[proved_lemma / meta-obstruction] Pure sumset minimality, without prime-specific structure, cannot force the missing endpoint. For any `N=4m` with `m>=2`, let
`A={2} union {odd integers a : 3<=a<=N/2-1}`.
Then every even integer `E` with `4<=E<=N-2` lies in `A+A`, but `N` does not:
- `4=2+2`;
- for `6<=E<=N/2+2`, use `E=3+(E-3)`, with both odd summands in `A`;
- for `N/2+2<=E<=N-2`, use `E=(N/2-1)+(E-N/2+1)`, again with both odd summands in `A`;
- the largest odd element of `A` is `N/2-1`, so any sum of two odd elements is at most `N-2`, and sums involving 2 cannot reach `N` either.
Thus a set can have *all* lower even sums present and the next endpoint absent. Any valid contradiction must exploit genuinely arithmetic facts about primes, not the order-minimality pattern alone.

## 2026-08-28 19:58 +08 — multi-neighbor computation and resource stop
I attempted to test whether an ordinary Goldbach integer can satisfy the **full reflected-shift obstruction simultaneously for several consecutive `h`**.
- First direct sieve search up to 300,000 timed out after about 67 s.
- A reduced/optimized direct search up to 30,000 also timed out after about 27 s.
- I then capped the experiment to 6,000; it completed in about 1.3 s. It reconfirmed `E=40` as the first example for `h=1`, but found no ordinary Goldbach `E<6000` satisfying the full obstruction for both `h=1` and `h=2` simultaneously (hence none for `h<=3` or `h<=4`).
- I considered an FFT convolution test to one million, but the Local Shell Python environment has no `numpy`; the attempt failed immediately with `ModuleNotFoundError`. I did not install packages or escalate to heavier computation, honoring the resource-discipline rule.

Interpretation: the absence below 6000 is **not** promoted to a lemma. The combined `h=1,h=2` obstruction says that every prime occurring in every Goldbach representation of `E` lacks a prime predecessor at gap 2 or 4 (with the `h=2` middle split also excluded). Proving that every sufficiently large Goldbach `E` has a representation using a prime with predecessor gap 2 or 4 would itself require strong special-prime additive information; infinitude of fixed gaps 2 or 4 is not known. Hence the finite observation does not create a rigorous descent route.

Decision: stop this computational branch. It generated a useful formulation but no proof-quality infinite statement.

## 2026-08-28 20:01 +08 — stress test of the candidate routes
- **Parity:** the sieve-cover reformulation requires proving that some `N-p` has no prime divisor up to its square root, i.e. is prime. Ordinary sieve lower bounds are precisely weakest at distinguishing one prime factor from an even/odd number of prime factors. No parity-breaking input emerged here.
- **Hidden averaging:** knowing every lower even has at least one representation is pointwise below `N`, but average theorems about representation counts do not force the coefficient at the single endpoint `N` to be positive. An isolated exceptional endpoint is compatible with an average statement unless a pointwise error term is proved.
- **Uniformity:** heuristic prime-tuple/circle-method main terms would be positive, but the required error control must be uniform in the `N`-dependent shifts and strong enough for this particular `N`. Replacing a uniform theorem by “for most N” is invalid for a least counterexample.
- **Sign:** a positive expected/main term does not prove `r(N)>0` unless the signed error is strictly smaller pointwise. None of the nearby identities controls that sign.
- **Convergence:** no infinite product/series is used as proof. The local CRT product is finite and exactly positive. Any singular-series discussion for the triple-prime heuristic remains heuristic unless convergence and a uniform asymptotic with controlled error are supplied.
- **Finite exceptions:** the published `4*10^18` verification gives a hard finite cutoff. By contrast BHP Theorem 1 has an unspecified numerical `x0`; it cannot be fused with that cutoff without an explicit comparison.
- **Circularity / quantifiers:** the dominant failure mode is selecting a desired prime-gap endpoint and then treating it as a summand in an unrelated minimality-guaranteed Goldbach representation. The exact requirement is `R_d ∩ G_d != empty`; neither `R_d != empty` nor `G_d != empty` separately implies it.

No candidate_breakthrough survives these checks.

## 2026-08-28 20:06 +08 — finalization checkpoint
- Verified output directory contains only `TRACE.md` and `RESULT.md` as research deliverables.
- Independently computed `RESULT.md` SHA-256: `fa103a8d2dc17ba922ca2a17925c92eea0cd9a029b38978b446ffeb23bfb81f7`.
- Reported final LSM progress with unresolved blockers: representation/gap alignment, sieve parity, lack of exact midpoint symmetry from prime-gap bounds, and lack of pointwise uniformity from averaged inputs.
- Marked LWS child `goldbach-g17-260828` complete successfully with completion ref `sha256:fa103a8d2dc17ba922ca2a17925c92eea0cd9a029b38978b446ffeb23bfb81f7`; LWS returned durable task status `completed`, generation 1, protocol revision 4, legacy state `COMPLETED`.
- No local Lean compilation was run. No push was performed. No shared file was edited.
