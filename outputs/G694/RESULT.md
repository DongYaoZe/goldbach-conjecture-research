# G694 RESULT — low-excess M1 determinant covariance: high valuations delete, but determinant-character detection is on-shell flat

Date: 2026-08-31
Durable child: `goldbach-g694-260831`
Logical session: `s_36b610a9aeb75cadb8fc2850`

## Verdict

**PROVED COMPONENT DELETION + NEW EXACT NO-FREE-LUNCH LEMMA; NO FIXED-POWER CLOSURE OF THE LOW-EXCESS SIGNED COVARIANCE. M1 remains OPEN. Goldbach remains OPEN.**

Starting from hostile-certified Route333, G694 independently rebuilds the excess-valuation split rather than assuming the Wave29 candidate. For every fixed `0<theta<1` and `eta>0`, the determinant/common-modulus excess layer
\[
h_{q_1}(\Delta)>K^\eta
\]
is uniformly power-sparse and contributes
\[
\boxed{\mathcal M_{\rm high\ excess}
\ll ARK^{2-\eta\theta}N^{o(1)}.}
\tag{694.1}
\]
Thus it may be deleted before the final analytic attack.

On the remaining low-excess core define
\[
D=N_0\Delta,
\qquad
h_{q_1}(\Delta)=
\prod_{\substack{p\mid q_1\\p\mid\Delta}}
 p^{\max(v_p(\Delta)-1,0)},
\tag{694.2}
\]
\[
\boxed{
D_*:=\frac{D}{g\,h_{q_1}(\Delta)},
\qquad g=(q_1,q_2).
}
\tag{694.3}
\]
Then
\[
\boxed{(D_*,q_1q_2b_1b_2)=1.}
\tag{694.4}
\]
Moreover `g h_{q_1}(Delta)<=K^{eta+o(1)}` on this core, so only a prescribed arbitrarily thin fixed-power collar of determinant/modulus overlap has been stripped.

The new G694 observation is that this excellent coprimality does **not** by itself unlock a character, reciprocity, or fixed-modulus Kloosterman gain. On every exact physical determinant pair,
\[
q_2b_1-q_1b_2=D=(g h_{q_1}(\Delta))D_*.
\]
Since every displayed variable is a unit modulo `D_*`, one has the exact ratio identity
\[
\boxed{
b_1\overline{q_1}\equiv b_2\overline{q_2}\pmod{D_*}.
}
\tag{694.5}
\]
Hence for **every** Dirichlet character `chi mod D_*`,
\[
\boxed{
\chi(b_1)\overline{\chi(q_1)}
=
\chi(b_2)\overline{\chi(q_2)},
}
\tag{694.6}
\]
and equivalently
\[
\chi(q_2b_1)\overline{\chi(q_1b_2)}=1.
\tag{694.7}
\]
The ordinary additive detector is equally flat:
\[
\frac1{D_*}\sum_{r\bmod D_*}
 e_{D_*}\!\left(r(q_2b_1-q_1b_2)\right)=1.
\tag{694.8}
\]
Therefore inserting character/additive orthogonality **after** imposing the exact determinant fibre merely rewrites an identity. It supplies no `K`-oscillation to the signed outer covariance.

There are two still sharper projections of the same phenomenon. Write
\[
\Delta_*:=\frac{\Delta}{g h_{q_1}(\Delta)},
\qquad D_*=N_0\Delta_*.
\tag{694.9}
\]
Then
\[
q_2\equiv q_1\pmod{\Delta_*},
\qquad
b_2\equiv b_1\pmod{\Delta_*},
\tag{694.10}
\]
while on the primitive affine packet `(N_0,q_1q_2)=1`, for a fixed physical `k`,
\[
\boxed{
b_{j,k}\overline{q_j}\pmod{N_0}
\text{ is independent of }j.}
\tag{694.11}
\]
Thus both the moving `Delta_*` part and the fixed-target `N_0` part contain exact row-flat character coordinates. This rules out the proposed shortcut “full prime separation + character detector = free covariance saving.” It does **not** rule out a genuinely pre-determinant four-structure character/spectral argument.

