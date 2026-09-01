# G727 RESULT — sign-preserving H4 discriminant delta transform exposes a Salié kernel, but no fixed-log closure

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g727-260831`  
Logical session: `s_f48a34b41bf739f19ad64513`

## Executive verdict

\[
\boxed{\textbf{PARTIAL POSITIVE STRUCTURAL TRANSFORM / NO FIXED LOG GAIN PROVED.}}
\]

Starting **only** from the hostile-certified Route345 primitive H4 packet, G727 independently rederives the candidate Route362 quadratic factor-switch and then performs the requested delta/circle-method audit without first taking absolute values over the two Liouville signs.

The main new theorem-facing statement is exact.

Put

\[
P=akgh,\qquad C_-=c_2-Ps,
\qquad A(M):=4PM-C_-^2.
\]

For the primitive endpoints

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\]

Route345 gives

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

and the exact physical sign

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),
\qquad M=XY'.
\]

G727 independently obtains

\[
\boxed{kgX^2+(Ps-c_2)X+ahM=0}
\tag{727.1}
\]

and therefore

\[
\boxed{z^2=(c_2-Ps)^2-4PM=-A(M),
\qquad z=kgX-ahY'.}
\tag{727.2}
\]

The legal root is not a free integer root. Exact reconstruction gives

\[
C_-+z=2kgX,\qquad C_--z=2ahY'.
\tag{727.3}
\]

Since the populated Route345 packet has `(a,k)=1`, `(a,g)=1`, `(k,h)=1`, `(g,h)=1`, the two congruences in (727.3) put every legal root into one residue class

\[
\boxed{z\equiv z_0\pmod{2P}.}
\tag{727.4}
\]

Thus the genuine discriminant variable lives on the macroscopic root lattice

\[
z=z_0+Ht,\qquad H:=2P.
\tag{727.5}
\]

This is the exact arithmetic lattice that must be retained in any circle-method completion.

Now insert Heath-Brown's exact delta symbol, with

\[
F(t,M):=(z_0+Ht)^2+A(M).
\]

For any `Q_D>1`, Theorem 1 of Heath-Brown gives

\[
\delta_{F=0}
=c_{Q_D}Q_D^{-2}
\sum_{q\ge1}\sum_{b\bmod q}^{*}
 e_q(bF)\,
 h\!\left(\frac q{Q_D},\frac F{Q_D^2}\right).
\tag{727.6}
\]

The factor

\[
\boxed{\lambda(M)\lambda(M+c_2s)}
\]

stays outside this linear identity. No Liouville sign is spent in (727.6).

On a prime delta modulus `q` with `(q,2P)=1`, completing the legal lattice variable produces an actual Salié kernel. For a dual frequency `nu`, define the complete lattice kernel

\[
\mathcal K_{q,\nu}(A;H,z_0)
:=\frac1q\sum_{b\bmod q}^{*}e_q(bA)
\sum_{r\bmod q}
 e_q\!\left(b(z_0+Hr)^2+\nu r\right).
\tag{727.7}
\]

Elementary quadratic Gauss completion gives exactly

\[
\boxed{
\mathcal K_{q,\nu}(A;H,z_0)
=
\frac{\varepsilon_q}{\sqrt q}
 e_q(-\nu z_0\overline H)
\sum_{b\bmod q}^{*}
\left(\frac bq\right)
 e_q\!\left(
 bA-\overline b\,\overline{4H^2}\,\nu^2
\right).
}
\tag{727.8}
\]

Hence the base point `z_0` disappears from the quadratic arithmetic and survives only as a harmless linear phase. The remaining complete sum is a normalized Salié sum. In particular the zero dual frequency is

\[
\boxed{
\mathcal K_{q,0}(A;H,z_0)
=\varepsilon_q^2\left(\frac Aq\right)
}
\tag{727.9}
\]

when `A` is nonzero modulo `q` (and is zero when `A=0 mod q`). Thus the zero mode is a genuine quadratic-character-twisted two-Liouville packet, while every nonzero dual mode is a shifted Salié packet.

This is a real structural advance over simply saying “the discriminant is a square”: the requested delta/Kloosterman route has an exact arithmetic output.

However, **individual Gauss/Salié square-root cancellation gives no H4 saving by itself**. On a dyadic delta-modulus shell `q~Q_D`, let `J` denote the number of legal lattice parameters `t` in one smooth root block. Completion has approximately `Q_D/J` effective dual frequencies. After the `1/q` Poisson factor, the quadratic Gauss factor and the Salié square-root factor normalize one complete dual kernel to size `q^{o(1)}`. Ignoring only harmless smooth powers, the raw counting ledger is

\[
\boxed{
Q_D^{-2}
\times Q_D
\times \frac{Q_D}{J}
\times J
\asymp 1.
}
\tag{727.10}
\]

Thus the circle completion exactly rebuilds the unsaved physical scale. At the natural discriminant choice `Q_D` comparable to the square-root size of the quadratic form, the root-lattice step `H=2P` reappears as a comparably large dual-frequency family. The large root lattice has been Fourier-dualized, not deleted.

The closest current primary theorem is unexpectedly close at the **kernel** level. Route345/G685's exact C4 anatomy writes, with the small cross gcd denoted `p_x`,

\[
M=p_x^2AD,
\qquad
M+c_2s=q_x^2BC,
\tag{727.11}
\]

with squarefree factors and

\[
\lambda(M)\lambda(M+c_2s)=\mu(A)\mu(D)\mu(B)\mu(C).
\tag{727.12}
\]

Then the discriminant radicand is literally

\[
\boxed{
C_-^2-4PM
=(-4Pp_x^2)\,AD+C_-^2.
}
\tag{727.13}
\]

For a prime delta modulus, this is exactly the shifted-product geometry

\[
x^2\equiv a_0mn+b_0\pmod q
\]

studied by Shparlinski--Xiao (2026). Their Theorem 2.5 accepts arbitrary **separable** complex weights `alpha_m beta_n` in a Type-II sum of the corresponding modular square roots.

But the physical H4 coefficient is not separable in `A,D`. The second Liouville factor is

\[
\mu(B)\mu(C)
\quad\text{with}\quad
q_x^2BC=p_x^2AD+c_2s,
\tag{727.14}
\]

and the exact target-sieve, squarefree, one-count and Fourier/localizer selectors are linked to the same physical tuple. Therefore the actual coefficient is a joint matrix in `(A,D)`, not `alpha_A beta_D`. Replacing the second sign by `1`, or Cauchying it away, is not a legal use of the theorem: it erases a physical sign and leaves an arbitrary two-dimensional coefficient that can align with the Salié kernel. No sign may then be reused.

There is a second independent mismatch. Heath-Brown's exact delta identity necessarily sums **all moduli** `q`. Shparlinski--Xiao's shifted Salié Type-II theorem is for a large prime modulus. The current Blomer--Pascadi 2026 theorem does cover arbitrary moduli for ordinary Kloosterman sums with separable coefficient sequences, but its printed kernel is the untwisted Kloosterman sum `S(am,n;c)`, not the quadratic-character-twisted Salié kernel (727.8). The fact that quadratic characters occur inside their proof does not license replacing their theorem by an all-modulus shifted-Salié theorem.

Finally, a completely exact treatment of all legal H4 selectors makes the obstruction stronger rather than weaker. The congruence part of root legality is absorbed by the lattice (727.4), but squarefree/target/localizer/root reconstruction selectors still form a linked coefficient on the lattice. Fourier-completing such an arbitrary selector produces a linked dual coefficient array. A positive Parseval/Cauchy norm on that array is at the unsaved energy scale unless a new theorem exploits its arithmetic structure. Thus one cannot obtain (727.8) as a theorem-ready physical bilinear form by silently smoothing away legality.

Consequently G727 proves **no fixed negative power of `log N`** relative to

\[
\boxed{
\mathfrak S_{d,e}\asymp \frac{Y^2}{d^2eK}.
}
\tag{727.15}
\]

The strongest safe successor is an all-modulus, physical-coefficient delta-Salié covariance theorem: obtain some fixed `delta>0` in the exact Heath-Brown transform of the Route345 packet, with

- the two Liouville signs retained until the new cancellation is extracted;
- the legal root lattice `z=z_0+2Pt` retained;
- the complete delta-modulus family retained, including moduli sharing factors with `2P`;
- the physical squarefree/target/one-count/Fourier-localizer coefficient retained;
- and a fixed-log saving over (727.15).

On prime coprime moduli this theorem is equivalently a weighted average of the normalized Salié kernels (727.8); on the zero dual mode it contains the quadratic-character correlation (727.9); on general moduli it contains the corresponding imprimitive quadratic-Gauss/Kloosterman hybrid.

No directly checked current theorem proves this exact aggregate.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting packet and independent Route362 replay

Route345 is the only structural route assumed positively. On one hard target-gcd state `(d,e)`, the natural unsaved mean-square scale is (727.15). The hostile-certified packet has

\[
g=(E,E'),\qquad h=(n,n'),\qquad (g,h)=1,
\qquad r=ghs,
\]

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\]

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

and primitive determinant

\[
XY'-X'Y=-c_2s.
\]

The full endpoint Möbius sign is exactly

\[
\lambda(XY')\lambda(X'Y)
=\lambda(M)\lambda(M+c_2s),
\qquad M=XY'.
\]

To replay Route362 independently, use

\[
X'=X+ahs,\qquad Y'=M/X
\]

inside the shifted endpoint equation. Multiplication by `X` gives (727.1). Its discriminant is

\[
(c_2-Ps)^2-4PM,
\]

and because

\[
kgX+ahY'=c_2-Ps,
\]

it is exactly

\[
(kgX-ahY')^2.
\]

Conversely a root satisfying the exact divisibility/support selectors reconstructs `X',Y',Y` and both endpoint equations. Hence the quadratic factor-switch has multiplicity at most two.

**Classification:** `proved_lemma`; independent algebraic PASS of the Route362 factor-switch, but not of any analytic saving claim.

---

## 2. Exact legal root lattice

From (727.3), a legal root satisfies

\[
z\equiv-C_-\pmod{2kg},
\qquad
z\equiv C_-\pmod{2ah}.
\tag{727.16}
\]

The inherited endpoint unit relations give

\[
(a,k)=(a,g)=(k,h)=(g,h)=1,
\]

so `(kg,ah)=1`. The two moduli in (727.16) have gcd exactly `2`, and the two residue conditions are compatible modulo `2`. Therefore CRT gives one class modulo

\[
\operatorname{lcm}(2kg,2ah)=2akgh=2P.
\]

This proves (727.4) directly. It also explains G708's observed root step `2P` without importing that candidate statement.

**Classification:** `proved_lemma / new independent derivation`.

---

## 3. Heath-Brown delta insertion is sign-safe

Primary source checked directly: D. R. Heath-Brown, *A new form of the circle method, and its application to quadratic forms*, J. reine angew. Math. 481 (1996), 149--206, Theorem 1.

For every integer `n` and every `Q_D>1`, it gives

\[
\delta_n=c_{Q_D}Q_D^{-2}
\sum_{q\ge1}\sum_{b\bmod q}^{*}
 e_q(bn)h(q/Q_D,n/Q_D^2),
\]

with `c_{Q_D}=1+O_N(Q_D^{-N})`, `h` smooth, `h(x,y)\ll x^{-1}`, and its printed support condition.

Apply this with

\[
n=F(t,M)=(z_0+2Pt)^2+4PM-C_-^2.
\]

This is a linear identity inserted before any absolute value. Therefore the physical pair sign

\[
\lambda(M)\lambda(M+c_2s)
\]

is preserved exactly.

The identity by itself gives no gain; it only changes coordinates.

**Classification:** `literature` for the delta identity; sign preservation is exact algebra.

---

## 4. Prime coprime completion: exact Salié formula

Fix an odd prime `q` with `(q,H)=1`, where `H=2P`. After completing one legal lattice block modulo `q`, the relevant complete arithmetic kernel is (727.7).

Expand

\[
(z_0+Hr)^2=z_0^2+2Hz_0r+H^2r^2.
\]

The quadratic Gauss sum

\[
\sum_{r\bmod q}
 e_q\left(bH^2r^2+(2bHz_0+\nu)r+bz_0^2\right)
\]

equals

\[
\varepsilon_q\sqrt q\left(\frac bq\right)
 e_q\left(-\nu z_0\overline H
 -\overline b\,\overline{4H^2}\nu^2\right).
\]

The `bz_0^2` term cancels exactly in completing the square. Substitution proves (727.8).

For `nu=0`, the remaining `b` sum is the ordinary quadratic Gauss sum, giving (727.9). For `nu!=0`, it is a Salié sum. No asymptotic or heuristic is used.

Task-owned finite diagnostics verify this identity in 4,240 prime-modulus cases.

**Classification:** `proved_lemma`.

---

## 5. Why individual Salié cancellation is exactly normalization-neutral

Suppose one legal root-lattice block has `J` values of `t`. On a modulus shell `q~Q_D`, completion in `t` has effective Fourier length `Q_D/J` for a standard smooth block. The `1/q` completion factor is offset by the square-root quadratic Gauss sum and square-root Salié sum. Hence one complete dual kernel is naturally `O(q^{o(1)})` rather than gaining a power of `q`.

The shell has `~Q_D` moduli, `~Q_D/J` dual frequencies, Fourier mass of scale `J`, and the Heath-Brown prefactor `Q_D^{-2}`. This yields (727.10).

This calculation is the exact reason the attractive square-root cancellation does not solve H4 by itself. Any useful saving must occur **after** the complete kernels have been formed, by averaging them against the actual arithmetic coefficient.

Changing `Q_D` does not create a free gain: making the delta modulus larger lengthens the dual-frequency family proportionally. At a natural nondegenerate quadratic scale, the macroscopic root-lattice step returns in the dual side.

**Classification:** `proved normalization ledger` for the smooth bare detector; the full physical coefficient can only make the theorem interface harder.

---

## 6. Literal kernel match to Shparlinski--Xiao 2026

Primary source checked directly: I. E. Shparlinski and Y. Xiao, *Shifted bilinear sums of Salié sums and the distribution of modular square roots of shifted primes*, arXiv:2601.10113v1 (15 Jan 2026).

They fix a large prime modulus `q` and study

\[
W_{a,b,\lambda}(\alpha,\beta;M,N)
=
\sum_{m\le M}\sum_{n\le N}
\alpha_m\beta_n
\sum_{x^2\equiv amn+b\ (q)}e_q(\lambda x).
\]

Their Theorem 2.5 gives a nontrivial Type-II estimate in suitable ranges for arbitrary separable complex weights `alpha_m beta_n`.

Now use the certified C4 anatomy behind Route345:

\[
M=p_x^2AD,\qquad M+c_2s=q_x^2BC.
\]

The G727 discriminant is (727.13), exactly an affine shift of the product `AD`. Thus **the prime-modulus root kernel itself is a literal Shparlinski--Xiao shifted-product kernel** after fixing the outer variables.

This is the closest positive source match found in G727.

It still does not apply to the physical packet because the coefficient contains the second linked sign `mu(B)mu(C)` with (727.14), as well as the linked legality/localizer data. Their theorem is not stated for an arbitrary matrix coefficient `gamma_{A,D}`. No legal step converts the physical matrix into `alpha_A beta_D` while preserving a usable cancellation source.

The zero frequency is also outside their nonzero-frequency hypothesis `gcd(a lambda,q)=1` and becomes the quadratic-character packet (727.9).

**Classification:** `literature near-match / no legal attachment`.

---

## 7. Current all-modulus Kloosterman technology does not fill the gap

Primary current source checked directly: V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026), Theorem 1.1.

Their theorem gives a power saving for arbitrary complex separable sequences against ordinary Kloosterman sums `S(am,n;c)` for every modulus `c` in a broad range, including a `c^{-1/32+o(1)}` saving in the critical range.

G727's exact prime kernel is instead quadratic-character twisted as in (727.8), and general delta moduli produce imprimitive quadratic-Gauss/Salié hybrids. The printed Blomer--Pascadi theorem is not an all-modulus shifted-Salié theorem. Its proof's use of quadratic characters cannot be promoted to a new unprinted interface.

The current Pascadi 2511.08445 and Milićević--Qin--Wu 2511.07550 bilinear-Kloosterman papers were also inspected for context; neither supplies the exact all-modulus, shifted-Salié, linked-four-Möbius interface required here.

**Classification:** `primary-source no-match`; no impossibility theorem about future spectral methods is claimed.

---

## 8. Physical selector obstruction

The bare delta detector has the clean formula (727.8). The full physical packet additionally requires:

- endpoint squarefree support;
- target coprimality/sieve masks;
- cross-gcd and same-side-gcd localizers;
- positivity/dyadic support of the reconstructed endpoints;
- one-count data;
- the actual punctured-tau Fourier/localizer/root-number coefficient.

The congruence part of root legality is exactly the `2P` lattice. The remaining selectors are linked to `(M,t)`.

If they are retained during completion, their additive Fourier coefficients become an additional linked dual array. Parseval controls that array only in a positive norm. Using such a norm without a theorem that couples it to the Salié kernel spends the remaining arithmetic signs/structure and returns the critical energy scale. Conversely, simply dropping the selectors enlarges a **signed** sum and is not a valid domination.

Thus G727 does not claim that (727.8), by itself, is already a clean physical bilinear form.

**Classification:** `structural no-go for coefficient-blind completion`, not a no-go for a theorem exploiting the selector array.

---

## 9. Strongest safe successor theorem

Let `Omega_delta(d,e)` denote the exact hostile-certified Route345 primitive H4 family, expressed in the independently certified discriminant coordinate. For each outer state set

\[
P=akgh,\quad H=2P,\quad C_-=c_2-Ps,
\quad A(M)=4PM-C_-^2,
\]

and let `z=z_0+Ht` be the exact legal root lattice.

A sufficient theorem is an all-modulus estimate for the complete Heath-Brown transform

\[
\boxed{
\mathcal D_{d,e}(Q_D)
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}
}
\tag{727.17}
\]

for some fixed `delta>0`, uniformly in a legal polynomial range of the freely chosen delta parameter `Q_D`, where `mathcal D` is formed **before any coefficient-blind absolute value** from

\[
\lambda(M)\lambda(M+c_2s),
\]

the exact physical selector/kernel, and the complete arithmetic kernels (727.7).

For prime `(q,2P)=1` these are precisely the normalized Salié kernels (727.8). For `nu=0` they are quadratic-character correlations. For composite or bad-gcd delta moduli the theorem must retain the exact corresponding quadratic-Gauss hybrid rather than discard those moduli.

This target is more specialized than a generic new Chowla theorem and more honest than a generic Kloosterman theorem: it asks exactly for cancellation in the object produced by the square-discriminant delta method.

**Status:** OPEN.

---

## 10. Diagnostic checker

`outputs/G727/CHECKER.py` is diagnostic only. It verifies:

```text
quadratic_discriminant_and_root_lattice=PASS 11568
prime_lattice_poisson_to_salie=PASS 4240
zero_frequency_quadratic_character=PASS 146
C4_shifted_product_radicand=PASS
checks=PASS (diagnostic only)
```

The checker validates exact finite algebra; it is not evidence for an infinite analytic estimate.

---

## 11. Claim classification

| Claim | G727 status |
|---|---|
| Route345 primitive two-Liouville packet | **hostile-certified input** |
| Route362 quadratic equation/discriminant | **independently rederived / proved_lemma** |
| factor-switch multiplicity `<=2` with legal root selectors | **proved_lemma** |
| legal root lies in one class mod `2P` | **proved_lemma / new independent formulation** |
| Heath-Brown delta insertion preserves both Liouville signs | **literature + exact linearity** |
| prime coprime lattice completion gives normalized Salié kernel | **proved_lemma** |
| root-lattice base point cancels from quadratic Salié arithmetic | **proved_lemma** |
| zero dual frequency is a quadratic-character twist | **proved_lemma** |
| individual Salié square-root cancellation gives H4 log saving | **NO; normalization-neutral** |
| C4 radicand literally matches shifted product `amn+b` | **proved_lemma** |
| Shparlinski--Xiao 2026 kernel geometry matches prime piece | **YES / literature near-match** |
| Shparlinski--Xiao 2026 controls physical G727 coefficient | **NO; nonseparable second Liouville + selector mismatch; prime-only** |
| Blomer--Pascadi 2026 closes composite delta moduli | **NO; ordinary Kloosterman, not printed shifted-Salié interface** |
| coefficient-blind Fourier/Parseval of legality gives saving | **NO; returns positive critical energy** |
| fixed negative log gain for the complete G727 transform | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance

Direct project inputs include:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G727.md`, SHA-256 `4744ed2a38e844adff59cb68806d65b0c1d17187f04a238b09bb80e387665d2f`;
- Route345, SHA-256 `49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef`;
- Route331, SHA-256 `32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae`;
- Route329, SHA-256 `54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c`;
- candidate Route362, read only after independent algebra was reconstructed, SHA-256 `c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342`;
- G681 RESULT, SHA-256 `2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d`;
- G685 RESULT, SHA-256 `b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963`;
- G647 RESULT, SHA-256 `0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b`;
- G668 RESULT, SHA-256 `b38c3d166c3a15a32529c789dda56621f4bb6dbcd64ead4bb66d91db984e2318`.

