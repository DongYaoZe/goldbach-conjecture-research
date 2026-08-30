# G128 RESULT — signed Chen/Buchstab audit at the exact `eta=1/3` endpoint

Date: 2026-08-29  
Durable child: `goldbach-g128-260829`  
Logical session: `s_2422ef46a65929ebbd5794ad`

## Verdict

**No current Chen/Wu/beta-sieve switching argument closes the Route010 one-sided reserve at `alpha=N^(1/3)` while preserving the full Route006 signs.**

The endpoint is nevertheless materially better than the `eta>1/3` phase analyzed in G122. At the exact endpoint, the Wu large-large semiprime cell is precisely the **positive alpha-rough semiprime cell**, so G122's `eta>1/3` large-large crossing obstruction does not survive unchanged. Keeping that positive cell is mathematically mandatory for an optimal lower bound.

The new endpoint audit gives three sharper obstructions.

1. **First logical obstruction:** Wu's Lemma 2.2, Matomaki--Zuniga Alterman's switching theorem, and Runbo Li's later switching/Harman estimates are one-sided inequalities whose proofs explicitly discard sign information. They are not arithmetic-function identities and cannot be multiplied by the sign-changing Route006 smooth-core/Mobius coefficient.
2. **First concrete Chen cell obstruction even if one grants such transport:** for a macroscopic semiprime complement `m=pq` with
   `p=N^u`, `0<u<kappa_1=1/11.49`, `q asymp N^(1-u)`, the exact Route006 centered coefficient is
   `mathfrak S(N)-log p+o(1)<0`, while the Wu/Runbo Lemma-2.2 certificate gives this configuration **weight exactly zero**. Thus the first small-factor semiprime band is invisible to the record Chen certificate.
3. **First ordinary lower-sieve constant obstruction:** at `z=alpha=N^(1/3)`, even Runbo Li's maximum stated Goldbach distribution level `theta=19101/32000=0.59690625...` gives
   `s=theta/(1/3)=1.79071875<2`, hence the linear lower-sieve function is exactly `f(s)=0`. A positive ordinary lower sieve at this cutoff would require `theta>2/3`.

Termwise upper-sieving the negative small-factor semiprime bands does not rescue the argument: a multiplicative dyadic `p`-shell costs `O(mathfrak S(N)N/log N)` after the Route006 `Lambda(N-pq) log p` weights, and a fixed exponent interval contains `Theta(log N)` such shells, giving an `O(mathfrak S(N)N)` envelope. The Route010 reserve is only `(e^gamma-o(1))N/log N`. The positive rough-semiprime coefficient is only `+mathfrak S(N)`, so after sign is lost its total natural/upper-sieve scale is smaller than the derivative-sized negative envelope by a factor of order `mathfrak S(N)/log N=o(1)`.

Therefore the missing ingredient is not a better scalar Chen constant. It is a **new signed, smooth-core-coupled Buchstab/switching inequality** that keeps the alternating Mobius layers together before absolute values.

Goldbach remains open.

---

## 1. Exact setup and complete centered coefficient

Fix

\[
\alpha=N^{1/3}.
\]

After the already-audited squarefree, prime-power, and nonprimitive bookkeeping of Routes006/064 and G119--G121, consider a primitive squarefree composite complement

\[
m=N-n<N,
\qquad (m,N)=1.
\]

Write uniquely

\[
m=a r,
\]

where `a` is the product of all prime factors of `m` that are `<=alpha`, and every prime factor of `r` is strictly `>alpha`. Thus

\[
P^+(a)\le\alpha<P^-(r)
\]

with the empty-product conventions `a=1` or `r=1` as appropriate.

Let

\[
x_m=\left\lceil\frac m\alpha\right\rceil-1
\]

and retain the **entire** Route006 mean

\[
J_N(m)
=
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]

Define the truncated smooth-core logarithmic divisor sum

\[
B_\alpha(a)
:=
\sum_{\substack{d\mid a\\d\le\alpha}}
\mu(d)\log d.
\tag{1.1}
\]

Because every divisor `d<=alpha` of `m` uses only primes from `a`, and because a squarefree composite has total Mobius-log divisor sum zero,

\[
W_{\mathrm{high},\alpha}(m)=B_\alpha(a).
\tag{1.2}
\]

Hence the exact primitive centered coefficient of `Lambda(N-m)` is

