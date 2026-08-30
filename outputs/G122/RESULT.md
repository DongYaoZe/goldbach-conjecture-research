# G122 RESULT — Chen/Wu/beta-sieve does not close the eta>1/3 nonrough sector

Date: 2026-08-29  
Durable child: `goldbach-g122-260829`  
Logical session: `s_734951a42b8e00e5c6d38fd1`  
Session run: `r_4c3c34b1d7998463b3971c0b`

## Executive verdict

**NO CLOSURE.** I aggressively tested the `eta>1/3` sign phase with the exact Route006 centered weight

\[
\boxed{
E_{N,\alpha}(m)
=W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)+o(1),
\qquad \alpha=N^\eta,
}
\]

on primitive squarefree bulk, using the complete centered mean verified independently by G119/G120 and the legal rough-sector deletion verified by G121.

The hoped-for estimate

\[
\text{total potentially negative nonrough mass}
< (e^\gamma-o(1))\frac N{\log N}
\tag{T}
\]

is **not obtained** by current Chen/Wu/linear-beta-sieve machinery. There are three nested exact failures.

1. **First structural failure — P2/crossing support is incomplete.** After the favorable rough sector is dropped, negative mass is not confined to semiprimes or to smooth-core crossings `a>alpha`. There is an exact parity-only cell
   \[
   m=p_1p_2q,\qquad p_1p_2\le\alpha<q,
   \]
   with
   \[
   W_{\rm high}=0,\qquad \mu(m)=-1,\qquad
   E_{N,\alpha}(m)=-\mathfrak S(N)+o(1)<0.
   \]
   This `Omega=3` sector lies outside the `P_2` support of the classical Chen/Wu Goldbach certificate. Thus a P2-only or `a>alpha`-only closure already misses genuine negative Route006 mass.

2. **First analytic beta-sieve failure — the lower sieve is zero.** Ordinary BV gives `D=N^{1/2-o(1)}`. At `z=alpha=N^eta`,
   \[
   \boxed{s=\frac{\log D}{\log z}=\frac1{2\eta}+o(1)<\frac32<2.}
   \]
   The standard linear lower-sieve function is exactly `f(s)=0` for `s<=2`. A positive lower beta-sieve at this cutoff would require a legal distribution exponent
   \[
   \theta>2\eta>\frac23.
   \]
   Even **granting** a `theta=5/8` exponent would give `s<15/8<2`. In the actual Route006 problem this grant is not legal anyway: G38 shows the raw signed coefficients are not the well-/triply-well-factorable weights to which the record beyond-square-root theorems apply.

3. **First exact failure inside the Chen/Wu P2 branch — the large-large certificate is alpha-blind.** Wu's 2008 certificate assigns weight exactly `4` both to a prime complement and to every semiprime `pq` with `p,q>=N^{1/3}`. For any `eta>1/3`, choose
   \[
   \frac13<\beta<\eta,\qquad
   p\asymp N^\beta,\qquad p\le\alpha<q.
   \]
   Then the exact Route006 coefficient is
   \[
   \boxed{
   E_{N,\alpha}(pq)
   =\mathfrak S(N)-\log p+o(1)
   =-(\beta+o(1))\log N<0,
   }
   \]
   while Wu sees precisely the same large-large configuration as when `p>alpha`. The switching certificate therefore does not see the sign change at the new cutoff `alpha=N^eta`.

The remaining obstruction is not a slightly suboptimal Chen constant. It is the need for a **signed, parity-sensitive coupling across nonrough Buchstab/Omega layers** that retains the Route006 Möbius signs and derivative logarithms. Goldbach remains open.

---

## 1. Accepted exact setup

G119 and G120 independently rederived the complete Route006 switched mean. With

\[
x_m=\left\lceil\frac m\alpha\right\rceil-1,
\]

the mean is

\[
J_N(m)=
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\]

containing **all** primitive `k<=x_m`, not only `k|m`. In the fixed-power bulk relevant here,

\[
J_N(m)=-\mathfrak S(N)+o(1).
\]

After the globally negligible nonprimitive and proper-prime-power bookkeeping, a squarefree composite complement therefore has

\[
\boxed{
E_{N,\alpha}(m)
=W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)+o(1).
}
\tag{1.1}
\]

No complement factor is replaced by a prime-side Heath--Brown/Vaughan factor anywhere in this audit.

