# G1053 RESULT — subpower designated-prime theorem for M2

Date: 2026-09-03 (+08:00)  
Durable child: `goldbach-g1053-260901`  
Logical session: `s_fc48c8f63709edf304baf390`  
Target: one fixed sufficiently large adversarial even integer `N` throughout.

## Verdict

\[
\boxed{
\textbf{NEW CANONICAL-LARGEST-PRIME SHELL REDUCTION}
+
\textbf{SHARP DENSE-LENGTH NO-GO FOR BLACK-BOX PRIME LARGE SIEVE}
+
\textbf{WEAKEST SUFFICIENT DESIGNATED-PRIME COVARIANCE INTERFACE}
}
\]

but

\[
\boxed{\textbf{NO CURRENT SUBPOWER DESIGNATED-PRIME THEOREM CLOSES M2.}}
\]

Fix one requested final logarithmic accuracy and the corresponding frozen G997/G1046 central survivor. Write

\[
L=\log N,\qquad Q=N^{1/2},\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},
\qquad \frac47<\beta<\frac7{12},
\tag{0.1}
\]
so that
\[
P^2=QH.
\tag{0.2}
\]

Frozen G997, hostile-certified by G1046, allows the surviving large-divisor states to be restricted to

\[
d>C_*HP,
\qquad
v\le L^B,
\qquad
r=vd,
\qquad
(v,d)=1,
\qquad
\omega(d)<a\log L,
\tag{0.3}
\]
for fixed constants `B,a`, with the omitted states arbitrary-fixed-log negligible. Every such survivor has

\[
q:=P^+(d)\ge Y,
\qquad
Y=\exp\!\left(c\frac{L}{\log L}\right)
\tag{0.4}
\]
for a fixed `c>0`.

G1053 proves the following new exact consequences and obstruction.

### A. The G997 designated prime is eventually the unique largest prime of the full conductor

Because
\[
v\le L^B
\quad\text{and}\quad
q\ge \exp(cL/\log L)\gg L^B,
\tag{0.5}
\]
we have `q>v`, hence every prime factor of `v` is smaller than `q`. Since `q=P^+(d)`, squarefreeness and `(v,d)=1` give

\[
\boxed{q=P^+(r).}
\tag{0.6}
\]

Thus the factorization

\[
\boxed{r=q m,\qquad q=P^+(r),\qquad P^+(m)<q}
\tag{0.7}
\]

is canonical and one-count on every sufficiently large G997 survivor. In particular

\[
\mu(r)=-\mu(m).
\tag{0.8}
\]

No factorization entropy is introduced by designating `q`.

### B. One dyadic designated-prime shell has a genuine support-density logarithm

Let

\[
q\sim V,
\qquad
Y\le V\le Q.
\tag{0.9}
\]
For fixed lift `s`, put `R=Q/s`. Since `r\asymp R` and `r=qm` canonically, the number of possible conductors in this shell satisfies

\[
\boxed{
\#\{r\asymp R:P^+(r)\sim V\}
\ll \frac{R}{\log V}.
}
\tag{0.10}
\]

The proof is elementary. If `q\sim V`, then `m` lies in an interval of length `O(R/V)`. Also the standard Chebyshev binomial argument gives

\[
\pi(2V)-\pi(V)\ll \frac V{\log V}.
\tag{0.11}
\]
Indeed, for integer `n`, every prime `n<p<=2n` divides `binom(2n,n)`, so

\[
(\pi(2n)-\pi(n))\log n
\le \log\binom{2n}{n}
\le 2n\log2.
\tag{0.12}
\]
This proves (0.11), and multiplying the possible `m` and `q` counts proves (0.10). The largest-prime condition only removes pairs.

Frozen G868 gives, after summing all legal large divisor states for one fixed `(r,s)`,

\[
E_{r,s}^{\rm large}
\ll
\frac{P\sqrt{Hr}}{\log P}.
\tag{0.13}
\]
Hence the positive clean envelope of the fixed designated-prime shell is

\[
\boxed{
\mathcal E_V^{\rm clean}
\ll
\frac{Q^2}{\log P\,\log V}.
}
\tag{0.14}
\]

The absolutely convergent lift factor `sum_s s^{-3/2}/phi(s)` is absorbed in the constant. Thus a fixed `q` scale really carries one prime-density logarithm.

### C. The support-density logarithm alone disappears when the prime scale is released

Let `V_j=2^j`, with

\[
j_0\asymp \log Y\asymp \frac L{\log L},
\qquad
j_1\asymp \log Q\asymp L.
\tag{0.15}
\]
Summing (0.14) positively over all designated-prime scales gives

