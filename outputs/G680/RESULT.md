# G680 RESULT — exact p-adic overlap cusp-packet normalization; Hadamard covariance still open

Date: 2026-08-31

Status: **PARTIAL POSITIVE / LOCAL INTERFACE CLOSED. THE TWO-SPECTRUM COVARIANCE ESTIMATE REMAINS OPEN. No I30 deletion. Goldbach remains OPEN.**

## 0. Scope and inherited target

Work throughout with the hostile-certified Route305/Route319 I30 core, fixed adversarial even target, and the coefficient-preserving DFI split. The two balanced one-side geometric blocks share the same DFI variables `q,r`, physical variables `d,k`, and retain two independent balanced coefficient arrays. The inherited positive energy ledger is

\[
\boxed{\mathcal E_{\rm raw}=P^{6+o(1)}},
\qquad
\boxed{\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}}
\]

for some fixed `delta>0`. The literal same-`b` diagonal is

\[
\boxed{\mathcal E_{b_1=b_2}=P^{5+o(1)}},
\]

hence is subcritical for every fixed `delta<1/4`. The missing off-diagonal covariance gain is exactly

\[
\boxed{P^{1/2+2\delta}}.
\]

G680 does **not** re-open the positive Route252 moment and does not reuse any spent Möbius/kappa sign.

The new contribution is an exact source-compatible normalization of the overlapping prime-power cells left open by Route319/G665.

---

## 1. One-side local setup

Suppress harmless smooth/dyadic factors and write one DFI-twisted balanced Kloosterman block schematically as

\[
 e_q(\varrho s c)\,S(M,k;sc),
\qquad (\varrho,q)=1.
\]

The old coprime ABL interface could be used literally only after reaching a cell with `(s,q_s)=1`. G680 instead keeps an arbitrary fixed p-adic valuation cell.

For one prime `p`, put

\[
 e=v_p(q),\qquad a=v_p(s),\qquad f=v_p(c),\qquad m=a+f=v_p(sc).
\]

After freezing the valuation `f`, the variable unit part of `c` sees the exact residual DFI conductor

\[
\boxed{p^{(e-m)_+}}.
\tag{1.1}
\]

Equivalently, globally on the fixed valuation cell define

\[
\boxed{v:=\frac{q}{(q,sc)}}.
\tag{1.2}
\]

At every prime dividing `v`, absorb the entire corresponding prime-power from `c` into the fixed cusp denominator. More precisely set

\[
 h:=\prod_{p\mid v}p^{v_p(c)},
\qquad c=h c_0,
\qquad S:=s h.
\tag{1.3}
\]

Then

\[
Sc_0=sc,
\qquad
\boxed{(c_0,v)=1}.
\tag{1.4}
\]

By CRT, on this fixed valuation cell the DFI phase has the form

\[
 e_v(\varrho\eta c_0)
\]

for a fixed `eta in (Z/vZ)^*`; the exact value of `eta` is immaterial and can be absorbed into the primitive DFI residue. Thus residue/character detection acts on the variable `c_0` modulo the **exact** conductor `v`.

---

## 2. Exact source-legal level and local exponents

Define

\[
\boxed{L:=Sv}.
\tag{2.1}
\]

This is a source-legal `Gamma_0(L)` realization with cusp denominator `S`. At a prime `p`, its exponent is

\[
\boxed{
v_p(L)=
\begin{cases}
 e,& a+f<e,\\
 a,& a+f\ge e.
\end{cases}}
\tag{2.2}
\]

Indeed, if `a+f<e`, then `p|v`, so the `p^f` in `c` is absorbed into `S`; hence `v_p(S)=a+f` and `v_p(v)=e-a-f`, whose sum is `e`. If `a+f>=e`, no p-part of the DFI phase survives and no p-part of `c` needs to be absorbed; then `v_p(v)=0` and `v_p(S)=a`.

This repairs the Route319 overlap guardrail sharply:

