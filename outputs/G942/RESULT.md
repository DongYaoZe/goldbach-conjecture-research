# G942 RESULT — high-actual-conductor matched-long branch

Date: 2026-09-01 (+08:00)
Durable logical session: `s_b8d675ec111649d405e8ff69`

## Verdict

**PARTIAL POSITIVE.** G942 proves a new deletion region outside the G784/G835/G879 actual-conductor `v`-contour corridor.

Let

\[
L=\log N,\qquad \ell=\log L,
\]

and let `chi_*` be the synchronized primitive real exceptional character of conductor `q_*`, with simple zero `beta_*`, when the exceptional slot is nonempty.

The main new point is chronological: the G880 derivative-to-physical-`k` inversion does **not** need to wait until after the third `v` pole. The frozen G732 matched double residue already contains

\[
L'(\beta_*-2i\tau,\chi_*).
\]

Expanding this derivative and restoring the exact ratio Fourier profile **before** any third `v` contour gives the same live physical `chi_*(k)` sign while the coefficient `mu(v)chi_*(v)` is still present. Weighted character orthogonality can then be spent in `k`, after which the remaining physical variables are restored positively.

For every fixed `A>0` there is a fixed exponent `B_A` such that every legal matched-long H4 cell with

\[
\boxed{
K\ge K_A(q_*):=\sqrt{q_*}(1+\log q_*)L^{B_A}
}
\tag{942.1}
\]

has matched exceptional double-residue contribution

\[
\boxed{O_A(XY L^{-A}).}
\tag{942.2}
\]

No condition

\[
\log V\ge C_A\bigl(\ell^2+\log q_*\bigr)
\]

is used. Hence (942.2) applies in particular to high-actual-conductor matched-long rows for which the G784/G879 third contour is unavailable.

The surviving high-conductor wall is compressed to

\[
\boxed{
\text{matched-long, outside the G784/G879 corridor, and }
K<K_A(q_*).
}
\tag{942.3}
\]

G942 also proves an exact target-divisibility valuation filter, but shows that its positive sparsity cannot supply a uniform negative logarithm on the surviving rows.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen dependency gate

Positive frozen/hash-valid inputs used here are G586, G609, G630, G693, G716, G732, G784, G835, G879 and G880. No new external analytic theorem is imported positively. The weighted Pólya--Vinogradov estimate used below is the self-contained finite-Fourier lemma already proved and frozen in G880. The reciprocal-derivative and exceptional-zero facts enter only through frozen source-audited project statements.

G941 is now frozen/hash-valid but concerns the separate middle/upper matched-short branch and is not used positively here.

No target averaging is introduced. No Lean/lake command is used. No push is performed.

---

## 2. Exact matched double residue before the third contour

On a matched target-sharing row write

\[
u=hv,\qquad g_h=h t_h,\qquad t_h=(B,C/h),
\qquad a_h=B/t_h,\qquad c_h=C/(h t_h).
\tag{942.4}
\]

The hostile-certified sign identity is

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{942.5}
\]

No independent `mu(h)` remains.

Frozen G732 gives, before a third `v` contour,

\[
\begin{aligned}
\mathfrak D_{h,v,\lambda}^*(\tau)
={}&-\frac{q_*}{\varphi(q_*)}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\mu(v)\chi_*(v)\\
&\times
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^2}
\Gamma_{h,*}(\beta_*)\\
&\times
\int_{I_{h,v}}x^{\beta_*-1}
M_h(v,x)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)\,dx,
\end{aligned}
\tag{942.6}
\]

where

\[
M_h(v,x):=c_h-a_hvx>0,
\qquad
\boxed{g_hM_h(v,x)=C-Bhvx.}
\tag{942.7}
\]

All literal factor/product/ratio localizers, endpoints, one-count data and material `tau` dependence remain inside `mathscr W`.

---

## 3. Exact target-divisibility filter

Put

\[
q_*^{\rm odd}:=q_* /(q_*,2).
\]

Frozen G716 proves

\[
\boxed{
q_*^{\rm odd}\mid c_h
\iff
r_h^*:=q_* /(q_*,c_h)\in\{1,2\}.
}
\tag{942.8}
\]

Since `g_h=(Bh,C)=h t_h` and `c_h=C/g_h`, every matched row satisfies

\[
q_*^{\rm odd}g_h\mid C.
\]

Therefore

\[
\boxed{
q_*^{\rm odd}\mid C/(B,C),
\qquad
h q_*^{\rm odd}\mid C.
}
\tag{942.9}
\]

For an odd prime `p|q_*`, write

\[
c_p=v_p(C),\qquad b_p=v_p(B),\qquad
\varepsilon_p=1_{p\mid h}.
\]

