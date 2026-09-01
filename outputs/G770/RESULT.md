# G770 RESULT — Li–Liu certificate in the global gcd-incidence coordinate

Date: 2026-09-01
Durable child: `goldbach-g770-260901`
Logical session: `s_0148e2beb8f5e49b2c4f29dc`

## Verdict

**EXACT BRIDGE PROVED. A SINGLE SIGNED BRANCH-CONTRAST ESTIMATE IS SUFFICIENT. NO GOLDBACH CLOSURE.**

G770 gives an exact common refinement of two interfaces from G745:

1. Li–Liu's 2026 weighted-sieve certificate, including every sieve atom occurring in their unconditional `(1+1.9)` inequality;
2. the global fixed-`N` divisor-incidence/gcd/Fourier coordinate of G745.

The bridge does not require replacing prime indicators by von Mangoldt weights and therefore introduces no prime-power error. The key device is exact Möbius inversion of arbitrary arithmetic branch indicators.

The main new identity is this. For any arithmetic functions `f,g` on positive integers, define their divisor-Möbius transforms

\[
\widehat f(d):=(\mu*f)(d),\qquad \widehat g(e):=(\mu*g)(e).
\]

Then for every fixed integer `N`,

\[
\boxed{
\sum_{1\le m<N} f(m)g(N-m)
=
\sum_{d,e<N}\widehat f(d)\widehat g(e)\,C_N(d,e),
}
\tag{1}
\]

where

\[
C_N(d,e):=\#\{1\le m<N:d\mid m,\ e\mid N-m\}.
\]

This is an exact finite identity. It puts prime, semiprime and Li–Liu sieve weights into the same incidence kernel before any positivity or norm.

For the exact prime indicator `P(n)=1_{n\text{ prime}}`, put

\[
\kappa(d):=(\mu*P)(d).
\]

Then

\[
P(n)=\sum_{d\mid n}\kappa(d)
\]

exactly, and

\[
\boxed{
\kappa(d)=\sum_{p\mid d\atop p\ \mathrm{prime}}\mu(d/p).
}
\tag{2}
\]

Thus the physical Möbius signs are explicit rather than being hidden by a positive prime norm. In particular, for squarefree `d` with `\omega(d)=k`,

\[
\kappa(d)=k(-1)^{k-1}.
\]

The coefficient is not multiplicative. This matters below: unlike the von-Mangoldt G745 coordinate, there is no legitimate general cancellation of a common-gcd sign after descent.

Goldbach remains **OPEN**.

---

## 1. Primary-source facts used

The directly preserved primary source is

Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026), preserved in

`outputs/G745/sources/li_liu_src/1+1.9v2.tex`

with SHA-256

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

The source states:

- lines 274–280: for every sufficiently large even `N`,
  \[
  D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N};
  \]
- lines 843–850: `D_{1,a}` counts `N=p+rq`, and the Goldbach sieve sequence is
  \[
  \mathscr A=\{N-p:p<(1-\varepsilon)N\};
  \]
- lines 854–899: the basic weight
  \[
  w(n)=1_{P^-(n)\ge N^\alpha}-1_{\Omega(n)=2}1_{P^-(n)\ge N^\tau}
       +1_{\Omega(n)\ge3}1_{P^-(n)\ge N^\tau}
       -1_{\Omega(n)\ge3}1_{P^-(n)\ge N^\alpha}
  \]
  is exactly `1` only for a prime complement or for an allowed semiprime with
  \[
  N^\alpha\le r<N^\tau,
  \qquad q>\varepsilon N^{1-\tau};
  \]
- lines 1022–1068: the refined unconditional weighted certificate is the signed combination of `G_1,...,G_12` built out of standard sieve atoms `S(\mathscr A_c;\mathscr P(Q),z)`;
- lines 1761–1773: for `(1+1.9)` they take
  \[
  \alpha=4/53,\quad\beta=4/33,\quad\gamma=3/11,\quad\tau=9/19-\varepsilon,
  \]
  and
  \[
  4D_{1,1.9}(N)\ge 3G_1+G_2-4G_3-G_4-G_5+G_6+G_7-2G_8-G_9-G_{10}-G_{11}-G_{12}+O(N^{49/53});
  \]
- lines 2317–2329: the numerical evaluation yields
  \[
  4D_{1,1.9}(N)\ge0.00172\,C(N)N/\log^2N,
  \]
  and hence Theorem 1.1.

No theorem from a withdrawn or secondary source is used positively here.

---

## 2. Universal divisor-incidence transform

Let `f` be any arithmetic function. Möbius inversion gives

\[
f(m)=\sum_{d\mid m}(\mu*f)(d)=\sum_{d\mid m}\widehat f(d).
\]

Similarly

\[
g(N-m)=\sum_{e\mid N-m}\widehat g(e).
\]

