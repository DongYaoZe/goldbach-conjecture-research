# G547 RESULT — REPAIR: the proper-projector `M^{-2}` exponent survives, but G536's all-character proof is not source-legal

Date: 2026-08-31

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

G536's main numerical conclusion survives, but **not by the proof as written**.

The literal flaw is serious and already has a hostile precedent: G536 expands the reciprocal phase into **all characters modulo `d`**, bounds every Gauss sum by `d^{1/2+o(1)}`, and then invokes two `D^2+\text{length}` multiplicative-large-sieve moments as though Vaughan's character large sieve were an all-character theorem. It is not. Vaughan Theorem 4 is explicitly a **primitive-character** theorem, with `q/phi(q)` weight. G446 previously gave a fixed-power principal-character counterexample to exactly this shortcut in G418.

After exact conductor decomposition, however, the proper-projector block can be repaired. The exact induced Gauss factor makes the low-conductor and principal faces *smaller*, and a conductor-by-conductor application of the primitive large sieve yields the same final block exponent

\[
\boxed{
\mathfrak C(M)
\ll Q^2H\,M^{-2}(\log N)^C
}
\tag{1}
\]

through the complete small/intermediate quotient range

\[
M\le H(\log N)^K.
\]

A second repair handles nonprimitive additive numerators `(Nh,d)>1`; after exact numerator-gcd descent they do not worsen (1). The large-M absolute handoff is also valid. Consequently, for every fixed `A>0`, there exists `B=B(A)` such that the complete **proper-projector** material-frequency tail

\[
\boxed{m>(\log N)^B}
\]

is

\[
\boxed{O_A(Q^2H(\log N)^{-A})}
\tag{2}
\]

before the Route125 Poisson normalization, and hence

\[
\boxed{O_A(N(\log N)^{-A})}
\tag{3}
\]

physically after the exact `H^{-1}` factor.

Thus the exact repaired M-exponent is still

\[
\boxed{M^{-2}}.
\]

The remaining nonprimitive-lift theorem is genuinely compressed to

\[
\boxed{2\le m\le(\log N)^B.}
\]

Fixed `m` remains critical: the `M^{-2}` factor is then only a constant, and the hostile exact `m=3`, `q=3p`, `N=2^k` atom has coefficient magnitude tending `1/2`. No hidden squarefree/coprimality/semiprime-density factor tends to zero.

This result concerns the **nonprimitive proper-projector correction**. It does **not** delete the primitive M2 `m=1` physical face. Goldbach remains **OPEN**.

---

## 1. Exact starting block

On the balanced M2 geometry

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
U=P_1P_2=N^\beta=QH,
\qquad
\frac47<\beta<\frac7{12},
\]

G535/G517 certify that all nonprimitive conductor lifts equal the negative proper part of the primitive divisor projector. A dyadic proper quotient block `m~M`, `d~D=Q/M`, has the theorem-facing form

\[
\boxed{
\mathfrak C(M)=
\sum_{dm\asymp Q}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{d,m,h}(u)
 e_d\!\left(Nh\overline{mu}\right).
}
\tag{4}
\]

All inverses are on the exact unit support; squarefree and coprimality restrictions are retained. The original Route125 material-frequency normalization is

\[
\boxed{H^{-1}.}
\tag{5}
\]

The `m=1` physical face is absent from (4).

---

## 2. `v=mu` grouping: PASS, with a stronger multiplicity ledger

Group the whole dyadic quotient block **before Cauchy**:

\[
c_M(v)=
\sum_{mu=v\atop m\asymp M,\ u=p_1p_2\asymp U}
\frac{\mu(m)}{\phi(m)}c(u),
\tag{6}
\]

with exact one-variable restrictions from the fixed tensor cell included.

G536 called the representation multiplicity merely divisor-bounded. For the range in which (1) is used one can do better. Since

\[
M\le H(\log N)^K,
\qquad
H=N^{\beta-1/2},
\qquad
P_i=N^{\beta/2+o(1)},
\]

and `beta<1`, one has a fixed-power separation

\[
M\ll P_iN^{-c_\beta}.
\]

Hence the two P-sized prime factors of `v` are uniquely identifiable, up to the bounded ordered swap when the two prime boxes overlap; then `m` is forced. The relevant representation multiplicity is therefore `O(1)` per fixed prime-box/tensor cell.

Using

\[
\sum_{m\asymp M}\frac1{\phi(m)^2}\ll M^{-1}
\tag{7}
\]

and the ordered-semiprime coefficient energy

\[
\sum_u|c(u)|^2\ll U(\log N)^C,
\]

gives the sharper theorem-facing estimate

\[
\boxed{
E_M:=\sum_v|c_M(v)|^2
\ll \frac UM(\log N)^C.
}
\tag{8}
\]

