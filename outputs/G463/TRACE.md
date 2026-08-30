# G463 TRACE — primitive M2 Gauss-phase reassembly and spectral duality

Date: 2026-08-30
Durable child: `goldbach-g463-260830`
Logical session: `s_8ca7556ffa92f8b94dae5c0f`
Write boundary: only `outputs/G463/`.

No Lean/lake. No push. Fixed adversarial N throughout.

## T00 — independent provisional derivation before sibling comparison

Task: attack the primitive `s=1` Route194 M2 moment by expanding the primitive Gauss sum and performing character orthogonality before any positive moment.

Route194 normalization:
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P_1P_2=QH=N^\beta,
\qquad 4/7<\beta<7/12.
\]
The primitive-character target is
\[
\mathfrak G_{\rm prim}
=\sum_{r\sim Q}^{sf}\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}H_\chi P_{1,\chi}P_{2,\chi},
\]
with the exact Route125 separated localizers and primitive numerator `(Nh,r)=1`.

Expand
\[
\tau_r(\chi)=\sum_{x\bmod r}^{*}\chi(x)e_r(x).
\]
For units `A,B mod r`, primitive character orthogonality gives
\[
\sum_{\chi\bmod r}^{*}\chi(A)\overline{\chi(B)}
=\sum_{d\mid r}\mu(r/d)\phi(d)1_{A\equiv B\pmod d}.
\tag{T00.1}
\]
This is Möbius inversion on character conductors.

With `A=xp_1p_2`, `B=Nh`, the x-sum on a fixed congruence class modulo `d|r`, writing `r=dm`, is
\[
\sum_{x\bmod r}^{*}e_r(x)1_{xp_1p_2\equiv Nh\pmod d}
=\mu(m)e_d\!\left(Nh\overline{mp_1p_2}\right).
\tag{T00.2}
\]
Indeed CRT factors the additive character; the unrestricted unit sum on the m-component is the Ramanujan sum `c_m(1)=mu(m)`.

The two factors `mu(r/d)=mu(m)` therefore square to one. Since `mu(r)=mu(d)mu(m)` and `phi(r)=phi(d)phi(m)`, the primitive moment reassembles exactly to
\[
\boxed{
\mathfrak G_{\rm prim}
=\sum_{dm\asymp Q}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W_{dm,h}(p_1,p_2)
 e_d\!\left(Nh\overline{mp_1p_2}\right),
}
\tag{T00.3}
\]
with inherited `(Nh p_1p_2,dm)=1` and smooth localizers.

Critical observation: the face `m=1` in (T00.3) is exactly the original physical primitive M2 reciprocal packet
\[
\sum_{d\sim Q}^{sf}\mu(d)
\sum_{h,p_1,p_2}W_{d,h}(p_1,p_2)e_d(Nh\overline{p_1p_2}).
\tag{T00.4}
\]
Thus reassembly is not by itself a saving. It is a signed divisor-projector identity: primitive character projection = original full additive phase plus proper-divisor correction faces.

Additive reciprocity on a `(d,m,p_1,p_2)=1` cell gives
\[
e_d(Nh\overline{mp_1p_2})
=e_{mp_1p_2}(-Nh\bar d)\,e\!\left(\frac{Nh}{dmp_1p_2}\right).
\tag{T00.5}
\]
The smooth final factor is harmless on a fixed dyadic cell, but the oscillatory core is a short signed Möbius reciprocal sum in `d` modulo the semiprime-like modulus `mp_1p_2`; this is not automatically a classical complete Kloosterman/Kuznetsov family.

Provisional verdict before any G462 comparison: exact reassembly is a useful structural identity, but it contains the original critical M2 packet as an exact `m=1` face. Any positive gain must exploit cancellation jointly across the divisor-projector faces or prove a new signed incomplete reciprocal/Kloosterman dispersion theorem; separate facewise positive estimates cannot cross the wall.

## T01 — source and theorem-interface audit

Read independently after the provisional derivation:

- Route194 hostile-certified repaired M2 conductor compression;
- G418 exact character completion;
- G446 conductor repair;
- G448 conductor-lift decomposition;
- G450 separate-moment no-free-lunch;
- G423 recent Kloosterman theorem audit;
- primary Blomer--Pascadi 2026 and Pascadi 2026 cached PDFs/text.

