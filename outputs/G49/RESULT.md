# G49 RESULT — hostile audit of Route018 unique-divisor-shell obstruction

Date: 2026-08-28
Durable child: `goldbach-g49-260828`

## Verdict

**Route018 survives the hostile audit.** I found no sign, endpoint, squarefree-support, or coprimality error in its stated obstruction for every fixed `1/3<eta<1/2`. The choice of the reflected prime `n` before defining `N=m+n` is genuinely noncircular: the target `N` is not prescribed, so no Goldbach correlation is being assumed.

Two corrections/strengthenings emerged:

1. the phrase that the full Möbius-log identity cancels “across different dyadic H-blocks” is too loose, because the full identity also includes divisors on the other side of the `d>alpha` split; the safe statement is cancellation across the **full divisor lattice**, generally across shells and possibly across the `alpha` split;
2. the range `1/3<eta<1/2` is not sharp. The same three-prime construction extends, with different placement of `p,q` relative to the shell, to every fixed

\[
\boxed{0<\eta\le \frac12}.
\]

For `eta>1/2`, Route006's physical constraints themselves make a power-scale shell `H\asymp N^eta` eventually empty.

This remains only a **coefficient/termwise obstruction**. It does not imply that the full dyadic block is negative. Cancellation between different products `m` remains analytically open.

---

## 1. Exact reindexing and sign

The repaired Route011 physical block is

\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk).
\tag{1}
\]

Put `m=dk`. For each fixed `m<N`, all factorizations contributing to the shell give

\[
\boxed{
P_H=\sum_{m<N}\Lambda(N-m)A_H(m),
}
\tag{2}
\]

with

\[
\boxed{
A_H(m)=-\mu^2(m)
\sum_{\substack{d\mid m\\d>\alpha\\H\le m/d<2H}}
\mu(d)\log d.
}
\tag{3}
\]

The Route011 condition `d<N/H` is automatic in (3): if `m<N` and `k=m/d\ge H`, then

\[
d=\frac{m}{k}<\frac{N}{H}.
\]

All strict endpoints are therefore preserved.

If `m` is not squarefree, `mu^2(m)=0` and its coefficient vanishes. If `m` is squarefree and `k=m/d`, then `(d,k)=1` and

\[
\mu(d)=\mu(m)\mu(k),
\qquad
\log d=\log m-\log k.
\]

Hence

\[
\boxed{
A_H(m)=-\mu(m)
\sum_{\substack{k\mid m\\H\le k<2H\\m/k>\alpha}}
\mu(k)(\log m-\log k).
}
\tag{4}
\]

For the Route018 model

\[
m=\ell pq
\]

with three distinct primes and unique shell divisor `k=ell`, the complementary divisor is `d=pq`. Since `mu(pq)=+1`, directly from (3)

\[
\boxed{A_H(m)=-\log(pq)<0.}
\tag{5}
\]

The complementary formula gives the same sign because `mu(m)=-1` and `mu(ell)=-1`.

If `N-m=n` is prime, the physical summand is exactly

\[
\boxed{
\Lambda(N-m)A_H(m)=-(\log n)\log(pq)<0.
}
\tag{6}
\]

So the dangerous sign is real, not a bookkeeping artefact.

---

## 2. Möbius divisor identities

For every `m>1`,

\[
\sum_{d\mid m}\mu(d)=0.
\tag{7}
\]

Also

\[
\Lambda(m)=\sum_{d\mid m}\mu(d)\log(m/d),
\]

and using (7),

\[
\boxed{
\sum_{d\mid m}\mu(d)\log d=-\Lambda(m).
}
\tag{8}
\]

Thus for squarefree composite `m`, `Lambda(m)=0` and the unrestricted divisor Möbius-log sum is zero.

However, Route011 uses only `d>alpha` and one dyadic complementary shell. The full identity therefore does **not** force cancellation inside that shell, nor even necessarily within the union of high-divisor shells alone. For `m=ell p q` in the original Route018 scale range, some divisors lie below `alpha` and some above it. The exact safe interpretation is:

> the full Möbius-log identity cancels on the complete divisor lattice; after the `alpha` split and dyadic localization, that algebraic cancellation need not remain inside the physical block being estimated.

This is a wording refinement, not a failure of the obstruction.

---

## 3. Exact unique-shell criterion

Let `m=ell p q` with distinct primes. A simple sufficient condition for

\[
\{k\mid m:H\le k<2H\}=\{\ell\}
\tag{9}
\]