This sharpening matters for an arbitrary-log tail: a generic unspecified `N^{o(1)}` cannot simply be beaten by choosing a larger fixed power of `log N`.

Squarefree and coprimality restrictions only reduce the positive energy. When a fixed numerator-gcd factor remains, its coprimality restriction is retained in the corresponding fixed-g coefficient and again does not enlarge (8).

### Inverse-totient square mass

Equation (7) is valid in the unrestricted dyadic family. One convenient proof, recorded in the already-hostile-audited G491 ledger, writes

\[
g(n)=\left(\frac n{\phi(n)}\right)^2=1*a,
\qquad a(p)=O(p^{-1}),
\]

so `sum_d |a(d)|/d<infinity`, hence `sum_{n<=X}g(n)<<X`; on `n~M`, `phi(n)^{-2}=g(n)n^{-2}` gives (7). Exact squarefree/coprime restrictions only decrease the sum.

---

## 3. Source failure in G536: Vaughan Theorem 4 is primitive only

For primitive numerator `(A,d)=1`, unit-group Fourier inversion is exact:

\[
e_d(A\bar v)
=rac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi;A)\chi(v).
\tag{9}
\]

The sum in (9) is over **all** characters. G536 then uses, schematically,

\[
\sum_{d\asymp D}\sum_{\chi\bmod d}|H_\chi|^2
\ll(D^2+H)H,
\tag{10}
\]

\[
\sum_{d\asymp D}\sum_{\chi\bmod d}|V_\chi|^2
\ll(D^2+MU)E_M.
\tag{11}
\]

The cited primary theorem does not state (10)--(11). Vaughan, *Math 571 Chapter 5: The Large Sieve*, Theorem 4, states

\[
\boxed{
\sum_{q\le Q}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (N+Q^2)\sum_n|a_n|^2,
}
\tag{12}
\]

and explicitly says `*` means **primitive characters**.

G446 already proved that replacing all imprimitive Gauss sums by `sqrt(d)` and then using a `D^2` all-character moment can fail by a fixed power; the principal character is enough to falsify the literal shortcut.

Therefore the written G536 large-sieve attachment is **FAIL AS WRITTEN**.

---

## 4. Exact conductor repair

Let `chi mod r_0` be induced from primitive `psi mod c`, with squarefree

\[
r_0=cs,
\qquad(c,s)=1.
\]

On primitive numerator support, the exact induced Gauss identity is

\[
\tau_{r_0}(\chi;A)
=\mu(s)\psi(s)\overline{\psi(A)}\tau_c(\psi),
\tag{13}
\]

so the outer squarefree modulus sign gives

\[
\boxed{
\mu(r_0)\tau_{r_0}(\chi;A)
=\mu(c)\psi(s)\overline{\psi(A)}\tau_c(\psi).
}
\tag{14}
\]

The lift Möbius factor is consumed exactly. The correct proof therefore decomposes conductors first and applies (12) only to primitive `psi`.

For one fixed dyadic conductor/lift cell, if the h-length is `H_0`, the grouped-v length is

\[
X:=MU,
\]

and its L2 energy is `E`, Vaughan's primitive theorem gives

\[
\boxed{
F(c)
\ll
c^{-1/2}
\big((c^2+H_0)H_0\big)^{1/2}
\big((c^2+X)E\big)^{1/2}
(\log N)^C.
}
\tag{15}
\]

The `c^{-1/2}` is the exact result of splitting

\[
\frac{\sqrt c}{\phi(c)}
=\left(\frac c{\phi(c)}\right)^{1/2}
\left(\frac1{\phi(c)}\right)^{1/2}
\]

between the two primitive large-sieve moments. The dyadic induced-lift sum costs only fixed logarithmic factors through its exact `1/phi(s)` weight.

Equation (15) includes the principal conductor `c=1`. Thus the principal face is not omitted; it is smaller precisely because its exact Gauss factor is constant-sized rather than `sqrt(r_0)`.

---

## 5. The full-modulus `D^2` dominance and the `M^{-2}` algebra are correct

Set

\[
D=Q/M,\qquad X=MU,\qquad U=QH.
\]

If

\[
M\le H(\log N)^K,
\]

then

\[
\frac X{D^2}
=rac{MU}{D^2}
=rac{M^3H}{Q}
\le \frac{H^4}{Q}(\log N)^{3K}.
\tag{16}
\]

At the hostile endpoint `beta=7/12`,

\[
H^4/Q=N^{-1/6},
\]

and the margin is larger below it. Also `H/D^2` is smaller. Thus `D^2` genuinely dominates both sequence lengths at the full-modulus face throughout the strict beta range.

With (8), the full-conductor instance of (15) is

\[
D^{-1/2}(D^2H)^{1/2}
\left(D^2\frac UM\right)^{1/2}
=D^{3/2}\sqrt{\frac{HU}{M}}(\log N)^C.
\]