G462 RESULT was not present at comparison time, so no sibling result was imported.

The recent complete-Kloosterman theorems are genuinely different kernels. Blomer--Pascadi Theorem 1.1 bounds bilinear forms in complete Kloosterman sums `S(am,n;c)` for fixed modulus `c`, with strong savings near square-root argument lengths. Pascadi's Theorems 1.1--1.2 similarly treat fixed-modulus bilinear Kloosterman matrices. G463's reassembled kernel is instead an incomplete reciprocal phase with a varying modulus `d` and a Möbius coefficient on that modulus.

## T02 — exact primitive projector identity

For units `A,B mod r`, every character modulo squarefree `r` has a unique conductor divisor. Möbius inversion gives
\[
\sum_{\chi\bmod r}^{*}\chi(A)\bar\chi(B)
=\sum_{d\mid r}\mu(r/d)\phi(d)1_{A\equiv B\pmod d}.
\]
This is an identity of the primitive idempotent in the character group algebra.

After expanding the Gauss sum and evaluating the additive x-sum by CRT, the second `mu(r/d)` is the Ramanujan sum on the complementary CRT factor. Hence the two projector/Ramanujan Möbius factors cancel to `+1`, leaving the exact divisor reassembly (T00.3).

`checker.py` verifies this numerically for 216 choices across squarefree composite moduli `15,21,35,55,65,77`, with maximum error `4.36e-13`. It also checks the normalized divisor formula and additive reciprocity.

## T03 — relation to the original physical packet

For each physical squarefree `r`, the `d=r,m=1` term of the primitive projector is exactly the original reciprocal phase modulo `r`. Therefore
\[
\boxed{\mathfrak G_{prim}=\mathfrak B_{phys}+\mathfrak C_{proper}},
\]
where `C_proper` is the sum over proper divisor faces `m=r/d>1`.

This is the exact inverse statement to all-character completion: the omitted imprimitive-character contribution is `-C_proper`. Thus the primitive Gauss reassembly is an invertible change of coordinates, not a fresh averaging family.

G448 implies that the portion corresponding to polynomial conductor quotient is already power-small. At fixed-power scale, the only corrections which can remain critical are near-primitive/subpower divisor quotients, exactly mirroring Route194. In particular the `m=1` face cannot be removed by any cancellation depending only on the new quotient variable.

## T04 — additive reciprocity and completion

Reciprocity gives
\[
e_d(Nh\overline{mp_1p_2})
=e_{mp_1p_2}(-Nh\bar d)e\!\left(\frac{Nh}{dmp_1p_2}\right).
\]
The Archimedean factor is smooth on a dyadic block. Put
\[
c=mp_1p_2\asymp mU,\qquad D=Q/m.
\]
Then the oscillatory d-sum has the form
\[
\sum_{d\asymp D}\mu(d)a_d e_c(-Nh\bar d).
\]
Exact completion modulo c is
\[
\frac1c\sum_{k\bmod c}\widehat a(k)S(k,-Nh;c),
\qquad
\widehat a(k)=\sum_{d\asymp D}\mu(d)a_de_c(-kd).
\]
This does create complete Kloosterman sums, but it does **not** create the theorem-facing Blomer--Pascadi/Pascadi bilinear family for two reasons.