No audited primary theorem was found that performs that stronger operation while retaining simultaneously
\[
\boxed{
\mu(q_1),\quad \mu(q_2),\quad
\beta_K^\circ(b_1),\quad
\overline{\beta_K^\circ(b_2)},
\quad u\equiv u_*\pmod g,
}
\tag{694.12}
\]
with fixed adversarial `N` and a fixed `K^{-delta}` gain over `ARK^2`. In particular, the fully separated `D_*` removes gcd pollution but does not repair the four-arithmetic-slot deficit in Bettin--Chandee's determinant corollary, and it does not transform the packet into Blomer--Pascadi's fixed-modulus two-array Kloosterman form.

The honest endpoint is therefore a sharper open theorem: a **pre-determinant or determinant-relative signed four-structure covariance theorem** with the separated cofactor (694.4), not a pointwise fibre bound and not a positive scalar norm.

---

## 1. Hostile-certified starting packet

Use Routes289/304/333. Put
\[
Q=N^{1/2},\qquad A=Q/K,
\tag{694.13}
\]
and on the only fixed-power-critical determinant-top collar
\[
R=QK^{-o(1)},
\qquad
K_R=RK/Q=K^{1-o(1)},
\qquad e=K^{o(1)}.
\tag{694.14}
\]
After the determinant-gcd descent,
\[
q_j=q_0+a_0j,
\qquad
B_j=B_0+c_0j,
\qquad
b_{j,k}=B_j+q_jk,
\tag{694.15}
\]
with
\[
a_0B_0-q_0c_0=N_0=N/e.
\tag{694.16}
\]
For distinct rows `j_1,j_2`, write
\[
\Delta=j_2-j_1,
\qquad
q_i=q_{j_i},
\qquad
b_i=b_{j_i,k},
\qquad
g=(q_1,q_2).
\tag{694.17}
\]
The exact determinant is
\[
\boxed{q_2b_1-q_1b_2=N_0\Delta=:D.}
\tag{694.18}
\]
The hard component may impose, by hostile-certified ancestry:

- `|Delta|=K^(1-o(1))`;
- squarefree physical moduli `q_i`;
- low shared gcd / huge lcm;
- own units `(b_i,q_i)=1`;
- cross units `(b_1,q_2)=(b_2,q_1)=1`;
- no shared physical semiprime prime;
- `(N_0,q_1q_2)=1` on the primitive affine face;
- the exact common-`u` selector of Route304;
- the true centered one-count semiprime coefficient `beta_K^circ`, with no assumed pointwise smallness.

The inherited trivial centered mean-square scale is
\[
\boxed{ARK^2N^{o(1)}.}
\tag{694.19}
\]
Any fixed `K^{-delta}` improvement on the complete signed outer covariance would be sufficient for this M1 component.

---

## 2. Independent high-excess valuation deletion

This section is proved directly and does not use a current-wave duplicate.

Let `q` be squarefree and define
\[
h_q(n)=
\prod_{\substack{p\mid q\\p\mid n}}
 p^{\max(v_p(n)-1,0)}.
\tag{694.20}
\]
Fix `0<theta<1` and put
\[
w_q(n):=h_q(n)^\theta.
\]
For a prime `p|q`, the local values are
\[
w_q(1)=w_q(p)=1,
\qquad
w_q(p^k)=p^{\theta(k-1)}\quad(k\ge2).
\tag{694.21}
\]
Write `w_q=1*a_q` by Dirichlet convolution. Prime-power differencing gives
\[
a_q(p)=0,
\qquad
a_q(p^2)=p^\theta-1,
\tag{694.22}
\]
\[
a_q(p^k)=(p^\theta-1)p^{\theta(k-2)}\quad(k\ge3),
\tag{694.23}
\]
and `a_q(p^k)=0` for `p` not dividing `q`. All coefficients are nonnegative. Therefore
\[
\sum_{n\le X}w_q(n)
\le
X\sum_{d\ge1}\frac{a_q(d)}d.
\tag{694.24}
\]
The Euler factor at `p|q` is
\[
1+\sum_{k\ge2}\frac{a_q(p^k)}{p^k}
=1+O_\theta(p^{\theta-2}).
\tag{694.25}
\]
Since `theta<1`,
\[
\sum_p p^{\theta-2}<\infty.
\]
Hence, uniformly in every squarefree `q`,
\[
\boxed{
\sum_{n\le X}h_q(n)^\theta\ll_\theta X.
}
\tag{694.26}
\]
Markov gives the uniform tail
\[
\boxed{
\#\{n\le X:h_q(n)>H\}
\ll_\theta XH^{-\theta}.
}
\tag{694.27}
\]
Apply this to the `Delta` family for each fixed first row. The complete Route289 outer count has one `K`-sized row coordinate and one `K`-sized difference coordinate at the critical scale. Replacing the latter by (694.27) with `H=K^eta` therefore saves `K^{-eta theta}` without touching any sign. This proves (694.1).