Since `D=Q/M` and `U=QH`,

\[
\boxed{
D^{3/2}\sqrt{HU/M}
=\frac{Q^2H}{M^2}.
}
\tag{17}
\]

There is no missing `D`, `M`, `U`, or `H` factor in this algebra.

---

## 6. Imprimitive characters and principal character do not worsen (17)

For any primitive conductor `1<=c<=D`, compare (15), with `H_0=H`, to

\[
B_0:=D^{3/2}\sqrt{HE}.
\]

Expanding the squared ratio gives

\[
\boxed{
\frac{F(c)^2}{B_0^2}
\ll
\frac1{D^3}
\left(c^3+cX+cH+\frac{HX}{c}\right)(\log N)^C.
}
\tag{18}
\]

The first three terms are bounded by the full-modulus ratios already controlled in (16). The fourth is worst at `c=1` and equals

\[
\frac{HX}{D^3}
=\left(\frac{M^2H}{Q}\right)^2.
\tag{19}
\]

For `M<=HL^K`,

\[
\frac{M^2H}{Q}
\le \frac{H^3}{Q}L^{2K},
\]

whose hostile-top exponent is `-1/4`. Thus the principal conductor and every other low-conductor family are fixed-power below the repaired ceiling.

After summing dyadic conductor lifts, (17) survives with a fixed logarithmic loss. This is exactly the conductor repair missing from G536.

---

## 7. Nonprimitive additive numerator: repaired, not ignored

G536's displayed Fourier step implicitly assumes `(Nh,d)=1`. To justify its global tail wording, partition instead by

\[
g=(Nh,d),
\qquad d=gr.
\tag{20}
\]

Because `d` is squarefree, put

\[
a=(g,N),
\qquad t=g/a,
\qquad(a,t)=1.
\]

Then `t|h`; write `h=t h_0`. The reciprocal phase descends exactly:

\[
\boxed{
 e_d(Nh\bar v)
=e_r\!\left((N/a)h_0\bar v\right),
}
\tag{21}
\]

and exactness of the gcd gives

\[
\left((N/a)h_0,r\right)=1.
\]

Thus the reduced h-length is `H/t`, and the reduced physical modulus is at most `D/g`. We may now apply the conductor repair (15) on this genuinely primitive reduced numerator.

If `c<=D/g` is the primitive character conductor, the squared ratio to `B_0^2=D^3HE` is

\[
\frac1{tD^3}
\left(c^3+cX+\frac Ht c+\frac{HX}{tc}\right).
\tag{22}
\]

Using `g=at` and `c<=D/(at)` gives the envelopes

\[
\frac1{a^3t^4},
\quad
\frac{X}{at^2D^2},
\quad
\frac{H}{at^3D^2},
\quad
\frac{HX}{t^2D^3}.
\tag{23}
\]

After square roots, the first is absolutely summable:

\[
\sum_{a\mid\operatorname{rad}(N)}a^{-3/2}
\sum_{t\ge1}t^{-2}\ll1.
\tag{24}
\]

The other three carry respectively the fixed-power-small factors

\[
(X/D^2)^{1/2},\qquad
(H/D^2)^{1/2},\qquad
(HX/D^3)^{1/2}=M^2H/Q,
\]

so their residual divisor/harmonic sums, even if `N^{o(1)}`, are absorbed by a fixed positive power. They cannot contaminate the main arbitrary-log ledger.

Hence numerator-gcd descendants preserve the same repaired block theorem:

\[
\boxed{
\mathfrak C(M)
\ll Q^2H M^{-2}(\log N)^C,
\qquad M\le H(\log N)^K.
}
\tag{25}
\]

This is a new repair supplied by G547; it should replace any statement that primitive numerator support alone automatically covers the literal proper-projector family.

### Nonunit faces

No extra nonunit main term appears. The original reciprocal phase already requires `(v,d)=1`. After (21), characters modulo `r` extended by zero enforce `(v,r)=1`; the remaining `(v,g)=1` restriction is kept in the fixed-g coefficient and only lowers its L2 mass.

---

## 8. Large-M handoff and exact largest tail

For large quotient blocks, direct absolute incidence gives

\[
\boxed{
\mathfrak C(M)
\ll \frac QM H U(\log N)^C
=\frac{Q^2H^2}{M}(\log N)^C.
}
\tag{26}
\]

Thus all

\[
M\ge H(\log N)^K
\]

are `O_A(Q^2HL^{-A})` once K is chosen sufficiently large.

For

\[
L^B<M\le HL^K,
\]

equation (25) is a geometric dyadic `M^{-2}` tail. Choosing B large relative to A and the fixed legal-localizer exponent C gives

\[
\sum_{M>L^B}\mathfrak C(M)
\ll_A Q^2H L^{-A}.
\]