1. The Möbius coefficient destroys smooth-dual truncation. `a_d mu(d)` has no derivative decay, so `hat a(k)` is a full c-frequency family; Parseval only gives its total L2 energy.
2. Even in the favorable fantasy where the Möbius coefficient were smooth enough to truncate at the uncertainty length `c/D`, on the critical `m=N^{o(1)}` range
\[
\frac cD=m^2H=N^{\beta-1/2+o(1)}.
\]
Relative to `c=N^{\beta+o(1)}`, this is
\[
c^{\theta+o(1)},\qquad \theta=1-\frac1{2\beta}\in(1/8,1/7),
\]
far below the current complete-Kloosterman Type-II theorem lengths (e.g. Blomer--Pascadi's general-modulus nontrivial range starts near exponent `13/28`). The h-variable has the same short scale `H`.

Thus a formal Kuznetsov/completion step replaces the original critical packet by a short-short Kloosterman family plus a full Möbius Fourier dual coefficient; no existing audited theorem controls this jointly with the varying semiprime-like modulus `c=mp_1p_2`.

## T05 — fixed N and family normalization

The fixed target enters only as `Nh` in the additive phase. On the primitive layer `(Nh,r)=1`; every character/Gauss/CRT identity above is pointwise in this fixed integer. No N-average is introduced.

The complete h-family remains `h~H`. G463 never freezes h. The exact Route125 prefactor remains `H^{-1}`. Therefore the target for the unnormalized primitive moment is still a fixed power gain over `Q^2H`; any bound
\[
\mathfrak G_{prim}\ll Q^2H N^{-\eta}
\]
gives `N^{1-eta+o(1)}` after physical restoration.

Squarefree composite r is handled exactly, not by pretending it is prime: the primitive projector formula sums over every divisor, and the CRT/Ramanujan evaluation uses squarefreeness to make `(d,m)=1` and `c_m(1)=mu(m)`.

## T06 — minimal stronger theorem

The weakest honest theorem in the reassembled coordinates is a **near-primitive signed divisor-projector dispersion estimate**. For some fixed `delta0,eta>0`, uniformly on compact M2 beta-strips and fixed adversarial N,
\[
\boxed{
\sum_{\substack{dm\asymp Q\\m\le Q^{\delta_0}}}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W_{dm,h}(p_1,p_2)
 e_d(Nh\overline{mp_1p_2})
\ll Q^2H N^{-\eta}.
}
\tag{T06.1}
\]
The complementary polynomial-quotient region is already power-small by Route194/G448 after translating back through the exact projector identity.

(T06.1) is not stronger in substance than the Route194 near-primitive joint Gauss theorem: by the exact primitive Fourier transform, the two formulations are equivalent coordinate systems up to already-easy conductor sectors. Its value is diagnostic: it shows exactly what a spectral theorem would have to control without positive character moments.

A genuinely spectral sufficient theorem would need to handle the completed form with the full Möbius Fourier coefficient simultaneously over `(c,k,h)` and the prime-built varying moduli `c=mp_1p_2`; existing fixed-c Kloosterman bilinear theorems do not provide this.

## T07 — verdict

- Exact Gauss expansion + primitive orthogonality: **proved_lemma**.
- Exact divisor reassembly: **proved_lemma** / finite checked.
- `m=1` face equals original critical M2 packet: **proved_lemma**.
- Reassembly alone yields a fixed-power saving: **NO**.
- Additive reciprocity produces a literal existing Kuznetsov/Blomer--Pascadi theorem interface: **NO**.
- Current complete-Kloosterman results become applicable after naive completion: **NO**, due full Möbius dual frequency and wrong short argument lengths.
- Minimal new theorem: near-primitive signed divisor-projector dispersion (T06.1), equivalent to the Route194 near-primitive joint Gauss target.
- M2/H5/Goldbach: **OPEN**.

## T08 — provenance hashes

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
EF73F58A356520723F2599DCE4323A58591A8D7573187F27BDEB2ACDF641CD9F  tasks/G463.md
E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58  Route194
7005A9EF592FDC99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07  G418 RESULT
1DCD32763ACB578102130560F25877883C01E732D75287D6F0878B678EDB0AD9  G446 RESULT
339B6DB84BCFA3E115449BE68B82DEA7755DF177019DE0573C0016B218339D0C  G448 RESULT
84A0760370FDABE80361F65775894B81FE0A09B94597C1F298C842CAFEA6E548  G450 RESULT
099F6F12308C336C95DB228A759ABC4CFEA50F972912959D115297BECE32925C  G423 RESULT
D2E5B377F427390E55B8B24917BC9712C220F037BFEC295CCAE882D1A6C76F5A  Blomer--Pascadi 2026 PDF
88F94994462840E2B03BD9CEA38776FA3B65D1023DC6DFE00475BB1FCEB47E8E  Pascadi 2026 PDF
```

## T09 — freeze and durable completion

`RESULT.md` was frozen read-only with SHA-256

`292A9944C5BE4213EE831311FE7609EAA3DFD554CCB059368CEBD0EE105FB471`.

Post-freeze rehash matched exactly. Exact checker, `git diff --check`, reparse-point scan, and owned-scope validation passed. `child-spawn-status goldbach-g463-260830` returned `[]`. Durable completion succeeded with the same SHA-256 completion reference and status `completed` / `COMPLETED`.

The frozen RESULT was not modified after hashing.
