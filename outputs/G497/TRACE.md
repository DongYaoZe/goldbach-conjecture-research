# G497 TRACE — subcritical signed covariance theorem for M1

Date: 2026-08-30  
Durable child: `goldbach-g497-260830`  
Logical session: `s_478d9b2a15f191d350a00d5a`  
Run: `r_74305c9fd718cecbaabc0958`

## 0. Durable/session discipline

- Started a fresh Local Shell logical session in Goal mode.
- Bound `goldbach-g497-260830` to `s_478d9b2a15f191d350a00d5a`.
- All Goldbach-workspace writes are confined to `outputs/G497/`.
- No Lean/lake command was used.
- No push was performed.
- Fixed adversarial even `N` was preserved throughout.
- No sibling blindness fence applies to G497. Neighbor task G496 is a blind audit of G461; its outputs were not read.

## 1. Task decoding and protocol

`tasks/G497.md` contains a UTF-8 BOM plus embedded NUL formatting noise. It was byte-read and decoded without modification.

Exact byte SHA-256:

`EDBD1900EEF84C8902234DAC4164081E0693A0455949AD8AA3DBBA26BB752E95`.

Decoded goal: attack Route207's exact signed M1 covariance **before** replacing it by separate positive moments. Priorities are a linear `mu(q)` theorem, reciprocity to `m=pt1t2`, complete Kloosterman/spectral dispersion with q-dependent arrays, and mixed character/Gauss large-values. Any `K^-eta` at the covariance scale suffices on fixed-power `K>1`; arbitrary-log saving is sought on subpower `K`.

Protocol SHA-256:

`67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

## 2. Exact project target reconstructed

Read Route207, SHA-256

`286450F0A990335C3619918B4A381062315BF74180612D60DF69C137C95FC2BE`,

and G461 RESULT/TRACE, RESULT SHA-256

`EE9EB02945C0B8D10572B4890FF6EC0CF2FD51E6A52158C5B4FF3A6346B89E56`.

The live centered nonresonant covariance is

\[
D_{nr}=\sum_{q\sim Q}\mu(q)\sum_{a^*}\Delta_q(a)B_q(a),
\]

with

\[
Q=N^{1/2},\quad M=PT_1T_2=N^\beta,\quad H=M/Q,
\quad K=H/T_2=PT_1/Q.
\]

The exact positive-moment benchmark is

\[
D_{nr}\ll Q^2H N^{o(1)}=QM N^{o(1)}.
\]

The Poisson factor `H^-1` sends this to `Q^2=N`, so one needs a genuine saving **at this already-centered operator scale**.

In Q-exponents put

\[
H=Q^u,\qquad M=Q^{1+u},\qquad u=2\beta-1.
\]

Then

\[
1/7<u<1/6.
\]

If `K=Q^v`, then `0<=v<=u`, `T2=Q^(u-v)`, `X=PT1=Q^(1+v)` and `Y=HT2=Q^(2u-v)`.

## 3. Primary Korolev source audit

Primary source:

`outputs/G355/sources/korolev_1610.09171.tex`, SHA-256

`7FEC569881822E0EFC731E2875301E2553E3BF1D7E426C04BEB841D78F17A9E5`.

The source is cp1251-encoded TeX. The theorem statements were decoded directly.

### Theorem 1

For arbitrary sufficiently large integer modulus `c`, multiplicative `|f|<=1`, and `c^(1/2+eps)<<x<=c`, Korolev proves

`S_c(x;f) << x loglog(c)/(eps log(c))`.

This is source-legal for the post-reciprocity G497 modulus

`c=m=pt1t2~M`, `x=Q`,

because

`Q=M^rho`, `rho=1/(2 beta) in (6/7,7/8)`.

The numerator coprimality `(Nh,m)=1` is not automatic in every exceptional state. For a negative theorem-interface result it is enough to work on the favorable primitive-numerator subpacket: even there the bound is too weak.

Smooth dyadic q weights are handled by partial summation.

### Full-family restoration

For one fixed `(m,h)` the theorem gives only `Q/log M` up to loglog. Restoring `m` and `h` absolutely gives the scale

`Q M H / log M`,

whereas Route207 has already reached `Q M`. Thus the linear theorem loses a full `H` after restoration.

Since

`H=M^lambda`, `lambda=1-1/(2 beta) in (1/8,1/7)`,

a pointwise theorem followed by triangle must save at least `H`, before any requested `K^-eta`.

This is the main component-vs-whole correction of G497.

### Power-saving prime-modulus theorem

Korolev Theorem 5 gives

`sum mu(n)e_p(a n^{-1}+bn) << x p^{-c eps^4}`

for **prime** p and `p^(1/2+eps)<=x<=p`.

It does not attach to the composite `m=pt1t2`. A CRT projection to one physical prime factor also fails the published hypotheses because every M1 factor is `<Q`, while the q-variable interval has length `Q`; moreover the remaining CRT phases create multiplicative twists, outside the theorem's literal `mu` statement.

## 4. Korolev--Shparlinski current short trace input

Primary PDF:

`outputs/G442/sources/korolev_shparlinski_1804.01337.pdf`, SHA-256

`00FFDAE19F3AD7063AA4A833BBEA78BEFECD4F8DEE358E3D456EF05FF36364AC`.

Read Theorem 2.1 directly from the primary PDF. It proves for prime p and nonexceptional bounded-conductor trace K, at `N>=p^(1/2+eps)`,

\[
\sum_{n\le N}\mu(n)K(n)
\ll \varepsilon^{-1}N\frac{\log\log p}{\log p}.
\]

This confirms that the available short-range trace-function technology is logarithmic and prime-modulus; it does not give a hidden composite-modulus covariance theorem.

## 5. Completion of the reciprocal Möbius sum

For one fixed composite modulus m and primitive A, derived exactly

\[
e_m(A\bar q)
=\frac1m\sum_{r\bmod m}S(r,A;m)e_m(-rq).
\]

Two exact second moments are

\[
\sum_r|F(r)|^2=m\sum_q|c_q|^2,
\qquad
\sum_r|S(r,A;m)|^2=m\phi(m).
\]

Thus completion plus Cauchy gives `sqrt(Qm)=Q sqrt(H)` for one `(m,h)`, worse than the trivial q-sum by `sqrt(H)`.

Using Davenport's arbitrary-log additive Möbius Fourier bound in L-infinity and Weil on the complete Kloosterman sums instead incurs an `m^(1/2+o(1))` frequency-restoration cost. A fixed logarithmic saving cannot pay this polynomial loss.

The finite checker verifies the completion identity on 784 composite-modulus triples and the Kloosterman second moment in 44 primitive cases.

## 6. Bettin--Chandee / Wright reciprocal mapping

Read primary Bettin--Chandee TeX:

`outputs/G451/sources/bettin_chandee.tex`, SHA-256

`6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.