G121 proves that for `eta>=1/3` every primitive `alpha`-rough squarefree composite is a semiprime with `mu=+1`, `W_high=0`, and hence

\[
E_{N,\alpha}(m)=+\mathfrak S(N)+o(1)>0.
\]

Because the outside weight `Lambda(N-m)` is nonnegative, this already fully centered rough-composite sector may legally be omitted in a lower bound. Thus a Goldbach counterexample deficit is indeed forced into the **whole nonrough sector**.

Route010 gives the sharp joint worst-case reserve

\[
\boxed{
\mathfrak S(N)(1-\mathcal A(N))N
\ge (e^\gamma-o(1))\frac N{\log N},
\qquad e^\gamma=1.781072417990\ldots
}
\tag{1.2}
\]

and this scale is attained along even primorial targets. Therefore (T) is the correct uniform target for the proposed one-sided closure.

---

## 2. The actual nonrough sector is larger than the proposed crossing/P2 sector

Write

\[
m=a r,
\]

where `a` is the product of all prime factors of `m` not exceeding `alpha`, and `P^-(r)>alpha`.

G121 proves exactly that if `a<=alpha`, then

\[
W_{\rm low,\alpha}(m)=\Lambda(a).
\]

For squarefree composite `m`, `W_low+W_high=0`, hence

\[
\boxed{W_{\rm high,\alpha}(m)=-\Lambda(a).}
\tag{2.1}
\]

### 2.1 First exact witness: parity-only Omega=3, no crossing

Take

\[
a=p_1p_2\le\alpha,
\qquad r=q>\alpha
\]

with three distinct primes. Since `a` is composite,

\[
\Lambda(a)=0,\qquad W_{\rm high}=0.
\]

But

\[
\mu(m)=-1,
\]

so (1.1) gives

\[
\boxed{
E_{N,\alpha}(p_1p_2q)
=-\mathfrak S(N)+o(1)<0.
}
\tag{2.2}
\]

This is the **first exact failure of a P2-only or `a>alpha`-only attack**. It is nonrough and negative, yet:

- it has `Omega=3`, so it is outside `D_{1,2}`;
- it has `a<=alpha`, so there is no smooth-core crossing;
- it has `W_high=0`, so no derivative/log boundary term advertises its negativity.

A finite primitive witness from G121 is

\[
N=10^6,\quad \eta=0.4,\quad \alpha=251.1886\ldots,
\]

\[
m=7\cdot31\cdot311=67487,
\quad a=217\le\alpha,
\quad q=311>\alpha,
\]

with `N-m=932513` prime. The exact complete finite mean gives centered coefficient

\[
-1.751174803523\ldots<0.
\]

The asymptotic sign (2.2), not this finite computation, is the proof-level obstruction.

---

## 3. Linear beta-sieve: exact parameter and exact zero lower function

For the reflected complement sequence, divisibility `d|m=N-n` is the prime progression

\[
n\equiv N\pmod d.
\]

Ordinary Bombieri--Vinogradov supplies level

\[
D=N^{1/2}(\log N)^{-B}.
\]

At the proposed sign cutoff

\[
z=\alpha=N^\eta,
\qquad \frac13<\eta<\frac12,
\]

the linear-sieve parameter is

\[
\boxed{
s=\frac{\log D}{\log z}
=\frac1{2\eta}+o(1).
}
\tag{3.1}
\]

Hence

\[
1<s<\frac32.
\]

The standard linear sieve functions satisfy

\[
sf(s)=0\quad(0<s\le2),
\]

and, for `0<s<=3`,

\[
sF(s)=2e^\gamma.
\]

Therefore

\[
\boxed{f(s)=0}
\tag{3.2}
\]

throughout the entire `eta>1/3` phase.

More generally, if a theorem supplied a legal distribution exponent `theta`, then

\[
s=\frac\theta\eta+o(1),
\]

so a positive ordinary lower sieve requires

\[
\boxed{\theta>2\eta>2/3.}
\tag{3.3}
\]

This is not a small constant loss. Even a hypothetical use of `theta=5/8` gives

\[
s<\frac{15}{8}<2,
\]

so `f(s)` remains zero. And for the exact Route006 signed coefficient, G38 already identifies a prior legality problem: the record `5/8`/`66/107` results require special factorable weights not possessed by the raw Route006 modulus coefficients.

Thus **the first standard beta-sieve lower-bound step is exactly zero**.

---

## 4. Exact local product and the one-sided upper-sieve scale