* overlap does **not** require blindly assigning the coprime formula `s q_s`;
* overlap also does **not** force an extra level above the original DFI p-exponent on a live residual-conductor prime;
* on a prime whose DFI phase has already been killed by the physical modulus, the source-legal level can drop to the original cusp-denominator exponent `a`.

Within the standard `Gamma_0(level)` cusp realization in which the residue/Dirichlet character modulo `v` must appear outside the ordinary Kloosterman variable, `L=Sv` is template-minimal: the lower-left matrix entry must be divisible by `Sv` in order to force the lower-right entry to equal `c_0 mod v`. No claim is made that every conceivable adelic trace-formula realization has globally minimal conductor `L`.

---

## 3. The overlap invariants

Put

\[
\boxed{g:=(S,v)},
\qquad
\boxed{w:=\frac{v}{g}}.
\tag{3.1}
\]

For a live residual p-part (`a+f<e`),

\[
\boxed{v_p(g)=\min(a+f,e-a-f)},
\tag{3.2}
\]

and

\[
\boxed{v_p(w)=\max(e-2a-2f,0)}.
\tag{3.3}
\]

The number `w` is exactly the cusp width of a cusp with denominator `S` at level `L=Sv`:

\[
\boxed{
\frac{L}{(S^2,L)}=\frac{v}{(S,v)}=w.
}
\tag{3.4}
\]

The common prime-power overlap is therefore encoded by two finite pieces of local data:

1. a packet of cusp numerators modulo `g`;
2. a deterministic Fourier-index dilation `k -> w k`.

No positive norm has yet been taken.

---

## 4. Exact cusp-packet identity

This is the main proved lemma of G680.

Let

\[
L=Sv,\qquad g=(S,v),\qquad w=v/g,\qquad (c_0,v)=1.
\]

Let `chi` be any Dirichlet character whose conductor divides `v`. For every reduced numerator class

\[
u\pmod g,\qquad (u,g)=1,
\]

choose an integer representative with `(u,S)=1`, and choose integers `b_u,d_u` satisfying

\[
 u d_u-Sb_u=1.
\]

Use the scaling matrix

\[
\boxed{
\sigma_{u/S}
=
\begin{pmatrix}
 u\sqrt w & b_u/\sqrt w\\
 S\sqrt w & d_u/\sqrt w
\end{pmatrix}.
}
\tag{4.1}
\]

It is a valid scaling matrix for the cusp `u/S` of `Gamma_0(L)`. The cusp is singular for every such `chi`, because the general cusp criterion of Drappeau gives allowed character conductor dividing

\[
\frac{L}{(S,L/S)}
=
\frac{Sv}{(S,v)}
=Sw,
\]

and `v|Sw` since `g|S`.

With the generalized Kloosterman sum normalized using (4.1), one has the exact identity

\[
\boxed{
\overline{\chi}(c_0)S(m,k;Sc_0)
=
\sum_{u\pmod g}^{*}
S^{(L,\chi)}_{\infty,u/S}
\!\left(m,wk;S\sqrt w\,c_0\right).
}
\tag{4.2}
\]

Thus the overlapping p-adic cell is not an undefined ABL-like object: it is an **exact coherent packet of ordinary generalized cusp Kloosterman sums at the single level `L=Sv`**.

### Proof of the term bijection

Take

\[
\gamma=
\begin{pmatrix}A&B\\C&D\end{pmatrix}
\in\Gamma_0(L),
\qquad C=L\tau=Sv\tau.
\]

The bottom-left entry of `gamma sigma_{u/S}` equals `S sqrt(w) c_0` exactly when

\[
Cu+DS=Sc_0,
\]

i.e.

\[
\boxed{D=c_0-u v\tau}.
\tag{4.3}
\]

Hence

\[
\boxed{D\equiv c_0\pmod v},
\tag{4.4}
\]

so the multiplier contributes the constant outside factor `bar chi(c_0)`.

Define

\[
X=A u+B S,
\qquad
Y=C b_u+D d_u.
\]