Read Wright primary source:

`literature/wright_2604.25177_source`, SHA-256

`DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`.

Wright Theorem 2.1 is the most favorable current version for a fixed denominator factor R.

Map

- inverted variable length `M0=Q`;
- numerator-variable length `A=H`;
- physical denominator `nR~M=QH`;
- fixed target coefficient `theta=-N=-Q^2`.

Let `R=Q^r`; then `N0=M/R=Q^(1+u-r)`.

The coefficient norm product and `(AM0N0)^(1/2)` each have exponent `1+u-r/2`. The explicit `R^(1/4)` and the theorem's conductor factor contribute together `R^(1/2)`, because

`|theta|A/(M0N0) ~ R`.

Restoring the varying physical R-family costs `Q^r` at power scale. The first term `N0^-1/8` in Wright's parenthesis therefore exceeds the Route207 critical exponent by

\[
(7u+5r-1)/8.
\]

This is positive for every strict M1 `u>1/7` and every `r>=0`. At `R=1` it tends from 0 at the excluded endpoint beta=4/7 to `1/48` at beta=7/12.

Thus even the favorable fixed-factor mapping does not attach subcritically. A nontrivial R only worsens this first-term obstruction after family restoration.

## 7. Complete-Kloosterman/spectral route

For fixed q the exact centered Fourier identity is

\[
\sum_a\Delta_q(a)e_q(b\bar a)
=\frac1q\sum_{r\bmod q}\widehat\Delta_q(r)S(r,b;q).
\]

The checker verifies this on a nontrivial centered toy distribution.

The crucial theorem-interface facts are:

- `widehat Delta_q(r)` depends on q;
- its r-support is the full residue interval modulo q (centering only removes r=0);
- reopening `widehat Delta_q` returns the original reciprocal kernel exactly.

Read current Blomer--Pascadi primary TeX:

`literature/blomer_pascadi_2607.24311/main.tex`, SHA-256