For `(d,N)=1`, the reflected prime progression has main density

\[
\frac1{\varphi(d)}.
\]

In one-dimensional sieve notation this means, for odd `\ell\nmid N`,

\[
1-\frac{g(\ell)}\ell
=1-\frac1{\ell-1}
=\frac{\ell-2}{\ell-1}.
\]

Hence

\[
V_N(z)=
\prod_{\substack{3\le\ell<z\\\ell\nmid N}}
\frac{\ell-2}{\ell-1}.
\tag{4.1}
\]

Use

\[
\frac{\ell-2}{\ell-1}
=\left(1-\frac1\ell\right)
\left(1-\frac1{(\ell-1)^2}\right).
\]

Mertens and the twin-prime Euler product give, for the fixed-power cutoff `z=N^eta`,

\[
\boxed{
V_N(N^\eta)
=\left(\frac{e^{-\gamma}}{\eta}+o(1)\right)
\frac{\mathfrak S(N)}{\log N}.
}
\tag{4.2}
\]

(The factors of primes `p|N` exceeding `N^eta` contribute `1+o(1)` because there are only `O_eta(1)` of them.)

Since `F(s)=2e^gamma/s` and `s=1/(2eta)+o(1)`, one has `F(s)=4e^gamma eta+o(1)`, ranging from `4e^gamma/3=2.374763...` up to `2e^gamma=3.562145...` as `eta` runs from `1/3` to `1/2`. The ordinary BV upper linear sieve gives the main scale

\[
\boxed{
N V_N(\alpha)F(s)
=(4+o(1))\mathfrak S(N)\frac N{\log N}.
}
\tag{4.3}
\]

This is not itself a lower-bound obstruction, because the rough sector is favorable and can be discarded. It is nevertheless an important constant audit: **ordinary positive sieve majorants naturally retain the full Goldbach singular factor** `S(N)`. The sharp Route010 reserve does not; on its extremizing targets the product `S(N)(1-A(N))` collapses to only `e^gamma/log N`.

---

## 5. Wu's exact switching certificate is blind to the alpha crossing

Route009 reconstructs Wu's Lemma 2.2 with the correct residual-cofactor semantics. The parameters used in the Wu/Li certificate are

\[
\kappa_1=\frac1{11.49}=0.087032201915\ldots,
\]

\[
\kappa_2=\frac1{6.18}=0.161812297735\ldots,
\]

\[
g=\frac12-3\kappa_1=0.238903394256\ldots.
\]

For a semiprime `m=rs`, write

\[
u=\frac{\log r}{\log N},
\qquad
v=\frac{\log s}{\log N}.
\]

The exact Wu certificate is

\[
w(u,v)
=3U_1+U_2-U_3-U_4+U_5+U_6-2U_7-U_8-U_9,
\]

with `U_10=U_11=0` for a genuine semiprime. If

\[
u,v\ge\frac13,
\]

then

\[
U_1=U_2=1,
\qquad
U_3=\cdots=U_9=0,
\]

so

\[
\boxed{w(u,v)=4.}
\tag{5.1}
\]

For semiprimes, the entire indicator pattern above is identical throughout the large-large cell, regardless of whether the smaller factor lies just below or just above `alpha`; a prime complement also receives the same final weight `4`. Thus the cited certificate is exactly blind to the new `alpha` crossing.

### 5.1 The clean nonrough semiprime witness

Fix any `eta>1/3` and choose

\[
\frac13<\beta<\eta.
\]

Take

\[
m=pq,
\qquad
p\asymp N^\beta,
\qquad
p\le\alpha<q.
\]

Because the only low divisors are `1,p`,

\[
W_{\rm high}(pq)=-\log p.
\]

Since `mu(pq)=+1`,

\[
\boxed{
E_{N,\alpha}(pq)
=\mathfrak S(N)-\log p+o(1).
}
\tag{5.2}
\]

The singular series satisfies the standard support-budget bound

\[
\mathfrak S(N)=O(\log\log N)=o(\log N),
\]

so

\[
E_{N,\alpha}(pq)=-(\beta+o(1))\log N<0.
\tag{5.3}
\]

Yet `p,q>N^{1/3}`, so Wu assigns (5.1): **weight 4**, exactly as for a prime complement and exactly as for a favorable rough semiprime with both factors `>alpha`.

