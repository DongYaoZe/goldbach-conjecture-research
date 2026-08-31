# G544 PROVISIONAL — blind end-to-end audit of the M1 induced-conductor projection

Date: 2026-08-31
Blind status: **FROZEN BEFORE ANY ACCESS TO G531 / Route230 / Route233 / Route234 OR DERIVED SYNTHESIS**

## Provisional verdict

**PASS on the low-conductor projection mechanism.** The apparent `2 <= d < K` primitive-conductor obstruction in the detached positive product variance is an artifact of applying positive Cauchy before the induced characters are projected inside the actual q-dependent covariance.

The exact low-conductor contribution can be kept linear through the full lift family `q=ds`. For one fixed primitive character `psi mod d` its complete induced family is

\[
\boxed{\ll XY\,d^{-1/2}N^{o(1)}}.
\]

A dyadic conductor block `d~D` is therefore

\[
\boxed{\ll XY\,D^{3/2}N^{o(1)}}.
\]

Summing `2<=d<K` gives

\[
\boxed{\mathcal D_{<K}\ll XYK^{3/2}N^{o(1)}=QH^2K^{3/2}N^{o(1)}}.
\]

Since `H,K < N^{1/12+o(1)}` and `Q=N^{1/2}`,

\[
\frac{QH^2K^{3/2}}{Q^2H}
=\frac{HK^{3/2}}Q
\le N^{-7/24+o(1)}.
\]

Thus the whole low primitive-conductor spectrum is fixed-power negligible relative to the raw critical covariance scale `Q^2H`.

This does **not** delete M1. The high-conductor range `d>=K` is still only controlled at the critical `Q^2H` scale by the already-audited primitive-large-sieve side, and the later subcritical signed/high-conductor theorem remains open.

Goldbach remains OPEN.

---

## 1. Blind inputs and exact M1 scales

Only the task-authorized pre-G531 material was used:

- `00_RESEARCH_PROTOCOL.md`;
- Route207;
- G496 and G497;
- G511, G512, G514;
- the exact induced-character/Gauss identities contained in that pre-G531 infrastructure.

No G531, Route230, Route233, Route234, or synthesis derived from G531 was read before this file was written.

On one strict nonresonant M1 cell,

\[
Q=N^{1/2},\qquad X=PT_1=QK,\qquad Y=HT_2,\qquad K=H/T_2.
\]

Hence

\[
\boxed{XY=QH^2}.
\tag{1.1}
\]

Route207/G496 gives the centered physical covariance

\[
\mathcal D_{nr}
=\sum_{q\asymp Q}\mu(q)
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}\Delta_q(a)B_q(a),
\tag{1.2}
\]

with principal/Ramanujan component already separated. The exact resonance `t_2|h` has already been deleted in the certified pre-G531 infrastructure.

The detached positive-energy proof creates the low-conductor object `E_<K`. G544 does not start from that positive square. It returns to the linear covariance (1.2) and projects each induced character there.

---

## 2. Fourier expansion valid for nonunit numerator

Let

\[
A:=Nh,\qquad u:=pt_1t_2,
\]

with the physical reciprocal support `(u,q)=1`. For every integer `A`, not only units, Fourier inversion on the unit group is exact:

\[
e_q(A\bar u)
=\frac1{\phi(q)}
\sum_{\chi\bmod q}
G_q(\chi;A)\chi(u),
\tag{2.1}
\]

where

\[
G_q(\chi;A)
:=\sum_{x\bmod q}^{*}\chi(x)e_q(Ax).
\tag{2.2}
\]

The principal character in (2.1) is the Ramanujan term already separated by the centered-covariance decomposition. G544 concerns only the nonprincipal characters.

Because the outer coefficient is `mu(q)`, every contributing `q` is squarefree.

---

## 3. Exact induced Gauss identity with numerator gcd retained

Write

\[
q=ds,\qquad (d,s)=1,
\]

and let `chi mod q` be induced from a primitive nonprincipal `psi mod d`. CRT gives exactly