Substituting and interchanging finite sums gives

\[
\begin{aligned}
\sum_{1\le m<N}f(m)g(N-m)
&=\sum_{m<N}\sum_{d\mid m}\sum_{e\mid N-m}
\widehat f(d)\widehat g(e)\\
&=\sum_{d,e<N}\widehat f(d)\widehat g(e)
\#\{m<N:d\mid m,e\mid N-m\},
\end{aligned}
\]

which is (1).

Classification: **proved_lemma**.

This is the exact bridge principle needed by G770. G745 is one special case obtained by choosing the von-Mangoldt divisor coefficients; G770 instead allows branch and sieve indicators themselves to be transformed without changing the underlying incidence kernel.

---

## 3. Exact prime coordinate without von Mangoldt or prime-power loss

Take

\[
P(n)=1_{n\text{ prime}}.
\]

Its Möbius transform is

\[
\kappa(d)=(\mu*P)(d)
=\sum_{k\mid d}\mu(k)P(d/k).
\]

The only terms with `P(d/k)=1` occur when `d/k=p` is prime. Therefore

\[
\kappa(d)=\sum_{p\mid d\atop p\ \mathrm{prime}}\mu(d/p),
\]

proving (2).

Consequently the exact prime-prime Goldbach count is

\[
\boxed{
D_{1,1}(N)=
\sum_{d,e<N}\kappa(d)\kappa(e)C_N(d,e).
}
\tag{3}
\]

No prime powers appear, and no logarithmic de-weighting is needed.

This is algebraically cleaner than passing through `\Lambda(n)/\log n`, because that alternative introduces prime powers and variable logarithmic weights.

---

## 4. Exact Li–Liu sieve atom in the same kernel

Let a generic Li–Liu sieve atom be

\[
S(\mathscr A_c;\mathscr P(Q),z),
\]

where

\[
\mathscr A=\{N-p:p<(1-\varepsilon)N\}
\]

and

\[
P_Q(z):=\prod_{\substack{\ell<z\\\ell>2\\(\ell,Q)=1}}\ell.
\]

For `m=N-p`, the atom indicator is

\[
1_{c\mid m}\,1_{(m,P_Q(z))=1}.
\]

Exact inclusion-exclusion gives

\[
1_{(m,P_Q(z))=1}
=
\sum_{s\mid(m,P_Q(z))}\mu(s).
\]

Therefore

\[
\boxed{
S(\mathscr A_c;\mathscr P(Q),z)
=
\sum_{s\mid P_Q(z)}\mu(s)
\sum_{e<N}\kappa(e)\,C_{N,\varepsilon}(\operatorname{lcm}(c,s),e),
}
\tag{4}
\]

where

\[
C_{N,\varepsilon}(D,e)
:=\#\{m:\varepsilon N<m<N,\ D\mid m,\ e\mid N-m\}.
\]

The upper endpoint may be left as `m<N`: the exact prime-divisor identity on the second coordinate automatically gives zero when `N-m=1`.

When `(c,P_Q(z))=1`, which is the usual shape of the displayed Li–Liu atoms after their exclusions and strict sifting endpoints are respected,

\[
\operatorname{lcm}(c,s)=cs,
\]

so (4) simplifies to a literal signed `\mu(s)` divisor family.

Classification: **proved_lemma**.

Every `G_j` in Li–Liu Proposition `Goldbachweight1` is a finite outer sum of atoms of the form (4). Hence the complete signed certificate

\[
\mathcal L_{LL}(N)
:=3G_1+G_2-4G_3-G_4-G_5+G_6+G_7-2G_8-G_9-G_{10}-G_{11}-G_{12}
\]

has an exact representation

\[
\boxed{
\mathcal L_{LL}(N)
=
\sum_{D,e<N}\Lambda_{LL,N}(D)\,\kappa(e)\,C_{N,\varepsilon}(D,e),
}
\tag{5}
\]

where `\Lambda_{LL,N}(D)` is obtained by retaining, without absolute values,

- the displayed signed integer coefficient of each `G_j`;
- every outer prime tuple and its support inequalities;
- the physical inclusion-exclusion sign `\mu(s)`;
- the exact `D=lcm(c,s)` incidence divisor.

Equation (5) is an exact finite common refinement of the Li–Liu weighted certificate and the G745 incidence coordinate.

No large-sieve, Bombieri–Vinogradov, or positive norm has been applied in obtaining (5).

---

## 5. Prime and semiprime branches in one divisor coordinate

Define the exact `(1+1.9)` semiprime selector

\[
B_N(m)
:=1_{\exists\ r,q\ \mathrm{prime}:\ m=rq,\ r\le q^{9/10}}.
\]

