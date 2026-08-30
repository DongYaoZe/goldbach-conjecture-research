# G497 RESULT — signed M1 covariance: exact current-theorem gap and primitive-conductor reduction

Date: 2026-08-30  
Durable child: `goldbach-g497-260830`  
Logical session: `s_478d9b2a15f191d350a00d5a`

## Verdict

**NO CURRENT-THEOREM SUBCRITICAL COVARIANCE, BUT THE HARD SIGNED SECTOR IS SHARPENED SUBSTANTIALLY.**

For Route207's exact nonresonant M1 covariance

\[
\mathcal D_{nr}
=
\sum_{q\asymp Q}\mu(q)
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
\Delta_q(a)B_q(a),
\qquad Q=N^{1/2},
\tag{1}
\]

with

\[
M=PT_1T_2=N^\beta,
\quad H=M/Q,
\quad K=H/T_2=PT_1/Q,
\quad \frac47<\beta<\frac7{12},
\tag{2}
\]

none of the audited published inputs through 2026-08-30 gives

\[
\mathcal D_{nr}\ll Q^2H K^{-\eta}N^{o(1)}
\tag{3}
\]

for any fixed `eta>0`, nor the arbitrary-log analogue required when `K=N^{o(1)}`.

The exact Route207 positive-moment bound remains

\[
\boxed{\mathcal D_{nr}\ll Q^2H N^{o(1)}=QM N^{o(1)}}.
\tag{4}
\]

After the Poisson prefactor `H^{-1}`, (4) is the critical scale `Q^2=N`.

G497 nevertheless proves four useful structural facts.

1. A **source-legal linear Möbius inverse-sum theorem for the actual composite reciprocal modulus exists** (Korolev 2018, Theorem 1), but after restoring the full `(m,h)` family it is worse than (4) by a fixed power `H`, up to logarithms. Thus a pointwise `mu(q)` theorem is not automatically a covariance theorem.
2. Completing the Möbius sum to complete Kloosterman sums has exact dual cost `sqrt(H)` in the natural `L^2` normalization; arbitrary-log Davenport cancellation of the additive Fourier coefficients does not survive the complete-frequency restoration.
3. Wright's fixed-denominator-factor theorem cannot cross the critical covariance. After restoring the fixed-factor family, its first displayed term exceeds (4) by
   \[
   \boxed{Q^{(7u+5r-1)/8}},
   \qquad H=Q^u,\ R=Q^r,
   \tag{5}
   \]
   which is strictly larger than 1 on every strict M1 cell because `u>1/7` and `r>=0`.
4. In the Gauss-character formulation, the outer Möbius sign exactly cancels the Möbius factor in **imprimitive** Gauss sums, but the **primitive full-conductor sector retains the hard signed factor**. Standard character large-sieve/Hölder treatment of that sector is exactly critical. Hence the sharpest character-theoretic missing theorem is a primitive full-conductor signed large-values estimate, not a better separate fourth moment.

No Goldbach conclusion follows. **Goldbach remains OPEN.**

---

## 1. Exact Route207 scale

Write all powers relative to `Q=N^(1/2)`:

\[
H=Q^u,
\qquad
M=Q^{1+u},
\qquad
u:=2\beta-1=u.
\]

Since

\[
\frac47<\beta<\frac7{12},
\]

we have the strict interval

\[
\boxed{\frac17<u<\frac16.}
\tag{6}
\]

On the live `K>=1` packet put

\[
K=Q^v,
\qquad 0\le v\le u.
\]

Then

\[
T_2=Q^{u-v},
\quad
X=PT_1=QK=Q^{1+v},
\quad
Y=HT_2=Q^{2u-v},
\tag{7}
\]

and Route207's exact identity `XY=QH^2` gives the critical raw target

\[
\boxed{Q^2H=QM=Q^{2+u}.}
\tag{8}
\]

The task asks for any extra `K^{-eta}` on fixed-power `K>1`, or arbitrary logarithmic saving when `K` is only subpower.

---

## 2. Reciprocity and the linear Möbius inverse sum

For

\[
m=pt_1t_2\asymp M
\]

additive reciprocity gives exactly

\[
 e_q(Nh\overline m)
 =e_m(-Nh\overline q)
  e\!\left(\frac{Nh}{qm}\right).
\tag{9}
\]

Because `N/(qm)\asymp1/H`, the final factor is a smooth `h/H` weight. The signed theorem-facing inner sum for one fixed `(m,h)` is therefore of the shape

