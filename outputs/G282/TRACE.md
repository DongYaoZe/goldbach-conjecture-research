# G282 TRACE — sieve-divisor / actual-modulus / gcd-class averaging

Date: 2026-08-30
Durable child: `goldbach-g282-260830`
Logical session: `s_a71ff92c3570bf432373b3f0`
Session run: `r_b0793b1ff598f80e30ec077b`

## 0. Scope and discipline

Task packet: `tasks/G282.md`.  Only `outputs/G282/` is written.  No Lean/lake and no push.

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G282.md`;
- parent routes `PARENT_ROUTE_111`, `117`, `118`, `121`, `122`;
- cached primary-source text of Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123, specifically Proposition 3 on p.115.

No sibling task named as an independent duplicate was consulted.

The inherited hard object is the Route118 expansion

\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\]

with the selector coefficient family `c_R(q)`, and in particular the isolated `q=1` atom.  Route118 has already removed the actual-modulus Type-I range

\[
\frac{d}{(d,q)}\le (N/q)^{1/2} (\log(N/q))^{-B}.
\]

The purpose here is to test whether one can obtain additional square-root reach by dividing the residue and modulus by their gcd with the fixed target, or by averaging over the resulting sieve divisors/gcd classes.

---

## 1. Primary-source audit: maximal all-residue Möbius BV

The cached primary text is

`outputs/G238/sources/murty_vatwani_chowla.txt`, SHA-256
`3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

Bibliographic header: M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33, No.2 (2018), 111--123.

Proposition 3, p.115 (stated as cf. Corollary 1 of Siebert--Wolke): for every fixed `A>0` there is `B>0`, depending on `A`, such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{T1}
\]

Important interface facts checked directly from the source text:

1. the maximum is over **all** residue classes `a (mod q)`, not merely primitive ones;
2. there is a maximal endpoint `y<=x`;
3. the modulus range is square-root with logarithmic loss;
4. the theorem is unweighted in `n`; a monotone/logarithmic weight with total variation `O(log N)` is admissible only after Abel summation and one spare logarithm;
5. it does not state a theorem for a family of sequences `mu(n) 1_{(n,h)=1}` with a parameter `h` varying with the modulus.

This is the only external theorem actually used in the new no-go argument.

---

## 2. Exact gcd descent inside the Route118 equation

Start from one Route118 cell

\[
dk+qm=N.
\tag{2.1}
\]

Put

\[
g=(d,q),\qquad d=ga,\qquad q=gc.
\]

If `g` does not divide `N`, the cell is empty.  Otherwise write `N=gM`.  Since `(a,c)=1`, (2.1) becomes

\[
ak+cm=M.
\tag{2.2}
\]

Route118 treats `a=d/(d,q)` as the actual progression modulus for `m`.

Now take the gcd of this actual modulus with the fixed residue target:

\[
h=(a,M),\qquad a=hr,\qquad M=hX.
\tag{2.3}
\]

Because `(a,c)=1`, also `(h,c)=1`.  From

\[
hrk+cm=hX
\]

we obtain `h|m`; write

\[
m=ht.
\]

Then the equation descends exactly to

\[
\boxed{rk+ct=X,}
\tag{2.4}
\]

with

\[
(r,X)=1,\qquad (r,c)=1.
\]

Thus the residue class for `t` modulo `r` is primitive:

\[
t\equiv X\bar c\pmod r.
\tag{2.5}
\]

So at the level of congruence geometry the modulus really has fallen from `a=hr` to `r`.

### Möbius factor after the descent

For a nonzero term, `mu(d)mu(m) != 0`.  Then `d=ghr` and `m=ht` are squarefree.  In particular `(h,t)=1`, and the `h`-sign occurs twice.  On the surviving support,

\[
\boxed{
\mu(d)\mu(m)=\mu(g)\mu(r)\mu(t),
}
\tag{2.6}
\]

with the local exclusion

\[
\boxed{(t,h)=1.}
\tag{2.7}
\]

This is the first key structural fact: **the gcd sign cancels**.  Averaging over `h` does not inherit an alternating factor `mu(h)`.

The logarithmic weight is

\[
\log k=\log\frac{X-ct}{r},
\]

whose endpoint size plus total variation is `O(log N)` on any admissible interval.  If the local exclusion (2.7) were absent, Proposition 3 would indeed apply at the reduced modulus `r`.

---