The condition gives a unique orientation for `r>1`; in particular `r=q` cannot occur because `r\le r^{9/10}` fails for primes `r>1`. Thus `B_N` is a one-count selector.

Define

\[
\rho_N(d):=(\mu*B_N)(d).
\]

Then

\[
B_N(m)=\sum_{d\mid m}\rho_N(d)
\]

exactly. Hence the prime branch and semiprime branch are

\[
P_N:=\sum_{m<N}P(m)P(N-m)
=\sum_{d,e}\kappa(d)\kappa(e)C_N(d,e),
\tag{6}
\]

and

\[
S_N:=\sum_{m<N}B_N(m)P(N-m)
=\sum_{d,e}\rho_N(d)\kappa(e)C_N(d,e).
\tag{7}
\]

Therefore

\[
D_{1,1.9}(N)=P_N+S_N
\]

and the exact branch contrast is

\[
\boxed{
P_N-S_N
=
\sum_{d,e<N}
\bigl(\kappa(d)-\rho_N(d)\bigr)\kappa(e)C_N(d,e).
}
\tag{8}
\]

This is the requested sign-preserving common branch coordinate.

For transparency, the physical Möbius signs inside `\rho_N` remain

\[
\rho_N(d)=\sum_{k\mid d}\mu(k)B_N(d/k).
\tag{9}
\]

On squarefree `d` with `t=\omega(d)`, each eligible prime pair contained in `d` contributes the same sign `(-1)^{t-2}`. Thus

\[
\rho_N(d)=(-1)^{t-2}E_N(d),
\]

where `E_N(d)` counts eligible `(r,q)` pairs whose product is a divisor of `d` and satisfies the `(1+1.9)` inequality. This makes clear that `\rho_N` is also nonmultiplicative and can have growing magnitude.

---

## 6. Gcd descent and reciprocal Fourier phase are literally shared

For every pair `(d,e)`, let

\[
g=(d,e).
\]

If `g\nmid N`, then `C_N(d,e)=0`. If `g\mid N`, write

\[
d=ga,\qquad e=gb,\qquad N=gM,\qquad(a,b)=1.
\]

Then

\[
C_N(d,e)=C_M(a,b)
:=\#\{x,y\ge1:ax+by=M\}.
\tag{10}
\]

Let

\[
T=\left\lfloor\frac{M-1}{a}\right\rfloor.
\]

Exactly as in G745,

\[
\boxed{
C_M(a,b)
=
\frac{T}{b}
+
\frac1b\sum_{1\le h<b}
 e_b(-hM\bar a)
 \sum_{1\le x\le T}e_b(hx)
}
\tag{11}
\]

for `b>1`, with the second term empty for `b=1`.

For the Li–Liu truncated sequence `m>\varepsilon N`, one replaces the inner interval `1\le x\le T` by the exact corresponding truncated interval; the reciprocal phase remains

\[
\boxed{e_b(-hM\bar a).}
\tag{12}
\]

Thus:

- the Li–Liu full weighted certificate (5),
- the prime branch (6),
- the semiprime branch (7), and
- their contrast (8)

all use the same fixed-target variables `(g,a,b,h)` and the same reciprocal phase before positivity.

### Important adversarial caveat

The special G745 von-Mangoldt identity had

\[
\mu(ga)\mu(gb)=\mu(a)\mu(b)
\]

on squarefree support, so the common-gcd Möbius sign canceled exactly.

That cancellation does **not** carry over to `\kappa`, `\rho_N`, or the combined Li–Liu coefficient `\Lambda_{LL,N}`. These coefficients are not multiplicative. Therefore the correct descended coefficients are retained as

\[
\kappa(ga),\qquad \rho_N(ga),\qquad \kappa(gb),\qquad \Lambda_{LL,N}(ga),
\]

with their original signs intact.

Any argument that factors or cancels a common `g` sign here without proving a separate identity is invalid.

This is the principal structural cost of the exact bridge.

---

## 7. The shortest sufficient new theorem

Li–Liu gives, for all sufficiently large even `N`,

\[
P_N+S_N=D_{1,1.9}(N)
>
0.0004\,C(N)\frac{N}{\log^2N}.
\tag{13}
\]

From

\[
2P_N=(P_N+S_N)+(P_N-S_N),
\]

one obtains the following one-estimate criterion.

### Branch-contrast theorem target `BC(1.9)`

It is sufficient to prove that there exists a fixed `\eta>0` such that, for every sufficiently large even `N`,

\[
\boxed{
\sum_{d,e<N}
(\kappa(d)-\rho_N(d))\kappa(e)C_N(d,e)
\ge
-(0.0004-\eta)\,C(N)\frac{N}{\log^2N}.
}
\tag{14}
\]

Indeed, combining (13) and (14) gives

\[
2P_N\ge \eta\,C(N)\frac{N}{\log^2N}>0.
\]