\[
\mathcal K_{m,h}
=
\sum_{q\asymp Q}\mu(q)W_{m,h}(q)
 e_m(-Nh\bar q).
\tag{10}
\]

### Korolev 2018, Theorem 1

M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, proves for arbitrary sufficiently large integer modulus `c`, every multiplicative `|f|<=1`, and

\[
c^{1/2+\varepsilon}\ll x\le c,
\]

that

\[
\sum_{n\le x}^{(n,c)=1}
 f(n)e_c(an^{-1}+bn)
\ll
x\frac{\log\log c}{\varepsilon\log c}.
\tag{11}
\]

In G497,

\[
Q=M^\rho,
\qquad
\rho=\frac{1}{2\beta}
=rac1{1+u},
\qquad
\boxed{\frac67<\rho<\frac78.}
\tag{12}
\]

Thus (11) is comfortably in range on the favorable primitive-numerator subpacket `(Nh,m)=1`, and smooth dyadic weights follow by partial summation. It yields

\[
\mathcal K_{m,h}
\ll Q\frac{\log\log M}{\log M}.
\tag{13}
\]

This is a genuine use of the surviving `mu(q)` sign.

### Why it does not attach to Route207's critical covariance

If (13) is used pointwise and the `m` and `h` families are then restored absolutely, even the power-level count gives

\[
MH\cdot Q\frac{\log\log M}{\log M}
=
QMH\frac{\log\log M}{\log M}.
\tag{14}
\]

But the Route207 critical scale is only `QM`. The ratio is

\[
\boxed{H\frac{\log\log M}{\log M}.}
\tag{15}
\]

Now

\[
H=M^\lambda,
\qquad
\lambda=rac{u}{1+u}=1-\frac1{2\beta},
\qquad
\boxed{\frac18<\lambda<\frac17.}
\tag{16}
\]

Therefore (15) is a fixed-power loss. Prime support in `m=pt_1t_2` changes only logarithms.

This quantifies an important component-vs-whole distinction:

> A pointwise reciprocal theorem used after triangle restoration must save at least one whole factor `H=M^lambda`, with `1/8<lambda<1/7`, merely to reach the already-known critical covariance.

To prove (3) by this pointwise architecture one would need roughly

\[
\boxed{
\mathcal K_{m,h}
\ll
\frac{Q}{H}K^{-\eta}N^{o(1)}
}
\tag{17}
\]

for fixed-power `K`, or `Q/(H log^A N)` in the arbitrary-log regime. Thus **an arbitrary small pointwise power saving is not enough**; the statement “any `K^{-eta}` suffices” applies only to a theorem which already preserves the Route207 covariance/operator normalization.

### Korolev's power-saving prime-modulus theorem does not repair this

Korolev Theorem 5 gives a power saving for

\[
\sum_{n\le x}\mu(n)e_p(an^{-1}+bn)
\]

when the modulus `p` is prime and `p^{1/2+eps}<=x<=p`. It does not apply to `m=pt_1t_2`, which is genuinely composite.

Trying to project to one prime factor is also source-illegal:

- every physical factor `p,t_1,t_2` is `<Q` with fixed-power margin in M1, so the q-sum length `Q` exceeds the prime modulus and violates `x<=p`;
- CRT leaves reciprocal phases modulo the other factors; multiplicative Fourier expansion of those phases twists `mu(q)` by characters, while Korolev's power theorem is stated specifically for `mu`, not arbitrary `mu chi`.

The general multiplicative Theorem 1 remains applicable to such twists, but only with logarithmic saving.

---

## 3. Completing the Möbius sum recreates the dual-length wall

For `(A,m)=1` and `(q,m)=1`, finite Fourier inversion gives the exact identity

\[
\boxed{
 e_m(A\bar q)
 =\frac1m\sum_{r\bmod m}S(r,A;m)e_m(-rq),
}
\tag{18}
\]

where

\[
S(r,A;m)=\sum_{x\bmod m}^{*}e_m(rx+A\bar x).
\]

For a q-supported coefficient `c_q`, Parseval and Kloosterman orthogonality give

\[
\sum_{r\bmod m}\left|\sum_q c_qe_m(-rq)\right|^2
=m\sum_q|c_q|^2,
\tag{19}
\]

and, for primitive `A`,

\[
\boxed{
\sum_{r\bmod m}|S(r,A;m)|^2=m\phi(m).
}
\tag{20}
\]

