# G845 RESULT — strict-blind duplicate / hostile audit of the classical-BV bad-semiprime theorem

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N` throughout.
Status: **proved_lemma, literature-dependent only on the standard one-dimensional upper linear sieve, Bombieri--Vinogradov, PNT/Mertens, and Runbo Li's published `1.9728` theorem. Goldbach remains OPEN.**

## 1. Executive verdict

Let `1<a<2`. For a genuine semiprime complement `N-p=rq`, order the two prime factors canonically as `r<=q` and define the physical bad count

\[
B_a(N)=\#\{N=p+rq:\ p,r,q\ \text{prime},\ r\le q,\ r>q^{a-1}\}.
\]

Put

\[
\beta=\frac{a-1}{a}.
\]

The strongest leading coefficient obtained by the **classical prime-preserving fixed-`r` upper linear sieve with Bombieri--Vinogradov level `1/2`** is

\[
\boxed{
B_a(N)\le
\left(8\bigl(2-a-\log(a-1)\bigr)+o(1)\right)
C(N)\frac{N}{(\log N)^2}
}
\tag{G845.1}
\]

with

\[
C(N)=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}.
\]

The true bad condition is not the false hard cutoff `r>N^beta`. Exactly,

\[
r>q^{a-1}
\iff r>(rq)^\beta.
\tag{G845.2}
\]

Therefore bad representations can occur with `r<N^beta` whenever `m=N-p=rq<N`. G845 independently proves that the entire sub-`N^beta` bad branch is nevertheless

\[
o\!\left(C(N)N/\log^2N\right),
\]

so it does not alter the leading coefficient.

Numerically,

\[
K_{\rm BV}(a):=8(2-a-\log(a-1)),
\]

gives

- `K_BV(1.768)=3.967724366675719...`,
- `K_BV(1.770)=3.930918113075260...`,
- `K_BV(1.900)=1.642884125262612...`.

Runbo Li's published fixed-`N` lower theorem is

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{\log^2N}.
\tag{G845.3}
\]

The unique crossing of `K_BV(a)=1.9728` is

\[
\boxed{a_{\rm BV}=1.880577423557391\ldots.}
\tag{G845.4}
\]

Hence classical BV plus the standard prime-preserving linear upper sieve **does not reach `a=1.768`**. It yields Proposition `(1+a)` by direct one-count subtraction for every fixed

\[
a>a_{\rm BV},
\]

once `N` is sufficiently large depending on the fixed margin.

This independently confirms the final G805 / Route397 coefficient and threshold after correction of one error in G845's own frozen blind provisional derivation. It does not prove binary Goldbach.

## 2. Strict-blind chronology and the provisional correction

The task required a strict-blind derivation before reading G805, Route397, or derivatives.

Before unblinding, G845 wrote and froze

`outputs/G845/PROVISIONAL.md`

with SHA-256

`c6d52e77b71f2345b604ce077a2f06087219d3eb835c9e46f4eeef97f1b14c54`.

That file correctly derived:

1. the physical one-count definition of `B_a`;
2. the exact condition (G845.2);
3. the need to retain the true bad branch below `N^beta`;
4. the fact that a logarithmic sub-threshold collar is lower-order;
5. the fact that classical BV cannot plausibly reach `a=1.768`.

However its leading coefficient was wrong. It stated

\[
8\int_\beta^{1/2}\frac{du}{u(1-u)}
=8\log\frac1{a-1}.
\]

After the freeze, G805 and Route397 were opened. Their coefficient contains the kernel `1/[u(1-u)^2]`. Rechecking the blind calculation from first principles identified the exact error: for fixed `r=N^u`, the natural long-prime scale is

\[
X_r=N/r=N^{1-u},
\]

and the fixed-`r` prime-pair upper sieve contributes

\[
X_r/(\log X_r)^2,
\]

not `X_r/[\log N\log X_r]`. The blind provisional lost one factor `(1-u)^{-1}` when normalizing the two logarithms. The frozen file is intentionally preserved unchanged as audit evidence; the corrected calculation below is the final result.

### Blind-boundary caveat

Before the provisional freeze, a task-title inventory exposed only the title of G805 (`Alternative independent derivation of the bad-semiprime upper bound`). The G845 task packet itself already identified G845 as a duplicate of G805. No G805 mathematical content, coefficient, proof, Route397 content, or derivative result was read before the freeze. A broad keyword search was also run with G805 output and Route397 explicitly excluded; the returned snippets did not expose their theorem or coefficient. This chronology is recorded rather than silently claiming a stronger blind state than occurred.

G824 and G830 were explicitly forbidden positive evidence at dispatch. G845 did not read or use either one positively, before or after the dependency gate; their later state is irrelevant to this proof.

## 3. Physical bad count and exact geometry

Runbo Li defines

\[
D_{1,2}(N)=\#\{p\le N:\ p\ \text{prime},\ N-p=P_2\},
\]

where `P_2` has at most two prime factors counted with multiplicity.

For a genuine semiprime complement

\[
m=N-p=rq,
\]

order the two prime factors as `r<=q`. This is a canonical one-count parametrization, including the square case `r=q`.

Write

\[
b=a-1\in(0,1),\qquad \beta=\frac{b}{1+b}=\frac{a-1}{a}.
\]

The bad condition is

\[
r>q^b.
\]

Since `m=rq`,

\[
r>q^b
\iff r^{1/b}>q
\iff r^{1+1/b}>rq=m
\iff r>m^{b/(1+b)}=m^\beta.
\]

Thus (G845.2) is exact.

Two competing upper bounds for `q` are

\[
q<r^{1/b}
\]

from badness and

\[
q<N/r
\]

from positivity of `p=N-rq`.

They cross when

\[
r^{1/b}=N/r,
\]

i.e.

\[
r=R_0:=N^\beta.
\]

Hence the physical bad set naturally splits into

- **sub-threshold branch** `r<=R_0`, where `q<r^{1/b}` is active;
- **main branch** `R_0<r<=N^{1/2}`, where `q<N/r` is active.

This split retains the true condition. No false replacement `r>N^beta` is made.

## 4. Fixed-`r` prime-preserving classical upper sieve

Fix a prime `r` with `r\nmid N`, and let `X` be a fixed positive power of `N`. Consider the prime-indexed sequence

\[
\mathscr A_r(X)=\{N-rq:q\le X,\ q\text{ prime}\}.
\]

For squarefree `d` composed of odd primes and satisfying `(d,Nr)=1`,

\[
|\mathscr A_{r,d}(X)|
=\pi(X;d,N\bar r).
\]

The residue class `N\bar r (mod d)` is reduced. Thus Bombieri--Vinogradov gives, for any fixed `A>0`, a `B=B(A)` such that with

\[
D=X^{1/2}(\log X)^{-B},
\]

\[
\sum_{d\le D}\max_{(c,d)=1}
\left|\pi(X;d,c)-\frac{\operatorname{Li}(X)}{\varphi(d)}\right|
\ll_A \frac{X}{(\log X)^A}.
\tag{G845.5}
\]

The maximum over reduced residue classes makes the bound uniform in the fixed adversarial `N` and in `r`.

For the dimension-one upper linear sieve, write

\[
\frac{\omega(\ell)}{\ell}=\frac1{\ell-1}
\]

for odd primes `\ell\nmid Nr`. The local product is

\[
V_{N,r}(z)
=\prod_{\substack{2<\ell<z\\\ell\nmid Nr}}
\left(1-\frac1{\ell-1}\right).
\]

Using

\[
\frac{\ell-2}{\ell-1}
=\left(1-\frac1\ell\right)
\left(1-\frac1{(\ell-1)^2}\right)
\]

and Mertens' theorem gives

\[
V_{N,r}(z)
\le
\frac{2e^{-\gamma}}{\log z}
C(N)\frac{r-1}{r-2}(1+o(1)).
\tag{G845.6}
\]

Take, for example,

\[
z=D^{1/2},\qquad s=\frac{\log D}{\log z}=2.
\]

The standard linear-sieve upper function satisfies

\[
F(2)=e^\gamma.
\]

Since

\[
\log z=(1/4+o(1))\log X,
\qquad
\operatorname{Li}(X)\sim X/\log X,
\]

the main term becomes

\[
\boxed{
\#\{q\le X:q\text{ prime},\ N-rq\text{ prime}\}
\le
(8+o(1))C(N)\frac{r-1}{r-2}
\frac{X}{(\log X)^2}+E_r(X),
}
\tag{G845.7}
\]

with

\[
E_r(X)\ll_A X/(\log X)^A
\]

after the standard BV remainder sum.

### Why the local constant `8` is optimal within this exact classical template

More generally take `s=log D/log z`. For `1<=s<=3`, the standard upper sieve has

\[
F(s)=\frac{2e^\gamma}{s}.
\]

Because `D=X^{1/2-o(1)}`,

\[
\log z=(1/(2s)+o(1))\log X.
\]

Then

\[
F(s)\frac{2e^{-\gamma}}{\log z}
=
\left(\frac{2e^\gamma}{s}\right)
\frac{2e^{-\gamma}}{(1/(2s)+o(1))\log X}
=
\frac{8+o(1)}{\log X}.
\]

For `s>3`, the explicit formula for `F(s)` adds nonnegative integral terms, so `sF(s)>=2e^gamma`; no smaller leading constant results. Thus `8` is the optimum of the standard one-dimensional upper linear-sieve interface at BV level `1/2`, before introducing any switching, well-factorability, or beyond-square-root distribution theorem.

## 5. Endpoint repairs: small `p`, `r|N`, and one-count

### Small prime values of `p`

The sifted set removes a prime value `p=N-rq<z` because `p` divides itself. Restore these representations globally rather than separately for every `r`.

Across the canonical target set, a fixed prime `p` determines `m=N-p`; if `m` is semiprime, its canonical factorization `m=rq` with `r<=q` is unique. On every relevant branch,

\[
X\le N^{1/a+o(1)},
\]

hence with the above choice

\[
z\le N^{1/(4a)+o(1)}.
\]

Therefore the total restored small-`p` count is

\[
O(\pi(N^{1/(4a)+o(1)}))
=o(N/\log^2N).
\]

### Prime `r` dividing `N`

If `r|N`, then

\[
p=N-rq
\]

is divisible by `r`. If `p` is prime, necessarily `p=r`. For each prime divisor `r|N` there is then at most one possible `q`, so this contributes at most

\[
O(\omega(N))=o(N/\log^2N).
\]

### One-count chronology

The physical target is first canonically counted with `r<=q`. Only after embedding it into a positive upper-sieve count may conditions such as `q>=r` be dropped. No negative Möbius, kappa, or root-number sign is reused after positivity; this route has no signed cancellation step at all. The square `r=q` is counted once.

## 6. The true sub-`N^beta` bad branch is lower-order

This is the key repair to the false nominal cutoff.

On `r<=R_0=N^beta`, badness gives

\[
q<r^{1/b}.
\]

Choose

\[
\eta=\beta/2.
\]

### Very small `r<=N^eta`

Discard even the primality condition on `p`. Then

\[
\sum_{r\le N^\eta\atop r\text{ prime}}\pi(r^{1/b})
\ll N^{\eta(1+1/b)+o(1)}.
\]

But

\[
\eta(1+1/b)
=\frac12\frac{b}{1+b}\frac{1+b}{b}
=\frac12,
\]

so this is

\[
N^{1/2+o(1)}=o(N/\log^2N).
\]

### Intermediate `N^eta<r<=R_0`

Apply (G845.7) with

\[
X_r=r^{1/b}.
\]

The main contribution is bounded by

\[
\ll C(N)
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/b}}{(\log r^{1/b})^2}.
\]

Prime partial summation gives

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/b}}{(\log r^{1/b})^2}
\ll_a
\frac{R_0^{1+1/b}}{(\log N)^3}.
\]

Since

\[
R_0^{1+1/b}
=N^{\beta(1+1/b)}=N,
\]

this is

\[
O_a(N/\log^3N)
=o(N/\log^2N).
\]

The summed BV error is also negligible:

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{X_r}{(\log X_r)^A}
\ll_a \frac{N}{(\log N)^{A+1}}
\]

for fixed sufficiently large `A`.

Because `C(N)` is bounded below by the positive twin-prime product, ordinary `o(N/log^2N)` is also `o(C(N)N/log^2N)`.

Therefore

\[
\boxed{
B_a^{(<R_0)}(N)
=o\!\left(C(N)\frac{N}{\log^2N}\right).
}
\tag{G845.8}
\]

This proves rigorously that the physical bad points below the nominal cutoff exist but have no main-term coefficient.

## 7. Main branch and the corrected coefficient

For

\[
R_0<r\le N^{1/2},
\]

positivity is the active bound, so take

\[
X_r=N/r.
\]

Using (G845.7) and summing over prime `r`,

\[
B_a^{(\ge R_0)}(N)
\le
(8+o(1))C(N)N
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
+o\!\left(C(N)\frac{N}{\log^2N}\right).
\tag{G845.9}
\]

The factor `(r-1)/(r-2)=1+O(1/r)` changes only a lower-order amount because `r>=N^beta` on this branch.

Prime partial summation with

\[
r=N^u
\]

gives

\[
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
=
\frac{1+o(1)}{(\log N)^2}
\int_\beta^{1/2}\frac{du}{u(1-u)^2}.
\tag{G845.10}
\]

The extra `(1-u)^{-1}` relative to the frozen provisional comes from the **second** factor of `log X_r=(1-u)log N` in (G845.7).

Now

\[
\int\frac{du}{u(1-u)^2}
=\log\frac{u}{1-u}+\frac1{1-u}.
\]

At `u=1/2`, this equals `2`. At `u=beta`,

\[
\frac{\beta}{1-\beta}=a-1,
\qquad
\frac1{1-\beta}=a.
\]

Therefore

\[
\int_\beta^{1/2}\frac{du}{u(1-u)^2}
=2-a-\log(a-1).
\tag{G845.11}
\]

Combining (G845.8)--(G845.11) proves (G845.1).

## 8. Remainder summation is fixed-target, not target-averaged

For each fixed `r`, BV is applied at the scale `X_r` with a maximum over reduced residue classes. We then sum over the internal prime factor `r`; the target `N` remains fixed throughout.

On the main branch,

\[
X_r=N/r,
\]

so

\[
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}
\frac{X_r}{(\log X_r)^A}
\ll_a
\frac{N}{(\log N)^A}
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}\frac1r
\ll_a \frac{N}{(\log N)^A}.
\]

The prime harmonic sum over a fixed power interval is `O_a(1)`.

On the sub-threshold branch, the estimate in Section 6 gives `O_a(N/log^{A+1}N)`.

Choose `A>3`. All BV discrepancies are then `o(N/log^2N)`. No averaging over `N`, no almost-all target statement, and no target-density inference is used anywhere.

## 9. Numerical threshold and the published `1.9728` subtraction

Runbo Li's published Theorem 1.1 states for every sufficiently large even `N`

\[
D_{1,2}(N)\ge 1.9728 C(N)\frac{N}{\log^2N}.
\]

If

\[
B_a(N)<D_{1,2}(N),
\]

then at least one representation counted by `D_{1,2}` is not an `a`-bad genuine semiprime. Such a representation has either a prime complement (automatically a Proposition `(1+a)` representation, taking `r=1`) or a canonical semiprime complement `rq` with

\[
r\le q^{a-1}.
\]

Thus a sufficient asymptotic inequality is

\[
8(2-a-\log(a-1))<1.9728.
\]

The unique crossing in `(1,2)` is

\[
a_{\rm BV}=1.880577423557391\ldots.
\]

Diagnostic values from `coefficient_check.py` are

- `a=1.768`: `K_BV=3.967724366675719`, margin `1.9728-K_BV=-1.994924366675719`;
- `a=1.770`: `K_BV=3.930918113075260`, margin `-1.958118113075260`;
- `a=1.900`: `K_BV=1.642884125262612`, margin `+0.329915874737388`.

Thus the classical route is far too weak at `1.768`, but comfortably succeeds at `1.9`.

## 10. Post-freeze comparison with G805 and Route397

Only after the G845 provisional was hashed and made read-only were the following opened:

- `outputs/G805/RESULT.md`, SHA-256 `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`, read-only and hash-valid;
- `synthesis/PARENT_ROUTE_397_candidate_BV_1plus1p880577.md`, SHA-256 `87cb2f46e49e293ea9fcf2b8e449d830227fe09b90cb9d56cf994e980137518e`.

After correcting the lost `log X_r`, G845 agrees with G805 on all substantive points:

1. exact physical bad condition;
2. lower-order sub-`N^beta` branch;
3. fixed-`r` local upper-sieve constant `8`;
4. main kernel `1/[u(1-u)^2]`;
5. coefficient `8(2-a-log(a-1))`;
6. crossing `a_BV=1.880577423557391...`;
7. failure of classical BV to reach `1.768`.

This is therefore an independent hostile duplicate that **confirms** Route397, with a transparent self-correction preserved in the blind audit record.

## 11. Primary-source and current-status audit

### Runbo Li lower bound

Primary source preserved locally:

`outputs/G845/sources/runbo_li_2026.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

