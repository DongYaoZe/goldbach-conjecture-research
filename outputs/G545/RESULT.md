# G545 RESULT — hostile algebra/source audit of the M1 full-covariance projection

Date: 2026-08-31
Expected durable child registry id: `goldbach-g545-260831` (Python LWS registry operations deferred by task packet)

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

The **core G531 induced-conductor projection is correct** on the primitive/unit-numerator M1 packet. I independently verify the Fourier normalization, the exact induced-character Gauss identity and its `psi(s)` orientation, the physical `mu(q)` cancellation, every inducing-cofactor coprimality mask, the lift weight `N^{o(1)}/d`, the one-character bound `XY/sqrt(d)`, the dyadic block bound `XY D^{3/2}`, the all-`d<K` hostile-top margin, and the overlap with the already-audited high-conductor large-sieve range.

The repair is a **scope/assembly repair**, not an exponent repair. G531 explicitly derives its character formula only on the primitive numerator packet, while several headline/table sentences and Route230's phrase “full covariance” can be read as if the same conductor splitting alone also handled the nonunit numerator layers. It does not. On the maintained M1 root `(N,q)=1` is already fixed, so the omitted numerator-gcd layers are exactly `(h,q)>1`.

The source-faithful corrected theorem is:

> On the primitive/unit numerator layer `(h,q)=1`, G531's full-covariance induced-conductor projection is valid with
> \[
> \boxed{
> \mathcal D_D^{\rm unit}
> \ll XYD^{3/2}N^{o(1)},
> \qquad
> D_{\rm lin}=(Q/H)^{2/3}=N^{\frac23(1-\beta)}.
> }
> \]
> Every fixed-margin `D<D_lin` block is fixed-power subcritical, in particular the entire `2<=d<K` band. For `D>=D_lin`, the G496/G512 high-conductor positive large-sieve estimate is legal because `D_lin>>K`; Cauchy recovers, but does not improve, the critical raw scale
> \[
> \boxed{Q^2H N^{o(1)}}.
> \]

For the full physical nonresonant packet, one must **either** retain G514's separate exact numerator-gcd/second-Poisson critical treatment **or** explicitly prove an additional nonunit conductor decomposition. G545 proves a useful partial repair: the *low-conductor linear projection itself* extends across exact numerator-gcd layers with the **same** `XY/sqrt(d)` bound and the same `D_lin` frontier, at only divisor-function `N^{o(1)}` cost. I do not promote a new high-conductor nonunit large-sieve stitch here; G514 remains the certified route for those layers.

Thus G531 genuinely removes the old `d<K` low induced spectrum as an obstruction to the **linear covariance**. It does **not** produce a subcritical M1 theorem. After the repaired stitching, the surviving high-conductor component is still only bounded at the critical `Q^2H` scale. No `K^{-eta}` and no arbitrary logarithmic gain is obtained.

Goldbach remains **OPEN**.

---

## 1. Exact unit-numerator Fourier normalization — PASS

Let
\[
A=Nh,
\qquad u=pt_1t_2,
\qquad (Au,q)=1.
\]
With
\[
\tau_q(\chi):=\sum_{x\bmod q}\chi(x)e_q(x),
\]
character orthogonality gives exactly
\[
\boxed{
 e_q(A\bar u)
 =\frac1{\phi(q)}
 \sum_{\chi\bmod q}
 \tau_q(\chi)\overline{\chi(A)}\chi(u).
}
\tag{545.1}
\]
Indeed, after expanding `tau_q(chi)`, the character sum forces `xu=A (mod q)`.

This is the normalization used in G531. It requires `A` to be a unit if it is written with the ordinary Gauss sum and `\overline{\chi(A)}`. For nonunit `A`, the displayed formula is not the correct literal expansion; one must descend the numerator gcd or use a generalized Gauss coefficient. This is the source of the scope repair below.

On the maintained M1 root, G514 records that `(N,q)=1` is already fixed. Hence the unit numerator condition is exactly `(h,q)=1`.

---

## 2. Exact induced character and Gauss identity — PASS