This is the first exact failure **inside the P2 Chen/Wu branch**. The standard certificate thresholds stop at exponent `1/3`, whereas the Route006 sign changes at the new cutoff `eta>1/3`. Consequently the certificate cannot tell

\[
N^{1/3}<p\le N^\eta
\]

from

\[
p>N^\eta.
\]

Retuning a sieve to the latter threshold immediately encounters Section 3's `f(s)=0` / distribution-level barrier.

A finite sanity witness is

\[
N=10^8,\quad \eta=0.4,\quad
p=859,\quad q=11909,
\]

for which `N^{1/3}<p<=N^eta<q`, `m=pq=10229831`, `N-m=89770169` is prime, and exactly

\[
W_{\rm high}=\log q-\log(pq)=-\log859.
\]

Again, the finite example is only corroboration of the exact cell algebra.

---

## 6. Stronger modern Chen-type constants do not repair the sign

Runbo Li's current published Chen-type bound is

\[
D_{1,2}(N)
\ge 1.9728\,C(N)\frac{N}{(\log N)^2},
\]

where

\[
C(N)=C_2\prod_{\substack{p\mid N\\p>2}}
\frac{p-1}{p-2},
\qquad
\mathfrak S(N)=2C(N).
\]

Thus the count lower bound is extremely close to the conjectural binary-Goldbach constant. But it is a **nonnegative P2 count**. It gives no one-sided inequality for

\[
W_{\rm high}(m)+\mathfrak S(N)\mu(m).
\]

The exact reason is visible in Section 5: within a single Wu large-large cell, the same certificate weight `4` covers

- favorable rough semiprimes, with centered coefficient `+S(N)+o(1)`;
- negative nonrough semiprimes, with centered coefficient `S(N)-log p+o(1)`;
- prime complements, with a different positive derivative coefficient.

No monotone comparison between the Chen certificate and the Route006 centered sign exists on that cell.

The 2026 theorem `(1+1.9)` of Jiamin Li and Jianya Liu does not remove the witness either. If additionally

\[
\beta<\frac9{19},
\]

then for main-scale `q=N^{1-\beta+o(1)}`,

\[
p\le q^{0.9}.
\]

Because `9/19>1/3`, such a beta can be chosen for **every** `eta>1/3`. Hence the negative large-large geometry is fully compatible with the current unconditional `p+rq`, `r<=q^{0.9}` conclusion.

---

## 7. Derivative/log weight and the Route010 budget

The unique-small witness carries a derivative-sized negative factor

\[
\log p\asymp\beta\log N.
\]

For fixed `p\nmid N`, the residual prime-pair forms are

\[
q,\qquad N-pq.
\]

Their exact local forbidden-residue count is:

- one residue class at `ell=2`;
- one class for odd `ell|N`;
- one class at `ell=p`;
- two classes otherwise.

Therefore the associated prime-pair singular product is

\[
\boxed{
\mathfrak S_p(N)
=\mathfrak S(N)\frac{p-1}{p-2}
=(1+o(1))\mathfrak S(N)
}
\tag{7.1}
\]

for `p=N^{beta+o(1)}` and `p\nmid N`.

A standard two-linear-form Selberg/Brun upper sieve on a central interval gives, uniformly in such `p`, a bound of the shape

\[
\#\{q:\ q,\ N-pq\text{ prime}\}
\ll
\mathfrak S_p(N)
\frac{N/p}{\log^2(N/p)}.
\tag{7.2}
\]

Restoring the reflected `Lambda` weight costs at most `log N`, and restoring the Route006 negative derivative costs `log p`. Summing `p` over one multiplicative dyadic shell `P<p<=2P`, `P=N^beta`, uses

\[
\sum_{P<p\le2P}\frac{\log p}{p}=\log2+o(1).
\]

Consequently the standard termwise upper-sieve output for just this one shell is

\[
\boxed{
\ll_\beta
\mathfrak S(N)\frac N{\log N}.
}
\tag{7.3}
\]

A fixed exponent interval `1/3<log p/log N<eta` contains `Theta(log N)` such multiplicative shells, so naive termwise summation reaches

\[
\ll_\eta \mathfrak S(N)N,
\]

not `N/log N`.

This is exactly the derivative/log-budget phenomenon isolated in Route026: even an ideal sparse-family gain at the unweighted level can be consumed by the Route006 `log d` coefficient.

### Primorial stress test of the constant

Along the even primorial extremizers from Route010,

\[
\mathfrak S(N)\sim e^\gamma\log\log N,
\]