\[
\boxed{
C_{N,\alpha}(a,r)
=
B_\alpha(a)-\mu(a)\mu(r)J_N(ar).
}
\tag{1.3}
\]

This formula preserves all off-divisor mean terms. No factor-restricted mean has been introduced.

For the fixed-power bulk, one may remove for example `m<=N^(1/2)` at power-saving cost. On `m>N^(1/2)`, one has `x_m\gg N^(1/6)`, so the audited fixed-power mean estimate gives uniformly

\[
J_N(m)=-\mathfrak S(N)+o(1)
\]

(with much stronger logarithmic/exponential error available from the cited coefficient estimates). Therefore

\[
\boxed{
C_{N,\alpha}(a,r)
=
B_\alpha(a)+\mathfrak S(N)\mu(a)\mu(r)+o(1)
}
\tag{1.4}
\]

throughout the bulk.

The short strip is not silently pointwise replaced by (1.4): there one keeps (1.3). The finite checker in `centered_packet_check.py` exhibits an `a>alpha`, `r=1` example with `x_m=1` where the physical and mean terms cancel exactly, illustrating why the complete `J_N(m)` matters.

---

## 2. Exact endpoint restriction `Omega(r)<=2`

Every prime factor of `r` is strictly larger than `alpha=N^(1/3)`. Hence three such factors would give

\[
r>\alpha^3=N,
\]

contradicting `r\mid m<N`. Thus

\[
\boxed{\Omega(r)\le2.}
\tag{2.1}
\]

There is a stronger endpoint fact. If `Omega(r)=2`, then

\[
r>\alpha^2,
\qquad
ar<N=\alpha^3,
\]

so necessarily

\[
\boxed{a<\alpha.}
\tag{2.2}
\]

Thus the `Omega(r)=2, a>alpha` box is **empty**, not merely small.

If `a<=alpha`, every divisor of `a` is included in (1.1), so

\[
B_\alpha(a)
=
\sum_{d\mid a}\mu(d)\log d
=-\Lambda(a).
\tag{2.3}
\]

For squarefree composite `a`, this is zero; for prime `a=p`, it is `-log p`.

---

## 3. Complete branch table

Let `j=Omega(r)`. Since `mu(r)=(-1)^j`, (1.3) gives the following exact primitive coefficients.

| rough branch | size condition | exact coefficient | fixed-power bulk coefficient |
|---|---|---|---|
| `j=0`, `r=1`, `a<=alpha` | `m=a<=alpha` | `0` for squarefree composite `a` (indeed `x_m=0`) | not a bulk cell |
| `j=0`, `r=1`, `a>alpha` | allowed | `B_alpha(a)-mu(a)J_N(a)` | `B_alpha(a)+S(N)mu(a)+o(1)` |
| `j=1`, `r=q>alpha`, `a<=alpha` | allowed; `a<alpha^2` automatically | `-Lambda(a)+mu(a)J_N(aq)` | `-Lambda(a)-S(N)mu(a)+o(1)` |
| `j=1`, `a>alpha` | allowed, but `a<alpha^2` | `B_alpha(a)+mu(a)J_N(aq)` | `B_alpha(a)-S(N)mu(a)+o(1)` |
| `j=2`, `r=q_1q_2` | forces `a<alpha` | `-Lambda(a)-mu(a)J_N(ar)` | `-Lambda(a)+S(N)mu(a)+o(1)` |
| `j=2`, `a>alpha` | impossible by (2.2) | empty | empty |

Here `S(N)` denotes `mathfrak S(N)` in the compact table.

This is the complete nonrough packet once `a>1` is imposed, together with the one favorable rough-semiprime parent `a=1,j=2` which G128 requires us to retain.

---

## 4. Buchstab/Chen cell expansion before absolute values

The first cells show the exact parity pattern.

### 4.1 `r=P2` rough residual (`j=2`)

Here `a<alpha` automatically and

\[
C=-\Lambda(a)+\mathfrak S(N)\mu(a)+o(1).
\]

The initial smooth-core ladder is

\[
\begin{array}{c|c}
a & C \\
\hline
1 & +\mathfrak S(N)+o(1) \\
p & -\log p-\mathfrak S(N)+o(1) \\
p_1p_2\le\alpha & +\mathfrak S(N)+o(1) \\
p_1p_2p_3\le\alpha & -\mathfrak S(N)+o(1) \\
\vdots & \vdots
\end{array}
\tag{4.1}
\]