Let physical `q` be squarefree and write
\[
q=ds,\qquad (d,s)=1,
\]
with `psi mod d` primitive. The induced character modulo `q` is exactly
\[
\boxed{
\chi_{\psi,s}(n)=\psi(n)1_{(n,s)=1}.
}
\tag{545.2}
\]
The local nonunit mask modulo `d` is already contained in the Dirichlet character `psi`; the inducing-cofactor mask is the displayed `(n,s)=1` condition.

CRT gives
\[
\begin{aligned}
\tau_{ds}(\chi_{\psi,s})
&=
\left(\sum_{a\bmod d}\psi(a)e_d(a\bar s)\right)
\left(\sum_{b\bmod s}^{*}e_s(b\bar d)\right)\\
&=\psi(s)\tau_d(\psi)\,\mu(s).
\end{aligned}
\]
Therefore
\[
\boxed{
\tau_{ds}(\chi_{\psi,s})
=\mu(s)\psi(s)\tau_d(\psi),
\qquad
\mu(ds)\tau_{ds}(\chi_{\psi,s})
=\mu(d)\psi(s)\tau_d(\psi).
}
\tag{545.3}
\]
The surviving factor is `psi(s)`, not `conj(psi(s))`; the orientation follows from
\[
\sum_a\psi(a)e_d(a\bar s)=\psi(s)\tau_d(\psi).
\]

Montgomery–Vaughan, *The large sieve*, Mathematika 20 (1973), p.132, independently confirms the induced-family normalization at the magnitude level: if a character modulo `q` is induced from primitive modulus `d` and `q=dr`, then `|tau(chi)|^2=d` exactly when `r` is squarefree and coprime to `d`, otherwise it vanishes. The exact phase/sign in (545.3) is short enough to prove directly by CRT and was also finite-checked in task-owned PowerShell checks.

---

## 3. Exact projected component and local masks — PASS

On the unit numerator layer, substitution of (545.3) into (545.1) gives, up to a consistent global conjugation convention,
\[
\boxed{
\mathcal D_{d,\psi}^{nr}
=
\mu(d)\tau_d(\psi)\overline{\psi(N)}
\sum_{\substack{s:\,ds\asymp Q\\(s,d)=1}}^{sf}
\frac{\psi(s)}{\phi(ds)}
P_{\psi}^{(s)}T_{1,\psi}^{(s)}
\mathcal C_{ds,\psi}^{nr}.
}
\tag{545.4}
\]
Here
\[
P_\psi^{(s)}
=\sum_{p\asymp P\atop p\nmid s}\alpha_p\psi(p),
\qquad
T_{1,\psi}^{(s)}
=\sum_{t_1\asymp T_1\atop t_1\nmid s}\beta_{t_1}\psi(t_1),
\]
and the exact complementary packet contains
\[
\overline\psi(h)\psi(t_2)1_{(ht_2,s)=1}
\]
together with the physical nonresonance selector, smooth localizer and other inherited unit restrictions.

No local mask has been silently dropped. At the level used by G531, all of these masks only delete terms from the trivial envelopes
\[
\boxed{
|P_\psi^{(s)}T_{1,\psi}^{(s)}|\ll XN^{o(1)},
\qquad
|\mathcal C_{ds,\psi}^{nr}|\ll YN^{o(1)}.
}
\tag{545.5}
\]
The `s`-lift family is **not** hidden inside `C`: for one fixed physical `q=ds`, `C` has only the `(h,t_2)` family of cardinality `YN^{o(1)}`. The lift multiplicity is paid exactly once in the next section.

---

## 4. Lift mass `1/d` — PASS