is that `H<=ell<2H`, each of `p,q` lies outside `[H,2H)`, and every product involving them also lies outside the shell. Two useful regimes are:

- **below-shell regime:** `p,q<H` and `pq>=2H`;
- **above-shell regime:** `p,q>=2H`.

In the first regime, `1,p,q` are below the shell while `pq,ell p,ell q,ell pq` are at or above `2H`. In the second, every divisor involving `p` or `q` is already above the shell. In either case the shell is exactly `{ell}`.

For the constructed negative term, `d=pq`. If `d>alpha`, then because `m=N-n<N` and `n` is an odd prime,

\[
k=\ell=\frac{m}{d}<\frac{m}{\alpha}<\frac{N-1}{\alpha}=K,
\tag{10}
\]

so the Route006/011 `k<K` condition is automatic as well.

Finally, if `n` is chosen distinct from `ell,p,q` and `N=m+n`, then modulo every prime divisor of `m`,

\[
N\equiv n,
\]

hence

\[
\boxed{(N,m)=1.}
\tag{11}
\]

Therefore all divisors `k,d` of this `m` are coprime to `N`, so the term survives the noncoprime exclusions used in Route006/011.

---

## 4. Noncircular PNT construction in the stated range

Fix `1/3<eta<1/2` and put

\[
s=\frac{1-\eta}{2}.
\]

Choose, by the prime number theorem, distinct odd primes in fixed positive-width multiplicative intervals at scales

\[
\ell\asymp X^\eta,
\qquad
p,q\asymp X^s,
\qquad
n\asymp X.
\tag{12}
\]

Define

\[
m=\ell pq,
\qquad
N=m+n.
\tag{13}
\]

Then

\[
m\asymp X^{\eta+2s}=X,
\qquad
N\asymp X,
\]

and `N` is even because `m,n` are odd. Also `N-m=n` is prime by construction.

Let `H` be the dyadic number with `H<=ell<2H`; then `H\asymp X^eta\asymp N^eta`.

Because `eta>1/3`, `s<eta`, so `p,q=o(H)`. Because `eta<1/2`,

\[
pq\asymp X^{1-\eta}\gg X^\eta\asymp H.
\]

Hence eventually `p,q<H` and `pq>2H`, giving the unique shell `{ell}`.

Moreover

\[
\frac{pq}{\alpha}
\asymp
N^{1/2-\eta}(\log N)^L\to\infty,
\]

so `d=pq>alpha`, and all conditions in Sections 1–3 hold.

### Why choosing `n` first is not circular

There is no prescribed target here. We first choose ordinary primes `ell,p,q,n`, then **define** an even target `N=ell p q+n`. Thus the reflected prime relation `N-m=n` is an identity, not a solution of a fixed-target prime-correlation problem. This proves existence of a subsequence of targets having a negative prime-reflected shell coefficient, which is exactly enough to refute a universal termwise nonnegativity or within-`m` pairing principle.

To make infinitude literal, choose a rapidly increasing sequence `X_j`; since `N_j\asymp X_j`, the resulting targets can be forced into disjoint size intervals and are therefore distinct.

No Goldbach-strength input is hidden here. PNT is more than sufficient for the required independent prime choices.

---

## 5. Stronger range: the same obstruction for all `0<eta<=1/2`

The original lower restriction `eta>1/3` is unnecessary. It was used only to put `p,q` **below** the shell. For `eta<1/3`, the same symmetric scaling puts them **above** it, which is just as good.

Keep

\[
s=(1-\eta)/2,
\qquad
\ell\asymp X^\eta,
\qquad
p,q\asymp X^s,
\qquad
n\asymp X,
\tag{14}
\]

and `m=ell p q`, `N=m+n`.

### Case `0<eta<1/3`

Now `s>eta`, hence

\[
\frac{p}{H},\frac{q}{H}\to\infty.
\]

Thus eventually `p,q>2H`; every divisor involving `p` or `q` lies above the shell, while `1<H` and `ell` is the unique shell divisor. Also

\[
d=pq\asymp X^{1-\eta}\gg \sqrt N,
\]

so `d>alpha`.

### Case `eta=1/3`

Here `s=eta`; exponent separation alone does not decide shell placement. Choose fixed multiplicative prime intervals with `ell` near one constant multiple of `X^(1/3)` and `p,q` at larger constants, so that `p,q>2H`. PNT supplies such primes for all sufficiently large scales. Then again the shell is unique and `d\asymp X^(2/3)>alpha`.

