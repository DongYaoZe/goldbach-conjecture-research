# G880 RESULT — derivative-to-physical-k inversion deletes the long-k matched exceptional residue

Date: 2026-09-01  
Durable logical session: `s_5336e0516a904adb853db55a`

## Verdict

\[
\boxed{\textbf{PARTIAL POSITIVE / SHARP RESIDUE COMPRESSION}}
\]

The matched exceptional residue left by frozen G784/G835 is **not** an inert scalar multiple of

\[
L'(\beta_*-2i\tau,\chi_*).
\]

That shifted derivative is the Fourier image of a still-live physical logarithmic factor.  If the exact ratio-Fourier kernel is restored before positivity, then the derivative can be expanded and inverted back to a genuine signed character sum in the original factor variable `k`.

Write

\[
L:=\log N,\qquad \ell:=\log L,
\]

and let `chi_*` be the synchronized primitive real exceptional character of conductor `q_*`, with simple zero `beta_*`, when such a character exists.  On the matched branch put

\[
g_h=h t_h,\qquad
M_h(v,x):=c_h-a_hvx,
\qquad
c_h=\frac{C}{h t_h},\qquad a_h=\frac{B}{t_h}.
\]

Then

\[
\boxed{g_hM_h(v,x)=C-Bhv x.}
\tag{880.1}
\]

For each remaining smooth/tensor state `lambda`, let `F_{lambda,h,v,x}(z)` denote the inverse-normalized **actual ratio profile** corresponding to the Fourier kernel used in the matched residue; explicitly, with the same normalization as the G732 residue,

\[
F_{\lambda,h,v,x}(z)
:=\int_{\mathbb R}
\mathscr W_{\lambda,\tau}(hv,x;g_h)e^{i\tau z}
\frac{d\tau}{2\pi}.
\tag{880.2}
\]

If one first reinstates the full physical ratio transform, (880.2) is the original smooth factor-cell profile; the certified central/far `tau` bands of G609 contribute an arbitrary-logarithmic error and may be put back at that cost.  G609's mixed seminorm theorem gives fixed-polylogarithmic normalized `z`-variation for this profile.

The corrected triple residue of G732/G784 can then be rewritten, up to the already-certified arbitrary-log Fourier-tail/central error, as

\[
\boxed{
\begin{aligned}
\mathfrak T_{\lambda}^{*,\mathrm{corr}}
={}&
\frac{q_*}{\varphi(q_*)}
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)^3}
\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)
\\
&\times
\iint_{\mathrm{literal\ long\ support}}
 v^{\beta_*-1}x^{\beta_*-1}M_h(v,x)^{\beta_*-1}
\\
&\qquad\times
\sum_{k\ge1}
\chi_*(k)(\log k)k^{-\beta_*}
F_{\lambda,h,v,x}\!\left(
\log\frac{k^2}{g_hM_h(v,x)}
\right)
\,dx\,dv.
\end{aligned}}
\tag{880.3}
\]

The `k=1` term is zero.  Equation (880.3) is the principal new structural identity of G880.

Because `g_hM_h=C-Bhvx`, the Fourier coordinate is exactly

\[
\boxed{
\log\frac{k^2}{g_hM_h}
=\log\frac{k}{E_{\rm phys}},
\qquad
E_{\rm phys}:=\frac{C-Bhvx}{k}.
}
\tag{880.4}
\]

Thus the derivative reconstruction returns the **literal physical factor ratio**.  It does not manufacture a new oscillatory variable.

This immediately gives genuine cancellation.  G880 proves internally, from the finite Fourier transform of a primitive Dirichlet character, the weighted Pólya--Vinogradov lemma

\[
\boxed{
\left|\sum_n\chi_*(n)A(n)\right|
\ll
\sqrt{q_*}(1+\log q_*)
\left(\|A\|_\infty+\int|A'(t)|dt\right).
}
\tag{880.5}
\]

For a physical dyadic `k\asymp K` cell, the G609 smooth seminorms imply

\[
\boxed{
\begin{aligned}
&\left|
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right)
\right|\\
&\qquad\ll
\sqrt{q_*}(1+\log q_*)
K^{-\beta_*}(1+\log K)L^{C_F},
\end{aligned}}
\tag{880.6}
\]