The first row is the **positive alpha-rough semiprime mass**. It must not be discarded in an optimal one-sided lower bound.

The next row, `m=p q_1q_2`, is already a negative `P3` child with derivative `-log p`.

### 4.2 `r=P1` rough residual (`j=1`)

For `a<=alpha`,

\[
C=-\Lambda(a)-\mathfrak S(N)\mu(a)+o(1),
\]

so

\[
\begin{array}{c|c}
a & C \\
\hline
p & \mathfrak S(N)-\log p+o(1) \\
p_1p_2\le\alpha & -\mathfrak S(N)+o(1) \\
p_1p_2p_3\le\alpha & +\mathfrak S(N)+o(1) \\
\vdots & \vdots
\end{array}
\tag{4.2}
\]

The first row is G123's minimal composite survivor. Taking

\[
p\asymp N^u,
\qquad 0<u<1/3,
\qquad q\asymp N^{1-u},
\qquad pq\asymp N,
\]

gives

\[
C=\mathfrak S(N)-u\log N+o(\log N)<0.
\tag{4.3}
\]

For `a>alpha`, the Boolean truncation enters. The first crossing example is `a=p_1p_2>alpha` with both `p_i<=alpha` and no composite divisor of `a` below the cutoff besides the primes. Then

\[
B_\alpha(a)=-\log(p_1p_2),
\]

and because `mu(a)=+1`,

\[
C=-\log(p_1p_2)-\mathfrak S(N)+o(1)<0.
\tag{4.4}
\]

### 4.3 `r=1` all-small residual (`j=0`)

Only `a>alpha` is relevant to the bulk. The coefficient is

\[
C=B_\alpha(a)+\mathfrak S(N)\mu(a)+o(1).
\tag{4.5}
\]

Already for a squarefree semiprime `a=p_1p_2>alpha`,

\[
C=\mathfrak S(N)-\log(p_1p_2)+o(1),
\]

which is negative on power-sized bulk boxes. Higher smooth-core cells continue the truncated alternating Boolean pattern.

Thus the exact endpoint packet is not a `P2` problem. It is an alternating smooth-core Buchstab ladder over three residual orders `P0/P1/P2`, with the `P2` rough parent positive and several immediate children negative.

---

## 5. Why G122's large-large obstruction changes at the endpoint

For `eta>1/3`, G122 chose a semiprime with smaller factor exponent `beta` satisfying

\[
1/3<\beta<\eta.
\]

That configuration is a Wu large-large `P2` cell but is still nonrough relative to `alpha=N^eta`, giving a negative Route006 coefficient. This proved a support mismatch for every strict `eta>1/3`.

At `eta=1/3` there is no open interval `1/3<beta<eta`. A semiprime with both prime factors strictly `>alpha` is exactly the `a=1,j=2` row of (4.1), and its full centered coefficient is

\[
+\mathfrak S(N)+o(1).
\]

So the exact endpoint genuinely removes that particular mismatch. This is why retaining the positive rough-semiprime mass is not cosmetic.

---

## 6. Source-level legality of the available sieve machinery

### 6.1 Wu 2008: one-sided certificate, not a signed identity

Primary source inspected: J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764.

Wu Lemma 2.2 states the familiar one-sided combination

\[
4D_{1,2}(N)
\ge
3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4+
\Upsilon_5+\Upsilon_6-2\Upsilon_7-\Upsilon_8-\Upsilon_9-\Upsilon_{10}-\Upsilon_{11}
+O(N^{1-\varepsilon}).
\]

The proof is irreversibly one-sided before the final certificate exists: immediately after (2.3), Wu explicitly says that `S4` is **dropped by non-negativity**. Later steps compare Buchstab differences and obtain further lower bounds before producing `Upsilon_10,Upsilon_11`.

Therefore the final coefficient pattern is not an equality of arithmetic functions. Multiplication by the sign-changing Route006 coefficient `B_alpha(a)+S(N)mu(a)mu(r)` is illegal.

### 6.2 Matomaki--Zuniga Alterman: switching explicitly replaces sign by positivity

Primary source inspected: K. Matomaki and S. Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

Their weights have

\[
W(n)=1-\sum_{p\mid n}w_p,
\qquad 0\le w_p\le1.
\]

In the core reduction, they explicitly replace the bad contribution by

\[
W^+(n)=\max(W(n),0)
\]