\[
\sum_{j_0\le j\le j_1}\frac1{\log V_j}
\asymp
\sum_{j_0\le j\le j_1}\frac1j
\asymp
\log\frac{j_1}{j_0}
=O(\log\log L).
\tag{0.16}
\]

Therefore

\[
\boxed{
\text{the existence of }q\ge Y\text{ plus positive one-count sparsity gives no fixed negative power of }L.
}
\tag{0.17}
\]

This is the exact scale-entropy obstruction behind the failure of a purely deterministic designated-prime decomposition.

### D. Exact weakest sufficient successor theorem

Let `\mathcal T_V` denote the **exact pre-triangle physical M2 contribution** of the central survivor with `P^+(r)\sim V`, retaining the complete one-count coefficient, the still-linear `mu(r)`, root-number/kappa phases, the physical variables `h,p_1,p_2`, all target-dependent masks and the legal lift variable. The theorem must act before those signs are spent by positive level norms.

Suppose that for some fixed `kappa>0`, uniformly on every legal separated M2 cell and every `Y<=V<=Q`, one can prove the dense designated-prime covariance estimate

\[
\boxed{
|\mathcal T_V|
\ll
(\log V)^{-\kappa}\,\mathcal E_V^{\rm clean},
}
\tag{0.18}
\]

where `\mathcal E_V^{clean}` is the positive one-count envelope (0.14). Then

\[
\sum_V|\mathcal T_V|
\ll
\frac{Q^2}{\log P}
\sum_{j\ge j_0}j^{-(1+\kappa)}
\ll_\kappa
\frac{Q^2}{\log P}(\log Y)^{-\kappa}.
\tag{0.19}
\]
Since

\[
\log Y\asymp \frac L{\log L},
\tag{0.20}
\]
we obtain

\[
\boxed{
\sum_V|\mathcal T_V|
\ll
\frac{Q^2}{\log P}
L^{-\kappa}(\log L)^\kappa.
}
\tag{0.21}
\]

Now restore Route125's single macroscopic `+L`. Because `L/log P\asymp1`, and writing `L^{C}` for the remaining fixed legal tensor/Fourier/Mellin/endpoint/cell budget, the final bound is

\[
\boxed{
\mathcal B_{\rm central}^{\rm full}
\ll
Q^2 L^{C-\kappa}(\log L)^\kappa.
}
\tag{0.22}
\]

Consequently, for any desired fixed final saving `delta>0`, it is sufficient that

\[
\boxed{\kappa>C+\delta.}
\tag{0.23}
\]

In particular, a literal final full `1/L` requires `kappa>C+1`; if `C=0`, one analytic `1/log V` gives `L^{-1+o(1)}`, while any fixed `kappa>1` gives a strict full `L^{-1}` after scale restoration.

This is G1053's sharpest sufficient successor interface. It quantifies exactly how the subpower lower bound converts a logarithm in the designated prime into a logarithm in `N`.

### E. Why Iwaniec's prime-modulus large sieve does not provide (0.18) in the hard subpower range

On the character side, exact squarefree CRT writes

\[
r=q m,
\qquad
\chi=\xi\psi,
\qquad
\xi\pmod q,
\qquad
\psi\pmod m,
\tag{0.24}
\]
with the same-orientation two-prime polynomial

\[
C_{\psi\xi}
=
\sum_{u\asymp U}c_u\psi(u)\xi(u),
\qquad
U=P^2=Q^{2\beta}=N^\beta.
\tag{0.25}
\]

At the guaranteed lower scale

\[
V=Y=\exp(cL/\log L)=N^{c/\log L},
\tag{0.26}
\]
we have

\[
\boxed{
\frac{U}{V^2}
=\exp\!\left(\beta L-\frac{2cL}{\log L}\right)
=N^{\beta-o(1)}.
}
\tag{0.27}
\]

Thus the physical coefficient length is a fixed power larger than the square of the designated prime modulus.

Iwaniec 2022 Theorem 2, directly inspected in the cached primary PDF, is an arbitrary-coefficient prime-modulus large sieve in the range

\[
X\le V^2(\log V)^{-8},
\tag{0.28}
\]
with the true-order factor controlled by `log D`, `D=V/sqrt X`. G700 can use this theorem because its designated prime is a fixed positive power larger than the square-root coefficient length. G1053's subpower prime has the opposite geometry (0.27).

This is not merely a failure of one printed range. A true-order bound with multiplier

\[
M(V)\ll V^2(\log V)^{-\kappa}
\tag{0.29}
\]
**cannot hold for arbitrary coefficients of length `U>>V^2`**. Pick one prime `q_0\sim V`, one nonprincipal character `xi_0 mod q_0`, and take