uniformly in the fixed adversarial target and all legal external row parameters.  Relative to the same-seminorm absolute `k` envelope, this is the genuine factor

\[
\boxed{
\min\left\{1,
\frac{\sqrt{q_*}(1+\log q_*)}{K}
\right\}
}
\tag{880.7}
\]

before the remaining positive restoration.

Consequently, after charging the fixed-polylogarithmic G835 `h,lambda,tau`/one-count restoration, for every requested `A>0` there is a fixed exponent `B_A` such that **every matched corridor cell** satisfying

\[
\boxed{
K\ge K_A(q_*):=
\sqrt{q_*}(1+\log q_*)L^{B_A}
}
\tag{880.8}
\]

has total matched contribution

\[
\boxed{O_A(XY L^{-A}).}
\tag{880.9}
\]

Here the G835 contour remainder is already arbitrary-logarithmic; (880.9) is the new deletion of the **extracted residue itself** on the long-`k` subrange.  No target average is used.

The surviving corridor residue is therefore compressed to

\[
\boxed{K<K_A(q_*).}
\tag{880.10}
\]

At the maximum G784/G835 actual-conductor corridor,

\[
\log q_*=O_A(\ell^4),
\]

so

\[
\boxed{
\log K_A(q_*)=O_A(\ell^4),
\qquad K_A(q_*)=N^{o(1)}.
}
\tag{880.11}
\]

Thus the surviving matched-long exceptional residue inside the contour corridor is no longer a whole factor range: it is a **subpower short-`k` endpoint residue**.  On such a cell the complementary physical factor `E_{phys}` can be very long, but its Möbius/exceptional sign is precisely the sign already consumed in creating the projector denominator pole; it cannot be reused after residue extraction.

No theorem in G880 deletes (880.10).  Target-sharing recombination remains nonvanishing, the natural `h/t_h` transfer is sign-preserving, the apparent `g_h^{-i\tau}` phase is exactly part of the physical ratio (880.4), and the synchronized exceptional branch contains one fixed conductor `q_*`, not an honest conductor ensemble over which a new average may be taken.

Therefore

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency gate and chronology

G880 was dispatched with the explicit warning that G824 and G830 were unfinished at dispatch time.

At G880's dependency gate:

- G784 was frozen/hash-valid, SHA-256  
  `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`;
- G835 was frozen/hash-valid, SHA-256  
  `61af066b479849ed8c22f69e3b55557900a7d6b2c9916193629f3dbd78f3aa8a`;
- G824 had meanwhile become frozen/hash-valid, but it is an M2 task and is **not used positively** in G880;
- G830 still had no frozen `RESULT.sha256` and is **not used positively**;
- G879 had no output at the first dependency gate and was not used.  It later froze while G880 was already in progress; G880 does not retroactively depend on it.

The exact surviving matched residue was therefore taken from frozen G732/G784/G835 only.

No new external analytic theorem is used in the G880 cancellation step.  The new character-sum estimate is proved below from finite Fourier analysis.  External zero-repulsion and exceptional-zero inputs enter only through the already frozen G784/G835 theorem interface.

---

## 2. Exact starting residue and sign chronology

Frozen G732 gives the corrected matched triple residue

\[
\begin{aligned}
\mathfrak T_{\lambda}^{*,\mathrm{corr}}
={}&-\frac{q_*}{\varphi(q_*)}
\int
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^3}
G_C(\beta_*)
\\
&\times\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)
\\
&\times
\iint
v^{\beta_*-1}x^{\beta_*-1}
M_h(v,x)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)
\,dx\,dv\,\frac{d\tau}{2\pi}.
\end{aligned}
\tag{880.12}
\]

The target-coprime factor is

\[
G_C(s)=\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1},
\qquad G_C(\beta_*)>0.
\tag{880.13}
\]

The physical Möbius chronology is already

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{880.14}
\]

The `mu(v)chi_*(v)` sign is consumed by the third exceptional pole.  The earlier projector denominator pole consumed the corresponding Möbius sign in the factor variable.  There is no free `mu(h)` to spend.