Since `Q<m=QH`, Cauchy in (18) gives for one fixed `(m,h)`

\[
\ll\sqrt{Q\phi(m)}
\ll \sqrt{Qm}
=Q\sqrt H.
\tag{21}
\]

So the natural `L^2` completion is worse than the trivial `Q` by `sqrt(H)`. This is exactly the dual-length phenomenon `m/Q=H` already diagnosed in G461.

One can instead invoke the classical arbitrary-log Davenport bound for the additive Fourier coefficients of `mu`; but combining an `L^infty` Fourier bound `Q log^{-A}N` with Weil and summing all `m` frequencies costs a fixed factor `m^{1/2+o(1)}`. No fixed logarithmic saving can pay this polynomial completion loss.

Hence linear additive Möbius cancellation does not transfer to the inverse phase through complete Kloosterman completion.

`checker.py` verifies (18) on 784 composite-modulus tuples and (20) in 44 primitive cases.

---

## 4. Wright fixed-factor theorem: exact no-go inequality

Wright's Theorem 2.1 treats

\[
\mathcal B(M_0,N_0,A;R)
=
\sum_{a\sim A,m\sim M_0,n\sim N_0}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\tag{22}
\]

with a fixed denominator factor `R`.

Map the reciprocal G497 phase by

\[
M_0=Q,
\qquad A=H,
\qquad nR=m_{\rm phys}\asymp M=QH,
\qquad \vartheta=-N=-Q^2.
\tag{23}
\]

Let

\[
R=Q^r,
\qquad r\ge0,
\qquad
N_0=M/R=Q^{1+u-r}.
\tag{24}
\]

After allowing the optimal logarithmic prime sparsity only as `N^{o(1)}`, the three coefficient norms contribute

\[
Q^{1+u-r/2}.
\]

The factor `(AM_0N_0)^{1/2}` contributes the same power. The explicit `R^{1/4}` in Wright and the conductor factor satisfy

\[
1+\frac{|\vartheta|A}{M_0N_0}
\asymp R,
\tag{25}
\]

so together they contribute `R^{1/2}`. Finally a source-legal use for varying physical `R` must restore the `R`-family.

The **first term alone** in Wright's parenthesis, `N_0^{-1/8}`, therefore has exponent excess over the Route207 critical scale `Q^{2+u}` equal to

\[
\boxed{
\Delta_W(u,r)
=\frac{7u+5r-1}{8}.
}
\tag{26}
\]

Because every strict M1 cell has `u>1/7`,

\[
\boxed{\Delta_W(u,r)>0\quad\text{for every }r\ge0.}
\tag{27}
\]

Even `R=1` gives

\[
\Delta_W(u,0)=\frac{7u-1}{8},
\]

rising to `1/48` as `beta->7/12`. Any nontrivial fixed factor makes the displayed obstruction larger after restoration.

Thus Wright cannot provide the requested `K^{-eta}` improvement; the theorem has already lost the short-occupancy information before the fixed-factor gain is realized.

The exact inequality (26) is exhaustively rational-grid checked in `checker.py`.

---

## 5. Completing the centered covariance gives the wrong coefficient geometry

For one `q`, Fourier-expand the centered residue distribution:

\[
\widehat\Delta_q(r)
=
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
\Delta_q(a)e_q(-ra).
\]

Then, exactly,

\[
\boxed{
\sum_a\Delta_q(a)e_q(b\bar a)
=
\frac1q\sum_{r\bmod q}
\widehat\Delta_q(r)S(r,b;q).
}
\tag{28}
\]

This is not a free transition to a current complete-Kloosterman theorem.

1. The dual coefficient `widehat Delta_q(r)` is **q-dependent**; it is the additive Fourier transform of the centered semiprime/product residue distribution for that exact modulus.
2. Its dual support is the full `r mod q` family. Centering deletes `r=0` but does not shorten the remaining interval.
3. Expanding `widehat Delta_q` back in its definition turns (28) exactly back into the original reciprocal kernel. Completion alone has therefore not reduced dimension.

The current Blomer--Pascadi general-modulus theorem is a powerful fixed-modulus bilinear estimate for

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c),
\]

with arbitrary coefficient sequences on **fixed integer intervals**. Its balanced theorem is nontrivial for interval length between `c^(13/28+eps)` and `c^(7/12-eps)` and saves `c^{-1/32}` at square-root length. In (28), however, one dual interval has length `c=q` itself; padding the sparse second array with zeros does not change that full interval parameter. The theorem is therefore outside its useful range before the outer varying-q family is even addressed.

