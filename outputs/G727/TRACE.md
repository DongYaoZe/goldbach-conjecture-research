# G727 TRACE — H4 quadratic-discriminant delta / Salié attack

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g727-260831`  
Logical session: `s_f48a34b41bf739f19ad64513`  
Write scope: `outputs/G727/` only

## 0. Durable setup and protocol

Task packet: `tasks/G727.md`, SHA-256

`4744ed2a38e844adff59cb68806d65b0c1d17187f04a238b09bb80e387665d2f`.

Research protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

A fresh Local Shell logical Goal session was started:

`session=s_f48a34b41bf739f19ad64513`.

The first attempted durable id, guessed from the calendar date as `goldbach-g727-260901`, was rejected by LWS as unknown. No child state or project file was mutated by that failed bind. The authoritative LWS SQLite registry was then inspected read-only and showed the actual dispatch id

`goldbach-g727-260831`

under wave32. Binding that id succeeded:

`goldbach-g727-260831 session=s_f48a34b41bf739f19ad64513`.

Hard constraints retained:

- fixed adversarial even target throughout;
- no target averaging;
- no Lean/lake;
- no push;
- only writes below `outputs/G727`;
- physical Möbius/Liouville and one-count information not reused after any positive norm;
- unfinished/candidate material used only after independent replay when needed;
- Goldbach remains open unless a complete proof is genuinely obtained and audited.

## 1. Certified ancestry read independently

Read hostile-certified Route345:

`synthesis/PARENT_ROUTE_345_hostile_certified_H4_primitive_two_Liouville_reduction.md`

SHA-256

`49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef`.

Also read its certified structural ancestry as needed:

- Route331, SHA `32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae`;
- Route329, SHA `54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c`;
- G681 RESULT, SHA `2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d`;
- G685 RESULT, SHA `b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963`;
- G647 RESULT, SHA `0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b`;
- G668 RESULT, SHA `b38c3d166c3a15a32529c789dda56621f4bb6dbcd64ead4bb66d91db984e2318`.

The maintained H4 mean-square scale is

\[
\mathfrak S_{d,e}\asymp (K/e)T^2
=Y^2/(d^2eK),
\qquad T\asymp Y/(dK),
\quad k\asymp K/e.
\]

Route345 supplies the exact primitive endpoint packet

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\]

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

\[
XY'-X'Y=-c_2s,
\]

and the exact sign compression

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),
\qquad M=XY'.
\]

The same-side gcds `g,h` are only logarithmically large on the hard packet and the primitive determinant `s` is outside the certified logarithmically thin band.

## 2. Route362 was not assumed; its algebra was replayed

Candidate Route362 and G708 were read only after reconstructing the factor-switch independently.

Set

\[
P=akgh.
\]

Since

\[
X'=X+ahs,\qquad Y'=M/X,
\]

the shifted endpoint equation gives

\[
kg(X+ahs)+ah(M/X)=c_2.
\]

Multiplying by `X` yields

\[
kgX^2+(Ps-c_2)X+ahM=0.
\]

Put

\[
C_-=c_2-Ps.
\]

The discriminant is

\[
C_-^2-4PM.
\]

The endpoint identities also give

\[
kgX+ahY'=C_-,
\]

so

\[
C_-^2-4PM=(kgX-ahY')^2.
\]

Thus with

\[
z=kgX-ahY'
\]

one has the exact square-discriminant equation

\[
z^2=C_-^2-4PM.
\]

This independently confirms the algebraic core of candidate Route362. The converse requires the exact divisibility/support/gcd selectors; square discriminant alone is not enough.

## 3. Exact legal root lattice

From the definitions,

\[
C_-+z=2kgX,
\qquad
C_--z=2ahY'.
\]

Hence legal roots satisfy

\[
z\equiv-C_-\pmod{2kg},
\qquad
z\equiv C_-\pmod{2ah}.
\]

The certified populated packet has

\[
(a,k)=(a,g)=(k,h)=(g,h)=1,
\]

so `(kg,ah)=1`. The two moduli above have gcd `2`; the residues are compatible modulo `2`. CRT therefore gives exactly one residue class modulo

\[
\operatorname{lcm}(2kg,2ah)=2akgh=2P.
\]

Thus

\[
z=z_0+Ht,
\qquad H=2P.
\]

This root lattice was then used in the delta completion. It is not legal to pretend `z` ranges densely through all integers.

## 4. Primary delta source

Fetched directly from the Oxford Research Archive:

D. R. Heath-Brown, *A new form of the circle method, and its application to quadratic forms*, J. reine angew. Math. 481 (1996), 149--206.

Local primary PDF:

`outputs/G727/sources/heath_brown_circle.pdf`

SHA-256

`1183E4E349E80E8E3C7E0A99DC13D4C234AB609C9FCF1B85A00F4DA8519D6814`.

Directly inspected Theorem 1. It states for every integer `n` and every `Q>1`

\[
\delta_n=c_QQ^{-2}
\sum_{q\ge1}\sum_{a\bmod q}^{*}
 e_q(an)h(q/Q,n/Q^2),
\]

with `c_Q=1+O_N(Q^{-N})`, `h` smooth, `h(x,y)\ll x^{-1}`, and the stated support restriction.

Applied with

\[
F(t,M)=(z_0+Ht)^2+4PM-C_-^2.
\]

This insertion is linear. The pair sign

\[
\lambda(M)\lambda(M+c_2s)
\]

is retained before any absolute value.

## 5. Exact prime-modulus lattice completion

For a prime delta modulus `q` with `(q,H)=1`, define

\[
\mathcal K_{q,\nu}(A;H,z_0)
=\frac1q\sum_{b(q)}^*e_q(bA)
\sum_{r(q)}e_q(b(z_0+Hr)^2+\nu r),
\]

where

\[
A=4PM-C_-^2.
\]

Completing the quadratic Gauss sum gives

\[
\sum_{r(q)}e_q\left(
 bH^2r^2+(2bHz_0+\nu)r+bz_0^2
\right)
\]

\[
=\varepsilon_q\sqrt q\left(\frac bq\right)
 e_q\left(
 -\nu z_0\overline H
 -\overline b\,\overline{4H^2}\nu^2
 \right).
\]

The `bz_0^2` term cancels exactly. Therefore

\[
\mathcal K_{q,\nu}
=\frac{\varepsilon_q}{\sqrt q}
 e_q(-\nu z_0\overline H)
\sum_{b(q)}^*\left(\frac bq\right)
 e_q\left(bA-\overline b\,\overline{4H^2}\nu^2\right).
\]

This is a normalized Salié sum. The root-lattice base `z_0` is only a linear phase.

For `nu=0`, the `b` sum is a quadratic Gauss sum and

\[
\mathcal K_{q,0}=\varepsilon_q^2(A/q)
\]

for nonzero `A mod q`; it is zero for `A=0 mod q`.

No external theorem is required for this algebraic formula.

## 6. Diagnostic verification

Created `outputs/G727/CHECKER.py` and ran it. Preserved output:

```text
quadratic_discriminant_and_root_lattice=PASS 11568
prime_lattice_poisson_to_salie=PASS 4240
zero_frequency_quadratic_character=PASS 146
C4_shifted_product_radicand=PASS
checks=PASS (diagnostic only)
```

The checker tests:

- endpoint equations and discriminant identity;
- uniqueness of the legal root class modulo `2P`;
- the exact prime Gauss/Salié completion formula;
- zero-frequency quadratic-character reduction;
- C4 shifted-product radicand algebra.

Finite checks are diagnostic only.

## 7. Normalization audit

Let one smooth legal-lattice block have `J` values of `t`. On a dyadic delta shell `q~Q_D`, ordinary completion has dual length about

\[
Q_D/J.
\]

The completion factor `1/q`, the quadratic Gauss size `sqrt(q)`, and the Salié size `sqrt(q)` leave a normalized complete kernel of natural size `q^{o(1)}`. The delta shell bookkeeping is therefore

\[
Q_D^{-2}\times Q_D\times(Q_D/J)\times J\asymp1.
\]

This exactly reconstructs the physical scale; individual Salié square-root cancellation is already spent by the completion.

At a natural nondegenerate discriminant scale, the raw root-lattice step `H=2P` appears on the dual side as a large frequency family rather than disappearing.

Conclusion: any fixed-log gain must be an **average theorem for the complete kernels against the physical coefficient**, not a pointwise Weil/Salié estimate.

## 8. Primary shifted-Salié near-match

Fetched directly from arXiv:

I. E. Shparlinski and Y. Xiao, *Shifted bilinear sums of Salié sums and the distribution of modular square roots of shifted primes*, arXiv:2601.10113v1 (15 Jan 2026).

PDF:

`outputs/G727/sources/shparlinski_xiao_2601.10113.pdf`

SHA-256

`6BAB12AAC2A001DEBD50FF638C526BC46CD778E06DCD4B64EDD0279D56475C3E`.

The paper fixes a large prime modulus and defines the Type-II sum

\[
W_{a,b,\lambda}(\alpha,\beta;M,N)
=\sum_m\sum_n\alpha_m\beta_n
\sum_{x^2\equiv amn+b(q)}e_q(\lambda x).
\]

Directly inspected Theorem 2.5. It gives a nontrivial bound in suitable ranges for separable complex weights `alpha_m beta_n`.

The certified C4 anatomy behind Route345 gives

\[
M=p_x^2AD,
\qquad
M+c_2s=q_x^2BC,
\]

so

\[
C_-^2-4PM=(-4Pp_x^2)AD+C_-^2.
\]

Thus the **prime-modulus kernel geometry literally matches** Shparlinski--Xiao's shifted product `amn+b` after fixing outer variables.

But the exact H4 coefficient is

\[
\mu(A)\mu(D)\mu(B)\mu(C)
\]

with

\[
q_x^2BC=p_x^2AD+c_2s.
\]

The factor `mu(B)mu(C)` is joint in `(A,D)`, not a separable coefficient. The physical legality/localizer data is linked as well. Therefore Theorem 2.5 cannot be applied literally.

Its hypothesis `gcd(a lambda,q)=1` also excludes the zero-frequency piece, which is exactly the quadratic-character correlation above.

## 9. Current all-modulus Kloosterman audit

Fetched/read current primary sources:

1. V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.
   PDF SHA:
   `D2E5B377F427390E55B8B24917BC9712C220F037BFEC295CCAE882D1A6C76F5A`.

   Directly inspected Theorem 1.1. It treats arbitrary complex separable sequences against ordinary Kloosterman sums `S(am,n;c)` for all moduli and gives a power saving in the critical range. It is not printed for the quadratic-character-twisted Salié kernel produced here.

2. A. Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445.
   PDF SHA:
   `88F94994462840E2B03BD9CEA38776FA3B65D1023DC6DFE00475BB1FCEB47E8E`.

3. D. Milićević, X. Qin and X. Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550.
   PDF SHA:
   `F53A2EF9040B1C6573A2290B372A0FE9C4FEFDA61882281CA6CE4EE90FC163C6`.

The latter two were checked as current context. No printed interface found among these sources accepts the exact all-modulus shifted-Salié / linked-four-Möbius coefficient produced by G727.

No external source is used positively to claim a new H4 saving.

## 10. Selector / extension audit

A bare square detector has a clean Salié completion. The physical packet is more restrictive.

The legal congruences are captured by the `2P` root lattice, but endpoint squarefree masks, target masks, positivity/support, one-count constraints and the punctured-tau localizer/root-number kernel are linked to `(M,t)`.

It is not valid to drop them from a signed sum. If one Fourier-completes the exact selector instead, its Fourier coefficients form a new dual coefficient array. Parseval/Cauchy controls that array in a positive norm, and without a theorem coupling the array to the Salié kernel this returns the unsaved energy scale.

This was treated as an independent theorem-interface obstruction rather than hidden under a generic `N^{o(1)}`.

## 11. Final analytic conclusion

The delta route produces a genuine, sign-preserving theorem-facing kernel, but no fixed logarithmic saving is obtained.

The strongest safe successor is an all-modulus physical delta-Salié covariance theorem that proves, for some fixed `delta>0`,

\[
\mathcal D_{d,e}(Q_D)
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta},
\]

with both Liouville signs, the exact `2P` root lattice, all delta moduli (including `(q,2P)>1`), and the physical selector/Fourier coefficient retained until cancellation is extracted.

On prime coprime delta moduli the kernels are normalized Salié sums; the zero mode is quadratic-character-twisted; composite moduli are the corresponding imprimitive quadratic-Gauss/Kloosterman hybrids.

No current checked theorem closes this aggregate.

Status:

- independent Route362 algebra: **PASS / proved lemma**;
- legal `2P` root lattice: **PASS / proved lemma**;
- sign-preserving delta insertion: **PASS**;
- prime lattice-to-Salié completion: **PASS / proved lemma**;
- individual Salié bound yields H4 saving: **FAIL as a mechanism / normalization-neutral**;
- Shparlinski--Xiao kernel match: **real near-match but coefficient/prime-only mismatch**;
- current all-modulus Kloosterman attachment: **no literal source match**;
- requested fixed-log H4 saving: **OPEN**;
- H4: **OPEN**;
- Goldbach: **OPEN**.

No target averaging, no Lean/lake, no push.

## Finalization

Final acceptance checks on 2026-09-01:

- `python outputs/G727/CHECKER.py`: PASS (`11568` quadratic/root-lattice cases; `4240` prime Salié-transform cases; `146` zero-frequency character cases; C4 radicand identity PASS).
- scoped `git status --short -- outputs/G727`: only `?? outputs/G727/`.
- scoped `git diff --check -- outputs/G727`: clean.
- Local Shell secret scan over `outputs/G727/**/*`: zero findings.
- `RESULT.md` explicitly retains `NO FIXED-LOG` and `Goldbach remains OPEN` verdicts.
- `RESULT.md` frozen read-only.
- final `RESULT.md` SHA-256: `4bf36a931dcb4b8b6f7579bfc1f749a8f815386bf70ae12c108ffe9cf2bcdf60`.
- `RESULT.sha256` written with the same hash.

No Lean/lake was used. No push was performed. All G727 writes stayed under `outputs/G727`.