G880 uses no sign after a positive estimate has erased it.  The character sign `chi_*(k)` identified below is exposed **before** Pólya--Vinogradov is applied; after (880.5) no later cancellation is claimed from it.

---

## 3. The shifted derivative is a live physical `k` sum

For a nonprincipal Dirichlet character `chi` and `Re(s)>0`, bounded periodic partial sums of `chi(n)` and summation by parts give locally uniform convergence of

\[
L'(s,\chi)
=-\sum_{k\ge1}\chi(k)(\log k)k^{-s}.
\tag{880.15}
\]

In particular,

\[
L'(\beta_*-2i\tau,\chi_*)
=-\sum_{k\ge1}
\chi_*(k)(\log k)k^{-\beta_*+2i\tau}.
\tag{880.16}
\]

This expansion is not an absolute Euler-product manipulation.  To justify inserting it into (880.12), truncate the `k` series at `R`, interchange the finite sum, and use summation by parts for the tail.  The G609 Fourier kernel decays by arbitrarily high fixed powers in `|tau|`, so after choosing the maintained seminorm order the tail is dominated and tends to zero.  Thus the interchange is legal.

Now combine the three explicit `tau` phases:

\[
k^{2i\tau}(h t_h)^{-i\tau}M_h(v,x)^{-i\tau}
=
\exp\!\left(
 i\tau\log\frac{k^2}{g_hM_h(v,x)}
\right).
\tag{880.17}
\]

Since the outer minus sign in (880.12) cancels the minus sign in (880.16), applying the inverse definition (880.2) gives (880.3).

The physical interpretation is exact.  From

\[
g_hM_h=C-Bhvx
\]

and the original factor equation

\[
kE_{\rm phys}=C-Bhvx,
\]

one gets (880.4).  Therefore the shifted derivative is precisely the Fourier transform of the original logarithmic `k` factor against the ratio coordinate `log(k/E_phys)`.

This is stronger than G784's bound

\[
|L'(\beta_*-2i\tau,\chi_*)|\le L^{O(1)}.
\]

That scalar bound was useful to show no blow-up, but it discarded the actual character cancellation now recovered in (880.3).

**Classification:** `proved_lemma` from frozen exact projector algebra plus exact Fourier inversion.

---

## 4. Self-contained Pólya--Vinogradov lemma

G880 does not import Pólya--Vinogradov as a black box.

Let `chi` be primitive and nonprincipal modulo `q`.  For `a mod q` set

\[
\tau_a(\chi):=\sum_{x\bmod q}\chi(x)e(ax/q).
\]

If `(a,q)=1`, substitution gives

\[
\tau_a(\chi)=\overline{\chi(a)}\tau_1(\chi).
\tag{880.18}
\]

If `(a,q)>1`, primitivity gives a residue `b` with

\[
b\equiv1\pmod{q/(a,q)},\qquad \chi(b)\ne1.
\]

Then `ab\equiv a mod q`, and substitution `x\mapsto bx` yields

\[
\tau_a(\chi)=\chi(b)^{-1}\tau_a(\chi),
\]

so

\[
\tau_a(\chi)=0.
\tag{880.19}
\]

Parseval on the finite cyclic group gives

\[
\sum_{a\bmod q}|\tau_a(\chi)|^2
=q\sum_{x\bmod q}|\chi(x)|^2
=q\varphi(q).
\]

There are `phi(q)` unit values of `a`, all with the same modulus by (880.18), hence

\[
\boxed{|\tau_1(\chi)|=\sqrt q.}
\tag{880.20}
\]

Fourier inversion therefore represents `chi(n)` by a normalized sum of additive characters with denominator of modulus `sqrt(q)`.  For any interval `I` of consecutive integers,

\[
\begin{aligned}
\left|\sum_{n\in I}\chi(n)\right|
&\le
\frac1{\sqrt q}
\sum_{1\le a<q}
\left|\sum_{n\in I}e(an/q)\right|\\
&\le
\frac1{\sqrt q}
\sum_{1\le a<q}
\min\left\{|I|,\frac1{|\sin(\pi a/q)|}\right\}.
\end{aligned}
\tag{880.21}
\]