\[
a_u=\overline{\xi_0(u)}\,1_{(u,q_0)=1}
\tag{0.30}
\]
on an interval of length `U`. Then one term of the large-sieve left side has size `asymp U^2`, whereas

\[
\sum|a_u|^2\asymp U.
\tag{0.31}
\]
Any inequality with multiplier `M(V)` therefore forces `M(V)\gg U`, contradicting (0.29) whenever `U>>V^2(\log V)^{-\kappa}`.

Hence

\[
\boxed{
\text{a successful G1053 theorem cannot be a black-box arbitrary-coefficient prime large sieve.}
}
\tag{0.32}
\]

It must exploit the literal physical factorability of `c_u`, the complementary character `psi`, the one-count largest-prime structure, and/or the signed cross-level covariance before positivity.

### F. Short-block slicing does not recover a source-legal logarithm

A tempting repair is to cut the long `U`-sequence into blocks on which Iwaniec Theorem 2 applies. But the printed arbitrary-coefficient theorem requires

\[
X\le V^2(\log V)^{-8}.
\tag{0.33}
\]
Thus the number of blocks is at least

\[
J\gg \frac{U(\log V)^8}{V^2}.
\tag{0.34}
\]
Cauchy over the block sum costs `J`. Near the largest source-legal block size, `D>= (log V)^4`, so the theorem's denominator is only `log D=O(log log V)`, not a full `log V`. The restored block multiplier is therefore at least

\[
J\frac{V^2}{\log D}
\gg
U\frac{(\log V)^8}{\log\log V},
\tag{0.35}
\]
which is worse than the ordinary long-sequence scale and contains no usable negative logarithm.

Iwaniec's Theorem 4 reaches the boundary length `X=V^2`, but only with its printed crop and coefficient-distribution hypothesis. It is not a theorem for concatenating `U/V^2` arbitrary translated blocks into a single `U>>V^2` physical polynomial. G1053 does not assume an unprinted translation/concatenation extension.

### G. The reciprocal-prime route isolates the real twist obstruction

The primary Fouvry--Shparlinski 2011 Theorem 3.2 gives, for the untwisted reciprocal-prime sum `S_q(a;x)`, uniformly in arbitrary integer `q`,

\[
S_q(a;x)
\ll
\tau(q)^{1/2}q^{-1/2}x(\log x)^2
+
\tau(q)q^{1/4}x^{4/5}(\log x)^{3/2}.
\tag{0.36}
\]

If the designated factor `q\sim V=N^{o(1)}` appeared **alone** as the reciprocal modulus and the physical prime had length `x=P=N^{\beta/2}`, both terms would be strongly nontrivial: the first has the super-polylogarithmic factor `V^{-1/2}`, and the second has the fixed-power factor `P^{-1/5}V^{1/4}` relative to the trivial prime length.

But the actual G868 phase has full modulus

\[
d=q m
\tag{0.37}
\]
and CRT gives

\[
e_d(A\bar p)
=
 e_q(A\bar m\,\bar p)
 e_m(A\bar q\,\bar p).
\tag{0.38}
\]

The second factor is a nonconstant `p`-dependent unit-modulus twist. Fouvry--Shparlinski Theorem 3.2 does not allow an arbitrary complementary reciprocal twist or complementary primitive character `psi(p)`. One cannot bound

\[
\sum_{p\sim P}b_p\,e_q(A\bar p)
\tag{0.39}
\]
by an untwisted theorem after inserting an arbitrary `|b_p|=1`: choosing `b_p` to cancel the displayed phase would recover the full prime mass. Thus the isolated-`q` pointwise saving is not stable under the actual CRT complement.

Applying Theorem 3.2 directly to the full modulus `d\asymp Q` also fails: its second term has size

\[
Q^{1/4}P^{4/5}
=Q^{1/4+4\beta/5},
\tag{0.40}
\]
which exceeds the trivial `P=Q^\beta` by the fixed power

\[
Q^{1/4-\beta/5},
\qquad
1/4-\beta/5>0
\tag{0.41}
\]
throughout M2.

The other reciprocity orientation is also source-mismatched. Treating the designated prime `q` as the reciprocal-prime **variable** against the physical modulus `u=s p_1p_2\asymp Q^{2\beta+o(1)}` gives prime length `V=N^{o(1)}`, far below the nontrivial range of Fouvry--Shparlinski Theorem 3.3; in the proof of that theorem the range below modulus exponent `3/4` is explicitly trivial. Here