Therefore the largest clean repaired statement is exactly the one G536 wanted:

\[
\boxed{
\text{the complete literal proper-projector tail }m>L^{B(A)}
\text{ is arbitrary-log negligible.}
}
\tag{27}
\]

The notation `B(A)` presumes the fixed normalized Route125 localizer class; more explicitly it is `B(A,C_{loc})`.

After the exact Route125 `H^{-1}` factor,

\[
\boxed{
\mathcal C_{m>L^B}
=O_A(NL^{-A}).
}
\tag{28}
\]

---

## 9. Fixed `m` is not secretly small

The repaired bound (25) gives, for fixed admissible `m_0>1`, only a constant factor `m_0^{-2}`. Every exact restriction has constant, not vanishing, density:

- `1/phi(m_0)` is constant;
- `(d,m_0)=1` and squarefreeness remove only fixed local factors;
- P-sized primes are eventually automatically coprime to fixed `m_0`;
- admissible fixed-target/frequency coprimality restrictions remove only fixed residue proportions.

The exact infinite diagnostic from G517/G535 is decisive. For `N=2^k`, `q=3p`, `m=s=3`,

\[
\boxed{
\mathcal L_{s=3}(3p;A,B)
=-\frac12e_p(B\overline{3A})
-\frac1{2(p-1)}.
}
\tag{29}
\]

The leading coefficient tends to magnitude `1/2`, and the induced conductor-p character subspace has asymptotic rank density `1/2`. Thus fixed m cannot be discarded by a hidden coefficient-density, low-rank, or prime-density argument.

This does not prove a lower bound for the complete physical sum; it proves that a new phase-sensitive fixed-cofactor theorem is still required.

---

## 10. PASS / REPAIR / FAIL table

| Item audited | G547 verdict |
|---|---|
| exact nonprimitive lifts = negative proper projector | **PASS — hostile-certified G517/G535 algebra** |
| `v=mu` before Cauchy | **PASS** |
| semiprime/product multiplicity | **PASS after sharpening: O(1) in the `M<=H polylog << P` range** |
| `sum_v |c_M(v)|^2 << U/M` | **PASS after fixed-log localizer repair, eq. (8)** |
| `sum_{m~M} phi(m)^(-2) << M^-1` | **PASS** |
| Fourier inversion on unit support | **PASS** |
| use Vaughan primitive large sieve directly on all characters | **FAIL AS WRITTEN** |
| exact conductor decomposition of all characters | **PASS / required repair** |
| principal character | **separately included; fixed-power smaller** |
| imprimitive character faces | **included by conductor repair; no worse exponent** |
| nonprimitive additive numerator `(Nh,d)>1` | **REPAIR via exact gcd descent, eqs. (20)--(25)** |
| `D^2 >> H,MU` at full modulus for `M<=H polylog` | **PASS with fixed-power margin** |
| Cauchy algebra to `Q^2H/M^2` | **PASS exactly** |
| exact block exponent after all repairs | **`M^{-2}`** |
| Route125 `H^{-1}` restoration | **PASS** |
| large-M absolute handoff | **PASS** |
| full tail `m>L^B` arbitrary-log negligible | **PASS AFTER REPAIR** |
| fixed m receives asymptotic density saving | **NO** |
| all nonprimitive `s>1` lifts deleted | **NO; only reduced to `2<=m<=L^B`** |
| primitive M2 `m=1` face | **OPEN / untouched** |
| Goldbach conjecture | **OPEN** |

---

## 11. Parent-facing corrected statement

The promotable G536 theorem should not cite an unspecified “all-character large sieve.” It should be stated as follows.

> **Repaired proper-projector tail lemma.** Fix a compact strict balanced-M2 beta strip and the normalized Route125 localizer class. For `m~M`, after exact numerator-gcd descent and exact character-conductor decomposition, Vaughan's primitive multiplicative large sieve gives
> \[
> \mathfrak C(M)\ll Q^2H M^{-2}(\log N)^C
> \]
> for `M<=H(log N)^K`. Direct incidence gives
> \[
> \mathfrak C(M)\ll Q^2H^2M^{-1}(\log N)^C
> \]
> for all M. Hence for every A there is B(A) such that every proper quotient `m>(log N)^B` is `O_A(Q^2H(log N)^(-A))` before Route125 normalization.

This is a genuine nonprimitive-dimensional compression. It leaves the polylogarithmically many small proper quotients and leaves the primitive M2 face completely untouched.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

## Sources

Primary/source-facing details are recorded in `outputs/G547/SOURCE_AUDIT.md`. Principal inputs include Vaughan Theorem 4, exact induced Gauss factorization as audited in G446/G448, hostile-certified proper-projector algebra G517/G535, and hostile-certified inverse-totient/localizer ledgers G491/Route206.
