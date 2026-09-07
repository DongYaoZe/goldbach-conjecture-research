# G939 RESULT — hostile audit and repair of G880 long-k matched-residue deletion

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N`

## Verdict

\[
\boxed{\textbf{REPAIR + PROMOTE AFTER REPAIR}}
\]

G880 contains a real chronology gap, but its long-`k` cancellation mechanism can be repaired without changing the final threshold order.

The valid core is:

1. the shifted derivative really can be expanded as a live primitive-character `k`-sum;
2. once the **full** ratio Fourier line is legally restored, the three `tau` phases reconstruct the literal physical ratio coordinate
   \[
   \log\frac{k^2}{g_hM_h}=\log\frac{k}{E_{\rm phys}};
   \]
3. the weighted primitive-character estimate gives the genuine cellwise gain
   \[
   \min\!\left\{1,\frac{\sqrt{q_*}(1+\log q_*)}{K}\right\};
   \]
4. after the fixed-polylog physical restoration, every matched corridor cell with
   \[
   \boxed{K\ge \sqrt{q_*}(1+\log q_*)L^{B_A}}
   \]
   is `O_A(XY L^{-A})` for a suitable fixed `B_A`.

However, G880's sentence that the G609 central/far `tau` pieces "may be put back" after the exceptional residue has already been extracted is not justified by G609 itself. G609 proves smallness of those bands for the **original physical Fourier integral**, not separately for the extracted third residue. Before this repair, G880's identification of its inverse profile with the actual physical factor-cell profile is therefore not chronology-legal.

G939 repairs exactly this point by proving a new **residue-band extension lemma**: on the G879/G784 matched-long corridor, the central and far `tau` portions of the corrected third residue are themselves arbitrary-logarithmically small. The central band is killed by width. The far band is killed by G609 Fourier decay together with a current-primary-source near-one growth bound for `L'(beta_*-2it,chi_*)` derived from Benli--Goel--Twiss--Zaman Lemma 2.5 plus their explicit critical-line bound. Only after this separate residue estimate is established is it legal to extend the material residue back to the whole Fourier line and invoke the physical ratio profile.

Thus the G880 component theorem survives, but only with this repaired chronology.

The surviving corridor obstruction is still the short endpoint

\[
\boxed{K<\sqrt{q_*}(1+\log q_*)L^{B_A}.}
\]

No theorem here deletes that endpoint, the short-`v` branch, or the high-actual-conductor branch.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency and provenance gate

The following frozen/hash-valid project results were used positively:

- G784, SHA-256 `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`;
- G879, SHA-256 `b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc`;
- G880, SHA-256 `4457b530d2100cf819a05977a25ee4788c8ec63bafa3cd876517f150b30513cf`;
- G609, SHA-256 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`;
- G716, SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- G732, SHA-256 `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`.

G830 was read because the task explicitly requests its matched-long infrastructure. At the G939 gate its `RESULT.md` exists, but no `RESULT.sha256` sidecar exists. It is therefore treated as comparison/provisional evidence only, not as a positive frozen premise. Its quantitative conclusions agree with frozen G784/G879 on the points needed below.

No target averaging is used.

---

## 2. Exact matched residue and sign chronology

Use the hostile-certified matched variables

\[
u=hv,\qquad g_h=h t_h,\qquad
t_h=(B,C/h),
\]
\[
a_h=B/t_h,\qquad c_h=C/(h t_h),
\qquad M_h(v,x)=c_h-a_hvx.
\]

Then

\[
\boxed{g_hM_h(v,x)=C-Bhvx.}
\tag{939.1}
\]

The exact squarefree sign identity is

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{939.2}
\]

There is no independent `mu(h)` sign available after this compression. G939 never reuses a Möbius, kappa, parity, or root-number sign after an absolute estimate.

On the matched coherent branch

\[
r_h^*=q_* /(q_*,c_h)\in\{1,2\},
\]
where `chi_*` is the single synchronized primitive real exceptional character of conductor `q_*`, with simple zero `beta_*`.

Frozen G732/G784/G879 give, on the genuinely Mellin-admissible actual-conductor corridor, the corrected third residue on the material `tau` band:

\[
\begin{aligned}
\mathfrak T_{\lambda,\mathrm{mat}}^*
={}&-\frac{q_*}{\varphi(q_*)}
\int_{\mathcal M}
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^3}
G_C(\beta_*)\\
&\times\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)\\
&\times\iint
v^{\beta_*-1}x^{\beta_*-1}M_h(v,x)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)
\,dx\,dv\,\frac{d\tau}{2\pi},
\end{aligned}
\tag{939.3}
\]
where

\[
\mathcal M=\{L^{-J}\le |\tau|\le L^D\}
\]
for fixed `J,D` chosen from the required logarithmic precision.

All physical endpoint, factor/product/ratio localizers and one-count data remain inside the row kernel.

---

## 3. Derivative-to-`k` expansion: PASS

For a nonprincipal Dirichlet character and `Re s>0`, bounded periodic partial sums of `chi(n)` plus summation by parts give locally uniform convergence

\[
L'(s,\chi)=-\sum_{k\ge1}\chi(k)(\log k)k^{-s}.
\tag{939.4}
\]

Thus on the material band

\[
L'(\beta_*-2i\tau,\chi_*)
=-\sum_{k\ge1}\chi_*(k)(\log k)k^{-\beta_*+2i\tau}.
\tag{939.5}
\]

The expansion is conditional, not an absolutely convergent Euler-product manipulation. Truncation in `k`, finite interchange, and summation-by-parts control of the tail justify insertion into (939.3). This part of G880 is correct.

Combining the explicit phases gives exactly

\[
k^{2i\tau}(h t_h)^{-i\tau}M_h(v,x)^{-i\tau}
=
\exp\!\left(i\tau\log\frac{k^2}{g_hM_h(v,x)}\right).
\tag{939.6}
\]

This exact algebra is also correct.

---

## 4. Hostile chronology defect in G880

The defect is not (939.5) or (939.6). It is the identification of a **material-band inverse transform** with the actual physical ratio profile.

G609 proves exact full-line Fourier inversion for the physical factor cell. In its normalization, the physical profile is recovered only from the complete Fourier transform. G609 separately proves that the central and far `tau` pieces of the **original physical contribution** are arbitrary-log small.

But after G784/G879 have extracted the exceptional third residue, one has a different decomposition:

\[
\text{matched material contribution}
=
\text{material third residue}
+
\text{material contour remainder}.
\]

Smallness of the original physical central/far bands does not imply that the central/far pieces of the third residue are separately small; in principle a residue and its corresponding contour remainder can be individually large and cancel. Therefore the G880 statement

> reinstate the full physical ratio transform; the G609 central/far bands may be put back at arbitrary-log cost

is not a legal inference from G609 alone.

If one refuses to put those bands back, the exact inverse transform of (939.3) is only the band-limited profile

\[
F_{\mathrm{mat}}(z)
:=\int_{\mathcal M}\mathscr W_{\lambda,\tau}e^{i\tau z}\frac{d\tau}{2\pi},
\tag{939.7}
\]
not the compactly supported physical factor-cell profile. In particular, after frequency truncation one may no longer call `K` the literal original physical dyadic `k` support without an additional argument.

So G880 as written requires repair before promotion.

---

## 5. New residue-band extension lemma

G939 supplies the missing argument.

Write

\[
\delta_*:=1-\beta_*.
\]
The synchronized exceptional depth gives

\[
\delta_*\ll L^{-73/100}.
\tag{939.8}
\]
Inside the G784/G879 actual-conductor corridor,

\[
\log q_*=O_A((\log\log N)^4).
\tag{939.9}
\]
Hence

\[
\delta_*\log q_*=o(1).
\tag{939.10}
\]

### 5.1 Current-primary-source global near-one bound for the shifted derivative

Benli--Goel--Twiss--Zaman v3, Lemma 2.5, together with their explicit primitive critical-line bound, gives for primitive `chi_*`, `1/2<=sigma<=1+eta`,

\[
|L(\sigma+it,\chi_*)|
\ll
\left((2q_*(1+|t|))^{1/4}\right)^{\frac{1+\eta-\sigma}{1/2+\eta}}
(1+\eta^{-1})^{\frac{\sigma-1/2}{1/2+\eta}}.
\tag{939.11}
\]

Take

\[
X_t:=3q_*(2+|t|),\qquad \eta\asymp (\log X_t)^{-1},
\]
and apply Cauchy's estimate on a circle of radius `asymp 1/log X_t` around `beta_*-2it`. Uniformly for real `t`,

\[
\boxed{
|L'(\beta_*-2it,\chi_*)|
\ll
(\log X_t)^{C_0}X_t^{C_1\delta_*}
}
\tag{939.12}
\]
for absolute fixed constants `C_0,C_1`.

Because of (939.9)--(939.10), the conductor factor `q_*^{C_1 delta_*}` is bounded. The remaining `t` growth is `|t|^{C_1 delta_*}` with an exponent tending to zero.

The arXiv record was checked live on 2026-09-01: BGTZ remains v3, last revised 2026-01-08. No later correction/withdrawal is listed.

### 5.2 Denominator and fixed scalar factors

Tao--Teräväinen's current primary source gives, in its Siegel-zero discussion,

\[
\boxed{1/L'(\beta_*,\chi_*)\ll1.}
\tag{939.13}
\]

Their local TeX derives this from the standard logarithmic-derivative expansion near the simple exceptional zero. The arXiv record was checked live on 2026-09-01: the current version is v4, last revised 2023-11-09, with a published JEMS DOI; no later correction/withdrawal is listed.

Frozen G784/G879 also give fixed-polylog control of `G_C(beta_*)`, `q_*/phi(q_*)`, the matched finite local factors, tensor/localizer seminorms, and one-count restoration on the corridor.

### 5.3 Central residue band

For fixed `|tau|<=1`, (939.12) is fixed-polylogarithmic in `L`. The absolute aggregate mass of the remaining physical residue kernel is at most

\[
XYL^{C_{\rm res}}
\]
for a fixed `C_res`: the one-count `h` restoration is the reciprocal sum from G879, and the physical smooth/tensor/localizer norms are fixed-polylog.

Therefore

\[
\boxed{
\mathfrak T^*_{|\tau|\le L^{-J}}
\ll XY L^{-J+C_{\rm res}}.
}
\tag{939.14}
\]

Choosing `J>=A+C_res+3` gives `O_A(XY L^{-A})`.

### 5.4 Far residue band

For every fixed `R`, G609 gives Fourier decay

\[
|\mathscr W_{\lambda,\tau}|\ll_R L^{C_R}(1+|\tau|)^{-R}
\tag{939.15}
\]
with the same type of bound after the fixed normalized physical derivatives needed for restoration.

Combine (939.12) and (939.15). For sufficiently large `N`, `C_1 delta_*<1/4`, say, so the far residue density is bounded by

\[
XYL^{C_R+C_{\rm res}}
(1+|\tau|)^{-R+1/4}
(\log(3q_*(2+|\tau|)))^{C_0}.
\]
Choose a fixed `R>=4`. Integrating over `|tau|>L^D` gives

\[
\boxed{
\mathfrak T^*_{|\tau|>L^D}
\ll_R
XYL^{C_R+C_{\rm res}-D(R-5/4)}
(1+D\log L)^{C_0}.
}
\tag{939.16}
\]

For every requested `A`, choose fixed `D=D(A)` large enough. Then (939.16) is `O_A(XY L^{-A})`.

Equations (939.14) and (939.16) prove the missing statement:

\[
\boxed{
\mathfrak T^*_{\rm full}
=
\mathfrak T^*_{\rm material}
+O_A(XY L^{-A}).
}
\tag{939.17}
\]

This estimate is for the **third residue itself**, not borrowed from G609's original physical central/far deletion.

**Classification:** proved repair from frozen physical inputs plus current primary BGTZ and Tao--Teräväinen source bounds.

---

## 6. Full ratio-Fourier inversion after the repair

Only now define the full inverse profile

\[
F_{\lambda,h,v,x}(z)
:=\int_{\mathbb R}
\mathscr W_{\lambda,\tau}(hv,x;g_h)e^{i\tau z}\frac{d\tau}{2\pi}.
\tag{939.18}
\]

By G609's exact full-line Fourier theorem, this is the actual smooth physical factor-cell profile (up to the harmless convention translating between `mathscr W` and the normalized Fourier transform).

Insert (939.5), use (939.6), and then apply (939.18). Up to the arbitrary-log error (939.17), the full corrected residue is

\[
\begin{aligned}
\mathfrak T_{\lambda}^{*,\mathrm{corr}}
={}&
\frac{q_*}{\varphi(q_*)}
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)^3}
\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)\\
&\times\iint
v^{\beta_*-1}x^{\beta_*-1}M_h(v,x)^{\beta_*-1}\\
&\qquad\times
\sum_{k\ge1}\chi_*(k)(\log k)k^{-\beta_*}
F_{\lambda,h,v,x}\!\left(\log\frac{k^2}{g_hM_h(v,x)}\right)
\,dx\,dv.
\end{aligned}
\tag{939.19}
\]

Since (939.1) and the original factor equation give

\[
kE_{\rm phys}=C-Bhvx=g_hM_h,
\]
we have exactly

\[
\boxed{
\log\frac{k^2}{g_hM_h}
=
\log\frac{k}{E_{\rm phys}}.
}
\tag{939.20}
\]

Now, and only now, `F` is the literal physical ratio cell and the dyadic `k\asymp K` label has its intended physical meaning.

---

## 7. Weighted character-sum bound: PASS

G880's elementary character-sum lemma is correct. For a primitive nonprincipal character modulo `q`, finite Fourier inversion and the Gauss-sum identity give the Pólya--Vinogradov-type interval bound

\[
\max_I\left|\sum_{n\in I}\chi(n)\right|
\le 2\sqrt q(1+\log q).
\tag{939.21}
\]

Abel summation gives, for a `C^1` weight supported on one interval,

\[
\boxed{
\left|\sum_n\chi(n)A(n)\right|
\le
2\sqrt q(1+\log q)
\left(\|A\|_\infty+\int|A'(t)|dt\right).
}
\tag{939.22}
\]

No external theorem is needed for (939.21)--(939.22).

On a physical dyadic `k\asymp K` cell set

\[
A(k)=(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right),
\qquad m=g_hM_h.
\]

The G609 full physical profile has fixed-polylog normalized ratio seminorms, hence

\[
\|A\|_\infty+\int|A'(t)|dt
\ll
K^{-\beta_*}(1+\log K)L^{C_F}.
\tag{939.23}
\]

Therefore

\[
\boxed{
\left|\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right)
\right|
\ll
\sqrt{q_*}(1+\log q_*)
K^{-\beta_*}(1+\log K)L^{C_F}.
}
\tag{939.24}
\]

The corresponding same-seminorm absolute envelope is

\[
\ll K^{1-\beta_*}(1+\log K)L^{C_F}.
\tag{939.25}
\]

Thus the actual cancellation factor is

\[
\boxed{
\min\left\{1,
\frac{\sqrt{q_*}(1+\log q_*)}{K}
\right\}.
}
\tag{939.26}
\]

This is exposed before positivity; no sign is reused afterward.

---

## 8. Conductor/localizer restoration and exact threshold

G879 independently proves that the full legal matched-long physical restoration costs only a fixed power of `L`:

- the `h` family is paid with `sum_h V_h^{beta_*} << XL`, not by `tau(C)`;
- there is one synchronized primitive exceptional conductor `q_*`, not a conductor ensemble;
- material `tau`, tensor, lambda, parity/mask and one-count restoration are fixed-polylog once the genuine Mellin-admissibility gate is imposed.

G939's residue-band extension adds only another fixed logarithmic budget after `J,D,R` are fixed from the requested final accuracy.

Let `C_tot(A)` be a fixed exponent dominating:

1. the G879 physical restoration;
2. the full-profile seminorm budget;
3. the residue central/far repair budget;
4. the `O(L)` dyadic factor-cell count and harmless logarithmic weights.

Then it is sufficient to choose

\[
B_A>A+C_{\rm tot}(A)+3.
\tag{939.27}
\]

Every matched corridor cell satisfying

\[
\boxed{
K\ge K_A(q_*):=
\sqrt{q_*}(1+\log q_*)L^{B_A}
}
\tag{939.28}
\]
has complete matched contribution

\[
\boxed{O_A(XY L^{-A}).}
\tag{939.29}
\]

The threshold order in G880 is therefore correct. The repair changes the proof chronology and the bookkeeping definition of `B_A`, not the `sqrt(q_*)` scale.

Inside the maximum actual-conductor corridor,

\[
\log q_*=O_A((\log\log N)^4),
\]
so

\[
\boxed{
\log K_A(q_*)=O_A((\log\log N)^4),
\qquad K_A(q_*)=N^{o(1)}.
}
\tag{939.30}
\]

---

## 9. Surviving obstruction

The repaired theorem deletes only the long-`k` part of the already-legal G784/G879 corridor.

What remains is the explicit short residue

\[
\boxed{
\sum_{k<K_A(q_*)}
\chi_*(k)(\log k)k^{-\beta_*}
\mathcal A_{N,\chi_*,A}(k),
}
\tag{939.31}
\]
where the coefficient retains the complete target-sharing `h`, `mu(t_h)`, parity/coherence, local factor, affine endpoint, and physical localizer data.

A one-dimensional interval character bound cannot uniformly save on a singleton or few-state `k` support. The consumed factor-variable Möbius sign cannot be reused, `g_h^{-itau}` has already been spent in reconstructing the same physical ratio, and fixed-target synchronization supplies no honest exceptional-conductor average.

Thus the next theorem target is a genuinely new short-`k` correlation estimate for (939.31), not a stronger scalar estimate for the shifted derivative.

Outside the actual-conductor corridor, the old short-`v` and high-conductor walls remain unchanged.

---

## 10. Claim-status ledger

| Claim | G939 verdict |
|---|---|
| G880 derivative Dirichlet expansion | **PASS** |
| exact phase identity | **PASS** |
| G880 immediate use of G609 to put central/far bands back into the extracted residue | **FAIL / chronology gap** |
| new residue central-band deletion | **PROVED** |
| new residue far-tail deletion | **PROVED using current-primary BGTZ near-one growth + G609 Fourier decay** |
| recovery of the full actual physical ratio profile after that repair | **PROVED** |
| literal ratio `log(k/E_phys)` | **PASS after full-line restoration** |
| weighted primitive-character bound | **PASS / internally proved** |
| conductor/localizer/one-count restoration | **PASS using frozen G879 plus explicit residue repair budget** |
| long/short threshold order `sqrt(q_*)(1+log q_*) L^{B_A}` | **PASS** |
| G880 component theorem as originally justified | **REPAIR REQUIRED** |
| repaired long-`k` matched-corridor deletion | **PROMOTED / proved component theorem** |
| surviving short-`k` residue | **OPEN** |
| short-`v` / high-conductor branches | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Primary-source audit

Primary/current sources used positively:

1. K. Benli, S. Goel, H. Twiss, A. Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3. Local current v3 TeX SHA-256 `01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f`. G939 directly read Proposition 2.4 / Lemma 2.5. Live arXiv status checked 2026-09-01: v3 remains current, last revised 2026-01-08; no later correction/withdrawal listed.
2. T. Tao, J. Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, arXiv:2107.02158v4 / JEMS. Local primary `sieve.tex` SHA-256 `c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`; G939 directly read the derivation of `1/L'(beta,chi_Siegel)<<1`. Live arXiv status checked 2026-09-01: v4 remains current, last revised 2023-11-09; no later correction/withdrawal listed.

No external result was silently imported through an unchecked tertiary source.

---

## 12. Bottom line

G880 found the right cancellation variable but crossed the Fourier chronology too quickly. The material exceptional residue cannot simply inherit G609's original physical central/far deletion.

G939 supplies the missing residue-specific estimate. The exceptional residue itself has arbitrary-logarithmically negligible central and far `tau` bands; therefore it may legally be extended to the full Fourier line. Only then does the inverse transform recover the true physical factor-cell profile, after which the primitive-character `k` sum gives the factor

\[
\frac{\sqrt{q_*}(1+\log q_*)}{K}.
\]

Consequently the repaired theorem is:

\[
\boxed{
K\ge \sqrt{q_*}(1+\log q_*)L^{B_A}
\Longrightarrow
\mathcal T_{\rm matched,corr,long-k}
=O_A(XY L^{-A}).
}
\]

The short endpoint below that threshold remains a genuine fixed-target exceptional correlation problem.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
