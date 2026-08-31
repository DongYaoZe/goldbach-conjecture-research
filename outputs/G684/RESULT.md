# G684 RESULT — hostile primary-source audit of the I30 p-adic overlap cusp/conductor normalization

Date: 2026-08-31

Verdict: **REPAIR, NOT FAIL.** The central G680/Route339 local algebra survives hostile primary-source checking: the fixed-cell residual additive conductor, the `c=h c0` absorption, the uniform `Gamma_0(Sv)` realization, the cusp width/dilation, singular-cusp condition, and the generalized Kloosterman term partition are all literally legal. However, Route339 is not yet a fully normalized source-facing spectral interface. Two pieces must be made explicit before it is promoted:

1. the residual additive phase is a **coherent Gauss/Dirichlet-character packet**, not one fixed multiplier;
2. the source-normalized Kuznetsov kernel carries an exact **`sqrt(w)` geometric normalization factor** when `c -> sqrt(w)c` and `k -> wk`.

There is also a useful strengthening: `L=Sv` is a safe common-level envelope, but after the character packet is opened, an individual character of primitive conductor `d_chi | v` can be realized at the smaller source-legal level `L_chi=S d_chi`.

No analytic two-spectrum saving is proved here. I30 remains OPEN. Goldbach remains OPEN.

---

## 1. Primary-source facts actually used

The primary generalized-cusp source audited directly is Drappeau's TeX

`outputs/G56/drappeau_src/divtm-siegel.tex`.

The relevant literal source facts are:

- for `Gamma_0(Q)`, cusp representatives may be written `u/W` with `W|Q`, `(u,W)=1`, and `u` determined modulo `(W,Q/W)`;
- Drappeau's displayed scaling matrix for `u/W` is built from `[Q,W^2]`;
- the cusp is singular for a Dirichlet multiplier exactly when the conductor of the character divides `Q/(W,Q/W)`;
- generalized Kloosterman sums are defined from the double coset `sigma_a^{-1} Gamma_0(Q) sigma_b` and depend on the chosen scaling matrices only by the stated harmless translation phases;
- the Kuznetsov geometric side is normalized by `S_{ab}(m,n;c)/c`, with Bessel argument `4 pi sqrt(mn)/c`;
- the spectral side contains the source normalization `sqrt(mn) rho_{f,a}(m) rho_{f,b}(n)` and includes holomorphic, Maaß, and Eisenstein spectra;
- Drappeau's general-cusp large sieve retains the cusp factor `mu(a)=(W,Q/W)/Q` and the multiplier-modulus/conductor normalization. These factors are not optional if that theorem is invoked.

The Assing--Blomer--Li primary TeX

`literature/assing_blomer_li_2005.13915.tex`

was also checked directly. Its source-level single-cusp implementation uses the coprime condition `(s,rq)=1` and spectra at level `qrs`; it does not itself license blindly substituting the overlapping-prime-power cell into the coprime formula.

Thus the legal framework for the overlap cell is genuinely the general-cusp formalism, not a literal reuse of the ABL coprime special case.

**Classification:** primary-source facts above are `literature`; the deductions below are proved from them and elementary matrix/CRT algebra.

---

## 2. Fixed p-adic cell: residual additive conductor — PASS

Work with one DFI-twisted one-side block

\[
 e_q(\varrho s c) S(m,k;sc), \qquad (\varrho,q)=1.
\]

At a prime `p`, freeze

\[
 e=v_p(q),\qquad a=v_p(s),\qquad f=v_p(c),\qquad M_p=a+f.
\]

The local additive phase is

\[
 e_{p^e}(\hbox{unit}\cdot p^{a+f} c_{\rm unit}).
\]

Therefore the exact residual conductor in the variable unit part is

\[
 \boxed{p^{r_p}},\qquad r_p=(e-a-f)_+.
\]

No smaller modulus works on a live cell because the remaining coefficient is a p-adic unit. If `a+f>=e`, the local additive phase is already trivial.

Globally on the fixed valuation cell,

