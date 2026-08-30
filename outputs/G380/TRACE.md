# G380 TRACE — blind hostile duplicate of direct FS Lemma-2.4 signed-residual collar

Status of this section: **BLIND PROVISIONAL DERIVATION, WRITTEN BEFORE READING G377.**

I have not read `outputs/G377/RESULT.md` or `outputs/G377/TRACE.md` at the time this provisional derivation is frozen into this TRACE.

Goldbach remains OPEN.

## 0. Protocol / source provenance

Read independently before the derivation:

- `00_RESEARCH_PROTOCOL.md`, SHA256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G380.md`, SHA256 `5AF10AD8D16515B46E3C3E9D1C74FB2B8EF4BD8DA32538DFC8C8158BA2BCF4F3`.
- Route125, SHA256 `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`.
- Route135, SHA256 `024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153`.
- Route139, SHA256 `096EEB94449089ADEC2FFC89EA3D6BB668AC3173B875E4A4B8CFD05FEF0D9284`.
- Route143, SHA256 `4732DD05FD1855BC1EDE46A6A1ED5A10A8A992F1318A6E3B10FA56E6C453835B`.
- Route146, SHA256 `4EB7DB6D5BC2797A7943B3E6583C537F444C19FE9B583CE12BC1B755C3242853`.
- Primary source: E. Fouvry and I. E. Shparlinski, *A ternary quadratic form over primes* (2011), cached PDF `outputs/G355/sources/fouvry_shparlinski_2011.pdf`, SHA256 `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`. This is a primary-source PDF file only; no sibling RESULT/TRACE was read. A fresh `pdftotext -layout` extraction was created under `outputs/G380/fouvry_shparlinski_2011.txt`, SHA256 `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`. Printed pp. 294–296 were also rendered and visually checked.

No Lean/lake command was run. No push was performed.

## 1. Primary FS statements, read literally

On printed p. 294 FS define

\[
\mathfrak S(a,q,\boldsymbol\beta,L,M,(M_\ell))
:=\sum_{\substack{1\le \ell\le L\\(\ell,q)=1}}
\left|\sum_{\substack{1\le m\le M_\ell\\(m,q)=1}}
\beta_m\,e\!\left(\frac{a\,\bar\ell\,\bar m}{q}\right)\right|,
\]

where `(a,q)=1`, `1<=M_ell<=M`, and `||beta||_infty` is finite.

FS Lemma 2.3 (printed p. 294) says, for every fixed epsilon>0,

\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
\tag{FS2.3}
\]

FS Lemma 2.4 (printed p. 295), under the crucial extra hypotheses

\[
L,M\le q,
\]

gives

\[
\mathfrak S
\ll \|\beta\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
\tag{FS2.4}
\]

FS Corollary 2.6 (printed pp. 295–296), obtained by using only the **last** estimate in Lemma 2.4 plus Lemma 2.3, states for `L,M<=Q`

\[
\sum_{q\sim Q}\max_{(a,q)=1}\mathfrak S(a,q,\boldsymbol\beta,L,M,(M_\ell))
\ll \|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
\tag{FS2.6}
\]

The point relevant to G380 is that the **second** estimate in Lemma 2.4 gives an additional asymmetric averaged bound not recorded in Corollary 2.6.

## 2. Exact Route125 primitive squarefree prime-peel normalization

Route125 starts from the exact logarithmically lifted block

\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]

Route139's exact squarefree peel, on the primitive squarefree layer, writes `m=rp`, with `p` a genuine prime divisor and `(p,r)=1`, and produces the signed residual coefficient `kappa(r)` before any arbitrary-coefficient compression.

For this blind audit I normalize the component by

\[
A=N^{1/2},\qquad M_0=N^\beta,
\qquad p\asymp P=N^\tau,
\qquad r\asymp R=N^\rho,
\qquad \rho=\beta-\tau.
\]

Here `M_0` denotes the original Route125 inverse-variable scale `m=rp`; to avoid conflict with FS notation I call the FS inner length `R` below.

On the primitive gcd layer `(a,rp)=1`, Poisson in the smooth `f` variable has prefactor

\[
\frac{N}{AM_0}=N^{1/2-\beta}
\]

and material nonzero frequency length

\[
H\asymp \frac{AM_0}{N}=N^{\beta-1/2}.
\]

Thus restoring all material frequencies costs exactly the reciprocal factor:

\[
\frac{N}{AM_0}\,H=N^{o(1)}
\]

(up to the already-audited smooth/dyadic/logarithmic factors). The theorem-facing phase for one material frequency `h` is

\[
e_q(K_h\overline{pr}),\qquad q=a\asymp Q=N^{1/2},
\]

with `K_h` containing the fixed adversarial target `N` and the Poisson frequency. This is literally the FS reciprocal-product phase.

Therefore the natural FS identification is

\[
Q=N^{1/2},\qquad L=P=N^\tau,
\qquad M_{FS}=R=N^{\beta-\tau},
\qquad \beta_m=\kappa(m)\,1_{m\ \mathrm{squarefree}}\times(\text{bounded smooth factors}).
\tag{map}
\]

Since on squarefree support `|kappa(r)|=2^{omega(r)}<=tau(r)=R^{o(1)}`, the FS `l_infty` coefficient cost is subpower and is absorbed by a fixed power margin.

## 3. Why the prime may be enlarged only after the inner signed sum

For one fixed `(q,h)` and one dyadic prime block, set schematically

\[
I_p=\sum_{r\sim R}\kappa(r)w(r,p,q,h)
 e_q(K_h\overline{pr}).
\]

The legal order is

\[
\left|\sum_{p\sim P\atop p\ \mathrm{prime}} c_p I_p\right|
\le \sum_{p\sim P\atop p\ \mathrm{prime}}|I_p|
\le \sum_{\ell\le 2P}|I_\ell|,
\]

with bounded outer smooth/log weights `c_p` suppressed after the absolute value. Thus the `kappa(r)` signs survive inside the FS inner sum. Enlarging primes before the inner sum or taking absolute values in `r` would destroy the mechanism and revert to Route143's black-box residual restoration.

A dyadic lower cutoff in `r` is implemented by setting the arbitrary coefficient `beta_r` to zero outside the desired dyadic interval. Coupled product cutoffs may be represented by the allowed variable prefix `M_ell`; FS Lemma 2.4 explicitly permits an arbitrary sequence `1<=M_ell<=M`. Smooth cutoffs are handled by Abel/partial summation, and the Route125 logarithmic denominators are already separable by the audited Mellin/tensor device. These operations cost at most `N^{o(1)}` families.

The direct pointwise Lemma 2.4 bound depends on the coefficient sequence only through `||beta||_infty`; hence after tensor separation the bounded coefficient may depend on fixed outer parameters `(q,h)` without invalidating the subsequent summation of the pointwise inequality. The `J_K(q)` terms themselves are coefficient-independent.

## 4. Blind derivation: averaged second branch of Lemma 2.4

Use

\[
q^{1/4}L^{3/4}J_M(q)^{1/4}.
\]

Summing `q~Q`, Hölder gives

\[
\sum_{q\sim Q}J_M(q)^{1/4}
\le Q^{3/4}\left(\sum_{q\sim Q}J_M(q)\right)^{1/4}.
\]

By Lemma 2.3,

\[
\sum_{q\sim Q}\max_{(a,q)=1}\mathfrak S
\ll N^{o(1)}Q L^{3/4}(M^2Q+M^4)^{1/4}.
\]

Using `(X+Y)^{1/4}<=X^{1/4}+Y^{1/4}` yields

\[
\boxed{
\ll N^{o(1)}
\left(Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M\right).
}
\tag{B2}
\]

Substitute `Q=N^{1/2}`, `L=N^tau`, `M=N^{beta-tau}`. The two exponents are

\[
E_{2,1}=\frac58+\frac34\tau+\frac12(\beta-\tau)
=\frac58+\frac12\beta+\frac14\tau,
\]

\[
E_{2,2}=\frac12+\frac34\tau+(\beta-\tau)
=\frac12+\beta-\frac14\tau.
\]

Both are `<1` by fixed margin exactly when

\[
\boxed{
4\beta-2<\tau<\frac32-2\beta.
}
\tag{I2}
\]

More precisely the fixed power saving is

\[
\frac14\min\left\{\tau-(4\beta-2),\ \frac32-2\beta-\tau\right\}
\]

before harmless `N^{o(1)}` losses.

## 5. Blind derivation: averaged third branch / Corollary-2.6 orientation

Using the third estimate

\[
q^{1/4}M^{3/4}J_L(q)^{1/4}
\]

in exactly the same way gives

\[
\boxed{
\sum_{q\sim Q}\max\mathfrak S
\ll N^{o(1)}
\left(Q^{5/4}M^{3/4}L^{1/2}+QM^{3/4}L\right).
}
\tag{B3}
\]

This is the orientation printed as Corollary 2.6. Its two exponents are

\[
E_{3,1}=\frac58+\frac34(\beta-\tau)+\frac12\tau
=\frac58+\frac34\beta-\frac14\tau,
\]

\[
E_{3,2}=\frac12+\frac34(\beta-\tau)+\tau
=\frac12+\frac34\beta+\frac14\tau.
\]

Both are `<1` by fixed margin exactly when

\[
\boxed{
3\beta-\frac32<\tau<2-3\beta.
}
\tag{I3}
\]

The fixed saving is

\[
\frac14\min\left\{\tau-(3\beta-3/2),\ 2-3\beta-\tau\right\}.
\]

Thus the two candidate windows stated in G380 are recovered **after**, not before, the blind source derivation.

## 6. The first `min` branch does not add a third collar

For completeness, use the first FS branch and Hölder with exponents `8,8,4/3`:

\[
\sum_{q\sim Q}q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8}
\]

\[
\ll N^{o(1)}Q^{7/8}L^{1/2}M^{1/2}
(L^2Q+L^4)^{1/8}(M^2Q+M^4)^{1/8}.
\]

Expanding the two positive binomials gives four monomials with N-exponents

\[
\frac9{16}+\frac34\beta,
\quad
\frac12+\frac34\beta+\frac14\tau,
\quad
\frac12+\beta-\frac14\tau,
\quad
\frac7{16}+\beta.
\]

All four are `<1` only inside

\[
\beta<\frac9{16},\qquad 4\beta-2<\tau<2-3\beta,
\]

which is a subset of the overlap of `(I2)` and `(I3)`. Hence the first branch adds no new exponent region.

## 7. Exact blind region

For the H5 exterior one has `beta>1/2`. Both windows `(I2)` and `(I3)` are nonempty iff

\[
\boxed{\beta<\frac7{12}.}
\]

For every fixed-margin point

\[
\boxed{
\frac12<\beta<\frac7{12},\qquad
\tau\in
\left(3\beta-\frac32,\,2-3\beta\right)
\cup
\left(4\beta-2,\,\frac32-2\beta\right),
}
\tag{REGION}
\]

the primitive signed-residual FS component has a fixed power saving after the complete material-frequency restoration.

The source condition `L,M<=q` becomes

\[
\tau\le\frac12,\qquad \beta-\tau\le\frac12.
\]

For `beta>1/2`, either open window in `(REGION)` automatically gives the strict versions

\[
\tau<\frac12,\qquad \tau>\beta-\frac12,
\]

so the FS length hypotheses hold with fixed margin whenever the collar inequalities do.

Geometry of the union:

- If `1/2<beta<4/7`, the two open windows overlap and the union is essentially one continuous collar from `3beta-3/2` to `3/2-2beta` (with all claims interpreted with fixed margins).
- At `beta=4/7`, the windows touch at `tau=2/7`, but that common boundary itself has no fixed saving.
- If `4/7<beta<7/12`, two disjoint collars remain, one collapsing toward `tau=1/4` and one toward `tau=1/3` as `beta->7/12-`.

Examples from exact rational arithmetic:

- `beta=10/19`: `I3=(3/38,8/19)`, `I2=(2/19,17/38)`.
- `beta=13/24`: `I3=(1/8,3/8)`, `I2=(1/6,5/12)`.
- `beta=4/7`: `I3=(3/14,2/7)`, `I2=(2/7,5/14)`.

Thus the direct signed-residual use of Lemma 2.4 reaches genuinely beyond the Route143 `beta<13/24` upper/giant-prime component: it has nonempty lower-prime component cells all the way to `beta<7/12`, but it is not a whole-strip theorem.

## 8. `p | r` audit

The squarefree prime peel has `(p,r)=1`. FS Lemma 2.4 does not contain an `(ell,m)=1` restriction, so one must not silently erase this condition.

For prime `p`, write the desired inner sum as the unrestricted FS inner sum minus the added sector `p|r`. After the inner signed sum has been preserved, the added sector may be bounded trivially. On one `(q,h)` family its number of `(p,r)` pairs is

\[
\sum_{p\sim P}\frac{R}{p}\ll R N^{o(1)}.
\]

After summing `q~Q` and restoring the Poisson prefactor/frequency pair, the error is

\[
\ll N^{1/2+\beta-\tau+o(1)}.
\]

It is fixed-power small precisely when

\[
\tau>\beta-\frac12,
\]

which, as noted above, is automatic with fixed margin throughout `(REGION)`. Thus the missing `(p,r)=1` condition is repairable and does not shrink the two FS windows.

## 9. Smooth/tensor weights, `M_ell`, dyadic and logarithmic losses

- Outer prime dyadic restriction: after `|inner signed sum|` is formed, `sum_{p~P, prime}` is bounded by `sum_{ell<=2P}`. Extra integers and `ell<P` only enlarge a nonnegative outer sum; no prime cancellation is assumed.
- Inner dyadic restriction: encode it in the arbitrary coefficient by setting `beta_m=0` off the dyadic residual interval.
- Product/endpoint cutoff: FS explicitly allows `M_ell` depending on the outer variable. This matches a cutoff of the form `r<=C/p` after the usual dyadic separation. A lower endpoint is handled by coefficient support/difference of prefixes.
- Smooth coupled weights and Route125 denominators: Mellin/Fourier tensor separation or Abel summation gives polylog/subpower family count; no positive power of N is introduced.
- `log p`, `log b`, `log f`, and the two logarithmic denominators from the exact lift/peel contribute only powers of `log N` on a fixed dyadic cell.
- The prime-peel identity has only `O(log N)` prime dyadic blocks, again subpower.

Therefore any fixed positive exponent margin in `(REGION)` survives complete dyadic/log/tensor restoration.

## 10. Primitive numerator and fixed-N quantifier

FS Lemma 2.4 requires the phase numerator to be primitive modulo q. On the Route125 primitive inverse-variable layer `(q,pr)=1`, this is an **additional** condition on the Poisson numerator:

\[
(K_h,q)=1,
\]

with `K_h` containing the fixed target `N` and frequency `h`.

On this primitive-numerator component, FS is uniform in the numerator and in fact allows taking `max_(a,q)=1`, so the theorem does **not** average over N. The prescribed even `N` stays fixed throughout. This is a valid every-fixed-N component estimate.

If `D=(K_h,q)>1`, one can formally descend the phase to modulus `q/D`, but then the source hypotheses `L,M<=q/D` need not remain true uniformly, and the descended modulus family no longer sits automatically in one `Q=N^{1/2}` dyadic block. I therefore **do not** include nonprimitive frequencies in the blind positive statement. They require separate gcd/descent anatomy. This is one reason the result must remain a component lemma.

## 11. Reproducible exact checker

`outputs/G380/check_fs_collar.py` (final SHA256 `3FF8DE5E96E8683A92C979FDCE4A7F3787A7F834920CA9B659F7D7DBD2661010`) uses exact rational arithmetic to:

1. reconstruct all branch exponents;
2. verify the two candidate windows are exactly equivalent to the corresponding pair of exponents being `<1`;
3. verify structural `L,M<=Q` and the `p|r` error condition throughout sampled interior points;
4. verify the first FS branch never produces a point outside the union of the two windows.

The checker completed successfully.

## 12. BLIND PROVISIONAL VERDICT

**PROVISIONAL POSITIVE COMPONENT LEMMA.**

For the primitive squarefree Route125 peeled-prime family at `A~N^(1/2)`, keeping the signed residual `kappa(r)` as the inner arbitrary coefficient of Fouvry–Shparlinski Lemma 2.4 and taking the peeled prime as the outer variable does produce a genuine fixed-power collar. The exact blind exponent region is `(REGION)` above, with the second FS `min` branch furnishing a collar absent from the printed Corollary 2.6.

This conclusion survives the literal `L,M<=q` conditions, variable cutoffs, smooth/tensor separation, material-frequency restoration, the `(p,r)=1` correction, dyadic/log losses, and fixed adversarial N on the **primitive-numerator component**.

It does **not** prove a whole `beta<7/12` H5 strip, a complete prime-peel anatomy, or the full Route125 box. In particular the nonprimitive numerator frequencies, cells outside the two tau windows, squarepart/gcd layers not included in this normalization, and all recombination issues remain outside this provisional lemma.

Goldbach remains OPEN.

## 13. Post-blind comparison with G377

Only after Sections 0–12 above had been written did I read `outputs/G377/TRACE.md` and `RESULT.md`.

G377 is strongly concordant with the blind G380 derivation. It independently obtains the same source map `(ell,m)=(p,r)`, the same two asymmetric averaged branches, the same exact root-scale windows

\[
3\beta-\frac32<\tau<2-3\beta,
\qquad
4\beta-2<\tau<\frac32-2\beta,
\]

and the same common ceiling `beta<7/12`. It also independently finds that the first FS branch adds no cells, that the `p|r` correction costs `QR`, and that nonprimitive numerator descent cannot simply be imported because the descended modulus may become shorter than `P` or `R`.

The exact G377 RESULT hash read after unblinding is

`821644D6DC4EED3B9A2D7F063E3FE60E9918BCAEE25D7E5FE6557315C342E997`.

One useful precision from the comparison is that on the primitive root layer the source numerator condition may be written explicitly as

\[
(N,q)=1,\qquad (h,q)=1,
\]

which is equivalent to the compact condition `(Nh,q)=1` used above. This confirms that the fixed-N quantifier is legal: FS maximizes over the primitive numerator, while N itself is never averaged.

G377 additionally combines the component with Baker/Route143 to describe larger anatomy coverage. G380 deliberately does **not** promote that combination, because its task explicitly forbids upgrading the component to an anatomy or whole-strip theorem. The G380 final statement remains the direct FS signed-residual component only.

No contradiction or new fatal bookkeeping defect was found in the post-blind comparison. The duplicate therefore supplies independent hostile confirmation of the same component interface.

## 14. General-alpha check (normalization audit only)

Keeping `Q=A=N^alpha`, `P=N^tau`, `R=N^(beta-tau)`, the third FS branch gives

\[
E_{3,1}=\frac54\alpha+\frac34\beta-\frac14\tau,
\qquad
E_{3,2}=\alpha+\frac34\beta+\frac14\tau,
\]

hence

\[
5\alpha+3\beta-4<\tau<4-4\alpha-3\beta.
\]

The second branch gives

\[
E_{2,1}=\frac54\alpha+\frac12\beta+\frac14\tau,
\qquad
E_{2,2}=\alpha+\beta-\frac14\tau,
\]

hence

\[
4\alpha+4\beta-4<\tau<4-5\alpha-2\beta.
\]

Both intervals have the same nonemptiness condition

\[
9\alpha+6\beta<8.
\]

At `alpha=1/2` these specialize exactly to the two blind G380 windows and `beta<7/12`. This general-alpha reconstruction is only a consistency check on the Route125 normalization, not an additional claimed route.

## Freeze / scope completion record

- RESULT.md is frozen read-only.
- Frozen SHA-256: $h.
- Sidecar: RESULT.sha256.
- Exact rational checker rerun before freeze and passed.
- Final validation is scoped to outputs/G380; no Lean/lake and no push were run.