This is a support/cardinality deletion. No Möbius or centered-semiprime cancellation is claimed.

---

## 3. Exact low-excess separated determinant cofactor

On squarefree modulus support Route333 gives
\[
(D,\operatorname{rad}(q_1q_2))=g,
\qquad
(D,b_1b_2)=1.
\tag{694.28}
\]
The primitive affine identity gives
\[
g=(q_1,\Delta)=(q_2,\Delta).
\tag{694.29}
\]
Because `(N_0,q_1q_2)=1`, a common modulus prime `p|g` occurs in `D=N_0Delta` with valuation exactly `v_p(Delta)`. The single squarefree copy of `p` in `g` removes valuation one, and the factor (694.20) removes precisely the remaining excess. Exclusive modulus primes do not divide `D` at all. Thus (694.3) is an integer and
\[
(D_*,q_1q_2)=1.
\tag{694.30}
\]
Since `D_*|D` and `(D,b_1b_2)=1`, also
\[
(D_*,b_1b_2)=1.
\tag{694.31}
\]
This proves (694.4).

On the low-excess sector `h_{q_1}(Delta)<=K^eta`, hostile-certified low-gcd ancestry gives
\[
\boxed{g h_{q_1}(\Delta)\le K^{\eta+o(1)}.}
\tag{694.32}
\]
Therefore the price of strict prime separation can be confined to an arbitrarily thin fixed-power collar before any hypothetical later `K^{-delta}` theorem is attached.

---

## 4. New exact lemma: determinant-character flatness

### Lemma G694.A

On the low-excess physical fibre, define `D_*` by (694.3). Then
\[
\boxed{b_1\bar q_1\equiv b_2\bar q_2\pmod{D_*}.}
\tag{694.33}
\]

**Proof.** Since `D_*|D`, (694.18) gives
\[
q_2b_1\equiv q_1b_2\pmod{D_*}.
\]
By (694.4), both `q_1q_2` are units modulo `D_*`; multiply by their inverses. QED.

Consequently every multiplicative character modulo `D_*` is termwise flat in the determinant ratio, proving (694.6)--(694.7).

The same statement has the exact additive form (694.8). It follows that neither character orthogonality nor additive orthogonality applied **on the already selected determinant fibre** is an analytic estimate. It is an exact representation of the indicator already known to equal one.

### Dynamic-factor flatness

From (694.9), `Delta_*|Delta`. Since
\[
q_2-q_1=a_0\Delta,
\tag{694.34}
\]
and
\[
b_2-b_1
=(c_0+a_0k)\Delta,
\tag{694.35}
\]
we obtain (694.10). Thus a character modulo any divisor of the moving determinant factor `Delta_*` sees the two same-side physical arguments as identical residues.

### Fixed-target ratio flatness

For any two physical rows at a fixed `k`, (694.18) is divisible by `N_0`. Since `(N_0,q_1q_2)=1`,
\[
b_{j_1,k}\bar q_{j_1}
\equiv
b_{j_2,k}\bar q_{j_2}\pmod{N_0}.
\tag{694.36}
\]
Hence `b_{j,k}/q_j mod N_0` is constant across the entire physical `j` row for fixed `k`.