The journal paper is Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Mathematical Reports 28(78) (2026), nos. 1--2, 39--61**, DOI `10.59277/mrar.2026.28.78.1.2.39`. The PDF defines `D_{1,2}` and states Theorem 1.1 with the constant `1.9728` in exactly the normalization used above. The current Romanian Academy issue page and the author's current publication page were checked on 2026-09-01; targeted searches found no correction, erratum, or withdrawal notice.

### Standard linear sieve and Bombieri--Vinogradov

A current primary research source was independently read and preserved:

`outputs/G845/sources/li_liu_1plus1p9_v2.tex`

SHA-256:

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224, current source dated 2026-08-12, explicitly records:

- the standard linear-sieve upper/lower lemma;
- `F(s)=2e^gamma/s` for `1<=s<=3`;
- Bombieri--Vinogradov in equation (1.11) with level `x^(1/2)/log^B x` and maxima over `y<=x` and reduced residue classes;
- the statement that the weighted Pan--Ding theorem includes the classical BV theorem.

Historical primary provenance was also checked against Henryk Iwaniec's current official IMPAN records for *Rosser's sieve* (Acta Arith. 36 (1980), 171--202) and *A new form of the error term in the linear sieve* (Acta Arith. 37 (1980), 307--320), and against the current publisher record for Bombieri's *On the large sieve* (Mathematika 12 (1965), 201--225). No correction/withdrawal affecting the standard interfaces used here surfaced.

No modern beyond-square-root result, Bado transfer, G824, G830, switching theorem, well-factorable gain, or target-average theorem is used positively in G845.

## 12. Claim ledger

- `proved_lemma`: exact equivalence `r>q^(a-1) iff r>(rq)^((a-1)/a)`.
- `proved_lemma`: physical bad branch below `N^((a-1)/a)` is lower-order at `C(N)N/log^2N` scale.
- `proved_lemma` + standard literature: classical prime-preserving BV/linear-sieve bound (G845.1).
- `proved_lemma`: within the standard one-dimensional level-`1/2` upper-sieve template, the fixed-`r` leading constant cannot improve below `8` by changing the sieve parameter `s`.
- `finite_verified` diagnostic: coefficient values and crossing `a_BV=1.880577423557391...`.
- `literature`: Runbo Li's published `1.9728` lower bound; standard linear sieve; Bombieri--Vinogradov; PNT/Mertens.
- `refuted`: G845's own frozen provisional coefficient `8 log(1/(a-1))`; the error was the loss of one `log X_r` factor.
- `comparison`: G805 and Route397 agree with the corrected theorem after blind freeze.
- `open`: reaching `a=1.768` by classical BV; any route to `a=1`; binary Goldbach.

**Goldbach remains OPEN.**