### Case `1/3<eta<1/2`

This is Route018's original below-shell argument.

### Case `eta=1/2`

Take `ell\asymp X^(1/2)` and `p,q\asymp X^(1/4)` with fixed multiplicative constants chosen so that `pq>2H`. Then `m\asymp X`, `N\asymp X`, `p,q=o(H)`, the shell is unique, and

\[
d=pq\asymp \sqrt N.
\]

For the Route006 cutoff `alpha=sqrt(N)/(log N)^L` with fixed positive `L`, `d>alpha` for sufficiently large `N`; fixed constants can also be chosen to make `d>sqrt(N)` if desired.

Therefore:

> **Strengthened unique-shell obstruction.** For every fixed `0<eta<=1/2` (with the Route006 fixed positive `L`), there are infinitely many even targets `N`, dyadic shells `H\asymp N^eta`, and squarefree `m<N` with `N-m` prime such that exactly one divisor `k|m` lies in `[H,2H)`, its complementary divisor satisfies `d>alpha`, all relevant factors are coprime to `N`, and the corresponding coefficient is strictly negative.

The upper endpoint is essentially sharp for Route006 power-scale shells. If `eta>1/2` and `H\asymp N^eta`, then every putative physical term has `k>=H` and `d>alpha`, so

\[
dk\gg \frac{N^{\eta+1/2}}{(\log N)^L}>N
\]

for large `N`, contradicting the required `dk<N`.

---

## 6. Finite verification

The parent script `outputs/PARENT/route018_unique_shell_probe.py` was executed unchanged and all assertions passed. Its three examples were reproduced exactly, including:

- `N=100000000`, `H=1024`, `(ell,p,q)=(1637,167,227)`, reflected prime `37942967`, `A_H=-10.542943829898158`;
- `N=100000000`, `H=4096`, `(ell,p,q)=(4127,107,131)`, reflected prime `42151841`, `A_H=-9.548026157663058`;
- `N=10000000000`, `H=4096`, `(ell,p,q)=(6521,821,1091)`, reflected prime `4159068569`, `A_H=-13.705373095285498`.

G49 also created `outputs/G49/independent_audit.py`. Its final run passed:

- 2500 randomized squarefree tests comparing the original `(d,k)` coefficient, the `m=dk` reindexing, and the complementary-divisor formula with strict endpoints;
- the three parent examples with independent primality, shell, sign, and coprimality checks;
- explicit endpoint diagnostics at `eta=1/3` and `eta=1/2`;
- additional independently constructed prime-reflected examples at eta labels `0.10,0.20,0.30,0.34,0.35,0.36,0.38,0.40,0.45,0.48,0.49`.

Finite computations are diagnostics only; the infinite statements above are analytic/elementary consequences of prime existence in fixed multiplicative intervals.

---

## 7. What Route018 proves and what remains open

The audit certifies the following negative statements about possible purely algebraic fixes:

1. `A_H(m)>=0` is false even when `N-m` is actually prime and all factors are coprime to `N`.
2. A dangerous positive-Möbius complementary divisor `d` need not have an opposite-parity partner from another divisor decomposition of the **same** `m` in the same dyadic shell.
3. The full identity `sum mu(d)log d=-Lambda(m)` cannot be localized to one dyadic physical block without additional analytic input.

But this does **not** prove

\[
P_H<0.
\]

Other products `m'` in the same shell may contribute with either sign. Therefore the surviving analytic problem is cancellation **between different products `m`**, equivalently among distinct reflected values `N-m`, or some still more global signed structure.

So Route018 is a valid obstruction to a within-`m` parity-cancellation shortcut, not a proof of negativity of the whole block and not a proof or disproof of Goldbach.

## Classification

- exact reindexing and squarefree complementary formula: **proved_lemma**;
- signs/endpoints/coprimality of the unique-shell term: **proved_lemma**;
- full Möbius-log divisor identity: **standard exact identity**;
- Route018 construction for `1/3<eta<1/2`: **survives hostile audit**;
- reflected-prime choice before defining `N` is circular: **refuted**;
- original eta range is sharp: **refuted**;
- strengthened construction for every fixed `0<eta<=1/2`: **proved_lemma**;
- wording that cancellation occurs only among high-side dyadic blocks: **requires correction/qualification**;
- total block negativity: **open / not implied**;
- Goldbach conjecture: **open**.

No Lean/lake compilation was used. No push was performed.