This fixed-target identity is particularly important: replacing the varying determinant cofactor by the fixed modulus `N_0` does not create a cross-row character family either. The exact affine geometry has already diagonalized that ratio.

---

## 5. Consequence for mixed prime-product character means

Opening the true coefficient gives
\[
\beta_K(b_i)
=
\sum_{p_it_i=b_i}
\omega_P(p_i)\omega_{T_1}(t_i),
\tag{694.37}
\]
with both physical prime factors larger than `K^2` by fixed positive `N`-powers on compact strict M1 cells.

It is tempting to use (694.4), detect the determinant modulo `D_*` by characters, factor `chi(b_i)=chi(p_i)chi(t_i)`, and then seek cancellation in four prime/character polynomials. Lemma G694.A identifies the exact first trap:

- if the determinant equality is imposed first, the product of character phases is exactly `1` term by term;
- if the detector is inserted before the equality, the physical common-`k` condition and exact quotient equality still have to be restored, while `D_*` itself varies with the determinant state;
- taking a positive character moment at that stage erases `mu(q_1)mu(q_2)` unless a new joint theorem is proved before the norm;
- the affine `q` family has only `K` row points and retains the multiplicative Möbius coefficient, so ordinary long character-sum estimates do not supply a source-legal fixed `K` power here.

Therefore multiplicative separation of `b_i=p_it_i` is useful algebra, but **character factorization alone is not the missing covariance theorem**.

No claim is made that all possible pre-determinant character methods are impossible. The proved statement is the narrower and reusable no-free-lunch rule: a detector attached after the exact determinant restriction is analytically flat.

---

## 6. Determinant-local arithmetic centering

Route333's exact unit-normalized local factor is
\[
\sigma_p(D;q_1,q_2)=
\begin{cases}
1,&p\mid q_1q_2,\\[1mm]
p/(p-1),&p\nmid q_1q_2,\ p\mid D,\\[1mm]
1-1/(p-1)^2,&p\nmid q_1q_2D.
\end{cases}
\tag{694.38}
\]
The admissible local product is order-one/subpower, not `K^{-delta}`.

Full separation makes the determinant-dependent part especially transparent. For every odd prime `p|D_*`, (694.4) ensures `p` is outside both moduli. Relative to the generic non-determinant factor,
\[
\frac{p/(p-1)}{1-1/(p-1)^2}
=
\frac{p-1}{p-2}
=
1+\frac1{p-2}.
\tag{694.41}
\]
Hence, apart from the separately fixed parity factor, the determinant-prime multiplier has the exact positive divisor expansion
\[
\boxed{
\prod_{\substack{p\mid D_*\\p\ge3}}
\left(1+\frac1{p-2}\right)
=
\sum_{\substack{d\mid\operatorname{rad}(D_*)\\2\nmid d}}
\prod_{p\mid d}\frac1{p-2}.
}
\tag{694.42}
\]
Every coefficient on the right is nonnegative. Since `D_*=N_0Delta_*`, its moving part only inserts positive divisor incidences `d|Delta_*` after fixed-target prime factors are separated. Absolute restoration is at most subpower; (694.40) contains no negative fixed power of `K`. Thus determinant-local support centering can reorganize the arithmetic main, but it does not itself create cancellation.

This has a second consequence for centering. The physical coefficient is centered only by a scalar/profile mean,
\[
\beta_K^\circ=\beta_K-\lambda_K.
\tag{694.41}
\]
That identity does **not** imply that the two-form covariance on each determinant fibre has zero arithmetic main. The local factors (694.38) explicitly depend on determinant primes. Thus a future major-arc proof may need a determinant-local main `M_X(D_*)` in addition to the scalar centering.