Standard Kuznetsov dispersion has the same architectural mismatch: it naturally averages `S(m,n;c)` against a smooth scalar modulus weight and coefficient sequences independent of the varying modulus. G497 instead has both the nonsmooth `mu(q)` and the q-dependent full dual array `widehat Delta_q`. No audited spectral theorem accepts this complete package.

A current literature search on 2026-08-30, including the newly published Pascadi composite-modulus work and Blomer--Pascadi 2026, found no source-legal theorem that repairs this coefficient-interface mismatch.

---

## 6. Exact Gauss-conductor cancellation: the hard sign moves to primitive conductor

On the primitive numerator sector, multiplicative Fourier inversion gives the nonprincipal character representation used in G461. The important new observation is what happens to the outer `mu(q)` after conductor decomposition.

Let `q=fd` be squarefree with `(f,d)=1`, and let a character `chi mod q` be induced from a primitive `psi mod f`. Direct CRT gives

\[
\boxed{
\tau_q(\chi)
=\mu(d)\psi(d)\tau_f(\psi).
}
\tag{29}
\]

Indeed the Gauss sum splits into a primitive Gauss sum modulo `f` and the Ramanujan sum modulo `d`.

Since

\[
\mu(q)=\mu(f)\mu(d),
\]

we obtain the exact cancellation

\[
\boxed{
\mu(q)\tau_q(\chi)
=\mu(f)\psi(d)\tau_f(\psi).
}
\tag{30}
\]

`checker.py` verifies (29)--(30) on four nontrivial squarefree induced-character examples.

This explains two phenomena at once.

### Principal character

For `f=1,d=q`, (30) is signless. This is exactly Route207's already-separated Ramanujan principal packet; outer Möbius cancellation is unavailable there.

### Primitive full conductor

For `d=1,f=q`, there is no cancellation of the hard sign:

\[
\mu(q)\tau_q(\psi)
\]

remains intact for primitive `psi mod q`.

Hence conductor decomposition can simplify imprimitive sectors but cannot eliminate the full-conductor obstruction.

After reinserting the already-controlled resonance only for the purpose of factorizing the character benchmark, standard fourth-moment character large sieves plus `|tau(psi)|=sqrt(q)` reproduce exactly the critical `Q^2H` scale. This is the same positive-moment wall as G461; the sign `mu(q)` and the phase of the Gauss sum disappear under Hölder.

Therefore the sharp character-theoretic hard core is a **primitive full-conductor signed Gauss large-values problem**, schematically

\[
\boxed{
\sum_{q\asymp Q}\frac{\mu(q)}{\phi(q)}
\sum_{\psi\bmod q}^{*}
\tau_q(\psi)\overline\psi(N)
\,P_\psi T_{1,\psi}\,\mathcal C^{nr}_{q,\psi}
}
\tag{31}
\]

where `C^{nr}` retains the exact coupled nonresonant `(h,t_2)` packet. A theorem for (31) must gain before absolute values/Hölder.

---

## 7. Sharp theorem interfaces left by G497

### A. Preferred covariance theorem

The clean target remains

\[
\boxed{
\mathcal D_{nr}
\ll Q^2H K^{-\eta}N^{o(1)}
}
\tag{32}
\]

for any `eta>0` on fixed-power `K>1`, and

\[
\boxed{
\mathcal D_{nr}
\ll_A Q^2H(\log N)^{-A}
}
\tag{33}
\]

on subpower `K`.

### B. Equivalent primitive-Gauss target

Prove the same saving for the full-conductor primitive sector (31), with the exact nonresonant coupling and all fixed-target weights retained. Standard separate character moments are too weak precisely because they erase both `mu(q)` and the Gauss phase.

### C. Post-reciprocity joint Möbius-inverse target

A useful theorem may instead act on the **whole exact `(m,h,q)` array** after (9), preserving its covariance normalization and proving a `K^{-eta}` or arbitrary-log operator saving.

If one insists on a pointwise `(m,h)` theorem followed by triangle restoration, the quantitative demand is much stronger:

\[
\boxed{
\mathcal K_{m,h}
\ll (Q/H)K^{-\eta}N^{o(1)}
}
\tag{34}
\]

or `Q/(H log^A N)`. Since `H=M^lambda` with `1/8<lambda<1/7`, this is a fixed-power Möbius inverse-sum requirement before the requested `K` gain.