`77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

Their balanced all-moduli theorem is nontrivial for fixed-modulus integer-interval lengths in

`c^(13/28+eps) < L < c^(7/12-eps)`

and gives the `c^-1/32` critical square-root saving. The G497 completed r-array has interval length c itself, outside that useful range; the sparse second coefficient can be zero-padded but this does not shorten the r-interval parameter.

The general theorem also remains a fixed-c theorem. Applying it separately to each q does not create a varying-q signed covariance estimate.

A fresh web search on 2026-08-30 also checked the newly published Pascadi composite-modulus paper and current Kloosterman literature. No theorem surfaced which accepts simultaneously a short dyadic varying modulus, a Möbius modulus sign, and arbitrary q-dependent full dual coefficient arrays.

## 8. Mixed Gauss/character route

On squarefree q, write `q=fd`, `(f,d)=1`, and let chi mod q be induced from primitive psi mod f.

Proved directly by CRT:

\[
\tau_q(\chi)=\mu(d)\psi(d)\tau_f(\psi).
\]

Therefore

\[
\mu(q)\tau_q(\chi)=\mu(f)\psi(d)\tau_f(\psi).
\]

This was finite-checked for four induced nonprincipal characters.

Consequences:

1. Principal character `f=1,d=q`: the Möbius sign is squared away, exactly as Route207's Ramanujan principal ledger says.
2. Imprimitive characters: the outer `mu(q)` really cancels the Gauss-sum `mu(d)` factor. This is a genuine structural simplification.
3. Primitive full-conductor sector `f=q,d=1`: the hard `mu(q) tau_q(psi)` remains intact.

The full-conductor sector is precisely where the standard fourth-moment character large sieve reproduces the critical `Q^2H` bound after Hölder.

For source provenance, independently read Montgomery--Vaughan, *The Large Sieve*, primary pp.1--4 text SHA

`C758EE5695932A381B2FFC9B5C150289A1E5263A4BC723CF38BA58E954F94028`

and primary PDF SHA

`720058876B871E8D1FEF22ACB285550A227AE9E3B1BEDAA042F6D62F3299E8B9`,

especially Theorem 1 / equation (1.4), the base large-sieve inequality underlying the standard character form.

Thus the mixed-Gauss attack reduces the missing theorem to a primitive full-conductor signed large-values problem; it does not close it.

## 9. Exact checker

Created only under G497:

- `outputs/G497/checker.py`
- `outputs/G497/checker.txt`

Current output:

```
Wright strict M1 exponent grid: PASS
completion identity checks: 784
Kloosterman second-moment checks: 44
centered Fourier-to-Kloosterman identity: PASS
induced Gauss/Mobius cancellation checks: 4
Korolev scale ledger Q=M^rho, rho in (6/7,7/8): PASS
pointwise restoration needs an H=M^lambda saving, lambda in (1/8,1/7): PASS
```

The finite calculations only verify algebraic identities/exponent bookkeeping. They are not evidence for the infinite conjecture.

## 10. Final theorem-interface diagnosis

The task's phrase “any K^-eta suffices” must be interpreted at the **already-critical covariance scale**. It does not mean any pointwise Möbius inverse-sum power saving can be triangle-restored.

Three exact future interfaces remain:

1. Direct covariance:
   `D_nr << Q^2 H K^-eta N^o` or arbitrary-log saving.
2. Primitive Gauss large-values:
   retain `mu(q) tau_q(psi)` and the nonresonant coupled Dirichlet polynomials before Hölder.
3. Joint post-reciprocity inverse operator:
   estimate the full `(m,h,q)` array at scale `QM`, rather than one `(m,h)` at a time. A pointwise theorem would need the much stronger `Q/H` scale before the K gain.

Current linear Möbius, completion, Wright, fixed-modulus complete-Kloosterman, and separate character large-sieve inputs do not meet any of these interfaces.

## 11. Status

- new fixed-power M1 deletion: **none**;
- new subpower/log M1 deletion: **none**;
- pointwise reciprocal theorem restoration threshold: **proved exact power ledger**;
- Wright fixed-factor no-go: **proved exact theorem map**;
- Gauss imprimitive Möbius cancellation: **proved algebraic lemma**;
- primitive full-conductor signed theorem: **open**;
- Goldbach conjecture: **OPEN**.

## 12. Freeze record

Final mechanical gates were rerun after drafting:

- `checker.py`: PASS on all exponent/transform checks;
- scoped `git diff --check -- outputs/G497`: exit 0;
- strict UTF-8 decode: PASS; no NUL or U+FFFD in G497 outputs;
- secret scan over `outputs/G497`: zero findings;
- pre-freeze TRACE SHA-256: `DBDA03A3FC299209AE8E589078C8FC77CFCEACD68DD4D5CDB915EEA685849E3A`;
- frozen RESULT SHA-256: `E0A220EC043347E408935EDEFA55FD43631AAABE73078E933CCB3DFEDABCC0D1`;
- `RESULT.sha256` written in project-standard format;
- final intended owned file set: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`, `checker.txt`.

`RESULT.md` is not modified after this hash.
