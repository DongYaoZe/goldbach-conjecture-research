# G1048 RESULT — super-lcm CRT factorization and exact reduction to a signed vector Möbius-reciprocal norm

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g1048-260901`
Logical session: `s_4006c3a6a4c831ea6a0810fd`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT SUPER-LCM GEOMETRY + CRT PHASE FACTORIZATION + VECTOR-NORM EQUIVALENCE; FIXED-LOG COVARIANCE NOT PROVED.}}
\]

Work at one fixed adversarial sufficiently large even target `N`.  On the frozen G991 hard family

\[
D_1\ne D_2,
\qquad [D_1,D_2]>P^2L^C,
\qquad L=\log N,
\]

G1048 does **not** prove the requested fixed-log centered covariance.  It does sharpen the survivor in three ways.

First, if

\[
g=(D_1,D_2),\qquad D_1=ga,\qquad D_2=gb,
\]

then squarefreeness makes `g,a,b` pairwise coprime and

\[
M=[D_1,D_2]=gab.
\]

With `D_i\asymp X\asymp Q/(sv)` and `P^2=QH`, the super-lcm condition forces

\[
\boxed{
 g\ll \frac{X^2}{P^2L^C}
 \asymp \frac{Q}{Hs^2v^2L^C},
}
\tag{1048.1}
\]

while each private factor obeys

\[
\boxed{
 a,b\gg \frac{P^2L^C}{X}
 \asymp sv\,H L^C.
}
\tag{1048.2}
\]

Thus the hard family is exactly a **small shared-gcd / two large private-factor** family.  Moreover the coprime face `g=1` is itself hard for all sufficiently large `N`, since

\[
\frac{D_1D_2}{P^2}
\asymp \frac{Q}{Hs^2v^2}
\]

is a fixed positive power times only polylogarithmic losses.  Hence no theorem depending on a nontrivial shared gcd can close the whole G991 survivor.

Second, the apparent square-root obstruction is a **product-modulus** obstruction, not an individual CRT-factor obstruction.  Uniformly on the strict M2 strip,

\[
P\gg a^{9/16},\qquad P\gg b^{9/16},
\tag{1048.3}
\]

and, using (1048.1),

\[
P\gg g^{3/5}
\tag{1048.4}
\]

up to every fixed polylogarithm.  Nevertheless the hard condition gives

\[
P<\sqrt M\,L^{-C/2}.
\tag{1048.5}
\]

So each CRT factor separately lies comfortably in a `q^{1/2+epsilon}`-type length regime, while their product does not.  A successful theorem must exploit the simultaneous CRT structure rather than apply a theorem only at the full lcm modulus.

Third, the complete common-modulus reciprocal phase has an exact three-factor CRT decomposition.  G991 pulls two levels to `M` and gives the frequency

\[
\Delta
=c\bigl(bh_1\overline{p_1}-ah_2\overline{p_1'}\bigr),
\qquad
c\equiv N\overline{sv}\pmod M.
\]

At the physical second-prime sample `x=\overline{p_2}` one has exactly

\[
\boxed{
\begin{aligned}
e_M(\Delta\overline{p_2})
={}&e_a\!\left(c h_1\overline{g p_1p_2}\right)
\overline{e_b\!\left(c h_2\overline{g p_1'p_2}\right)}\\
&\times e_g\!\left(c\left(
 h_1\overline{a p_1p_2}
-h_2\overline{b p_1'p_2}
\right)\right).
\end{aligned}}
\tag{1048.6}
\]

On the coprime hard face `g=1`, the last factor disappears and the hard kernel is already a product of two reciprocal-prime trace factors at the two private moduli.  This is the minimal arithmetic core that any covariance theorem must handle.

Most importantly, G1048 proves that at **fixed logarithmic resolution** the pairwise hard-lcm formulation is equivalent to a cleaner full signed Hilbert-norm theorem.  Put

\[
V_D(p_2)
:=\rho_D b_{2,D}(p_2)A_D(\overline{p_2}),
\]

with the exact G991 physical `h,p_1` packet inside `A_D`.  Then

\[
\boxed{
\mathcal E_{s,v}
=\left\|\sum_{D\asymp X}^{sf}\mu(D)V_D\right\|_{\ell^2(p_2)}^2.
}
\tag{1048.7}
\]

Let

\[
\mathcal B_{s,v}:=X\sum_{D\asymp X}D E_D
\tag{1048.8}
\]

be the G991 coefficient-blind critical energy.  G991 already proves that the diagonal part is `O(\mathcal B/X)` and all distinct pairs with `[D_1,D_2]\le P^2L^C` contribute

\[
O\!\left(
\mathcal B\frac{P^2}{X^2}L^{O(1)}
\right)
=
O\!\left(\mathcal B Q^{\eta-1+o(1)}\right),
\qquad \eta=2\beta-1\in(1/7,1/6).
\tag{1048.9}
\]

Both are fixed-power smaller than every required logarithmic target.  Therefore if `\mathcal C^{hard}` denotes G991's signed super-lcm covariance, then

\[
\boxed{
\mathcal E_{s,v}=\mathcal C^{hard}_{s,v}+O(\mathcal B_{s,v}Q^{-c})
}
\tag{1048.10}
\]

for some fixed `c>0` on each fixed compact strict M2 cell (and with the explicit global exponent `Q^{-5/6+o(1)}` available for the small-lcm term).  Hence, for every fixed `A`,

\[
\boxed{
|\mathcal C^{hard}_{s,v}|\ll \mathcal B_{s,v}L^{-2A}
\quad\Longleftrightarrow\quad
\mathcal E_{s,v}\ll \mathcal B_{s,v}L^{-2A}
}
\tag{1048.11}
\]

up to a harmless change of constants.  The lcm cutoff is thus not an essential part of the weakest successor theorem.

Finally, additive reciprocity rewrites each vector entry as a genuine signed Möbius reciprocal sum in `D`:

\[
e_D\!\left(Nh\overline{sv p_1p_2}\right)
=
e\!\left(\frac{Nh}{Dsv p_1p_2}\right)
 e_{sv p_1p_2}(-Nh\overline D).
\tag{1048.12}
\]

Consequently (1048.7) is exactly a **Hilbert/vector-valued semiprime-modulus Möbius reciprocal norm**, with `p_2` as the common Hilbert coordinate and `h,p_1` retained coherently inside it.

This identifies a sharp failure of the scalar route.  Even if one grants an arbitrary fixed logarithmic saving for every frozen scalar coordinate `(h,p_1,p_2)`, then restores the `h,p_1` packet only by generic Cauchy, the ratio to the critical energy contains a fixed power `H^2` and still diverges.  Thus no coordinatewise scalar fixed-log theorem, by itself, can prove the requested covariance.

The weakest sufficient successor is therefore the vector norm estimate

\[
\boxed{
\left\|\sum_{D\asymp X}^{sf}\mu(D)V_D\right\|_2^2
\ll
X\left(\sum_{D\asymp X}DE_D\right)
L^{-2A-C_{rest}}
}
\tag{1048.V}
\]

for the **actual physical vector family**, with enough fixed logarithmic margin to pay the declared restoration budget.  By (1048.10)--(1048.11), this is sufficient for and logarithmically equivalent to the G991 hard super-lcm covariance target.  No frozen project theorem or positively used external theorem proves (1048.V).

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and chronology

G1048 is not STRICT BLIND.

Positive frozen project inputs directly read and hash-sidecar matched are:

- G991 RESULT: `65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87`;
- G988 RESULT: `71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537`;
- G933 RESULT: `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G872 RESULT: `b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876`;
- G876 RESULT: `6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c`.