whereas the **entire** available reserve is only

\[
(e^\gamma+o(1))\frac N{\log N}.
\]

Thus even a one-shell majorant of the generic form

\[
C_\beta\mathfrak S(N)\frac N{\log N},
\qquad C_\beta>0,
\]

cannot certify (T) uniformly on the extremizing sequence without an additional gain of at least `1/log log N`. Across a fixed exponent interval a further full logarithm of cancellation is needed relative to termwise counting.

This is a statement about what the available positive majorants prove, not an unconditional lower bound for the actual negative mass. A Hardy--Littlewood prediction for that actual mass would be heuristic and is not used as a proof.

Finite evidence only: at `eta=0.4`, restricting to clean prime `N-pq` and `N^{1/3}<p<=N^0.4<q`, the negative mass divided by `e^gamma N/log N` was approximately `0.672, 0.791, 0.782, 0.964` at `N=10^5,2*10^5,5*10^5,10^6` respectively. This supports the scale diagnosis but has no infinite logical role.

---

## 8. Smooth-core crossings a>alpha are genuinely negative too

For completeness, consider the crossing requested explicitly in G122. Let

\[
m=a r,
\qquad a>\alpha,
\qquad P^-(r)>\alpha.
\]

Every divisor `d<=alpha` lies entirely in `a`, so for squarefree composite `m`

\[
\boxed{
W_{\rm high,\alpha}(m)
=\sum_{\substack{d\mid a\\d\le\alpha}}
\mu(d)\log d.
}
\tag{8.1}
\]

This is a truncated Boolean divisor sum and has no fixed sign.

Take the clean crossing

\[
a=p_1p_2>\alpha,
\qquad p_1,p_2\le\alpha,
\qquad r=q>\alpha\text{ prime},
\]

with no other low composite divisor. Then the low divisors are only `1,p1,p2`, so

\[
W_{\rm high}=-\log(p_1p_2).
\]

Because `mu(m)=-1`,

\[
\boxed{
E_{N,\alpha}(m)
=-\log(p_1p_2)-\mathfrak S(N)+o(1)<0.
}
\tag{8.2}
\]

Finite sanity witness at `N=10^8`, `eta=0.4`:

\[
p_1=41,\quad p_2=43,\quad a=1763>\alpha,
\quad q=5953>\alpha,
\]

\[
m=10495139,\qquad N-m=89504861\text{ prime},
\]

and exactly

\[
W_{\rm high}=-\log1763=-7.474772\ldots.
\]

Route062/G108's boundary identity does not make these cells negligible at `eta>1/3`. Its low-complementary-modulus support bound is

\[
m\ll\alpha^2\sqrt N\,\operatorname{polylog}N
=N^{1/2+2\eta+o(1)},
\]

which is vacuous in the present range. Nor may one center the selected factor-restricted family separately: G108/G119/G120 show that this changes the Route006 object. Only the whole original mean may be used.

---

## 9. Failure table

| Attempt | First exact failure | Witness / calculation |
|---|---|---|
| Drop rough composites and attack only `a>alpha` crossings | **support failure** | `m=p1 p2 q`, `p1p2<=alpha<q`: `W_high=0`, `E=-S(N)+o(1)<0` |
| Restrict to Chen/Wu `P2` support | **support failure** | same `Omega=3` cell is outside `D_{1,2}` |
| Ordinary lower beta-sieve at `z=N^eta` | **parity endpoint** | `s=1/(2eta)+o(1)<3/2`, hence `f(s)=0` |
| Pretend `theta=5/8` is available | **still parity endpoint** | `s<(5/8)/(1/3)=15/8<2`; moreover raw Route006 weight is not in the required factorable class |
| Wu/Li double-sieve on P2 | **alpha-blind large-large cell** | all `p,q>=N^{1/3}` have exact Wu weight `4`; `p<=alpha<q` can nevertheless have `E=S-log p<0` |
| Use Li's `1.9728` P2 lower bound | **wrong sign observable** | nonnegative P2 count has no monotone relation to `W_high+S mu` on the weight-4 cell |
| Use 2026 `(1+1.9)` theorem | **witness remains admissible** | choose `1/3<beta<min(eta,9/19)` |
| Termwise two-linear-form upper sieve | **log/local-factor budget** | one `p` dyadic shell gives `O_beta(S(N)N/log N)`; primorial `S(N)~e^gamma loglog N` exceeds sharp reserve scale |
| Boundary-support deletion for `a>alpha` | **support bound becomes vacuous** | `alpha^2 sqrt N=N^{1/2+2eta}` with `eta>1/3` |
| Factor-restricted re-centering after selecting a small factor | **illegal change of object** | G108/G119/G120: full off-divisor mean must remain |