Because

\[
v_p(g_h)=\min(b_p+\varepsilon_p,c_p),
\]
matching at `p` is exactly

\[
\boxed{b_p+\varepsilon_p<c_p.}
\tag{942.10}
\]

Thus:

- if `c_p<=b_p`, the whole matched branch is exactly zero;
- if `c_p=b_p+1`, every row with `p|h` is exactly zero;
- if `c_p>=b_p+2`, that prime gives no additional `h`-bit restriction.

So G942 obtains genuine exact zero cells at high conductor without any contour.

This sparsity does not give a uniform logarithm. If the odd exceptional conductor is one large tight prime `p`, the reciprocal `h`-mass is improved only by

\[
\frac1{1+1/p}=1-O(1/p),
\]

which can be arbitrarily close to one. A prime exceptional conductor is not excluded by the synchronized theory.

Nor does `h q_*^{odd}|C` force `V=X/h` to become long. On the maintained heavy H4 geometry,

\[
C\asymp BXY,
\qquad BX\le Q_{\partial,A},
\qquad \log Q_{\partial,A}=O_A(\ell^4),
\qquad Y=N^{\eta+o(1)}
\tag{942.11}
\]

for fixed `eta>0`, while

\[
\log q_*\le L^{1/2}+O_A(\ell^4)=o(L).
\tag{942.12}
\]

Hence

\[
C/(q_*X)=N^{\eta+o(1)}\to\infty.
\tag{942.13}
\]

Thus `h<=C/q_*` is asymptotically weaker than the already physical `h<=u\asymp X`. Target divisibility does not push high-conductor rows into the G784 corridor.

---

## 4. Pre-third derivative-to-`k` inversion

For a nonprincipal character and `Re(s)>0`, summation by parts gives

\[
L'(s,\chi)=-\sum_{k\ge1}\chi(k)(\log k)k^{-s}.
\tag{942.14}
\]

Hence

\[
L'(\beta_*-2i\tau,\chi_*)
=-\sum_{k\ge1}\chi_*(k)(\log k)k^{-\beta_*+2i\tau}.
\tag{942.15}
\]

As in G880, truncate first, interchange the finite sum, and remove the truncation by summation by parts. G609 supplies the required fixed-power Fourier decay. Define

\[
F_{\lambda,h,v,x}(z)
:=\int_{\mathbb R}
\mathscr W_{\lambda,\tau}(hv,x;g_h)e^{i\tau z}
\frac{d\tau}{2\pi}.
\tag{942.16}
\]

The already-certified central/far `tau` bands may be restored at arbitrary-log cost. The phases satisfy

\[
\boxed{
k^{2i\tau}(h t_h)^{-i\tau}M_h^{-i\tau}
=
\exp\!\left(i\tau\log\frac{k^2}{g_hM_h}\right).}
\tag{942.17}
\]

The two minus signs cancel, so the pre-third matched object becomes

\[
\boxed{
\begin{aligned}
\mathfrak D_{\lambda}^{*,\mathrm{pre3}}
={}&
\frac{q_*}{\varphi(q_*)L'(\beta_*,\chi_*)^2}
\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)\\
&\times\sum_{v\in\mathcal V_h^{\rm long}}
\mu(v)\chi_*(v)
\int x^{\beta_*-1}M_h^{\beta_*-1}\\
&\qquad\times\sum_{k\ge1}
\chi_*(k)(\log k)k^{-\beta_*}
F_{\lambda,h,v,x}\!\left(\log\frac{k^2}{g_hM_h}\right)
\,dx.
\end{aligned}}
\tag{942.18}
\]

There is no `G_C(beta_*)/L'(beta_*,chi_*)` factor because the third `v` pole has not been taken. The denominator has power two, not three.

Also

\[
\boxed{
\log\frac{k^2}{g_hM_h}
=\log\frac{k}{E_{\rm phys}},
\qquad E_{\rm phys}:=(C-Bhvx)/k.}
\tag{942.19}
\]

Thus the recovered oscillation is the literal physical factor ratio, not a manufactured variable.

---

## 5. One-cell `k` cancellation

Frozen G880 proves internally that for every `C^1` interval weight `A`,