and then define the switched error with

\[
|\mu(n)|W^+(n),
\]

before factoring off the smallest prime and applying an upper linear sieve. This is exactly the correct architecture for detecting `P3`, but it deliberately erases Mobius parity.

Their general theorem that levels `0.267` in both original and switched problems suffice to find a `(p,P3)` pair therefore does **not** furnish a signed lower bound for (4.1)--(4.5).

### 6.3 Runbo Li 2026: record constant still uses one-sided Chen switching

Primary source inspected: Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61.

Lemma 3.1 is obtained by substituting `kappa_1=1/11.49`, `kappa_2=1/6.18` into Wu Lemma 2.2. The final theorem is

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2},
\qquad \mathfrak S(N)=2C(N).
\]

For the difficult `S11` term, equation (26) performs Chen switching and equation (27) is an exact Buchstab expansion of the switched set. But the next step estimates it from above using the distribution Lemma 2.2, Iwaniec's linear sieve and related arguments, obtaining

\[
S_{11}\le1.30656\,C(N)\frac{N}{(\log N)^2}.
\]

For `S14,S15`, the explicitly Harman-style device in equation (32) enlarges a sifted set because `p_3>p_4`, again a one-sided nonnegative upper bound.

Thus Runbo's improved distribution and switching constants are powerful for the original nonnegative `P2` count, but they do not restore the signed smooth-core parity erased in the Chen certificate.

---

## 7. First exact Chen cell that fails at `eta=1/3`

Let

\[
\kappa_1=\frac1{11.49}=0.0870322019\ldots
\]

and choose a compact exponent interval

\[
0<u_0<u<u_1<\kappa_1.
\]

Consider the macroscopic primitive semiprime cell

\[
m=pq\asymp N,
\qquad p\asymp N^u,
\qquad q\asymp N^{1-u},
\qquad (pq,N)=1.
\tag{7.1}
\]

Since `u<1/3`, this is `a=p<=alpha`, `r=q`, `Omega(r)=1`, so from (4.2)

\[
\boxed{
C_{N,\alpha}(p,q)
=
\mathfrak S(N)-\log p+o(1)
<0.
}
\tag{7.2}
\]

Now inspect every term of Wu Lemma 2.2 on this two-prime configuration.

- `Upsilon_1` and `Upsilon_2` are sifted at `N^{kappa_1}` or higher, so the factor `p<N^{kappa_1}` kills them.
- Every extracted one-prime or two-prime correction in `Upsilon_3,...,Upsilon_9` begins with an extracted factor at least `N^{kappa_1}` and lies in ranges far below the huge second factor `q asymp N^{1-u}`.
- `Upsilon_10,Upsilon_11` require four extracted prime factors.

Hence this semiprime configuration has **certificate weight exactly zero**.

Equivalently, in the configuration-level profile audited in Route009/G122, the Wu weight is

\[
w_{\mathrm{Wu}}(u)=0
\qquad (0<u<\kappa_1).
\tag{7.3}
\]

This is the first concrete endpoint cell where the record Chen certificate cannot pay for a negative Route006 coefficient at all.

The obstruction is robust: choose `u_0,u_1` away from every endpoint and choose `p` not dividing `N`. On the primorial-type targets that make Route010 sharp, the prime divisors of `N` extend only to size about `log N`, whereas `p=N^{u_0}` is much larger. Local coprimality therefore does not remove this cell.

---

## 8. Ordinary beta/linear sieve constant test

Matomaki--Zuniga Alterman recall the linear-sieve functions with

\[
f(s)=0\quad(0<s\le2),
\qquad
F(s)=\frac{2e^\gamma}{s}\quad(0<s\le3).
\]

At `z=alpha=N^(1/3)` and classical level `theta=1/2`,

\[
s=\frac{\theta}{1/3}=\frac32,
\]

so the lower main term is exactly zero.

Runbo Li states a maximum possible Goldbach distribution level

\[
\theta_{\max}=\frac{19101}{32000}=0.59690625\ldots.
\]

Even granting that full level to an ordinary lower beta sieve gives

\[
s=3\theta_{\max}=1.79071875<2,
\]

so again

\[
\boxed{f(s)=0.}
\tag{8.1}
\]

A positive ordinary lower sieve at `z=N^(1/3)` would require

\[
\theta>\frac23.
\]

For the upper sieve at the classical `theta=1/2` level, the local survival product is