Because `d,s` are coprime and squarefree,
\[
\frac1{\phi(ds)}=\frac1{\phi(d)\phi(s)}.
\]
For `s\asymp Q/d`,
\[
\frac1{\phi(s)}
\le \frac{N^{o(1)}}s,
\qquad
\frac1{\phi(d)}\le\frac{N^{o(1)}}d.
\]
Hence uniformly for every compatible `d`, including `d` close to `Q`,
\[
\boxed{
\sum_{\substack{s:\,ds\asymp Q\\(s,d)=1}}^{sf}
\frac1{\phi(ds)}
\ll \frac{N^{o(1)}}d.
}
\tag{545.6}
\]
There is no extra factor `Q/d`: it has already been absorbed by summing approximately `Q/d` terms, each of size approximately `1/Q`.

---

## 5. One-character and dyadic conductor bounds — PASS

For primitive nonprincipal `psi mod d`,
\[
|\tau_d(\psi)|=\sqrt d.
\]
Combining (545.4)–(545.6),
\[
\boxed{
|\mathcal D_{d,\psi}^{nr}|
\ll \frac{XY}{\sqrt d}N^{o(1)}.
}
\tag{545.7}
\]
This uses no cancellation in `psi(s)` and no prime-character theorem.

For `d\asymp D`, there are at most `d` primitive characters for each conductor and `O(D)` possible conductors. Therefore
\[
\boxed{
\mathcal D_D^{nr}
\ll XYD^{3/2}N^{o(1)}.
}
\tag{545.8}
\]
The `D^{3/2}` is correct: one conductor contributes at most `XY sqrt(d)`, and summing `O(D)` conductors produces `XYD^{3/2}`.

Since
\[
XY=QH^2,
\]
the normalized dyadic exponent is
\[
\boxed{
\frac{\mathcal D_D^{nr}}{Q^2H}
\ll \frac HQ D^{3/2}N^{o(1)}.
}
\tag{545.9}
\]
If `D=N^\delta`, the relative N-exponent is exactly
\[
\boxed{
\beta-1+\frac32\delta.
}
\tag{545.10}
\]
Thus the fixed-power linear projection frontier is
\[
\boxed{
\delta_{lin}=\frac23(1-\beta),
\qquad
D_{lin}=(Q/H)^{2/3}.
}
\tag{545.11}
\]
No exponent repair is needed.

---

## 6. Entire `d<K` band — PASS with large margin

Across strict M1,
\[
\frac47<\beta<\frac7{12},
\qquad
K\le H,
\qquad H=N^{\beta-1/2}.
\]
Hence
\[
\frac{XYK^{3/2}}{Q^2H}
=\frac{HK^{3/2}}Q
\le\frac{H^{5/2}}Q.
\]
At the hostile top `beta -> 7/12`,
\[
\boxed{
\frac52\left(\beta-\frac12\right)-\frac12
\to -\frac7{24}.
}
\tag{545.12}
\]
Therefore the **whole** `2<=d<K` induced spectrum is fixed-power below the physical covariance target throughout every strict M1 cell. The task-owned PowerShell checker verifies the endpoint arithmetic.

Also
\[
\log_ND_{lin}\ge\frac5{18}
\]
while the hostile M1 ceiling is
\[
\log_NK<\frac1{12}.
\]
Thus `D_lin>>K` with a large fixed-power gap.

---

## 7. High-conductor stitching on the unit packet — PASS

G496/G512 hostile-audited the product-side positive variance. On a primitive conductor block `d\asymp D`, after paying the exact inducing-modulus multiplicity,
\[
V_A(D)
\ll (D+X/D)X N^{o(1)}.
\tag{545.13}
\]
Because `D<=Q`, this is `O(QX)` once
\[
D\ge K=X/Q.
\]

Choose the conductor partition at `D_lin`. Since `D_lin>>K`, the ranges overlap massively:

- `D<D_lin`: use the linear projection (545.8);
- `D>=D_lin`: use the already-audited positive large-sieve product variance.

Every physical character has a unique primitive conductor, so this is a genuine partition, not duplicate counting. Cauchy with the certified frequency energy
\[
V_B\ll Q^2Y N^{o(1)}
\]
gives
\[
(QX)^{1/2}(Q^2Y)^{1/2}
=Q^2H.
\]
Therefore on the **unit numerator packet**
\[
\boxed{
\mathcal D_{nr}^{unit}
\ll Q^2H N^{o(1)}.
}
\tag{545.14}
\]
This is only critical. The high-conductor Cauchy step supplies **no** `K^{-eta}`.