G694 does not assert an asymptotic formula for that main. The source-safe two-stage architecture would have to prove both
\[
\sum_X\mu(q_1)\mu(q_2)W_X M_X(D_*)
\ll ARK^{2-\delta_0}N^{o(1)}
\tag{694.42}
\]
and a fixed-power estimate for the centered remainder. Simply subtracting a conjectural singular-series factor and discarding its signed outer sum would move, rather than solve, the obstruction.

---

## 7. Four-variable determinant dispersion: primary-source slot audit

Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, Corollary 1, was read directly from the cached primary TeX. It treats
\[
m_1n_2-m_2n_1=\Delta
\]
with arbitrary arithmetic coefficient sequences on `n_1,n_2`, but derivative-controlled smooth weights `f(m_1),g(m_2)` on the other two determinant variables.

The exact M1 determinant has four indispensable arithmetic objects:
\[
\mu(q_1),\quad\mu(q_2),\quad
\beta_K^\circ(b_1),\quad\overline{\beta_K^\circ(b_2)},
\tag{694.43}
\]
plus the common-`u` selector. Whichever pair is assigned to the source's arbitrary coefficient slots, at least two remaining arithmetic objects would have to be put into smooth slots or collapsed into a non-source coefficient. Full coprimality of `D_*` does not change this slot count.

Therefore Corollary 1 remains a genuine geometric near-match but not a legal four-arithmetic-weight attachment. G694 does not use it positively.

---

## 8. Fixed-modulus Kloosterman technology after full separation

Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, Theorem 1.1, was read directly from the cached primary text. It gives a strong power-saving bound for
\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\tag{694.44}
\]
at one fixed modulus `c`, with two arbitrary coefficient arrays; in the square-root-length regime the saving is `c^{-1/32+o(1)}`.

The low-excess M1 packet does **not** become (694.42) by setting `c=D_*`. The exact relation is a determinant equality, `D_*` varies with the outer determinant state, and the common-`u` selector plus four arithmetic weights remain linked. Additive detection modulo `D_*` gives (694.8), which is identically one on the already selected support, not a Kloosterman sum. A pre-determinant completion would require a new derivation whose output actually has the kernel (694.42) while retaining the other physical structures.

Thus the theorem is strong precedent but not a positive G694 estimate.

The withdrawn/corrected arXiv:2601.00292 route is not used.

---

## 9. Reciprocity and the common-u selector

The exact determinant fibre is
\[
b_1=B_1+(q_1/g)u,
\qquad
b_2=B_2+(q_2/g)u,
\tag{694.45}
\]
with the physical one-count line
\[
\boxed{u\equiv u_*\pmod g.}
\tag{694.46}
\]
Its normalized projector is
\[
1_{u\equiv u_*\ (g)}
=
\frac1g\sum_{s\bmod g}e_g(s(u-u_*)).
\tag{694.47}
\]
Route304/G641 proves the guardrail
\[
\frac{q_i}{(q_i,s)}\ge q_i/g=QK^{-o(1)}
\tag{694.48}
\]
for every nonzero transferred projector mode. Hence the low-excess `D_*` separation does not turn the selector into a low-conductor one-sided semiprime twist.

Reciprocity may change the presentation of the phases, but it does not remove the need to keep the two centered semiprime structures and the exterior Möbius pair before any positive norm. No source-legal reciprocity/Kuznetsov closure is obtained here.

---

## 10. Sharpened successor theorem

Let `X` range over the complete hostile-certified low-excess outer state, including all positive conductor/gcd partitions, large separation, own/cross units, no shared physical prime, and the exact one-count selector. Put
\[
g_X=(q_1,q_2),
\quad
D_{*,X}=\frac{N_0\Delta}{g_X h_{q_1}(\Delta)},
\quad
q_i'=q_i/g_X,
\quad
L_i(u)=B_i+q_i'u.
\tag{694.49}
\]
Retain
\[
(D_{*,X},q_1q_2L_1(u)L_2(u))=1
\]
on the physical line.