## 3. Exact sieve expansion restores the original modulus

The local exclusion (2.7) is not optional: deleting it changes `mu(ht)` into `mu(h)mu(t)` at integers sharing a prime with `h`, where the original term is actually zero.

Expand it exactly:

\[
1_{(t,h)=1}=\sum_{e\mid(t,h)}\mu(e).
\tag{3.1}
\]

Therefore for any weight `w(t)` and residue `u (mod r)`,

\[
\sum_{t\equiv u\,(r)}\mu(t)1_{(t,h)=1}w(t)
=
\sum_{e\mid h}\mu(e)
\sum_{\substack{t\equiv u\,(r)\\e\mid t}}
\mu(t)w(t).
\tag{3.2}
\]

On nonzero `d`, `(h,r)=1`, hence `(e,r)=1`.  By the Chinese remainder theorem, the two congruences in the inner sum of (3.2) are one residue class modulo

\[
\boxed{er.}
\tag{3.3}
\]

The largest divisor in the exact expansion is `e=h`.  Its modulus is

\[
\boxed{hr=a=d/(d,q),}
\tag{3.4}
\]

which is precisely the original Route118 actual modulus before gcd descent.

Consequently, a termwise/L1 use of maximal Möbius BV on the exact sieve expansion requires **all** `er` in (3.2) to lie in the BV range.  Since `e=h` occurs with coefficient `mu(h)=+-1`, this condition includes

\[
a=hr\le X_0^{1/2}(\log X_0)^{-B}
\]

at the relevant scale.  The proposed gcd reduction therefore does **not enlarge the certified BV region at all** when exact coprimality is restored by ordinary inclusion--exclusion.

This is stronger than a mere divisor-cardinality warning.  Even if `tau(h)` were tiny, the single endpoint divisor `e=h` already re-inflates the modulus to `a`.

If one nevertheless takes absolute values over the sieve divisors, an additional `tau(h)` multiplicity appears.  Unlike Route118's `tau(q)` loss, which is already controlled by the selector reciprocal ledger, `h` is a divisor of the fixed target scale and is not accompanied by a new reciprocal coefficient in (3.2).  Thus a cardinality-based treatment is doubly unattractive; but the decisive obstruction is (3.4), not the size of `tau(h)`.

---

## 4. Fixed-N audit: what variable is really averaged?

After (2.4), the only theorem-facing averaging variable for Proposition 3 is the progression modulus `r` (or `er` after exact sieve restoration).  The fixed target becomes the residue `X c^{-1} (mod r)`, which is harmless **inside the square-root range** because (T1) maximizes over all residues and endpoints.

The new gcd variable `h` is not an independent random/translation variable:

- `h` is forced by `h=(a,M)` and hence is a divisor of the fixed target `M=N/g`;
- its Möbius sign cancels in (2.6);
- exact removal of its local prime factors creates the divisor family `e|h`, and the endpoint `e=h` restores the original modulus.

Thus fixed `N` is no longer fatal in the already-known Type-I range, but remains fatal beyond it: the gcd split does not manufacture the missing macroscopic target average.

---

## 5. The `q=1, h=1` identity class survives untouched

Route121 proves that the selector support is the atom `q=1` plus a gap and then a band `q>R`, and an ordinary smooth `q`-localizer can isolate the `q=1` atom.  In that atom, `g=c=1` and the equation is

\[
dk+m=N.
\tag{5.1}
\]

Now the gcd descent uses

\[
h=(d,N).
\]

The class `h=1` has **no sieve-divisor family at all**: (3.2) contains only `e=1`.  It is simply

\[
\sum_{\substack{dk+m=N\\(d,N)=1}}
\mu(d)\mu(m)\log k.
\tag{5.2}
\]

After the inherited square-root collar is removed, this contains the same fixed-target two-Möbius obstruction as Route111/117.

If one also localizes the logarithmic factor to `k=2`, the class becomes a parity-restricted affine Chowla slice of the form

\[
(\log2)
\sum_{d\ \mathrm{in\ the\ post\text{-}BV\ range}\atop (d,N)=1}
\mu(d)\mu(N-2d),
\tag{5.3}
\]

with the standard even-target rewriting of `mu(N-2d)` if desired.  There is one reflected value for each modulus `d`; progression averaging has degenerated to a one-point cell.  Any theorem stable under both ordinary `q` localization and a fixed-`k` localization therefore has to control this every-target two-Möbius correlation.  Maximal BV, BDH, or a large sieve used only after taking absolute values over the outer modulus does not supply that cancellation.