Hence `P_N>0`, i.e. `N` is the sum of two primes.

Using (10)–(12), (14) is equivalently a **single fixed-`N`, coefficient-sensitive reciprocal-incidence estimate** in the shared `(g,a,b,h)` coordinate.

This is the shortest sufficient theorem found by G770 that genuinely uses the branch bridge rather than merely restating “bound the semiprime count”.

A simpler but stronger sufficient theorem is

\[
S_N\le(0.0004-\eta)C(N)N/\log^2N.
\]

The contrast form (14) is preferable structurally because it retains possible cancellation between the two branch coefficient systems before positivity.

Classification: (14) is an **open theorem target**.

---

## 8. What the bridge does and does not buy

### What is genuinely gained

1. **Exactness.** No `\Lambda/\log`, no prime-power correction, and no target average.
2. **Common geometry.** Li–Liu sieve atoms and both final branches live on the same incidence kernel and the same reciprocal Fourier phase.
3. **Sign provenance.** The Li–Liu sieve signs `\mu(s)`, the prime Möbius transform signs inside `\kappa`, and the branch signs inside `\rho_N` survive until the final estimate.
4. **One theorem target.** The branch contrast (14) is a single fixed-`N` statement whose proof would separate `r=1` from `r` prime.

### What is not gained

1. The transform `P\mapsto\kappa=\mu*P` is exact but produces a nonmultiplicative coefficient of size about `\omega(d)` on squarefree integers.
2. The semiprime transform `\rho_N` is also nonmultiplicative and can have size comparable to a pair-count among prime divisors.
3. Therefore the elegant G745 common-gcd sign cancellation is lost.
4. Applying absolute values to the transformed coefficients would erase precisely the branch cancellation that (14) is designed to exploit.
5. The universal transform is partly formal: by itself it does not make the parity problem easier. A successful theorem must exploit the detailed coefficient structure together with the reciprocal kernel.

Thus the new bridge is a useful exact interface and theorem-design coordinate, not a parity breakthrough by itself.

---

## 9. Finite diagnostic

G770 preserves

- `bridge_check.py`;
- `bridge_check.txt`.

The script checks for `N=30,42,60,84`:

1. exact Möbius inversion of the prime indicator;
2. exact Möbius inversion of the `(1+1.9)` semiprime selector;
3. prime-prime correlation equals the double-incidence sum;
4. semiprime-prime correlation equals the double-incidence sum;
5. the branch contrast equals its signed double-incidence representation;
6. direct incidence equals gcd-descent incidence for every `d,e<N`;
7. sample Li–Liu-type sieve atoms equal the signed `\mu(s)\kappa(e)` incidence expansion.

The output ends with

`G770_BRIDGE_DIAGNOSTIC=PASS`.

SHA-256:

- `bridge_check.py`: `0b8e6c6cae187e3f9162a3a28a4ff815880357a5cd329c23288c7b199c30b568`;
- `bridge_check.txt`: `5ab8a2b1790c58f733d7afaa6aa8335559e08c55c1436124bdf8a32e4cedb1c6`.

Finite checks are diagnostic only; the identities above are proved by finite Möbius inversion and exact congruence algebra.

---

## 10. Status table

| Statement | Status |
|---|---|
| Universal divisor-incidence transform (1) | **proved_lemma** |
| Exact prime coefficient `\kappa=\mu*1_P` | **proved_lemma** |
| Exact Li–Liu sieve-atom bridge (4) | **proved_lemma** |
| Exact full Li–Liu certificate representation (5) | **proved_lemma** |
| Exact prime/semiprime branch representations (6)–(8) | **proved_lemma** |
| Shared gcd/Fourier coordinate (10)–(12) | **proved_lemma** |
| Common-gcd sign cancellation for `\kappa,\rho_N` | **false in general / not used** |
| Branch-contrast estimate `BC(1.9)` (14) | **open theorem target** |
| Goldbach conjecture | **OPEN** |

## Parent-facing conclusion

G770 supplies the exact bridge requested by the task. The most reusable interface is

\[
P_N-S_N
=
\sum_{d,e<N}(\kappa(d)-\rho_N(d))\kappa(e)C_N(d,e),
\]

followed by the same gcd descent and reciprocal Fourier phase as G745.

Li–Liu already gives a positive lower bound for `P_N+S_N`. Therefore a **single** fixed-target lower bound on this signed contrast at the `0.0004 C(N)N/\log^2N` scale would force a positive prime-prime branch.

The bridge is exact and sign-preserving, but its nonmultiplicative coefficients show why the step is not automatically easier than Goldbach. The next useful children should attack (14) directly, preferably in dyadic `(g,a,b,h)` boxes while retaining `\kappa-\rho_N` before any positive norm.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