\[
V_N(N^{1/3})
=
(3e^{-\gamma}+o(1))\frac{\mathfrak S(N)}{\log N}.
\]

Since

\[
F(3/2)=\frac{4e^\gamma}{3},
\]

the main upper-sieve envelope is

\[
\boxed{
4\,\mathfrak S(N)\frac{N}{\log N}.
}
\tag{8.2}
\]

This is already larger than the Route010 reserve by an unbounded local factor on primorial-type targets.

---

## 9. Why keeping the positive rough `P2` mass still does not close by existing constants

At `eta=1/3`, the rough semiprime parent has coefficient only

\[
+\mathfrak S(N)+o(1),
\]

whereas a nonrough semiprime child `p q` has derivative-sized negative coefficient

\[
-\log p+O(\mathfrak S(N)).
\]

A standard two-linear-form upper sieve on one multiplicative dyadic shell `P<p<=2P`, with `P=N^u`, gives the already-audited scale

\[
O_u\!\left(\mathfrak S(N)\frac{N}{\log N}\right)
\]

after restoring `Lambda(N-pq)` and the `log p` coefficient. A fixed exponent interval contains `Theta(log N)` such shells. If one takes absolute values shellwise, the resulting envelope is therefore

\[
O\!\left(\mathfrak S(N)N\right).
\tag{9.1}
\]

By contrast, even a Chen-sized rough `P2` count of order `C(N)N/log^2 N` contributes, after the outer `Lambda` and the positive centered coefficient, only order

\[
C(N)\mathfrak S(N)\frac{N}{\log N}
\asymp
\mathfrak S(N)^2\frac{N}{\log N}.
\tag{9.2}
\]

Since uniformly `mathfrak S(N)\ll\log\log N`, (9.2) is smaller than the absolute envelope (9.1) by a factor `O(loglog N/log N)`.

This is a **method-scale comparison**, not a claim that the actual signed negative semiprime contribution has size `mathfrak S(N)N`. The point is precisely that current positive upper-sieve estimates lose too much once the cross-cell signs are discarded.

The task-local `constant_probe.py` records a heuristic calibration, clearly not used as proof:

- Runbo lower certificate: `4*1.9728=7.8912`;
- heuristic Wu nonrough-semiprime certificate mass: `6.14897394`;
- heuristic Wu rough large-large certificate mass: `5.54517744`;
- heuristic leading Route006 negative crossing-semiprime derivative constant: `2 log(3/2)=0.81093022` on the `C(N)N` scale;
- the Wu-blind band `u<kappa_1` alone carries heuristic leading constant `0.18210934` on that same `C(N)N` scale.

The interesting point is that the heuristic Wu constants do **not** say rough mass is absent; they suggest it could be substantial. The obstruction is that the known proof does not isolate it with the signed logarithmic coefficient needed here, while the derivative-sized negative children are much larger after sign-blind majorization.

---

## 10. Route010 reserve and local-factor stress test

Route010 proves the sharp uniform counterexample requirement

\[
\mathcal E_\triangle(N;\alpha)
\le
-(e^\gamma-o(1))\frac{N}{\log N}
\tag{10.1}
\]

along the primorial extremizing geometry.

On those targets

\[
\mathfrak S(N)\sim e^\gamma\log\log N,
\]

while the squarefree-gap factor producing the reserve simultaneously shrinks so that their product is only `e^gamma/log N`. Therefore one may not compare a Chen expression carrying `mathfrak S(N)` to (10.1) as though `mathfrak S(N)` were a fixed constant.

The blind semiprime cell (7.1) survives the same local geometry. Taking `p` in a fixed power interval makes `p` much larger than the primes forced to divide a primorial extremizer, and restricting to `(p,N)=1` changes the local density only in the usual controlled way. No endpoint equality `p=alpha` is involved.

Thus the obstruction is not an artifact of a bad singular-series normalization.

---

## 11. Weakest additional signed sieve statement that would close the endpoint

After the already-audited short-range, prime-power, and nonprimitive errors are removed, define the exact endpoint packet

\[
\mathcal P_{1/3}(N)
:=
\sum_{\substack{ar<N\\
\mu^2(ar)=1,\ (ar,N)=1,\ \Omega(ar)\ge2\\
P^+(a)\le\alpha<P^-(r)\\
\Omega(r)\le2}}
\Lambda(N-ar)
\left(
B_\alpha(a)-\mu(a)\mu(r)J_N(ar)
\right),
\qquad \alpha=N^{1/3},
\tag{11.1}
\]