Since `det(gamma)=1` and `u d_u-Sb_u=1`,

\[
XY\equiv1\pmod{Sc_0}.
\tag{4.5}
\]

Moreover (4.3) gives

\[
Y=c_0d_u-v\tau,
\]
so

\[
\boxed{Y\equiv c_0\bar u\pmod g}.
\tag{4.6}
\]

For generalized Fourier indices `(m,wk)`, the exponential in the generalized Kloosterman sum is exactly

\[
 e_{Sc_0}(mX+kY)
=
 e_{Sc_0}(m\bar Y+kY).
\tag{4.7}
\]

Conversely, every unit `Y mod Sc_0` belongs to a unique class (4.6), hence to a unique reduced cusp numerator class `u mod g`. The congruence

\[
v\tau\equiv c_0d_u-Y\pmod{Sc_0}
\]

is solvable precisely because `(v,Sc_0)=g` and (4.6) holds. The resulting bottom row `(C,D)` is primitive: multiplying it by the integral cusp matrix sends it to `(Sc_0,Y)`, whose gcd is one. Therefore it extends to a matrix in `SL_2(Z)`. This proves a term-by-term partition of the ordinary Kloosterman sum and hence (4.2).

For `g=1`, (4.2) reduces to the familiar single-cusp coprime geometry, up to the harmless choice of equivalent scaling matrix.

---

## 5. Finite exact diagnostic

`outputs/G680/checker.py` independently checks:

* all p-adic formulas (1.1), (2.2), (3.2), (3.3) on `2197` exponent cells;
* the exact matrix construction, `Gamma_0(L)` divisibility, multiplier congruence, determinant, phase identity, and partition of all unit Kloosterman variables for ten overlap examples, including non-squarefree and deep prime-power cases;
* the inherited energy/diagonal inequality for `249` rational `delta<1/4` checkpoints.

Representative deep cases include

\[
(S,v,c_0)=(25,125,3),\quad (9,27,4),\quad (18,24,5).
\]

The final line is

```text
G680 LOCAL CONDUCTOR / CUSP-PACKET CHECK PASS
```

This is a diagnostic, not a substitute for the algebraic proof above.

---

## 6. Refined spectral image after local normalization

Apply the normalization separately to the plus and minus balanced sides. Each side now carries

\[
(S_\pm,v_\pm,g_\pm,w_\pm,L_\pm),
\qquad
L_\pm=S_\pm v_\pm,
\qquad
g_\pm=(S_\pm,v_\pm),
\qquad
w_\pm=v_\pm/g_\pm.
\]

A source-legal spectral implementation therefore has the refined common-`k` Hadamard factor

\[
\boxed{
\rho_{f_+,u_+/S_+}(w_+k)
\overline{\rho_{f_-,u_-/S_-}(w_-k)}.
}
\tag{6.1}
\]

The cusp labels are summed coherently over

\[
u_+\pmod{g_+},\qquad u_-\pmod{g_-}.
\]

The DFI variables `q,r`, physical `d,k`, and both balanced coefficient arrays remain common. Schematically the shortest spectral target becomes

\[
\boxed{
\begin{aligned}
\mathscr B(d,k)
={}&
\sum_{q,r}\sum_{\text{local cells}}
\sum_{u_+\bmod g_+}^{*}
\sum_{u_-\bmod g_-}^{*}
\sum_{f_+\in\mathcal B(L_+,\chi_+)}
\sum_{f_-\in\mathcal B(L_-,\chi_-)}
\Omega_{q,r,d,\mathrm{cell}}(f_+,u_+;f_-,u_-)\\
&\times
\rho_{f_+,u_+/S_+}(w_+k)
\overline{\rho_{f_-,u_-/S_-}(w_-k)}.
\end{aligned}
}
\tag{6.2}
\]

Holomorphic and Eisenstein spectra must be included with the Maaß spectrum. The coefficient `Omega` is not arbitrary: it is the transform of the original two balanced arrays and all inherited hostile-certified gcd/localizer data.