\[
\boxed{
G_{ds}(\chi;A)
=c_s(A)\,\psi(s)\,\overline{\psi(A)}\,\tau_d(\psi),
}
\tag{3.1}
\]

where the right side is zero when `(A,d)>1`, because the primitive character is extended by zero. For every primitive `psi`,

\[
|\tau_d(\psi)|=\sqrt d.
\tag{3.2}
\]

For squarefree `s`, put

\[
g=(A,s).
\]

Then the Ramanujan factor is

\[
\boxed{
c_s(A)=\mu(s/g)\phi(g).}
\tag{3.3}
\]

The familiar primitive-numerator formula is only the special case `g=1`; G544 keeps (3.3) because the task explicitly requires the numerator-gcd layers.

Multiplying by `mu(q)=mu(d)mu(s)` changes phases/signs but not the magnitude. The critical normalization is the `1/phi(q)` in (2.1).

---

## 4. The numerator-gcd factor cancels locally against the lift denominator

Fix `d`, primitive `psi mod d`, and one physical tuple `(p,t_1,h,t_2)`. Let `A=Nh`, `u=pt_1t_2`. Only lifts `s` with `(s,du)=1` are physically allowed; this is exactly the inducing-cofactor local exclusion, and it can only reduce an upper bound.

For a permitted squarefree lift `s`, (3.1)--(3.3) give

\[
\frac{|G_{ds}(\chi;A)|}{\phi(ds)}
=\frac{\sqrt d\,\phi((A,s))}{\phi(d)\phi(s)}.
\tag{4.1}
\]

Write `s=gv` with `g=(A,s)`. Since `s` is squarefree,

\[
\phi(s)=\phi(g)\phi(v),
\]

so the apparent numerator-gcd enlargement cancels **exactly**:

\[
\boxed{
\frac{|G_{ds}(\chi;A)|}{\phi(ds)}
=\frac{\sqrt d}{\phi(d)\phi(v)}.
}
\tag{4.2}
\]

Now sum the q-lifts `ds~Q`. Grouping by the squarefree divisor `g|A`,

\[
\sum_s \frac{|G_{ds}(\chi;A)|}{\phi(ds)}
\ll
\frac{\sqrt d}{\phi(d)}
\sum_{g|A}
\sum_{v\asymp Q/(dg)}\frac{\mu^2(v)}{\phi(v)}.
\tag{4.3}
\]

The inner reciprocal-totient sum is `N^{o(1)}` uniformly in its dyadic scale, and

\[
\tau(A)=\tau(Nh)=N^{o(1)}
\]

uniformly for the fixed adversarial target and material `h` range. Also `d/phi(d)=N^{o(1)}`. Hence

\[
\boxed{
\sum_{s:\,ds\sim Q}
\frac{|G_{ds}(\chi;Nh)|}{\phi(ds)}
\ll d^{-1/2}N^{o(1)}.
}
\tag{4.4}
\]

This is the key point: numerator gcds with the inducing cofactor do **not** restore a factor `s`, `g`, or `Q/d`.

If `(Nh,d)>1`, the primitive Gauss factor is zero, so those numerator-gcd states are even easier.

---

## 5. Why the q-dependent complementary packet may stay inside the projection

The induced character modulo `q=ds` is

\[
\chi(n)=\psi(n)1_{(n,s)=1}.
\]

Thus the actual `p,t_1,t_2,h` transforms depend on the lift `s` through local exclusions. In particular the complementary `(h,t_2)` packet is genuinely q-dependent and should not be detached and replaced by a universal positive energy before the projection.

For the linear bound, however, this dependence is harmless. For each fixed physical tuple, the permitted-lift condition `(s,pt_1t_2)=1` only removes terms from (4.3). The numerator dependence through `(Nh,s)` was already handled exactly by (4.2). Therefore the complete q-dependent packet can remain inside the linear sum all the way through the lift projection.

Using only the dyadic/tensor-separated `L^1` lengths,