with prime-complement terms treated by the standard counterexample/proper-prime-power bookkeeping. In the fixed-power bulk this is equivalently

\[
\sum
\Lambda(N-ar)
\left(
B_\alpha(a)+\mathfrak S(N)\mu(a)\mu(r)
\right)
+o(N/\log N).
\tag{11.2}
\]

The **weakest single new theorem of the required type** is a uniform signed lower bound with a fixed positive gap:

\[
\boxed{
\exists\,\delta>0\ \text{such that}\quad
\mathcal P_{1/3}(N)
\ge
-(e^\gamma-\delta)\frac{N}{\log N}
}
\tag{SCB}
\]

for all sufficiently large even `N` (or at least for all hypothetical counterexamples).

This statement must be proved **as a coupled Buchstab/Chen inequality before factorwise absolute values**. In particular it must retain together:

- the positive `a=1,r=P2` rough parent;
- the negative `a=p,r=P1` and `a=p,r=P2` children;
- the alternating composite `a<=alpha` parity ladder;
- the `a>alpha` truncated Boolean cells in the `r=P0/P1` branches;
- the true complete mean `J_N(ar)`, or a globally justified replacement by `-mathfrak S(N)`.

Any theorem only for `P2`, any theorem with `|mu|`, any factor-restricted recentering, or any shellwise absolute-value estimate is strictly weaker than what is needed and leaves an `N`-scale envelope.

A more local first milestone would be a **signed small-factor semiprime inequality** that controls the Wu-blind band

\[
0<u<1/11.49,
\qquad m=pq\asymp N,
\]

with its actual coefficient `mathfrak S(N)-log p`, but that milestone alone would not close the full endpoint because the neighboring `P3` and truncated smooth-core cells remain. The coupled `(SCB)` statement is the minimal complete closure target exposed by this audit.

If `(SCB)` holds, Route010's counterexample upper bound (10.1) contradicts it for sufficiently large `N`, after the already-established negligible bookkeeping. No stronger scalar asymptotic is required.

---

## 12. Reproducibility and exact checks

Task-local checks:

- `exact_packet_check.py`: verifies `W_high=B_alpha(a)`, `a<=alpha => B_alpha(a)=-Lambda(a)`, `Omega(r)=2 => a<alpha`, and exhaustive toy endpoint factor-counting.
- `centered_packet_check.py`: verifies on primitive finite examples the exact identity
  `C=B_alpha(a)-mu(a)mu(r)J_N(ar)` with the **full off-divisor mean**.
- `constant_probe.py`: computes the exact linear-sieve endpoint values and clearly labeled heuristic Wu/Route006 calibration constants.

All assertions passed.

Primary PDFs were downloaded into this task directory and inspected directly; their hashes are recorded in `TRACE.md`.

---

## Final classification

- exact `eta=1/3` smooth-core/rough decomposition: **proved**;
- `Omega(r)<=2`: **proved**, endpoint-inclusive;
- `Omega(r)=2 => a<alpha`: **proved**;
- full primitive centered coefficient (1.3): **proved exact**;
- branch table including `a<=alpha/a>alpha`: **proved** with short-range qualification kept explicit;
- positive rough-semiprime mass `a=1,r=P2`: **retained and proved positive in the bulk**;
- G122 strict-`eta>1/3` large-large mismatch at the exact endpoint: **does not apply**;
- direct Wu/Runbo certificate transport into the signed Route006 packet: **illegal**;
- Matomaki--Zuniga weighted switching as a Mobius-parity-preserving theorem: **refuted by the source's use of `W^+` and `|mu|`**;
- ordinary lower beta sieve at `alpha=N^(1/3)` using BV level: **zero main term**;
- ordinary lower beta sieve even using Runbo's `19101/32000` maximum stated level: **zero main term**;
- first explicit Wu-blind negative cell `p=N^u`, `0<u<1/11.49`, `m=pq~N`: **proved configuration mismatch**;
- factorwise upper-sieve recovery at the Route010 `N/log N` reserve: **fails by a full logarithmic scale (and local-factor growth)**;
- current Chen/Wu/weighted-sieve closure: **not obtained**;
- weakest complete new target: the signed coupled Buchstab inequality `(SCB)`;
- Goldbach conjecture: **open**.