Pair `a` with `q-a`.  For `1<=a<=q/2`,

\[
|\sin(\pi a/q)|\ge 2a/q,
\]

so

\[
\boxed{
\max_I\left|\sum_{n\in I}\chi(n)\right|
\le 2\sqrt q(1+\log q).
}
\tag{880.22}
\]

The constant `2` is deliberately loose.

For a `C^1` weight `A` supported in an interval, Abel summation gives

\[
\boxed{
\left|\sum_n\chi(n)A(n)\right|
\le
2\sqrt q(1+\log q)
\left(\|A\|_\infty+\int|A'(t)|dt\right).
}
\tag{880.23}
\]

This proves (880.5) internally.

**Classification:** `proved_lemma`, no literature dependency.

---

## 5. Application to one physical `k` cell

Fix all external variables `(h,v,x,lambda)` and one dyadic factor cell `k\asymp K`.  Put

\[
m:=g_hM_h(v,x)>0
\]

and

\[
A(k):=(\log k)k^{-\beta_*}
F_{\lambda,h,v,x}\!\left(\log\frac{k^2}{m}\right).
\tag{880.24}
\]

The G609 mixed factor-cell theorem gives a fixed exponent `C_F` such that the relevant normalized `z` seminorm satisfies

\[
\|F\|_\infty+\int|F'(z)|dz\ll L^{C_F}
\tag{880.25}
\]

uniformly in the physical external state.

Since

\[
\frac{d}{dk}\log\frac{k^2}{m}=\frac2k,
\]

differentiating (880.24) and changing variables from `k` to `z` gives

\[
\|A\|_\infty+\int|A'(t)|dt
\ll
K^{-\beta_*}(1+\log K)L^{C_F}.
\tag{880.26}
\]

Applying (880.23) proves (880.6).

By contrast, the same smooth seminorm without the character sign has absolute envelope

\[
\ll K^{1-\beta_*}(1+\log K)L^{C_F}.
\tag{880.27}
\]

Dividing the two seminorm envelopes gives (880.7).  This is an actual cancellation factor, not a bound on a reciprocal `L` derivative.

**Classification:** `proved component estimate`.

---

## 6. Aggregate long-k deletion

Frozen G835 proves that restoring the complete matched `h,lambda,tau` family costs only a fixed power of `L`, with exact one-count chronology.  Frozen G784/G732 provide fixed-polylog control of every remaining scalar factor on the corridor:

- `G_C(beta_*)` is positive and at most fixed-polylogarithmic;
- `1/L'(beta_*,chi_*)` is bounded;
- the label-preserving local factors are finite and controlled;
- the physical tensor/Mellin seminorm budget is a fixed power of `L`.

Let `C_res` be one fixed exponent large enough to dominate these already-certified restoration costs, including the `O(L)` number of dyadic `K` cells.  The exact value is bookkeeping-dependent but, crucially, is fixed once the legal H4 tensor budget and requested contour accuracy are fixed; it is not `N^{o(1)}` notation.

For a requested final `A`, take for instance

\[
B_A:=A+C_{\rm res}+3.
\tag{880.28}
\]

Then on every cell satisfying (880.8), the factor (880.7) pays all restored logarithms and leaves `L^{-A}`.  Summing the physical one-count envelopes gives (880.9).

Combining this with G835's already-proved contour remainder yields:

> **G880 long-k matched-corridor theorem.**  For every fixed `A>0`, all smooth matched-long H4 cells satisfying both the G835 actual-conductor/length corridor and
> \[
> K\ge \sqrt{q_*}(1+\log q_*)L^{B_A}
> \]
> have complete matched contribution `O_A(XY L^{-A})`.

This is a genuine deletion of a nontrivial part of the previously surviving matched residue.

---

## 7. The irreducible short-k residue

After the long-`k` deletion, define

\[
\mathfrak R_{\rm short}^{*}(A)
\]

to be (880.3) restricted to physical factor cells satisfying

\[
K<K_A(q_*).
\tag{880.29}
\]

This is the smallest surviving matched residue isolated by G880 inside the G835 corridor.

It has the exact signed structure

\[
\boxed{
\sum_{k<K_A(q_*)}
\chi_*(k)(\log k)k^{-\beta_*}
\mathcal A_{N,\chi_*,A}(k),
}
\tag{880.30}
\]

where `mathcal A` is the complete target-sharing/affine smooth coefficient obtained from the `h,v,x,lambda` sum and integrals in (880.3).  It retains

- `sigma(r_h^*)` and the exact `r_h^*=1,2` parity state;
- the live `mu(t_h)` sign;
- `chi_*(-B/t_h)`;
- `Gamma_{h,*}(beta_*)` and `G_C(beta_*)`;
- all literal affine endpoints and one-count/factor/ratio localizers.

No sign has been dropped in writing (880.30).

The short range cannot be deleted by the same one-dimensional character-sum argument.  An interval of length one can have character sum of modulus `1`, so bounded-variation character orthogonality alone has no uniform negative logarithm when the support contains only a few `k` values.  G552 already certified that H4 does not uniformly force the physical `K` scale to exceed a Pólya--Vinogradov threshold.

Hence a successor theorem must use **new correlation of the short `k` variable with the full coefficient `mathcal A(k)`**, not merely a stronger scalar bound for `L'(beta_*-2itau,chi_*)`.

---

## 8. Why the other requested mechanisms do not finish the short residue

### 8.1 Target-sharing recombination

Hostile-certified Route288 proves that the complete bare target-sharing outer arithmetic retains a nonzero `E/L(s,chi_*)` direction on the coherent branch.  Frozen G732 additionally proves `G_C(beta_*)>0`.  Thus target sharing does not supply an algebraic zero at the exceptional pole.

### 8.2 `mu(t_h)` and shared-prime transfers

Frozen G693 proves that the natural shared-prime transfer between `h` and `t_h` is sign-preserving after the complete arithmetic character factors are included.  The visible sign change of `mu(t_h)` alone is not an admissible sign-reversing involution.

### 8.3 Material `tau`

The apparent phase `(h t_h)^{-i tau}` does not create an independent `h`-oscillation.  Equation (880.17) shows exactly where it goes: together with the derivative's `k^{2itau}` and `M_h^{-itau}` it reconstructs the physical ratio `k/E_phys`.  Spending it separately would double-count the same oscillation.

### 8.4 Conductor or spectral averaging

For one fixed adversarial target, Landau--Page synchronization leaves at most one primitive real exceptional character `chi_*`.  There is therefore no honest family of exceptional conductors over which G880 may average while retaining the fixed-`N` quantifier.  Imprimitive lift/mask labels are finite local corrections and cannot be reinterpreted as a new independent exceptional spectrum.

### 8.5 Bounded reciprocal derivative

The bound `1/L'(beta_*,chi_*) << 1` remains useful only as scalar control.  The actual cancellation in G880 comes from recovering `chi_*(k)` **before positivity**.  Replacing the derivative by its absolute polylogarithmic bound destroys precisely this information.

---

## 9. What remains outside the G835 corridor

G880 does not alter the two older exceptional walls outside the actual-conductor corridor:

1. short/finitely localized `v`, where no legal third continuous pole is available;
2. high actual conductor relative to physical `v` length, where the G784/G835 contour displacement cannot pay the requested logarithm.

The new theorem applies only after the G784/G835 third residue has been legally extracted.

Thus the matched-long frontier is now:

1. **G835 corridor + long `k`: deleted to arbitrary fixed logarithmic precision by G880;**
2. **G835 corridor + short `k`: explicit residue (880.30), open;**
3. **outside G835 corridor: previous short-`v` / high-conductor walls remain.**

---

## 10. Diagnostic checker

`outputs/G880/checker.py` is dependency-free and checks:

1. the exact phase identity
   \[
   k^{2i\tau}(gM)^{-i\tau}
   =e^{i\tau\log(k^2/(gM))};
   \]
2. the physical ratio identity
   \[
   \log(k/E_{phys})=\log(k^2/(gM));
   \]
3. the `d tau/(2pi)` Fourier normalization on a Gaussian test profile;
4. finite quadratic-character interval sums for small prime conductors against the deliberately loose Pólya--Vinogradov envelope.

Observed output:

```text
G880 checker PASS
max phase identity error: 7.850e-16
max physical ratio identity error: 0.000e+00
max Gaussian inverse error: 6.029e-14
max finite PV/bound ratio: 0.171383
Finite checks are diagnostic only; RESULT.md contains the exact proofs.
```

The computation is diagnostic only.  The character-sum lemma and residue reconstruction are proved symbolically above.

---

## 11. Claim-status ledger

| Claim | G880 status |
|---|---|
| corrected matched third residue | frozen G732/G784 input |
| aggregate contour remainder on G835 corridor | frozen G835 input |
| `mu(hv)mu(g_h)=mu(v)mu(t_h)` chronology | frozen hostile-certified input |
| shifted derivative is merely a harmless scalar | **REPAIRED: it contains recoverable physical `k` cancellation** |
| derivative-to-`k` inverse formula (880.3) | **PROVED** |
| Fourier coordinate equals literal `log(k/E_phys)` | **PROVED EXACTLY** |
| weighted Pólya--Vinogradov bound | **PROVED INTERNALLY** |
| long-`k` matched residue deletion | **PROVED COMPONENT THEOREM** |
| threshold | `K >= sqrt(q_*)(1+log q_*) L^{B_A}` |
| long-`k` full corridor contribution | `O_A(XY L^{-A})` |
| surviving corridor residue | **short `K<K_A(q_*)` only** |
| target-sharing exact annihilation | **NO** |
| reuse of `mu(h)` or consumed Möbius sign | **NO / forbidden** |
| independent `g_h^{-itau}` cancellation | **NO; it reconstructs physical ratio** |
| honest exceptional-conductor average at fixed `N` | **NO** |
| short-`k` residue deleted | **OPEN** |
| short-`v` / high-conductor branches | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ede8c2cce48bc3258c5541b8171e26e7735dc5f3eccc20b8bb656177f8cbfb5e  tasks/G880.md
17b43ed63e971b035700aa5b0b53adf3e81b5bb7b9e4230319f242cfc473ac6d  outputs/G539/RESULT.md
405ea4596ce9363829ee95174c141d8b79cbe2bca9d0fd152a8154d0553a5194  outputs/G552/RESULT.md
bdbcca9064dca723e191b39efb13fd87ea03e93ec53d4ed8dbcc9146a3525e06  outputs/G595/RESULT.md
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  outputs/G609/RESULT.md
7712f08df2e6529fd14aa52474a61fc610868db8fab99393171117d0c36a1b68  outputs/G693/RESULT.md
c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371  outputs/G716/RESULT.md
21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258  outputs/G732/RESULT.md
47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e  outputs/G784/RESULT.md
61af066b479849ed8c22f69e3b55557900a7d6b2c9916193629f3dbd78f3aa8a  outputs/G835/RESULT.md
cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89  synthesis/PARENT_ROUTE_288_hostile_certified_H4_full_coherent_outer_E_over_L_pole.md
9dfb4367ccd595c794e3b9440a60c71563c1c8bbad3dcbc86840a0033c1f6cd6  outputs/G880/checker.py
```

No Lean/lake command was used.  No target averaging was used.  No push was performed.  G880 writes only under `outputs/G880`.

## Bottom line

G784/G835 made the matched third residue legal.  G880 now uses that legality to recover information that the scalar derivative bound had hidden:

\[
L'(\beta_*-2i\tau,\chi_*)
\quad\Longleftrightarrow\quad
\chi_*(k)\log k
\text{ on the literal physical ratio cell}.
\]

After exact Fourier inversion, the explicit phases combine to

\[
\left(\frac{k}{E_{\rm phys}}\right)^{i\tau},
\]

so an elementary primitive-character estimate gives the true cancellation factor

\[
\frac{\sqrt{q_*}(1+\log q_*)}{K}.
\]

Therefore every G835-corridor cell with sufficiently long `k` is now arbitrary-logarithmically negligible.  The surviving corridor obstruction is sharply reduced to

\[
\boxed{
K<\sqrt{q_*}(1+\log q_*)L^{B_A},
}
\]

a subpower short-`k` exceptional residue carrying the full target-sharing coefficient.  No existing sign or local factor annihilates that residue.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