\[
\sum_{p,t_1}|a_{p,t_1}|\ll XN^{o(1)},
\qquad
\sum_{h,t_2}^{nr}|b_{h,t_2}|\ll YN^{o(1)},
\tag{5.1}
\]

(4.4) yields for one fixed primitive character

\[
\boxed{
|\mathcal D(d,\psi)|
\ll \frac{XY}{\sqrt d}N^{o(1)}.
}
\tag{5.2}
\]

No Cauchy inequality, zero-density theorem, prime-distribution theorem, or target average is used here.

---

## 6. Dyadic conductor blocks

On a dyadic block `d~D`, the total number of primitive characters is at most

\[
\sum_{d\asymp D}\phi(d)\ll D^2.
\]

Summing (5.2) absolutely over the block gives

\[
\boxed{
\mathcal D_D
\ll XYD^{3/2}N^{o(1)}.
}
\tag{6.1}
\]

This is exactly the scale named in the G544 task.

Since (6.1) is increasing in `D`, dyadic summation over `2<=d<K` gives

\[
\boxed{
\mathcal D_{2\le d<K}
\ll XYK^{3/2}N^{o(1)}.
}
\tag{6.2}
\]

Using (1.1),

\[
\mathcal D_{2\le d<K}
\ll QH^2K^{3/2}N^{o(1)}.
\tag{6.3}
\]

The Route207 raw critical scale is `Q^2H`. Their ratio is

\[
\boxed{
\frac{HK^{3/2}}Q.
}
\tag{6.4}
\]

On every strict M1 cell,

\[
H<N^{1/12+o(1)},\qquad K<N^{1/12+o(1)},\qquad Q=N^{1/2},
\]

hence

\[
\boxed{
\frac{HK^{3/2}}Q
\le N^{-7/24+o(1)}.
}
\tag{6.5}
\]

Thus the full low-conductor family has a very large fixed-power spare, including the hostile limiting top.

---

## 7. Principal, nonunits, local exclusions, fixed target

### Principal conductor `d=1`

Principal centering removes the principal character from the covariance. The corresponding physical Ramanujan packet was independently bounded in Route207/G496 by

\[
\ll QH^2N^{o(1)},
\]

which is fixed-power below `Q^2H`. It must not be counted again in (6.2).

### Nonunits in `u=pt_1t_2`

The reciprocal physical packet itself requires `(u,q)=1`. In the conductor decomposition:

- a prime divisor of `d` in `u` is already killed by the primitive character extended by zero;
- a prime divisor of `s` in `u` is excluded by the induced-character local factor `1_{(u,s)=1}`.

These are exact restrictions and only decrease the linear upper bound.

### Numerator gcd

No assumption `(Nh,q)=1` was silently inserted. Gcd with `d` annihilates the primitive Gauss term; gcd with `s` is handled by the exact cancellation (4.2). The fixed target `N` enters only through the divisor set `g|Nh`, whose cardinality is `N^{o(1)}`. No average over `N` is used.

---

## 8. Exceptional real/quadratic characters and incompatible conductors

The low-conductor proof uses only

\[
|\tau_d(\psi)|=\sqrt d
\]

and an absolute count of primitive characters. Therefore a real character, quadratic character, or a character associated with a possible near-one/Siegel zero obeys exactly the same bound (5.2). No exceptional-zero separation is required in the low range.

In fact fixed-order sectors are much smaller by the independent pre-G531 G514 count, but G544 does not need that extra saving.

Because every physical `q` is squarefree, a primitive conductor can appear only if it divides a squarefree modulus. Primitive conductors containing a square factor are absent. Even squarefree conductors carrying a factor `2` do not create a hidden family: nonprincipal characters modulo `2m` are induced from the odd part, so their primitive conductor is not `2m`. Quadratic characters whose fundamental conductor contains a factor `4` likewise cannot occur as primitive conductors dividing squarefree `q`.

Thus there is no exceptional-conductor gap hidden in (6.2).

---

## 9. Exact splice to the high-conductor large-sieve side

The primitive conductor spectrum is partitioned as follows:

1. `d=1`: principal/Ramanujan packet, already power-small;
2. `2<=d<K`: the linear induced-conductor projection (6.2), power-small by (6.5);
3. `d>=K`: the G496/G512 primitive-large-sieve side.

For the third range, the audited product variance is

\[
V_A^{d\ge K}\ll QX N^{o(1)},
\]

while the exact nonresonant complementary energy is

\[
V_B\ll Q^2Y N^{o(1)}.
\]

Consequently

\[
(V_A^{d\ge K})^{1/2}V_B^{1/2}
\ll Q^2H N^{o(1)}.
\tag{9.1}
\]

Choosing the boundary convention `d<K` versus `d>=K` makes these three pieces disjoint and exhaustive. There is no double counting and no conductor gap.

The exact `q/d` local exclusions in G512 are compatible with both sides: they are retained in the low linear projection and are a valid `N^{o(1)}` envelope on the high positive-energy side.

---

## 10. What obstruction was artificial, and what remains real

The G496 low-energy remainder

\[
\mathcal E_{<K}
\]

is a genuine obstruction to the **proof architecture that first forms the detached positive product variance**. There, induced repetitions of a low primitive character are squared before the Gauss coefficient and the q-dependent complementary packet can be used.

Inside the original linear covariance, the same induced family carries the exact Gauss size `sqrt(d)` together with `1/phi(ds)`. The q-lift sum is only `d^{-1/2}N^{o(1)}` per primitive character. Summing all low primitive characters still leaves the fixed-power margin (6.5).

Therefore the low-conductor `E_<K` obstruction is not a physical M1 obstruction; it is an artifact of premature positive energy.

What remains is the already-known high-conductor problem. The `d>=K` large-sieve side reaches only the **critical** power `Q^2H`; it does not produce the `K^{-eta}` saving (or sufficient arbitrary-log saving on subpower K) required for final deletion after the Route125 logarithmic normalization.

Equivalently, the surviving theorem may still be formulated as a signed high-conductor/primitive-Gauss covariance theorem or in the determinant coordinates reached by G514. G544 does not prove that successor theorem.

---

## 11. Blind source hashes

- G544 task: `6C04F8C416B5978D076578745B73B926CEFC2987CBB9D096A8A5D566E12EEEC8`
- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Route207: `DBF34C4CA0DE5B2AE0DB1BCA1B498EE7F3103ACEFDC402568DC0D7871CCD429D`
- G496 RESULT: `E7833AF41BC74EB4E419738C1CA8CE2CB423037C9DED5B50D8F1EF6297BD6887`
- G497 RESULT: `E0A220EC043347E408935EDEFA55FD43631AAABE73078E933CCB3DFEDABCC0D1`
- G511 RESULT: `77C80ED8A5A5716BA1A9119ABB1AE1DF022A7000217E66CF11490B6499C271B5`
- G512 RESULT: `BA26878353CCBB8C52C29B1A15ED74E542490E0FDB0077734CE0DD818ED04CC5`
- G514 RESULT: `3AAE7CB86F0C85BCD28249205529C1BDAA50A2BABACDADE41E0D89230D279BB6`

PowerShell-only finite checker `CHECKER.ps1` passed 228 induced-Gauss/Ramanujan cases, including numerator/lift gcd cases, and verified the hostile-top exponent `-7/24`.

## Blind classification

- exact general induced Gauss factorization: **proved algebraically + finite checked**;
- q-dependent local exclusion preservation: **proved lemma**;
- one-character `XY/sqrt(d)` bound: **proved lemma**;
- dyadic `XY D^(3/2)` bound: **proved lemma**;
- whole `2<=d<K` family fixed-power negligible: **proved lemma**;
- exceptional real/quadratic characters in low range: **covered unconditionally by the same absolute projection**;
- high conductor `d>=K` critical coverage: **certified pre-G531 input**;
- low `E_<K` as a physical obstruction: **refuted; architecture artifact**;
- full M1 deletion: **not proved**;
- Goldbach: **OPEN**.