### D. Spectral complete-Kloosterman target

A genuinely new dispersion theorem would have to accept

\[
\sum_{q\asymp Q}\frac{\mu(q)}q
\sum_{r\bmod q}\alpha_{q,r}
\sum_y\beta_{q,y}S(r,Ny;q),
\tag{35}
\]

where `alpha_{q,r}=widehat Delta_q(r)` is a centered **q-dependent full-frequency array** and `beta_{q,y}` is the exact nonresonant inverse-frequency packet. It must gain at the operator level rather than by applying a fixed-modulus theorem separately.

---

## 8. Attack ledger

| attack | exact G497 outcome |
|---|---|
| linear `mu(q)` inverse theorem, composite `m` | **legal but too weak**: Korolev gives `Q/log`, full restoration loses fixed-power `H` |
| Korolev prime-modulus power theorem | **wrong modulus/range**; every prime factor is shorter than the q interval and CRT creates twists |
| Davenport additive `mu` + Kloosterman completion | **no-go**: natural complete `L2` scale is `Q sqrt(H)` for one `(m,h)` |
| Bettin--Chandee / Wright after reciprocity | **no-go**; Wright first term has exact excess `(7u+5r-1)/8>0` |
| complete Kloosterman transform of centered covariance | **exact identity, wrong geometry**: q-dependent full dual array |
| current Pascadi / Blomer--Pascadi fixed-modulus inputs | **do not attach** to that varying-q full-array geometry |
| Gauss conductor decomposition | **positive structural reduction**: imprimitive Möbius factor cancels exactly |
| primitive full-conductor Gauss sector | **still critical / open**; standard Hölder erases the usable sign and phase |
| new M1 deletion from G497 | **NONE** |
| Goldbach | **OPEN** |

---

## 9. Primary-source ledger

Sources inspected directly:

1. **M. A. Korolev**, *On Kloosterman sums with multiplicative coefficients*, primary TeX SHA-256 `7FEC569881822E0EFC731E2875301E2553E3BF1D7E426C04BEB841D78F17A9E5`: Theorems 1--5, especially arbitrary-composite logarithmic Theorem 1 and prime-modulus power Theorem 5.
2. **M. A. Korolev and I. E. Shparlinski**, *Sums of algebraic trace functions twisted by arithmetic functions*, primary PDF SHA-256 `00FFDAE19F3AD7063AA4A833BBEA78BEFECD4F8DEE358E3D456EF05FF36364AC`: Theorem 2.1, logarithmic Möbius cancellation for nonexceptional trace functions at prime modulus down to `p^(1/2+eps)`.
3. **S. Bettin and V. Chandee**, *Trilinear forms with Kloosterman fractions*, primary TeX SHA-256 `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`, Theorem `thm:boundTri`.
4. **Thomas Wright**, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, primary source SHA-256 `DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`, Theorem 2.1.
5. **Valentin Blomer and Alexandru Pascadi**, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, primary TeX SHA-256 `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`, balanced and general bilinear complete-Kloosterman theorems.
6. **H. L. Montgomery and R. C. Vaughan**, *The Large Sieve*, Mathematika 20 (1973), primary PDF SHA-256 `720058876B871E8D1FEF22ACB285550A227AE9E3B1BEDAA042F6D62F3299E8B9`, Theorem 1 / equation (1.4), underlying the standard character-moment benchmark.

Project inputs:

- Route207 SHA-256 `286450F0A990335C3619918B4A381062315BF74180612D60DF69C137C95FC2BE`;
- G461 RESULT SHA-256 `EE9EB02945C0B8D10572B4890FF6EC0CF2FD51E6A52158C5B4FF3A6346B89E56`.

The G497 task packet itself has BOM/NUL formatting noise; its exact byte SHA-256 is `EDBD1900EEF84C8902234DAC4164081E0693A0455949AD8AA3DBBA26BB752E95` and it was decoded without modifying the source.

## Classification

- Route207 covariance and scale: **certified project input**;
- reciprocal/completion identities: **proved algebraically**;
- Wright exponent no-go (26): **literature-dependent theorem map + exact algebra**;
- Gauss induced-character cancellation (29)--(30): **proved algebraically**;
- Korolev attachment/no-go ledger: **literature-dependent + exact family restoration**;
- existence of a current subcritical signed covariance theorem: **not found / open**;
- G497 fixed-power or subpower M1 deletion: **none**;
- Goldbach conjecture: **OPEN**.