G1052 existed during G1048 with a writable result and **no `RESULT.sha256` sidecar**.  It was read only as explicitly provisional comparison evidence after G1048 had independently derived the common-Hilbert-space identity; no G1048 positive claim depends on G1052.

No new external analytic theorem is used positively in G1048.  All promoted claims below are elementary gcd/CRT/additive-reciprocity/Hilbert-space identities plus frozen G991 component bounds.  Therefore no new primary-source correction/withdrawal audit is required.  G988/G933 literature conclusions are cited only as frozen context/negative interface comparisons.

The physical chronology is preserved.  The outer `mu(D)` remains linear until the single common `p_2` Cauchy creates (1048.7).  No `mu(D)` sign is reintroduced after a positive level norm.  The inherited `kappa`, root-number, Buchstab, one-count and localizer data stay inside the frozen physical coefficients `rho_D`, `a_D`, `b_{i,D}` and are never reused as a second cancellation source.  No target averaging occurs.

---

## 2. Frozen G991 packet

Fix one legal polylogarithmic `s,v` collar cell.  Put

\[
Q=N^{1/2},\qquad
P=Q^\beta,\qquad
H=Q^{2\beta-1},\qquad
P^2=QH,
\qquad \frac47<\beta<\frac7{12},
\tag{1048.13}
\]