This does **not** prove that a specially weighted, non-localization-stable global aggregate cannot cancel.  It proves that the hoped-for generic family-over-moduli mechanism does not remove the hard identity class.

---

## 6. Reciprocal/multiplicity ledger

The search was explicitly required to avoid fake cardinality gains.

1. Existing selector gcd `g=(d,q)`: inherited Route118 bookkeeping has at most divisor-type multiplicity in `q` and a reciprocal selector ledger.  This part is already certified and is not the new obstruction.
2. New fixed-target gcd `h=(a,M)`: **unique** for each `(a,M)`, so the decomposition itself has no multiplicity loss.
3. Exact local-prime restoration: `e|h`, coefficient `mu(e)`, no reciprocal `1/e` in the identity (3.2), and the largest modulus is `er=hr=a`.
4. Gcd-class summation itself could in principle be log-safe if one had a genuinely scale-sensitive estimate `O((N/h)L^{-A})` per class; then reciprocal `1/h` weights would arise from the shortened scale.  No such theorem is produced here, and the `h=1` class would remain in any event.
5. Taking termwise absolute values over `e|h` produces `tau(h)` and loses the signed sieve structure.  This is forbidden as a claimed closure unless quantified; it is unnecessary for the no-go because `e=h` alone already proves no BV-threshold extension.

Target throughout is `o(N/log N)` for the full weighted master contribution.  Proposition 3 supplies arbitrary logarithmic saving only when the **actual modulus used after exact restoration** is below the square-root threshold.  The new descent does not alter that threshold.

---

## 7. Finite exact sanity check

A direct Python check (in-memory; no project file outside `outputs/G282`) tested the simpler `q=1` Route111 master

\[
\sum_{a>R}\mu(a)\sum_{ab<N-R}(\log b)\mu(N-ab)
\]

against the exact decomposition by `d=(a,N)`:

\[
a=dr,\quad N=dM,\quad n=M-rb,
\]

with the necessary conditions `(r,M)=1`, `(r,d)=1`, `(n,d)=1`.  For

`N = 60, 84, 90, 120, 210`, `R=4`,

the reconstructed sum agreed with the original to floating error at most `1.8e-14`, and every individual gcd class agreed exactly to the same precision.

Observed totals:

- `N=60`: `-4.314887331836`;
- `N=84`: `-3.317742374286`;
- `N=90`: `-14.111332282532`;
- `N=120`: `-24.723397972938`;
- `N=210`: `-73.375381862130`.

The same checker explicitly retained the primitive `b=2`, `d=1` slice; sample integer correlations were `-6,-8,0,-12,0` for the five targets.  These numbers are sanity checks only, not asymptotic evidence.

---

## 8. Conclusion reached

The useful new object is an exact **gcd-descent / sieve-reinflation lemma**:

> In a Route118 cell `dk+qm=N`, after dividing first by `g=(d,q)` and then by `h=(d/g,N/g)`, the progression modulus drops from `a=d/g=hr` to a primitive modulus `r`, and the two Möbius signs cancel the `h` sign.  But exact restoration of the forced condition `(t,h)=1` expands over `e|h` into progression moduli `er`, including `e=h`, whose modulus is again `hr=a`.  Hence ordinary maximal-BV/BDH/large-sieve treatment that resolves the sieve divisors separately gains no modulus range from this gcd descent.

The stronger fixed-target no-go is supplied by the identity class `q=1,h=1`, and after `k=2` localization by the surviving two-Möbius affine correlation.  A successful future theorem would have to exploit a **single signed coupled aggregate** across sieve/gcd classes without localization stability, or directly prove a fixed-target two-Möbius estimate.  Standard modulus averaging alone does not do it.

Goldbach remains OPEN.

## 9. Freeze / validation record

Pre-freeze independent SHA-256 of `RESULT.md`:

`9A15A9315B5C3D65257098E5AF0C5176A1998440FAA5D7497B419CCEFDBB0C8E`.

`git diff --check -- outputs/G282` returned clean; `git status --porcelain=v1 -- outputs/G282` showed only the new owned directory `?? outputs/G282/`; `secret_scan` on the two Markdown artifacts returned no findings.  The owned file set is exactly `TRACE.md` and `RESULT.md`.