The sufficient theorem remains

\[
\boxed{
\sum_{d,k}|\mathscr B_{\rm off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{6.3}
\]

The local repair therefore sharpens the theorem statement; it does **not** reduce the required covariance exponent.

---

## 7. Why the local packet gives no automatic power saving

Identity (4.2) is a partition **before positive norms**. It is lossless if the packet is kept coherent. Consequently it cannot by itself turn the raw physical energy `P^6` into something smaller.

Conversely, applying triangle inequality or Cauchy separately over the cusp labels can insert artificial factors as large as `phi(g_+)phi(g_-)`. Such a loss is not part of the physical problem and cannot be charged as though it were unavoidable.

Therefore the correct rule for all successor work is:

\[
\boxed{
\text{keep the character/residue and cusp packets coherent until the common-}k
\text{ covariance has been exploited.}
}
\tag{7.1}
\]

The same-b diagonal remains exactly the inherited `P^{5+o(1)}` scale under this lossless reparametrization.

---

## 8. Product-spectrum / Rankin--Selberg audit

### 8.1 General-cusp Kuznetsov and Drappeau large sieve

Drappeau's general-cusp formalism is sufficient to make every individual overlap packet in (4.2) source-legal. His general-cusp spectral large sieve controls one cusp / one automorphic spectrum at a time. It does not estimate the two-moving-spectrum product (6.1) while preserving common `q,r,d,k`.

Applying it independently on the plus and minus sides is exactly the separation forbidden by the G680 task: it discards the common-`k` covariance and returns the hostile-certified coefficient-blind `P^{6+o(1)}` architecture.

### 8.2 Hu--Petrow--Young generalized PGL2 PBK

Hu--Petrow--Young (Forum Math. Sigma 14 (2026), e27) gives a very flexible generalized **one-PGL2** PBK formula with specified nonarchimedean local components and an optimal large sieve for the one automorphic family produced by that framework. This is strong evidence that the packet `(g,w,u)` can be encoded by local test data.

But the published theorem does not supply a product of two independently moving PGL2 spectra with a common physical coefficient index and common DFI parameters. Thus it can help implement one side of (6.2), but does not prove (6.3).

### 8.3 Rankin--Selberg large sieves

For a **fixed pair** of forms, the common-`k` factor in (6.1) is Rankin--Selberg-flavored; away from ramified local data it resembles a finite Rankin--Selberg coefficient correlation. This observation alone is not enough:

* both automorphic partners move;
* both levels/cusps and the dilations `w_+,w_-` move with the shared DFI/local cell;
* the coefficient is at moving ramified cusps, not merely the standard unramified Hecke coefficient;
* the common `q,r,d` weight must remain attached to the pair family.

The current Pascadi--Thorner `GL_n` large-sieve framework explicitly treats a moving family `pi` and a **fixed** partner `pi_0` in `L(s,pi x pi_0)`. Freezing one G680 spectrum to fit that interface and then restoring the other by a positive norm is again separate-family Cauchy; it does not create the required `P^{1/2+2delta}` pair covariance.

This is a theorem-shape no-go, not a claim that a genuinely two-moving-family Rankin--Selberg large sieve is impossible.

### 8.4 Generic pair-family large sieve is not yet the theorem

One might formally regard `(f_+,f_-)` as a product/GL4-like pair family. G680 cannot promote this observation to a proof: the physical coefficients (6.1) include moving cusp vectors and unequal deterministic index dilations, while the pair family is arithmetically correlated by the same DFI `q`. No audited current generic large-sieve theorem has exactly these coefficients and this pair-family support.

Accordingly, no positive power gain is claimed from generic family cardinality or conductor heuristics.

---

## 9. Exact successor theorem

A theorem genuinely closing the G680/I30 spectral wall must, for some fixed `delta>0`, bound (6.2) by (6.3) **before** any separation of the two spectra, with all of the following retained:

1. both independent balanced coefficient arrays;
2. common DFI `q,r` and physical `d,k`;
3. exact residual conductors `v_+,v_-`;
4. exact levels `L_+=S_+v_+`, `L_-=S_-v_-` in the cusp-packet realization;
5. coherent cusp packets `u_+ mod g_+`, `u_- mod g_-`;
6. common base index `k` with local dilations `w_+k,w_-k`;
7. all hostile-certified gcd/localizer restrictions;
8. Maaß, holomorphic, and continuous spectra;
9. fixed adversarial target, with no target averaging and no resurrection of spent arithmetic signs.

The gain still required relative to separate coefficient-blind energies is

\[
\boxed{P^{-1/2-2\delta}}.
\]

No theorem located in the audited current sources supplies this interface.

---

## 10. Classification

| Item | G680 status |
|---|---|
| fixed-cell residual DFI conductor `v=q/(q,sc)` | **PROVED exact local lemma** |
| minimal normalization `c=h c0`, `S=sh`, `(c0,v)=1` | **PROVED exact** |
| source-legal realization level `L=Sv` | **PROVED exact within the generalized-cusp template** |
| local level exponent (2.2) | **PROVED exact** |
| overlap invariants `g=(S,v)`, `w=v/g` | **PROVED exact** |
| exact cusp-packet Kloosterman identity (4.2) | **PROVED algebraically; finite diagnostic PASS** |
| blanket Route319 coprime formula on overlap cells | **REPLACED by exact packet normalization** |
| local normalization alone gives a power saving | **NO** |
| same-b diagonal changes from `P^5` | **NO; exact reparametrization leaves it subcritical** |
| Drappeau one-spectrum large sieve proves pair covariance | **NO / separation mismatch** |
| HPY generalized PBK proves pair covariance | **NO LOCATED THEOREM / one-PGL2 shape** |
| fixed-partner Rankin--Selberg large sieve proves pair covariance | **NO / fixing one side destroys required two-moving-family covariance** |
| two-moving-spectrum bound (6.3) | **OPEN / shortest missing analytic theorem** |
| I30 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 11. Sources used

Local project/primary sources independently inspected:

* `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
* `tasks/G680.md`, SHA-256 `A252655AD01F45F2DB57F34F77FFA49FF5E1AD67132050C5718A078C79970F08`.
* Route305, SHA-256 `4693EA31B7AFC84BC9D223139B4E6FB984A00C969221BD011067C44A30454B42`.
* Route319, SHA-256 `1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F`.
* G649 RESULT, SHA-256 `01AC68604D66A586A18C5D0D99F553868E6923794412924848A25B0625B22493`.
* G665 RESULT, SHA-256 `59E8E40138B90C1B9A774B758C19A41DAFEDBE6D0CA2FDA1B02A86BC6B37FB34`.
* Assing--Blomer--Li primary TeX `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.
* Drappeau primary TeX cache `outputs/G56/drappeau_src/divtm-siegel.tex`, SHA-256 `871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763`.
* Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum Math. Sigma 14 (2026), e27.
* Alexandru Pascadi, Jesse Thorner, *GL_n large sieves and density estimates via positive semi-definiteness*, arXiv:2508.14888 (current version audited for the fixed-partner Rankin--Selberg interface).

No withdrawn/corrected theorem is used positively. No Lean/lake. No push.

## Bottom line

G680 **closes the precise local p-adic conductor/cusp gap left open by Route319/G665**. Overlap cells admit an exact, lossless generalized-cusp realization at level `L=Sv`, but generally as a coherent packet of cusp numerators with Fourier-index dilation `k -> wk`, not as the single coprime ABL cusp.

This is a genuine structural advance: the product-spectrum theorem can now be stated without an undefined local interface. It is **not** an analytic I30 deletion. The remaining obstacle is still the same fixed-power two-moving-spectrum Hadamard covariance: obtain slightly more than a square-root power, `P^(1/2+2delta)`, before separating the two spectra.

**I30 remains OPEN. Goldbach remains OPEN.**