---

## 8. Principal, exceptional and conductor-shape cases

### 8.1 Principal / Ramanujan

The conductor `d=1` packet is not part of (545.7). It is the separately centered/Ramanujan component already hostile-audited in Route207/G496, of size
\[
\ll QH^2N^{o(1)},
\]
which is fixed-power below `Q^2H`. PASS.

### 8.2 `(d,N)>1`

On the maintained M1 primitive root, G514 records `(N,q)=1` as already fixed. Since every inducing conductor satisfies `d|q`,
\[
\boxed{(d,N)=1}
\]
automatically. Thus a primitive conductor with `(d,N)>1` has no physical representative in this root. G531's discussion of that case is safe but more general than is needed here.

### 8.3 Conductor `4` and prime-power conductors

The physical coefficient `mu(q)` forces squarefree `q`. A primitive conductor inducing to `q` must divide `q`; therefore it is itself squarefree. No conductor containing `p^2`, in particular no conductor containing a factor `4`, occurs.

Ford–Maynard–Tao Lemma 2.1 says a possible exceptional quadratic conductor is squarefree apart from a factor at most `4`. If that factor is genuinely `4`, it is incompatible with the present squarefree physical q-family and the projection is absent. PASS.

### 8.4 Exceptional character size

Even when an exceptional squarefree conductor `d_0` is compatible, (545.7) gives
\[
\frac{|\mathcal D_{exc}|}{Q^2H}
\ll \frac{H}{Q\sqrt{d_0}}N^{o(1)}
\le N^{-5/12+o(1)}.
\]
Uniqueness is not used as a size estimate. PASS.

---

## 9. Nonunit numerator layer — the required repair

G531's ordinary Fourier formula is explicitly restricted to the primitive numerator sector. Because `(N,q)=1` is already fixed, write
\[
g=(h,q),\qquad h=gh_0,\qquad q=gq_0.
\]
For squarefree q,
\[
(g,q_0)=1,
\qquad (Nh_0,q_0)=1,
\]
and the phase descends exactly:
\[
\boxed{
 e_q(Nh\bar u)=e_{q_0}(Nh_0\bar u).
}
\tag{545.15}
\]
Thus the correct character expansion is modulo `q_0`, not the unmodified ordinary-Gauss expansion modulo q.

Write
\[
q_0=ds.
\]
The physical sign becomes
\[
\mu(q)=\mu(g)\mu(d)\mu(s),
\]
and the induced Gauss identity on `q_0` gives
\[
\boxed{
\mu(q)\tau_{ds}(\chi_{\psi,s})
=\mu(g)\mu(d)\psi(s)\tau_d(\psi).
}
\tag{545.16}
\]
The `mu(g)` factor remains harmless under absolute values.

More importantly, the low-conductor **linear** projection does not acquire a polynomial g-loss. For fixed `h`, every exact gcd `g` is a divisor of `h`; hence there are only
\[
\tau(h)=N^{o(1)}
\]
possible g. For each `(g,d)`,
\[
\sum_{s:gds\asymp Q}\frac1{\phi(ds)}
\ll \frac{N^{o(1)}}d.
\]
After summing the exact g-divisors inside the `(h,t_2)` packet, one still gets
\[
\boxed{
|\mathcal D_{d,\psi}^{all\ gcds}|
\ll \frac{XY}{\sqrt d}N^{o(1)}.
}
\tag{545.17}
\]
Hence the low-conductor frontier (545.11) survives the numerator-gcd repair with **no exponent change**.

This generalized identity was finite-checked in `CHECK.ps1` for squarefree `q=gds`; after normalizing the nonunit additive numerator, the direct Gauss sum agrees with the predicted `phi(g)`-lift / descended primitive Gauss formula to numerical error below `4e-14`.