Primary sources cached and read directly under `outputs/G727/sources`:

- Heath-Brown 1996 circle-method PDF, SHA-256 `1183E4E349E80E8E3C7E0A99DC13D4C234AB609C9FCF1B85A00F4DA8519D6814`;
- Shparlinski--Xiao arXiv:2601.10113v1 PDF, SHA-256 recorded in TRACE;
- Blomer--Pascadi arXiv:2607.24311 PDF, SHA-256 `D2E5B377F427390E55B8B24917BC9712C220F037BFEC295CCAE882D1A6C76F5A`;
- Pascadi arXiv:2511.08445 PDF, SHA-256 `88F94994462840E2B03BD9CEA38776FA3B65D1023DC6DFE00475BB1FCEB47E8E`;
- Milićević--Qin--Wu arXiv:2511.07550 PDF, SHA-256 `F53A2EF9040B1C6573A2290B372A0FE9C4FEFDA61882281CA6CE4EE90FC163C6`.

No external source is used positively to assert a new H4 cancellation estimate. No target averaging is introduced. No Lean/lake was used. No push was performed.

## Parent-facing conclusion

G727 validates the quadratic-discriminant factor-switch independently and shows exactly what a sign-preserving circle-method attack produces. The legal square root lies on one `2P` lattice, and prime coprime delta moduli turn the completed lattice into a normalized Salié sum with an affine-in-`M` argument. The root-lattice base cancels from the quadratic arithmetic, and the zero mode is an explicit quadratic-character twist.

The transform is therefore real, not cosmetic. But its square-root cancellation is normalization-neutral: completion restores the full physical state count. A new gain has to come from averaging the complete Salié/quadratic-character kernels against the actual linked H4 coefficient.

Shparlinski--Xiao 2026 is a striking kernel-level near-match after the C4 factorization, because the radicand becomes exactly `a AD+b`. It still cannot be inserted: the second Liouville factor and physical selectors give a nonseparable coefficient, and the exact delta method also contains all composite moduli. Current all-modulus Kloosterman theorems do not print the needed shifted-Salié interface.

Thus G727 exposes a much sharper missing theorem but does not obtain the requested fixed logarithmic saving.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