\[
\left|\sum_n\chi_*(n)A(n)\right|
\le
2\sqrt{q_*}(1+\log q_*)
\left(\|A\|_\infty+\int|A'(t)|dt\right).
\tag{942.20}
\]

Fix `(h,v,x,lambda)` and a dyadic cell `k\asymp K`. With

\[
A(k)=(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{g_hM_h}\right),
\]

G609's mixed seminorm theorem gives

\[
\|A\|_\infty+\int|A'|
\ll
K^{-\beta_*}(1+\log K)L^{C_F}.
\]

Therefore

\[
\boxed{
\left|\sum_{k\asymp K}\chi_*(k)(\log k)k^{-\beta_*}F(\cdots)\right|
\ll
\sqrt{q_*}(1+\log q_*)K^{-\beta_*}(1+\log K)L^{C_F}.}
\tag{942.21}
\]

There is no hidden super-polylogarithmic `K^{1-beta_*}` loss. Frozen G586 gives the primitive factor scale `E_{phys}=g_hE'` and `kE'=M_h`. Hence on the legal factor cell

\[
M_h^{\beta_*-1}K^{1-\beta_*}
=\left(K/M_h\right)^{1-\beta_*}
\asymp (E')^{-(1-\beta_*)}\ll1.
\tag{942.22}
\]

Multiplying (942.21) by `M_h^{beta_*-1}` therefore yields the genuine physical factor

\[
\boxed{
\frac{\sqrt{q_*}(1+\log q_*)}{K}L^{O(1)}.}
\tag{942.23}
\]

After this positive estimate the `chi_*(k)` sign is spent. No later cancellation is claimed from it.

---

## 6. Corridor-independent scalar and restoration ledger

Frozen G732 gives

\[
1/L'(\beta_*,\chi_*)\ll1.
\tag{942.24}
\]

Also, as already used in G879,

\[
q_*/\phi(q_*)\le(1+\log q_*)^2=L^{O(1)}.
\tag{942.25}
\]

The local factor `Gamma_{h,*}` is also fixed-polylog on the complete H4 support. G630 writes it as a finite product over `p|g_h`, with odd local factors bounded by products of `(1-p^{-beta_*})^{-1}` and `1+O(1/p)`. Since `beta_*>3/4`, `g_h<=Bh<=Bu<=Q_{partial,A}` and `log Q_{partial,A}=O_A(ell^4)`, ordering the distinct prime divisors `p_j>=j+1` gives

\[
\sum_{p\mid g_h}p^{-3/4}
\ll\sum_{j\le O_A(\ell^4)}j^{-3/4}=O_A(\ell).
\]

Thus

\[
\boxed{|\Gamma_{h,*}(\beta_*)|\le e^{O_A(\ell)}=L^{O_A(1)}.}
\tag{942.26}
\]

G609/G835/G879 provide the remaining corridor-independent geometric restoration: material `tau` length is fixed-polylog; smooth/tensor/localizer norms have fixed logarithmic budget; the target-sharing split is unique; on `u\asymp X`, `v\asymp X/h`; and

\[
\sum_h\#\{v\asymp X/h\}
\ll X\sum_{h\mid\operatorname{rad}C}\frac1h
\ll XL.
\tag{942.27}
\]

The `x` integral carries the natural H4 physical mass already normalized in the `XY` envelope. There is no independent gcd multiplicity.

Consequently there is a fixed exponent `C_pre` such that one dyadic `K` cell satisfies

\[
\boxed{
\mathcal D_K^{*,\mathrm{pre3}}
\ll XY L^{C_{\rm pre}}
\min\left\{1,\frac{\sqrt{q_*}(1+\log q_*)}{K}\right\}.}
\tag{942.28}
\]

Choosing `B_A=A+C_pre+3` and summing the `O(L)` dyadic factor scales proves (942.2).

**This proof never invokes the third `v` contour.**

---

## 7. The new high-conductor region is genuinely nonempty in scale

The synchronized ceiling gives

\[
\log q_*\le L^{1/2}+O_A(\ell^4),
\]

so

\[
\log K_A(q_*)\le\tfrac12L^{1/2}+O_A(\ell)=o(L),
\qquad K_A(q_*)=N^{o(1)}.
\tag{942.29}
\]

Hence every populated macroscopic factor cell `K=N^{kappa+o(1)}` with fixed `kappa>0` satisfies (942.1) for all synchronized conductors when `N` is large.

The overlap with the old corridor failure is nonempty. For example, the asymptotic scale choices

\[
\log q_*=\ell^5,\qquad \log V=\ell^3,\qquad K=N^\kappa
\tag{942.30}
\]

are compatible with `log q_*<<L^{1/2}` and `log V=O(ell^4)`, while the G784/G879 condition `log V>=C_A(log q_*+ell^2)` fails and the new `K` threshold holds strongly.

This is a genuine new deleted scale region. As usual, scale nonemptiness does not assert that every fixed target populates such a cell.

---

## 8. Sharp remaining obstruction

For high actual conductor with

\[
K<K_A(q_*),
\]

the one-dimensional `k` argument cannot give a uniform negative logarithm: a short interval can contain only one character value.

The old third-contour obstruction also remains. In the high-conductor regime the usable Deuring--Heilbronn displacement is of order

\[
\Delta_*\asymp \ell/\log q_*,
\]

so even with free scalar control the best one-variable `v` decay is

\[
\exp\!\left(-c\frac{\ell\log V}{\log q_*}\right).
\]

Since `log V=O_A(ell^4)`, if `log q_*/ell^4 -> infinity` this is only `L^{-o(1)}`, not a fixed logarithmic saving. Section 3 shows target divisibility does not force `V` larger.

There is also no honest exceptional-conductor average at fixed `N`: synchronization leaves one primitive exceptional label `chi_*`. The `h` states and imprimitive masks do not generate an independent conductor ensemble.

Therefore the sharp successor target is the short-`k`, pre-third functional obtained by restricting (942.18) to

\[
K<K_A(q_*),
\]

while retaining the live

\[
\mu(v)\chi_*(v)\,\chi_*(k)
\]

and the complete `h,t_h`, affine, ratio, endpoint and one-count coefficient. A sufficient next theorem is an aggregate bound

\[
\boxed{
\mathcal S_{\rm high,short-k}^*\ll_A XYL^{-A}}
\tag{942.31}
\]

on the corridor-failing conductor range.

It must exploit a genuinely joint correlation before positivity — for example a two-variable `(v,k)` completion/dispersion theorem or a target-sharing signed theorem. A stronger scalar estimate for `L'(beta_*-2itau,chi_*)` is strategically inferior because it discards precisely the `chi_*(k)` sign used in G942.

---

## 9. Claim ledger

| Claim | G942 status |
|---|---|
| `q_*^odd|c_h` matched criterion | frozen G716 input |
| `q_*^odd|C/(B,C)` and `h q_*^odd|C` | **PROVED exact** |
| primewise criterion `v_p(B)+1_{p|h}<v_p(C)` | **PROVED exact** |
| tight-conductor `p|h` cells | **EXACT ZERO** |
| target sparsity gives uniform `L^-delta` | **NO** |
| target divisibility forces `V` into G784 corridor | **NO / scale no-go** |
| derivative-to-`k` inversion needs third `v` pole first | **NO / REPAIRED** |
| pre-third identity (942.18) | **PROVED** |
| weighted character bound | frozen G880 internally proved lemma |
| beta-weight hides super-polylog loss | **NO / canceled by primitive factor scale** |
| `Gamma` fixed-polylog | **PROVED elementary bound** |
| pre-third long-`k` deletion (942.2) | **PROVED COMPONENT/AGGREGATE THEOREM** |
| G784/G879 corridor required for long-`k` deletion | **NO** |
| new high-conductor deleted scale region | **NONEMPTY** |
| every target populates it | **NOT CLAIMED** |
| corridor-failing short-`k` survivor | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
5ec004656e5bb313aaf6ed728c3ab41aca2cc113a0042cf30a9d1ffbee15a248  tasks/G942.md
ef0ca489b67e89cd057f4a2b559acfae4fe5aae5627fa53bc0c2a42c84df58b6  outputs/G586/RESULT.md
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  outputs/G609/RESULT.md
375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b  outputs/G630/RESULT.md
7712f08df2e6529fd14aa52474a61fc610868db8fab99393171117d0c36a1b68  outputs/G693/RESULT.md
c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371  outputs/G716/RESULT.md
21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258  outputs/G732/RESULT.md
47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e  outputs/G784/RESULT.md
61af066b479849ed8c22f69e3b55557900a7d6b2c9916193629f3dbd78f3aa8a  outputs/G835/RESULT.md
b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc  outputs/G879/RESULT.md
4457b530d2100cf819a05977a25ee4788c8ec63bafa3cd876517f150b30513cf  outputs/G880/RESULT.md
```

All listed positive dependency `RESULT.md` files were checked read-only with matching sidecar hashes during this run.

No new external source is promoted by G942. No target averaging, Lean/lake, push, reset, rebase or clean operation was used.

## Parent-facing bottom line

The high-conductor matched-long wall was partly an **order-of-operations wall**. Use the physical sign hidden in `L'(beta_*-2itau,chi_*)` before asking the short `v` variable to cross a third contour. This moves the G880 threshold

\[
K\ge\sqrt{q_*}(1+\log q_*)L^{B_A}
\]

outside the G835 corridor and deletes those matched-long cells directly.

What remains is much sharper:

\[
\boxed{
\text{high actual conductor + corridor failure + short }k.}
\]

That packet still contains the live `mu(v)chi_*(v)` direction and requires a genuinely joint theorem before positivity.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