However, G531 did not write this nonunit argument, and its **high-conductor** unit-packet stitch should not simply be copied to every descended `q_0` without redoing the frequency/modulus ledger. The project already has a clean route: G514's exact `(h,q)` inclusion-exclusion plus second h-Poisson reaches the full numerator-gcd family at the same raw critical `Q^2H` scale.

Therefore the parent-facing repair is:

\[
\boxed{
\text{G531 conductor splitting certifies the unit packet; combine with G514 for the remaining gcd layers.}
}
\tag{545.18}
\]

---

## 10. What the candidate actually proves after repair

The strongest certified interpretation is:

1. the apparent low induced-conductor obstruction `d<K` is an artifact of taking the detached positive product energy too early;
2. inside the linear covariance, every such induced sector is fixed-power negligible, with worst all-low normalized margin at least `N^{-7/24+o(1)}` at the hostile top;
3. the unit packet may be stitched to the high-conductor positive large sieve with no conductor gap because
   \[
   D_{lin}\gg K;
   \]
4. nonunit numerator layers must be kept explicit; their low induced projection has the same frontier, while the maintained full critical control is supplied by G514;
5. the final high-conductor/full-determinant M1 component is still only at
   \[
   \boxed{Q^2H N^{o(1)}}.
   \]

There is **no** subcritical gain. The needed successor theorem remains a signed high-conductor/full-determinant estimate
\[
\mathcal D_{high}^{nr}
\ll Q^2H K^{-\eta}N^{o(1)}
\]
on fixed-power K, or the appropriate arbitrary-log analogue.

---

## 11. Source audit

Primary/author sources inspected directly:

1. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134. Page 132 was visually checked. It explicitly groups characters induced by the same primitive character and states the induced Gauss magnitude condition `|tau(chi)|^2=d` for squarefree coprime inducing quotient. This supports the `sqrt(d)`, not `sqrt(q)`, normalization and the need to account for induced repetitions.
2. Kevin Ford, James Maynard, Terence Tao, *Chains of large gaps between primes*, arXiv:1511.04468, Lemma 2.1. The possible exceptional character is unique/quadratic and its conductor is squarefree apart from a factor at most 4.
3. Robert C. Vaughan, *Math 571 Chapter 6: The Bombieri–Vinogradov Theorem* (author notes, 13 Jan 2025), including the primitive-character mean-value setup used as a source cross-check for the high-conductor side.

Project sources independently audited are G531, Route207, Route230/234, G496, G497, G512 and G514. Source hashes are preserved in `SOURCE_HASHES.txt`.

## Classification table

| item | G545 verdict |
|---|---|
| unit Fourier normalization | **PASS** |
| induced character `psi(n)1_(n,s)=1` | **PASS** |
| induced Gauss sign/orientation | **PASS** |
| outer `mu(q)` cancellation on the inducing cofactor | **PASS** |
| exact s-local coprimality masks | **PASS** |
| `sum_s 1/phi(ds) << N^o/d` | **PASS** |
| per-character `XY/sqrt(d)` | **PASS** |
| dyadic `XY D^(3/2)` | **PASS** |
| all `d<K` fixed-power negligible | **PASS**, worst margin `-7/24` |
| unit-packet frontier | **PASS**, `D_lin=(Q/H)^(2/3)` |
| unit high-conductor stitch | **PASS**, critical only |
| principal/Ramanujan | **PASS / separate** |
| `(d,N)>1` | **absent on maintained `(N,q)=1` root** |
| conductor 4 / prime-power conductor | **absent from squarefree q-family** |
| nonunit numerator covered by G531 as written | **NO — scope repair required** |
| low-conductor projection after exact numerator-gcd descent | **PASS with same frontier**, G545 repair lemma |
| full physical critical scale | **available by G531(unit) + G514(nonunit)** |
| subcritical `K^-eta` gain | **NOT PROVED** |
| G531/Route230 promotion label | **REPAIR: say unit projection or explicitly cite G514 stitch** |
| Goldbach | **OPEN** |

No Git, Python, Python LWS CLI, Lean/lake, or push was invoked, in accordance with the G545 task packet.