Define
\[
\mathcal C_X=
\sum_{u\in I_X}
1_{u\equiv u_*\ (g_X)}W_X(u)
\beta_K^\circ(L_1(u))
\overline{\beta_K^\circ(L_2(u))}.
\tag{694.50}
\]
The shortest sufficient global theorem remains: for some fixed `delta>0`,
\[
\boxed{
\left|
\sum_{X\in\mathscr X_{\rm low}}
\mu(q_1)\mu(q_2)W_{\rm out}(X)\mathcal C_X
\right|
\ll
ARK^{2-\delta}N^{o(1)}.
}
\tag{694.51}
\]
But G694 adds two guardrails to its use:

1. **post-determinant character detection is flat** by Lemma G694.A;
2. if a determinant-local arithmetic main is produced first, its signed outer Möbius sum must also receive a fixed-power estimate rather than being silently removed by scalar centering.

A stronger but not necessary theorem would bound each `C_X` by `K_RK^{-delta}`; that discards the exterior Möbius covariance and should not be demanded unless the proof genuinely provides it.

---

## 11. Claim classification

| Claim | Status |
|---|---|
| Route289/304/333 live M1 fibre and scale | **hostile-certified input** |
| uniform moment `sum_{n<=X} h_q(n)^theta <<_theta X` | **proved_lemma** |
| high excess `h_q(Delta)>K^eta` deletion (694.1) | **proved component bound** |
| low-excess `D_*` integer and `(D_*,q_1q_2b_1b_2)=1` | **proved_lemma** |
| ratio flatness `b_1/q_1=b_2/q_2 mod D_*` | **proved_lemma** |
| `Delta_*` same-residue flatness (694.10) | **proved_lemma** |
| fixed-target row flatness modulo `N_0` (694.11) | **proved_lemma** |
| post-determinant character/additive detector gives free K saving | **refuted as a mechanism: detector is termwise 1** |
| scalar `beta_K^circ` centering kills every determinant-local arithmetic main | **not justified / unsafe shortcut** |
| Bettin--Chandee Cor. 1 direct four-weight attachment | **primary-source no-match** |
| Blomer--Pascadi Thm. 1.1 direct `c=D_*` attachment | **primary-source no-match** |
| fixed `K^{-delta}` gain for complete low-excess covariance | **OPEN** |
| whole M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 12. Provenance

Project inputs read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G694.md`, SHA-256 `8e8a6b6c22df187eacc05cd5a4ccbe1a8542c5c7db20fd4b6b7b6b19284c6b9c`;
- Route333, SHA-256 `c76fe27add4e03389882cdc0560b883f1be89883bb17c9a01a0476dac6a943e7`;
- Route289, SHA-256 `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
- Route304, SHA-256 `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`;
- G662 RESULT, SHA-256 `87c6640101bd66a72f2cf08bedb1e993a8ba0e3e1b5d351f9c05d6d050dfffc9`;
- G670 RESULT, SHA-256 `41b196e257db21be32c00fab559075dfb9f136b4d581722dd38b0272c0a95be8`;
- G631 RESULT, SHA-256 `aac1cb1abb4d58dbf5aab216aff26fb44ef7a6cb7b3ed8388b99c4abb47b807d`;
- G641 RESULT, SHA-256 `7acf10d1549dcf4644e5a775cd2c72dd40841138831fca9128907ecbeb352506`;
- G623 RESULT, SHA-256 `69baab4badfb397505fef847c1f6ca8ac50b700b7bab03f5f78a9904e75c130e`;
- G563 RESULT, SHA-256 `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`.

Route334 was read only after the excess-moment argument had been independently reconstructed; its candidate statement is consistent with the independent proof. No Wave30 sibling RESULT/TRACE, in particular no `outputs/G683/*`, was read.

Primary comparison sources read directly:

1. Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, Corollary 1; cached primary TeX SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.
2. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, Theorem 1.1; cached primary text SHA-256 `e0c290269a606476528f78a48886102a6353b35cb7c4dda1ec1bea28efe253df`.

No external analytic theorem is used positively to claim the missing covariance gain. All new positive G694 claims are elementary exact algebra or the uniform excess-moment argument in Section 2.

No Lean/lake. No push.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