\[
 \boxed{v=\frac{q}{(q,sc)}}
   =\prod_p p^{(v_p(q)-v_p(s)-v_p(c))_+}.
\]

This is exactly G680's residual conductor.

**Verdict:** PASS / `proved_lemma`.

---

## 3. The absorption `c=h c0`, `S=sh` — PASS

Define

\[
 h:=\prod_{p\mid v}p^{v_p(c)},\qquad c=h c_0,\qquad S=s h.
\]

At every live residual prime `p|v`, the entire frozen p-part `p^f` of `c` has been absorbed into `S`; hence

\[
 v_p(S)=a+f,\qquad v_p(c_0)=0.
\]

At dead primes (`a+f>=e`) no absorption is required for the residual phase and `p` is absent from `v`. Consequently

\[
 \boxed{Sc_0=sc},\qquad \boxed{(c_0,v)=1}.
\]

By CRT, after dividing out the fixed p-adic content on the cell, the additive phase can be written

\[
 \boxed{e_v(\alpha c_0)},\qquad (\alpha,v)=1,
\]

where `alpha` is fixed on the cell. Dead-prime factors retained inside `c_0` are units modulo `v` and are absorbed into this fixed `alpha`; they do not reintroduce a residual conductor.

**Verdict:** PASS / `proved_lemma`.

---

## 4. Uniform source-facing level `L=Sv` — literally legal

Set

\[
 \boxed{L=S v}.
\]

At a prime `p`,

\[
 v_p(L)=
 \begin{cases}
 e,&a+f<e,\\
 a,&a+f\ge e.
 \end{cases}
\]

Indeed, on a live cell `v_p(S)=a+f` and `v_p(v)=e-a-f`; on a dead cell `v_p(v)=0` and the minimal absorption leaves `v_p(S)=a`.

The denominator `S` divides `L`, so `u/S` is a legal `Gamma_0(L)` cusp denominator. Put

\[
 g=(S,v),\qquad \boxed{w=\frac{v}{g}}.
\]

Then

\[
 [L,S^2]=S^2 w,
\]

and the source cusp width is

\[
 \boxed{\frac{L}{(S^2,L)}=\frac{v}{(S,v)}=w}.
\]

At a live p-adic cell,

\[
 v_p(g)=\min(a+f,e-a-f),
\]

\[
 v_p(w)=\max(e-2a-2f,0).
\]

These are exactly G680's formulas.

### 4.1 G680's scaling matrix is source-legal

Choose a reduced cusp class `u mod g`, choose a representative with `(u,S)=1`, and choose `b_u,d_u` with

\[
 u d_u-S b_u=1.
\]

G680 uses

\[
 \sigma_{u/S}=
 \begin{pmatrix}
 u\sqrt w & b_u/\sqrt w\\
 S\sqrt w & d_u/\sqrt w
 \end{pmatrix}.
\]

Drappeau's displayed standard matrix at level `L` is, after using `[L,S^2]=S^2w`,

\[
 \sigma^{(0)}_{u/S}=
 \begin{pmatrix}
 u\sqrt w & 0\\
 S\sqrt w & 1/(u\sqrt w)
 \end{pmatrix}.
\]

The two are related exactly by a right unipotent translation:

\[
 \sigma_{u/S}=\sigma^{(0)}_{u/S}
 \begin{pmatrix}1&b_u/(uw)\\0&1\end{pmatrix},
\]

because `S b_u+1=u d_u`. Such a translated matrix is again a valid scaling matrix; this is precisely within the source's scaling-matrix freedom.

So the overlap construction is not using an invented cusp normalization.

### 4.2 Singular-cusp condition

Take a Dirichlet character modulo `v` (possibly imprimitive). It defines a multiplier on `Gamma_0(L)` since `v|L`. Drappeau's criterion says that the cusp `u/S` is singular when the character conductor divides

\[
 \frac{L}{(S,L/S)}
 =\frac{Sv}{(S,v)}
 =S w.
\]

Since `cond(chi)|v` and