\[
V=u^{o(1)}\ll u^{3/4}.
\tag{0.42}
\]

Therefore no audited Fouvry--Shparlinski orientation supplies (0.18).

### H. Structural conclusion

The subpower designated prime is not useless. Its exact value is now quantified:

1. it becomes the canonical largest prime of the full conductor;
2. it gives one fixed-shell support-density factor `1/log V` with exact one-count;
3. its lower bound `log V>=cL/log L` converts every **additional analytic** `1/log V` factor into one full `L^{-1+o(1)}` after all prime-scale shells are restored;
4. but no existing black-box prime large sieve can produce that analytic factor at physical length `U=P^2>>V^2`, and the strong untwisted reciprocal-prime estimate is destroyed by the complementary CRT twist unless one proves a genuinely joint theorem.

The weakest useful successor is therefore not a stronger pointwise reciprocal-prime estimate. It is a **physical dense-length designated-prime covariance theorem** of the form (0.18), or an equivalent factorable-vector prime-modulus theorem, with enough `log V` power to exceed the frozen restoration exponent.

This conclusion is consistent with frozen G1047: scalar reciprocal cancellation at fixed physical coordinates is not enough once the `h,p_1,p_2` family is restored; the missing theorem must remain coherent across those vector coordinates and the signed conductor levels.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence discipline and provenance

G1053 has no STRICT BLIND fence.

Frozen/read-only/hash-valid project inputs used positively:

```text
7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7  outputs/G997/RESULT.md
81ecfca974ca90cfee4177e648a3f9be59da43582c44ce0ca51bc2f76dcd422d  outputs/G1046/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
d5e881a5a9b7bcdbacc7f4acebbacf38e8ca0b5b113a4012215d5feb1c8eaecc  outputs/G700/RESULT.md
fac37df855404d3a68233f9833ebab204f13620547442042bbdf3d72828e6f92  outputs/G1047/RESULT.md  [context/cross-check only]
```