and

\[
X\asymp Q/(sv).
\tag{1048.14}
\]

For squarefree `D\asymp X`, frozen G991 has

\[
A_D(x)
=\sum_{h\asymp H}a_D(h)
\sum_{p_1\asymp P}b_{1,D}(p_1)
 e_D(c_Dh\overline{p_1}x),
\tag{1048.15}
\]

\[
S_D=\sum_{p_2\asymp P}b_{2,D}(p_2)A_D(\overline{p_2}),
\tag{1048.16}
\]

and the signed level family

\[
\mathcal T_{s,v}
=\sum_{D\asymp X}^{sf}\mu(D)\rho_D S_D.
\tag{1048.17}
\]

The exact unit support includes `(Nsvhp_1p_2,D)=1`.  G1048 uses no additional sign beyond the one already present in (1048.17).

---

## 3. Exact super-lcm private-factor geometry

Let a distinct hard pair be given and write

\[
g=(D_1,D_2),\qquad D_1=ga,\qquad D_2=gb.
\tag{1048.18}
\]

Because `D_1,D_2` are squarefree,

\[
(g,a)=(g,b)=(a,b)=1,
\tag{1048.19}
\]

and

\[
M=[D_1,D_2]=gab=\frac{D_1D_2}{g}.
\tag{1048.20}
\]

Assume `D_i\in[X,2X]` and

\[
M>P^2L^C.
\tag{1048.21}
\]

Then

\[
g=\frac{D_1D_2}{M}<\frac{4X^2}{P^2L^C},
\]

which proves (1048.1).  Also

\[
a=\frac M{D_2}>\frac{P^2L^C}{2X},
\qquad
b=\frac M{D_1}>\frac{P^2L^C}{2X},
\]

which proves (1048.2).

### Coprime hard face

Take `g=1`.  Then `M=D_1D_2\asymp X^2`, and

\[
\frac M{P^2}
\asymp
\frac{Q}{Hs^2v^2}.
\tag{1048.22}
\]

Since `H=Q^\eta`, `eta\in(1/7,1/6)`, while `s,v` are fixed polylogarithmic, (1048.22) exceeds every fixed power of `L`.  Thus the coprime level pairs already populate the hard region.

### Individual factors are not below square root

For `a,b\le2X\le2Q` and every strict `beta>4/7>9/16`,

\[
P=Q^\beta\gg a^{9/16},\qquad P\gg b^{9/16}.
\]

For the shared factor, (1048.1) gives `g\ll Q^{1-\eta}L^{O(1)}`.  Since `beta=(1+eta)/2` and `eta>1/7`,

\[
\beta-\frac35(1-\eta)
=\frac{-1+11\eta}{10}>\frac{2}{35}>0.
\]

Hence

\[
P\gg g^{3/5}L^A
\]

for every fixed `A` and sufficiently large `N`.  This proves (1048.3)--(1048.4).  The obstruction (1048.5) appears only after multiplying the CRT factors.

**Classification:** new proved elementary scale lemma.

---

## 4. Exact CRT factorization of the common reciprocal phase

Frozen G991 pulls both levels to the common modulus `M`.  With

\[
c\equiv N\overline{sv}\pmod M,
\]

the pair frequency at a second-prime sample is