\[
 v\mid S w=v\frac{S}{g},
\]

the cusp is singular for every character arising from the residual modulus `v`.

**Uniform-level verdict:** PASS. `Gamma_0(Sv)` is literally source-legal even when `S` and `v` share prime powers.

---

## 5. Generalized Kloosterman packet — PASS, with an explicit uniqueness check

For a fixed Dirichlet character `chi mod v`, G680's identity is

\[
 \boxed{
 \overline\chi(c_0)S(m,k;Sc_0)
 =
 \sum_{u\bmod g}^{*}
 S^{(L,\chi)}_{\infty,u/S}
 \left(m,wk;S\sqrt w\,c_0\right).
 }
\]

This identity survives the hostile source audit.

Let

\[
 \gamma=\begin{pmatrix}A&B\\C&D\end{pmatrix}\in\Gamma_0(L),
 \qquad C=L\tau=S v\tau.
\]

The bottom-left entry of `gamma sigma_{u/S}` equals `S sqrt(w)c_0` iff

\[
 C u+D S=S c_0,
\]

hence

\[
 D=c_0-u v\tau,\qquad D\equiv c_0\pmod v.
\]

Thus the multiplier is the constant outside factor `bar chi(c_0)`.

Put

\[
 X=A u+B S,
 \qquad
 Y=C b_u+D d_u.
\]

Then

\[
 X Y\equiv1\pmod{Sc_0},
\]

and

\[
 Y=c_0d_u-v\tau.
\]

For generalized Fourier indices `(m,wk)`, the phase is exactly

\[
 e_{Sc_0}(mX+kY),
\]

which is the ordinary Kloosterman phase after `X=Y^{-1} mod Sc_0`.

### 5.1 No hidden `w`-fold term multiplicity

A point that was only implicit in G680 deserves an explicit hostile check. The actual generalized lower-right coordinate is `Y/sqrt(w)`, and because the generalized modulus is

\[
 C_{\rm geom}=S\sqrt w\,c_0,
\]

the actual period of the integral variable `Y` is

\[
 S w c_0,
\]
not merely `Sc_0`.

However, `Y` also satisfies

\[
 Y\equiv c_0d_u\pmod v.
\]

Let `y` be an ordinary Kloosterman unit modulo `M=Sc_0`. The compatibility condition is

\[
 y\equiv c_0\bar u\pmod g,
\qquad g=(S,v).
\]

Then the pair of congruences

\[
 Y\equiv y\pmod{Sc_0},
\qquad
 Y\equiv c_0d_u\pmod v
\]

has **one and only one** solution modulo

\[
 \operatorname{lcm}(Sc_0,v)=S w c_0.
\]

Therefore each ordinary Kloosterman term lifts to exactly one generalized double-coset term in exactly one cusp numerator class. There is no missing factor `w` in the Kloosterman **term count**.

This was independently checked by `outputs/G684/checker.py` on deep overlap examples.

**Packet verdict:** PASS / `proved_lemma`.

---

## 6. REPAIR 1: the residual additive phase is a full Gauss/character packet

The exact Kloosterman identity in §5 is for one fixed multiplier `chi`. But the physical residual DFI phase is the additive character

\[
 e_v(\alpha c_0),\qquad (\alpha c_0,v)=1.
\]

On the unit group modulo `v`, multiplicative Fourier inversion gives the exact identity

\[
 \boxed{
 e_v(\alpha c_0)
 =\frac1{\varphi(v)}
 \sum_{\chi\ (\mathrm{mod}\ v)}
 \overline\chi(\alpha)\,\tau_v(\chi)\,
 \overline\chi(c_0),
 }
\]

where

\[
 \tau_v(\chi):=
 \sum_{x\in(\mathbf Z/v\mathbf Z)^\times}
 \chi(x)e_v(x).
\]

Thus the source-facing local object is not one spectrum `B(L,chi)` with an unspecified `chi`: it is a **coherent sum over the character family modulo `v`**, with the exact normalized Gauss coefficients