Protocol/task hashes checked earlier in the session:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
fe7c9faa275d951ad25bf5dec4092a285e019a76591683aacae9923f683f2b9c  tasks/G1053.md
```

Primary PDFs directly inspected for theorem-interface auditing:

```text
86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b  literature/iwaniec_2022_large_sieve_prime_moduli.pdf
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF  outputs/G355/sources/fouvry_shparlinski_2011.pdf
```

Bibliographic identities:

- Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337--2354.
- Etienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), 285--314, Theorems 3.2 and 3.3.

G1053 imports **no new external theorem positively to prove an M2 bound**. These sources are used only to establish literal interface/range failures and to identify what a successor must improve. The positive statements (0.6), (0.10), (0.14), and the conditional restoration calculation (0.19)--(0.23) are elementary consequences of frozen project inputs and the binomial prime-count bound.

Frozen G1055 was also inspected as a source-facing cross-check of the Fouvry--Shparlinski average orientation; no G1055-only claim is required for G1053's positive deductions.

---

## 2. Exact sign and chronology audit

1. `N` is fixed and adversarial throughout. No target averaging is introduced.
2. The restrictions `v<=L^B`, `omega(d)<a log L`, and `q=P^+(d)>=Y` are inherited subsets of the exact physical G997 divisor-state family.
3. The implication `q=P^+(r)` is taken before any new factorization sum. The representation `r=qm`, `q=P^+(r)` is unique, so no factorial or divisor multiplicity is introduced.
4. The shell count (0.10) is a positive support count and uses no Mobius, kappa or root-number cancellation.
5. The envelope (0.14) uses frozen G868 only as a positive normalization benchmark. G1053 does **not** claim a new sign cancellation after applying G868's positive bound.
6. The hypothetical successor (0.18) is explicitly required to act on the pre-triangle physical packet, before the outer `mu(r)` or any still-linear root-number/kappa phase is spent.
7. Once (0.18) is assumed/proved, subsequent shell restoration is positive and no spent sign is reused.
8. The Iwaniec and Fouvry--Shparlinski audits do not manufacture new physical signs or averages.

No sign is reused after positivity.

---

## 3. Diagnostic checks

`outputs/G1053/check_g1053.py` is diagnostic only. It verifies:

- for M2 `beta`, `U/V^2=exp(beta L-2cL/logL)` is eventually a fixed-power dense-length gap at the guaranteed subpower scale;
- `sum_{j>=j0}j^{-(1+kappa)}=O(j0^{-kappa})` numerically for representative `kappa`;
- the `kappa=0` shell restoration is harmonic and supplies no fixed negative log;
- a desired generic multiplier `V^2/(log V)^kappa` is exponentially smaller than `U` in the hard subpower regime.

Recorded output:

```text
G1053_DIAGNOSTICS=PASS
dense_length_gap_log= 546056.6148205142
harmonic_no_gain_sum= 3.688981957445226
```

The first attempted diagnostic used a merely finite `L=10^6` with an intentionally large illustrative constant `c=5`, which is not yet in the asymptotic regime for that sample. The script was corrected to test an actually asymptotic `L`; this changed no proof statement.

---

## 4. Claim ledger

| Claim | G1053 status |
|---|---|
| G997/G1046 central survivor and `q>=exp(cL/logL)` | **frozen hostile-certified input** |
| `q>P^+(v)` eventually on the polylog `v` collar | **PROVED elementary** |
| designated `q=P^+(r)` and `r=qm` is canonical one-count | **NEW PROVED LEMMA** |
| fixed `q~V` conductor shell has count `O(R/log V)` | **NEW PROVED elementary shell lemma** |
| fixed-shell clean positive envelope `Q^2/(log P log V)` | **NEW PROVED CONSEQUENCE of frozen G868** |
| positive restoration over all `V>=Y` gives a fixed negative `L` power | **NO; harmonic scale entropy** |
| extra analytic `(log V)^(-kappa)` gives global `(log Y)^(-kappa)` | **NEW PROVED conditional integration identity** |
| final full bound is `Q^2 L^(C-kappa)(log L)^kappa` | **PROVED conditional restoration ledger** |
| `kappa>C+delta` suffices for final `L^-delta` | **PROVED sufficient criterion** |
| Iwaniec 2022 arbitrary-coefficient theorem covers `U=P^2>>V^2` | **NO** |
| arbitrary-coefficient true-order multiplier `V^2/log^k V` can hold in dense length | **REFUTED by one-character resonance** |
| source-legal short-block slicing recovers the missing log | **NO** |
| isolated designated-factor Fouvry--Shparlinski prime sum would be strong | **YES, but wrong coefficient interface** |
| complementary CRT reciprocal twist may be ignored | **NO** |
| direct full-modulus Fouvry--Shparlinski bound is nontrivial on M2 | **NO; second term loses a fixed power** |
| q-as-prime-variable average orientation closes the subpower range | **NO; theorem is trivial there** |
| current literature proves (0.18) for the literal physical coefficients | **NO / OPEN** |
| whole M2 deletion | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## 5. Parent-facing reusable statement

> **G1053 subpower designated-prime audit.** On the frozen G997/G1046 central M2 survivor, `v<=L^B` while `q=P^+(d)>=exp(cL/logL)`, so eventually `q>v` and therefore `q=P^+(r)`. Thus every survivor has the canonical one-count factorization `r=qm`, `q=P^+(r)`, `P^+(m)<q`, with `mu(r)=-mu(m)`. On a dyadic designated-prime shell `q~V`, elementary Chebyshev counting gives `#\{r~R:P^+(r)~V\}<<R/logV`; combined with frozen G868 this yields the clean positive envelope `E_V<<Q^2/(logP logV)`. Summing this support gain alone over all `V>=Y` is harmonic and gives no fixed negative log. However, if a new pre-triangle physical covariance theorem supplies an **additional** `(logV)^(-kappa)` on each shell, then dyadic restoration gives `Q^2/logP*(logY)^(-kappa)`, and since `logY~L/logL`, full Route125 plus residual `L^C` restoration becomes `Q^2 L^(C-kappa)(logL)^kappa`; hence `kappa>C+delta` suffices for a final `L^-delta`. This is the sharp useful interface for the subpower prime. Existing black-box prime-modulus large sieve cannot provide it: the physical same-orientation coefficient length is `U=P^2=N^beta`, while at the guaranteed prime scale `V=N^{c/logL}` one has `U/V^2=N^{beta-o(1)}`. In fact no arbitrary-coefficient true-order multiplier `V^2/log^kV` can hold there, by a single-character resonance. Iwaniec's printed short-range theorem therefore cannot be stitched source-legally into the needed dense theorem. Fouvry--Shparlinski is strong for the isolated `q` reciprocal phase, but the actual CRT complement contributes a nonconstant reciprocal/character twist; direct use at the full modulus loses a fixed power, while the reversed prime-variable orientation is below the theorem's nontrivial range. Thus the next target must be a genuinely **factorable/vector, signed dense-length designated-prime covariance theorem**, not another scalar or arbitrary-coefficient large sieve. M2 and Goldbach remain open.

\[
\boxed{\textbf{G1053: structural progress and sharp successor; no closure.}}
\]