---

## 10. What would actually be sufficient

The eta-sign phase does give a real structural gain: the rough-composite sector is pointwise favorable and may be deleted. But the remaining whole nonrough sector contains alternating parity cells of the same natural sieve size.

A successful next lemma must therefore retain signs across those cells. Examples of genuinely relevant targets are:

1. a pointwise signed Buchstab/Chen identity in which `Omega=2,3,4,...` nonrough cells cancel **before** taking absolute upper bounds;
2. a Möbius/Liouville Type-II estimate for the exact reflected sequence, uniform in every fixed even `N`, strong enough to recover at least the missing `1/log log N` on primorial targets and in practice a full logarithm across the derivative shells;
3. a direct lower bound for the whole nonrough centered scalar, rather than separate positive majorants for each bad cell.

Improving the numerical constant `1.9728`, improving an upper beta-sieve constant, or extending the same nonnegative Chen certificate without a new parity-sensitive input does not address the first failures above.

---

## 11. Literature provenance

1. **Jie Wu**, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. **131** (2008), 367–387; arXiv:0709.3764. Relevant: Lemma 2.2 and equations (2.3)–(2.6).
2. **Kaisa Matomaki and Sebastian Zuniga Alterman**, *Weighted sieves with switching*, arXiv:2405.19063; linear-sieve equations `sF(s)=2e^gamma` for `s<=3`, `sf(s)=0` for `s<=2`, and the linear-sieve lemma with `s=log(x^theta)/log z`.
3. **Runbo Li**, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* **28** (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`; published bound `D_{1,2}(N)>=1.9728 C(N)N/log^2N`.
4. **Jiamin Li and Jianya Liu**, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026); unconditional `N=p+rq` with `r=1` or prime and `r<=q^0.9`.
5. Local source-level/audit dependencies: Routes 006, 009, 010, 026, 062, 064, 068; G97/G98/G108/G119/G120/G121; G27/G31/G38.

---

## Final classification

- Complete full-centered sign `W_high+S(N)mu(m)`: **survives G119/G120**.
- Legal deletion of primitive rough composites for `eta>=1/3`: **proved by G121**.
- All remaining negative mass lies in `a>alpha` crossings: **refuted by G121; explicit Omega=3 parity-only cell**.
- P2 Chen/Wu support covers all remaining negative mass: **refuted exactly**.
- Linear beta-sieve at `alpha=N^eta`, `eta>1/3`, has positive lower function: **false; `f(s)=0`**.
- Record `5/8` distribution would make `f(s)>0`: **false even hypothetically; `s<15/8`**.
- Record beyond-root distribution is directly legal for the raw Route006 weight: **false; factorability mismatch from G38**.
- Wu large-large cell distinguishes `p<=alpha<q` from `p,q>alpha`: **false; both have weight 4**.
- Li's `1.9728` Chen constant gives the needed signed Route006 lower bound: **false; wrong observable / parity-blind support**.
- `(1+1.9)` excludes the negative large-large witness: **false**.
- Smooth-core `a>alpha` crossings are automatically favorable/negligible: **false; explicit negative derivative cells survive and boundary support is not small**.
- Current Chen/Wu/beta-sieve machinery proves (T): **no**.
- Goldbach conjecture: **open**.

## Bottom line

The `eta>=1/3` rough-sign phase is a legitimate reduction, but it does **not** convert Route006 into a one-sided Chen theorem. The first obstruction is already combinatorial: the remaining nonrough negative sector contains parity-only `Omega=3` cells with `W_high=0`, outside P2 support. The first ordinary beta-sieve attempt then hits the exact parity endpoint `f(s)=0`. Finally, even within P2 support, Wu's large-large configuration assigns the same weight `4` on both sides of the new `alpha=N^eta` sign boundary, while standard positive upper bounds retain the singular factor and derivative logarithm and miss the sharp Route010 reserve.

So the next useful target is not a better Chen/Wu constant. It is a genuinely signed, pointwise parity-breaking estimate coupling the full nonrough Route006 cells before absolute-value sieve bounds are taken.