\[
 A_v(\chi;\alpha)
 =\frac{\overline\chi(\alpha)\tau_v(\chi)}{\varphi(v)}.
\]

Orthogonality gives the exact Parseval normalization

\[
 \boxed{
 \sum_{\chi\ (\mathrm{mod}\ v)}|A_v(\chi;\alpha)|^2=1.
 }
\]

So there is **no intrinsic `phi(v)` power loss** if the character packet is kept coherently. But the family is real and cannot be deleted. A triangle/Cauchy step over characters can cost as much as

\[
 \sum_\chi |A_v(\chi;\alpha)|\le \sqrt{\varphi(v)}.
\]

With two I30 sides, the corresponding `chi_+`,`chi_-` pair-family must remain attached to the common physical variables just as the cusp labels do.

Route339's schematic `Omega` can absorb these coefficients, but the route does not display the character-family summation. For a source-facing theorem interface this omission must be repaired explicitly.

**Verdict:** REPAIR.

---

## 7. REPAIR 2: the source-normalized Kuznetsov kernel carries `sqrt(w)`

The algebraic Kloosterman identity in §5 has no scalar factor. But the source Kuznetsov formula is not written for a bare Kloosterman sum: its geometric kernel is `S_{ab}(m,n;c)/c`.

Put

\[
 M=Sc_0,
 \qquad
 C=M\sqrt w=S\sqrt w\,c_0.
\]

The dilation `k -> wk` exactly preserves the Bessel argument:

\[
 \boxed{
 \frac{4\pi\sqrt{m\,wk}}{C}
 =
 \frac{4\pi\sqrt{mk}}{M}.
 }
\]

But the `1/c` measure changes by

\[
 \frac1M=\frac{\sqrt w}{C}.
\]

Hence for every admissible test function `Phi`, the literal source-normalized identity is

\[
 \boxed{
 \begin{aligned}
 &\frac{\overline\chi(c_0)S(m,k;M)}{M}
 \Phi\!\left(\frac{4\pi\sqrt{mk}}{M}\right)\\
 &\qquad=
 \sqrt w\sum_{u\bmod g}^{*}
 \frac{S^{(L,\chi)}_{\infty,u/S}(m,wk;C)}{C}
 \Phi\!\left(\frac{4\pi\sqrt{m\,wk}}{C}\right).
 \end{aligned}
 }
\]

The factor `sqrt(w)` is not a new term multiplicity and does not contradict the exact packet identity; it comes solely from the source's geometric `1/c` normalization.

On the spectral side the source also uses `sqrt(mn) rho(m)rho(n)`, so the replacement `n=k -> wk` changes the Fourier normalization as well. All such `w`-dependence must be retained inside the eventual physical coefficient `Omega` before any energy exponent is claimed.

G680's schematic spectral formula suppresses this local normalization. It may be absorbable by the original physical weights in a complete derivation, but that compensation was not proved in G680. Since `w` can be polynomially large on deep overlap cells, it cannot be labelled a harmless constant.

G684 therefore does **not** certify the old global `P^6 -> P^(11/2-2delta)` energy ledger after inserting this local source normalization; that is a separate successor audit. No analytic two-spectrum gain or loss is asserted here.

**Verdict:** REPAIR.

---

## 8. Stronger source-legal interface: use the primitive conductor of each character

The uniform level `L=Sv` is legal, but it is not character-wise minimal once the Gauss packet is made explicit.

For a character `chi mod v`, let `chi^*` be its primitive parent and let

\[
 d_\chi=\operatorname{cond}(\chi)\mid v.
\]

Since `(c_0,v)=1`,

\[
 \chi(c_0)=\chi^*(c_0).
\]

For this one character, define

\[
 \boxed{L_\chi=S d_\chi},
 \qquad
 \boxed{g_\chi=(S,d_\chi)},
 \qquad
 \boxed{w_\chi=d_\chi/g_\chi}.
\]

Exactly the same matrix/CRT proof gives