\[
e_M\!\left(c(bh_1\overline{p_1}-ah_2\overline{p_1'})\overline{p_2}\right).
\tag{1048.23}
\]

For pairwise coprime `g,a,b`, the exact CRT identity is

\[
e_{gab}(z)
=e_a(z\overline{gb})
e_b(z\overline{ga})
e_g(z\overline{ab}).
\tag{1048.24}
\]

Applying (1048.24) to (1048.23), and reducing each numerator modulo the corresponding factor, gives (1048.6).

The physical unit masks also show

\[
\Delta\not\equiv0\pmod a,
\qquad
\Delta\not\equiv0\pmod b,
\tag{1048.25}
\]

because modulo `a` the first term is a product of units and modulo `b` the second term is a product of units.  Thus the two private reciprocal factors are genuine; they are not removable zero frequencies.

On `g=1`, (1048.6) becomes exactly

\[
e_{D_1}\!\left(c h_1\overline{p_1p_2}\right)
\overline{e_{D_2}\!\left(c h_2\overline{p_1'p_2}\right)}.
\tag{1048.26}
\]

This coprime two-level product is therefore already a mandatory subtheorem of any complete G1048 covariance result.

**Classification:** new proved CRT identity.

---

## 5. Möbius sign ledger on the hard pair

For squarefree pairwise coprime `g,a,b`,

\[
\mu(D_1)\mu(D_2)
=\mu(ga)\mu(gb)
=\mu(g)^2\mu(a)\mu(b)
=\boxed{\mu(a)\mu(b)}.
\tag{1048.27}
\]

So the shared gcd contributes no Möbius oscillation at all to the quadratic covariance.  Any surviving signed gain must come from the private factors `a,b` together with their actual physical phase and coefficient dependence.

At fixed `v`, the outer `mu(v)` likewise squares in the post-`p_2` energy.  No residual `kappa` or root-number sign is reclaimed after that positivity.

**Classification:** exact chronology/sign identity.

---

## 6. Exact common-Hilbert-space identity and logarithmic equivalence

Define

\[
V_D(p_2)
:=\rho_D b_{2,D}(p_2)A_D(\overline{p_2}).
\tag{1048.28}
\]

Then (1048.17) is

\[
\mathcal T_{s,v}
=\sum_{p_2}\sum_D\mu(D)V_D(p_2).
\]

The one legal Cauchy in the common physical `p_2` family gives

\[
|\mathcal T_{s,v}|^2
\le n_*\mathcal E_{s,v},
\qquad
\mathcal E_{s,v}
=\left\|\sum_D\mu(D)V_D\right\|_2^2,
\tag{1048.29}
\]

which proves (1048.7).  Expanding the norm gives exactly G991's `D_1,D_2` kernel.

Now split this expansion into:

1. `D_1=D_2`;
2. `D_1\ne D_2`, `[D_1,D_2]\le P^2L^C`;
3. the hard family.

Frozen G991 bounds the first two pieces by (1048.9), both fixed-power smaller than `\mathcal B`.  This proves (1048.10).  Since the left side of (1048.7) is nonnegative and the remainder is `o(\mathcal B L^{-B})` for every fixed `B`, (1048.11) follows in both directions.

This is a useful simplification: a future theorem need not carry an explicit pairwise lcm cutoff if it controls the full physical signed norm.  G991 has already certified that every omitted pair family is harmless at logarithmic resolution.

**Classification:** new exact Hilbert identity + proved consequence of frozen G991 component bounds.

---

## 7. Additive reciprocity gives the exact vector Möbius-reciprocal coordinate

For every supported state set

\[
u=sv p_1p_2,
\qquad (D,u)=1.
\]

The elementary reciprocal identity

\[
\frac{\overline u}{D}+\frac{\overline D}{u}
\equiv \frac1{Du}\pmod1
\]

with the appropriate signs gives exactly

\[
e_D(Nh\overline u)
=e\!\left(\frac{Nh}{Du}\right)e_u(-Nh\overline D),
\]

which is (1048.12).

Therefore the common vector in (1048.7) has entries of the schematic but exact theorem-facing form

\[
\boxed{
F(p_2)
=\sum_{D\asymp X}^{sf}\mu(D)\rho_D b_{2,D}(p_2)
\sum_{h,p_1}
 a_D(h)b_{1,D}(p_1)
W_D(h,p_1,p_2)
 e_{sv p_1p_2}(-Nh\overline D),
}
\tag{1048.30}
\]

where `W_D` contains the exact smooth Archimedean factor and inherited legal one-count/localizer data.  No tensor separation of `W_D` is assumed.

Thus G1048's missing theorem is literally a **vector-valued Möbius reciprocal theorem over `D`**, not another scalar reciprocal-prime theorem in `p_2`.

**Classification:** exact algebraic reformulation.

---

## 8. Why coordinatewise scalar fixed-log cancellation cannot close G1048

This is an architecture no-go, not a lower bound for the actual physical covariance.

Use the clean prime-indicator ledger

\[
n\asymp \frac P L
\]

for the `p_2` count and

\[
m\asymp \frac{HP}{L}
\]

for the coherent `(h,p_1)` count.  Also

\[
\mathcal B\asymp X^3m.
\tag{1048.31}
\]

Suppose, optimistically, that after freezing `(h,p_1,p_2)` one has an arbitrary fixed logarithmic scalar saving

\[
|R_{h,p_1,p_2}|\ll X L^{-A_0}
\tag{1048.32}
\]

for some fixed `A_0>0`.  Restoring the `(h,p_1)` family by the strongest generic one-step Cauchy estimate gives

\[
|F(p_2)|^2
\ll m^2X^2L^{-2A_0},
\]

and hence

\[
\mathcal E
\ll nm^2X^2L^{-2A_0}.
\tag{1048.33}
\]

Relative to (1048.31),

\[
\frac{\mathcal E}{\mathcal B}
\ll
\frac{nm}{X}L^{-2A_0}
\asymp
sv\,H^2 L^{-2-2A_0}.
\tag{1048.34}
\]

Since `H=Q^\eta` with `eta>1/7`, the right side diverges by a fixed power for every fixed `A_0`.  Therefore **no scalar theorem supplying only a fixed power of `1/log` per frozen coordinate can be restored generically to the desired vector covariance**.

Frozen G988's scalar composite-modulus `1/log^{1-o(1)}` theorem is consistent with this obstruction; G1048 does not invoke that external theorem positively.  The deficit is the lost coherent `h,p_1` geometry, not the existence of scalar Möbius cancellation.

**Classification:** new proved scale no-go for the coordinatewise-restoration architecture.

---

## 9. Sign-gauge guardrail

There is an additional abstract warning.  Suppose a proposed Hilbert-space theorem is uniform over a coefficient class closed under independent levelwise sign changes

\[
V_D\mapsto \varepsilon_DV_D,
\qquad |\varepsilon_D|=1.
\]

Then choosing `\varepsilon_D=\mu(D)` absorbs every Möbius sign into the vectors.  Such a theorem cannot obtain a special improvement *because* the coefficient is `mu(D)`.

This does not refute (1048.V): the actual physical vectors are highly structured functions of `D`, and the physical class need not be invariant under arbitrary sign changes.  It proves only that a successful theorem must exploit that arithmetic dependence — the reciprocal phase, one-count support, private CRT factors and actual coefficient chronology — rather than generic Hilbert geometry.

This is the common-space analogue of frozen G872's direct-sum sign-gauge obstruction.

**Classification:** exact linear-algebra guardrail.

---

## 10. Weakest sufficient successor theorem

G1048 did not prove the requested hard covariance.  The pairwise G991 target can now be replaced by a cleaner equivalent fixed-log theorem.

> **G1048-V — physical vector Möbius-reciprocal theorem.**  On every legal fixed compact M2 cell, every fixed adversarial sufficiently large even `N`, and every legal polylogarithmic `s,v` collar, let `V_D` be the exact physical vector (1048.28)/(1048.30), with the deterministic one-count masks, `h`, both prime variables, all live localizers and the inherited coefficient chronology retained.  Then for some fixed `A>0` large enough to pay the declared restoration budget,
> \[
> \left\|\sum_{D\asymp X}^{sf}\mu(D)V_D\right\|_2^2
> \ll
> X\left(\sum_{D\asymp X}DE_D\right)L^{-2A-C_{rest}}.
> \]

By G991 plus (1048.10), this theorem is logarithmically equivalent to controlling only the distinct super-lcm covariance.  Its square root supplies exactly the desired fixed negative logarithm in the linear signed level family.

A more arithmetic but stronger-looking equivalent implementation may instead prove the pair kernel after the CRT factorization (1048.6).  Such a theorem must already handle the coprime face `g=1`, where the sample is a product of two nontrivial reciprocal-prime factors at two private moduli.

No frozen project theorem proves G1048-V.  No current sibling is promoted to fill it.

---

## 11. Diagnostics

`outputs/G1048/CHECKER.py` is standard-library only.  It checks diagnostically:

- `D_i=ga,gb`, pairwise coprimality and `lcm=gab` on sample squarefree pairs;
- the exact CRT phase factorization (1048.6) over many finite unit states;
- `mu(D_1)mu(D_2)=mu(a)mu(b)`;
- the exact common-Hilbert norm expansion;
- the M2 exponent inequalities behind the individual-factor square-root margins;
- the fixed-power divergence in the scalar-coordinate restoration ratio.

Finite checks are diagnostic only; promoted claims above have direct proofs.

---

## 12. Claim ledger

| Statement | G1048 status |
|---|---|
| G991 hard family and component deletions | **frozen proved input** |
| `g,a,b` pairwise coprime and `M=gab` | **proved exact** |
| hard-lcm implies small shared `g`, large private `a,b` | **new proved lemma** |
| coprime `g=1` face is contained in hard family | **new proved scale lemma** |
| each individual CRT factor is above a fixed `1/2+epsilon` prime-length threshold | **new proved scale lemma** |
| full product modulus is nevertheless below prime square-root length | **frozen G991 consequence** |
| three-factor CRT reciprocal identity (1048.6) | **new proved exact identity** |
| shared gcd carries Möbius sign in the covariance | **NO; it squares away exactly** |
| full signed energy equals one common `ell^2(p_2)` norm | **new exact formulation of G991 kernel** |
| hard covariance and full signed norm are fixed-log equivalent | **new proved consequence of G991 deletions** |
| additive reciprocity gives vector semiprime-modulus Möbius reciprocal form | **proved exact** |
| scalar fixed-log coordinate theorem + generic Cauchy restoration suffices | **NO; fixed `H^2` power wall** |
| generic sign-invariant Hilbert theorem can exploit `mu(D)` specially | **NO / sign-gauge guardrail** |
| vector theorem (1048.V) | **OPEN successor theorem** |
| requested fixed-log hard covariance | **NOT PROVED** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

## Parent-facing conclusion

G1048 does not cross the M2 logarithmic wall, but it substantially simplifies the exact remaining theorem.

The G991 survivor is a small-shared-gcd/two-private-factor CRT family.  The hard square-root failure appears only at the product modulus `[D_1,D_2]`; every individual CRT factor is already above a fixed square-root margin.  The exact sample phase factors accordingly into two private reciprocal-prime phases and one shared-gcd phase.  The shared gcd contributes no Möbius sign, and the coprime face `g=1` already remains hard.

More importantly, G991's diagonal and small-lcm components are fixed-power small, so at any fixed logarithmic precision the super-lcm covariance theorem is equivalent to the full common-space estimate

\[
\left\|\sum_D\mu(D)V_D\right\|_2^2
\ll X\sum_DDE_D\,L^{-2A}.
\]

After additive reciprocity this is exactly a **vector-valued semiprime-modulus Möbius reciprocal theorem** retaining `h,p_1,p_2`.  Scalar fixed-log cancellation at frozen coordinates cannot be restored by generic Cauchy because it leaves a fixed-power `H^2` deficit.  Therefore the next theorem must be genuinely vector/physical, exploiting the arithmetic `D` dependence before positivity.

**M2 remains OPEN. Binary Goldbach remains OPEN.**