\[
 \boxed{
 \overline{\chi}(c_0)S(m,k;Sc_0)
 =
 \sum_{u\bmod g_\chi}^{*}
 S^{(L_\chi,\chi^*)}_{\infty,u/S}
 \left(m,w_\chi k;S\sqrt{w_\chi}\,c_0\right).
 }
\]

The cusp is singular because Drappeau's criterion becomes

\[
 d_\chi\mid
 \frac{S d_\chi}{(S,d_\chi)}=S w_\chi.
\]

### 8.1 Refined p-adic conductor ledger

On a live p-adic cell let

\[
 M_p=a+f<e,
 \qquad r=e-M_p,
 \qquad t=v_p(d_\chi)\le r.
\]

Then

\[
 \boxed{v_p(L_\chi)=M_p+t},
\]

\[
 \boxed{v_p(g_\chi)=\min(M_p,t)},
\]

\[
 \boxed{v_p(w_\chi)=\max(t-M_p,0)}.
\]

The uniform G680 choice is the endpoint `t=r`, giving `v_p(L)=e`. If the contributing character is imprimitive (`t<r`), its source-legal level and dilation can be strictly smaller.

On a dead cell `r=0`, necessarily `t=0` and the level exponent is the old `a`.

Thus the strongest audited local statement is:

> `Gamma_0(Sv)` is a correct uniform common-level envelope, but the primitive-conductor decomposition yields a finer moving family of source-legal levels `Gamma_0(S d_chi)`.

This is a precision strengthening, not an analytic saving theorem.

---

## 9. Exact repaired local interface

Combining the Gauss expansion and the conductor-wise cusp packet gives the strongest source-legal one-side identity located in this audit:

\[
 \boxed{
 \begin{aligned}
 e_v(\alpha c_0)S(m,k;Sc_0)
 ={}&
 \sum_{\chi\ (\mathrm{mod}\ v)}
 A_v(\chi;\alpha)
 \sum_{u\bmod g_\chi}^{*}
 S^{(S d_\chi,\chi^*)}_{\infty,u/S}
 \left(m,w_\chi k;S\sqrt{w_\chi}\,c_0\right),\\
 A_v(\chi;\alpha)={}&
 \frac{\overline\chi(\alpha)\tau_v(\chi)}{\varphi(v)},\\
 g_\chi={}&(S,d_\chi),\qquad
 w_\chi=d_\chi/g_\chi.
 \end{aligned}
 }
\]

For the source-normalized Kuznetsov kernel, this becomes

\[
 \boxed{
 \begin{aligned}
 &\frac{e_v(\alpha c_0)S(m,k;Sc_0)}{Sc_0}
 \Phi\!\left(\frac{4\pi\sqrt{mk}}{Sc_0}\right)\\
 &\quad=
 \sum_{\chi\ (\mathrm{mod}\ v)}
 A_v(\chi;\alpha)\sqrt{w_\chi}
 \sum_{u\bmod g_\chi}^{*}
 \frac{S^{(S d_\chi,\chi^*)}_{\infty,u/S}
 (m,w_\chi k;S\sqrt{w_\chi}c_0)}
 {S\sqrt{w_\chi}c_0}
 \Phi\!\left(\frac{4\pi\sqrt{m w_\chi k}}
 {S\sqrt{w_\chi}c_0}\right).
 \end{aligned}
 }
\]

This formula displays every local object that a successor two-spectrum theorem must retain:

1. exact residual modulus `v`;
2. normalized Gauss weights `A_v(chi;alpha)`;
3. the moving character/primitive-conductor family;
4. character-wise level `S d_chi` (or the safe uniform envelope `Sv`);
5. cusp numerator packet `u mod g_chi`;
6. index dilation `w_chi k`;
7. generalized modulus `S sqrt(w_chi)c_0`;
8. the exact source-normalization factor `sqrt(w_chi)`;
9. Maaß, holomorphic and continuous spectra after Kuznetsov.

No arithmetic sign erased by a positive norm is reused in this local derivation.

---

## 10. What did and did not fail

| Item | G684 verdict |
|---|---|
| residual p-adic additive conductor `p^(e-a-f)_+` | **PASS / proved exact** |
| global residual conductor `v=q/(q,sc)` on the fixed valuation cell | **PASS / proved exact** |
| `c=h c0`, `S=sh`, `(c0,v)=1` | **PASS / proved exact** |
| uniform level `L=Sv` | **PASS as a legal common-level envelope** |
| local exponent `e` on live cells, `a` on dead cells | **PASS for the uniform envelope** |
| `g=(S,v)`, width/dilation `w=v/g` | **PASS / source-matched** |
| G680 scaling matrix | **PASS; exact translate of Drappeau's displayed scaling matrix** |
| singularity for characters arising modulo `v` | **PASS** |
| generalized Kloosterman packet identity | **PASS / proved exact** |
| hidden `w`-fold Kloosterman term multiplicity | **NO; unique CRT lift** |
| cusp packet family `u mod g` | **REAL and already recognized by G680; keep coherent** |
| residual additive phase represented by one unspecified `chi` | **REPAIR: full Gauss/character packet required** |
| intrinsic `phi(v)` loss | **NO if packet is kept coherently; normalized Gauss coefficients have L2 mass 1** |
| source-normalized Kuznetsov kernel scalar-free | **REPAIR: exact `sqrt(w)` factor must be carried** |
| `L=Sv` character-wise minimal | **REPAIR: use `L_chi=S cond(chi)` when desired** |
| one-spectrum large-sieve cusp/conductor factors can be dropped | **NO; source retains them** |
| analytic two-moving-spectrum covariance saving | **OPEN / not addressed by this local audit** |
| I30 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

Overall Route339 status should therefore be **REPAIRED LOCAL INTERFACE**, not hostile-certified exactly as currently worded and not rejected.

---

## 11. Finite diagnostic

`outputs/G684/checker.py` independently checks:

- `2197` valuation cells `0<=e,a,f<=12`;
- the uniform and character-refined local exponent identities;
- unique CRT lifting from ordinary Kloosterman units to the actual generalized lower-right period `S w c_0`;
- preservation of the Bessel argument after `c -> sqrt(w)c`, `k -> wk`;
- deep overlap examples including `(S,v,c0)=(25,125,3)`, `(9,27,4)`, `(18,24,5)`.

It returns

```text
G684 LOCAL SOURCE-NORMALIZATION DIAGNOSTIC PASS
```

This is diagnostic only; the proof above is algebraic/source-based.

---

## 12. Provenance

Primary/project files independently read and hashed:

- `00_RESEARCH_PROTOCOL.md` — `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G684.md` — `FF5B8A63350F972D95B028FDA4B55F86E90F97A2A67E82B44C0AC2D4B5AB0F88`.
- `outputs/G680/RESULT.md` — `6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721`.
- `synthesis/PARENT_ROUTE_339_candidate_I30_padic_product_spectrum_interface.md` — `53CA00426978BF581138244DBC822264A7C14C66F448CD8F345B9BD586779B3F`.
- `synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md` — `1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F`.
- Assing--Blomer--Li primary TeX `literature/assing_blomer_li_2005.13915.tex` — `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.
- Drappeau primary TeX `outputs/G56/drappeau_src/divtm-siegel.tex` — `871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763`.

No withdrawn/corrected theorem is used positively. No Lean/lake. No push.

## Bottom line

The overlapping-prime-power cusp geometry discovered in G680 is **real and source-legal**. The hostile audit does not find a fatal p-adic or generalized-cusp error. What it finds is a normalization gap between an exact bare Kloosterman identity and a complete source-facing spectral interface.

The repaired interface must carry the coherent Gauss-character packet and the exact `sqrt(w_chi)` Kuznetsov normalization, preferably at the character-wise primitive level `S cond(chi)`. Only after those factors are restored is it meaningful to re-audit the global two-spectrum energy ledger.

**Route339: REPAIR. I30 remains OPEN. Goldbach remains OPEN.**
