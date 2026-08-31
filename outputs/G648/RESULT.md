# G648 RESULT — independent M2 CRT-stable weighted reciprocal-prime attack

Date: 2026-08-31
Durable child: `goldbach-g648-260831`
Logical session: `s_48d95440f420c9146dea13d3`

## Verdict

\[
\boxed{\textbf{BLIND REPLICATION/PASS + INDEPENDENT G632 SOURCE PASS; NO NEW M2 DELETION}}
\]

G648 was run under a strict blind fence. Before freezing `PROVISIONAL.md`, it did not read `outputs/G632`, Route299, Route300, or syntheses derived from them. The blind provisional was frozen read-only with SHA-256

`AC2F61298819BC5A11D30A04185E9C47840421E8C621E358909A40F42CDFF8BB`.

The final conclusions are:

1. **The strongest blind reduction independently reconstructs the hostile-certified Route194 conductor-critical picture.** Exact multiplicative Fourier expansion followed by exact primitive-conductor decomposition preserves the complementary CRT factor. If `d=rs` is squarefree and `chi mod d` is induced from primitive `psi mod r`, then
   \[
   \boxed{\tau_d(\chi)=\mu(s)\psi(s)\tau_r(\psi)},
   \qquad
   \boxed{\mu(d)\tau_d(\chi)=\mu(r)\psi(s)\tau_r(\psi)}.
   \]
   The lift Möbius sign cancels but the complementary CRT weight `psi(s)` remains. Existing primitive-character large sieve plus `2 x 4 x 4` Hölder recovers the **entire missing fixed power** `H`; every conductor `R<=Q^(1-delta)` is fixed-power small, and only `R=Q^(1-o(1))` remains critical. Post-unblinding this is identified as an independent blind replication/PASS of Route194, not a new theorem.

2. **G632 / Route299's grouped-semiprime Bettin--Chandee attachment passes independent source replay.** G648 directly located the stronger four-term proof-level estimate in Bettin--Chandee, equation label `unconditional`, rather than using only the headline theorem. With
   \[
   A=H,\qquad M\asymp mP^2,\qquad N\asymp Q/m,
   \]
   it yields the dominant exponent
   \[
   \boxed{E_3=18\beta/5+3/20}
   \]
   and hence the relative saving
   \[
   \boxed{g_{BC}(\beta)=2\beta/5-3/20}.
   \]
   This recovers `H^kappa` with `1/2<=kappa<11/20` and leaves the exact fixed-power deficit
   \[
   \boxed{D_{BC}(\beta)=8\beta/5-17/20>0.}
   \]
   Thus the central G632/Route299 arithmetic and theorem interface are independently confirmed, but M2 is not closed.

3. **The two results live at different normalizations.** Bettin--Chandee is a genuine pre-absolute-value improvement over the trivial reciprocal packet `Q^2H^2`, but it remains above the required `Q^2H` target by `Q^DBC`. The conductor-decomposed signed character method already reaches the critical power `Q^2H L^{O(1)}`. Therefore the strongest maintained M2 obstruction is still the near-primitive signed Gauss/root-number cubic covariance: one needs an additional logarithmic saving there (or any fixed positive power, which is stronger than necessary).

4. **No other blind attack supplied the missing gain.** Additive reciprocity preserves `mu(d)` but produces a semiprime modulus for which current Möbius/trace theorems do not literally attach. Bourgain--Garaev's arbitrary-modulus multilinear lemma requires a theorem-prescribed number `k(gamma)` of independent large sets and does not certify that the three physical sets `(p1,p2,h)` suffice. Wright II's 2026 subdyadic theorem does not accept the full semiprime/squarefree support without a restoration cost.

No whole M2 theorem, no whole Goldbach route, and no binary Goldbach proof is obtained.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

---

## 1. Exact M2 packet and full-H target

Use the maintained Route249/268/285 scales relative to the square-root modulus scale `Q`:

\[
\boxed{
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
\frac47<\beta<\frac7{12},
\qquad
P^2=QH.
}
\tag{1.1}
\]

For one primitive small-quotient tensor, the pre-absolute reciprocal packet has phase shape

\[
\mathcal C_m
=
\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp Q/m}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W_{m,d,h,p_1,p_2}
 e_d\!\left(Nh\overline{mp_1p_2}\right),
\tag{1.2}
\]
with the exact unit/squarefree/smooth/localizer restrictions inherited from Route249. The fixed Goldbach target `N` is adversarial and is never averaged.

At fixed-power level the trivial size is

\[
QHP^2=Q^2H^2.
\tag{1.3}
\]
The physical pre-Route125 target is

\[
\boxed{Q^2H(\log N)^{-A}.}
\tag{1.4}
\]
Thus a direct reciprocal-prime theorem which does not exploit another family must recover one full factor

\[
\boxed{H=Q^{2\beta-1}.}
\tag{1.5}
\]

The corrected complete descendant remains

\[
q=amtcr,
\qquad
j=amk,
\qquad
ar\mid N-jp_1p_2,
\qquad
(q/(tc),j)=am.
\tag{1.6}
\]
G648 does not erase the `(t,c)` layers or reuse a physical Möbius sign after a positive norm has removed it.

---

## 2. Blind CRT-stable multiplicative Fourier reduction

For units `A,y mod d`, define

\[
\tau_d(\chi)=\sum_{x\bmod d}\chi(x)e_d(x).
\]
Character orthogonality gives the exact identity

\[
\boxed{
e_d(A\bar y)
=\frac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\overline{\chi(A)}\chi(y).
}
\tag{2.1}
\]

Hence the primitive `m=1` tensor becomes

\[
\boxed{
\mathcal C
=
\sum_{d\asymp Q}^{sf}
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
}
\tag{2.2}
\]

This transform retains the physical modulus family, `mu(d)`, the full material-frequency polynomial, both prime polynomials, and the fixed target in one same-character expression.

### 2.1 Exact induced Gauss / CRT weight

Let

\[
d=rs,\qquad (r,s)=1,
\]
be squarefree and let `chi mod d` be induced from primitive `psi mod r`. Direct CRT gives

\[
\boxed{
\tau_d(\chi)=\mu(s)\psi(s)\tau_r(\psi).
}
\tag{2.3}
\]
Therefore

\[
\boxed{
\mu(d)\tau_d(\chi)
=
\mu(r)\psi(s)\tau_r(\psi).
}
\tag{2.4}
\]

This is important for the task's CRT-stability requirement. The complementary modulus is not discarded. The factor `mu(s)` cancels, but the exact unit-modulus twist `psi(s)` survives on the same primitive character.

The induced character also keeps the complementary nonunit masks:

\[
H_{\psi;s}
=
\sum_{h\asymp H,(h,s)=1}a_h\psi(h),
\qquad
P_{i,\psi;s}
=
\sum_{p\asymp P,(p,s)=1}b_{i,p}\psi(p).
\tag{2.5}
\]

These masks do not create a polynomial loss. For `h`, use the exact expansion

\[
1_{(h,s)=1}=\sum_{c\mid(h,s)}\mu(c),
\tag{2.6}
\]
so fixed `s` gives at most `tau(s)=Q^{o(1)}` ordinary character polynomials. For a prime variable, primes `p~P` dividing `s` are at most `O(log s/log P)` in number. Thus the complementary factor is retained honestly while the large-sieve fixed-power ledger is unchanged.

### 2.2 Conductor large sieve envelope

Vaughan's character large sieve, Theorem 4, states for primitive characters

\[
\sum_{q\le R}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (L+R^2)\sum_n|a_n|^2.
\tag{2.7}
\]

Fix a dyadic primitive conductor `r~R` and a complementary cofactor `s~Q/R`. The Gauss/phi weight in (2.2) is

\[
\frac{|\tau_r(\psi)|}{\phi(rs)}
\ll \frac{R^{1/2}}Q Q^{o(1)}.
\]
Restoring `s` by triangle costs `Q/R`, leaving the power factor `R^{-1/2}`.

For fixed `s`, large sieve gives

\[
\sum_{r\sim R}\sum_{\psi}^{*}|H_{\psi;s}|^2
\ll (R^2+H)H\,L^{O(1)},
\tag{2.8}
\]
while applying it to the product-convolution of one prime polynomial gives

\[
\sum_{r\sim R}\sum_{\psi}^{*}|P_{i,\psi;s}|^4
\ll (R^2+P^2)P^2\,L^{O(1)}.
\tag{2.9}
\]

Hölder with exponents `2,4,4` yields

\[
\boxed{
\mathcal C_R
\ll
R^{-1/2}
\sqrt{H(R^2+H)}
\,P\sqrt{R^2+P^2}
L^{O(1)}.
}
\tag{2.10}
\]

At `R=Q`, because `P^2=QH`, this is exactly

\[
\boxed{
\mathcal C_Q\ll Q^2H L^{O(1)}.
}
\tag{2.11}
\]

Thus ordinary large sieve already recovers the full missing **fixed power** `H`. It does not provide the negative logarithm in (1.4).

### 2.3 Only near-primitive conductor is critical

From (2.10),

\[
\frac{\mathcal C_R}{Q^2H}
\ll
\begin{cases}
(R/Q)^{3/2}L^{O(1)},&R\ge P,\\[2mm]
\sqrt{RH}\,Q^{-1}L^{O(1)},&H^{1/2}\le R\le P,\\[2mm]
H(Q\sqrt R)^{-1}L^{O(1)},&R\le H^{1/2}.
\end{cases}
\tag{2.12}
\]

Consequently, for every fixed `delta>0`,

\[
\boxed{R\le Q^{1-\delta}}
\tag{2.13}
\]
is fixed-power negligible. Only

\[
\boxed{R=Q^{1-o(1)},\qquad s=Q^{o(1)}}
\tag{2.14}
\]
can remain critical.

This was obtained blindly. After the provisional freeze, G648 opened hostile-certified Route194 and found that Route194 had already proved precisely this conductor-critical reduction. Therefore (2.3)--(2.14) are an **independent blind replication/PASS of Route194 on the later Route249 packet**, not a new project breakthrough.

---

## 3. The actual maintained signed theorem target

The near-primitive signed core is schematically

\[
\boxed{
\mathfrak G_{near}
=
\sum_{d\asymp Q}^{sf}
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\bmod d}^{*}
\tau_d(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
}
\tag{3.1}
\]
with polylogarithmic induced-cofactor twists and the exact legal Route249 localizers/descent masks retained.

The large sieve gives only

\[
\mathfrak G_{near}\ll Q^2H L^{O(1)}.
\tag{3.2}
\]
The clean successor theorem is therefore

\[
\boxed{
\mathfrak G_{near}
\ll_A Q^2H L^{-A}
}
\tag{3.3}
\]
for every fixed `A`, uniformly for the fixed adversarial target and legal coefficient class. Any fixed positive power saving is stronger than (3.3) and would also suffice.

For literal small quotient `m<=L^B`, `m` enters the primitive character form only as a unit twist `chi(m)` and a polylogarithmic modulus rescaling. Thus the fixed-power conductor diagnosis is unchanged. For the complete `(a,t,c)` descendant, G648 does **not** claim that (3.3) has been proved automatically; those exact layers must remain in the final coefficient-uniform theorem and be restored with the already-audited harmonic/logarithmic ledger.

---

## 4. Independent source replay of G632 / Route299

The blind provisional initially applied only the headline Bettin--Chandee theorem and found the weaker binding saving `Q^(beta/10)`. That statement remains frozen in `PROVISIONAL.md` as part of the blind record.

After unblinding, G648 read G632 and independently returned to the Bettin--Chandee primary source. At the end of the proof of Theorem `thm:boundTri`, equation label `unconditional`, the paper proves

\[
\begin{aligned}
\mathcal B(M,N,A)
\ll {}&
\|\alpha\|\|\beta\|\|\nu\|(AMN)^\varepsilon
\left(1+\frac{|\vartheta|A}{NM}\right)^{1/4}\\
&\times\Big(
A^{1/2}M^{1/2}N^{3/8}
+A^{1/2}N^{7/8}
+A^{1/5}M^{3/5}N^{7/20}
+A^{7/20}M^{3/10}N^{13/20}
\Big).
\end{aligned}
\tag{4.1}
\]

This is directly source-audited from

`outputs/G648/sources/bc/bettin_chandee.tex`, SHA-256

`6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.

### 4.1 Exact M2 map

Group

\[
x=mp_1p_2.
\]
Let `alpha_x` be the one-count semiprime coefficient, `beta_d=mu(d)b_d`, and `nu_h=c_h`. Then

\[
\|\alpha\|_2\ll P L^C,
\qquad
\|\beta\|_2\ll Q^{1/2}L^C,
\qquad
\|\nu\|_2\ll H^{1/2}L^C,
\tag{4.2}
\]
so the norm product has exponent `Q^(2beta+o(1))`.

Use

\[
A=H,\qquad
M\asymp mP^2,\qquad
N_{BC}\asymp Q/m,\qquad
\vartheta=N_{Goldbach}\asymp Q^2.
\tag{4.3}
\]
Then

\[
\frac{|\vartheta|A}{MN_{BC}}\asymp1
\tag{4.4}
\]
and the phase is literally

\[
e\!\left(\vartheta\frac{h\bar x}{d}\right)
=e_d\!\left(N_{Goldbach}h\overline{mp_1p_2}\right).
\tag{4.5}
\]
The physical `mu(d)` remains inside the theorem coefficient before any absolute value.

Substitution in (4.1) gives the four total exponents

\[
E_1=4\beta-\frac18,
\qquad
E_2=3\beta+\frac38,
\tag{4.6}
\]
\[
E_3=\frac{18\beta}{5}+\frac3{20},
\qquad
E_4=\frac{33\beta}{10}+\frac3{10}.
\tag{4.7}
\]
Throughout

\[
\frac47<\beta<\frac7{12},
\]
`E3` is the largest. Hence

\[
\boxed{
\mathcal C_m
\ll Q^{18\beta/5+3/20+o(1)}
}
\tag{4.8}
\]
and the saving over the trivial `Q^(4beta)` is

\[
\boxed{
g_{BC}=\frac{2\beta}{5}-\frac3{20}.}
\tag{4.9}
\]

Against the required full `H` exponent `2beta-1`, the exact deficit is

\[
\boxed{
D_{BC}=\frac{8\beta}{5}-\frac{17}{20}>0.
}
\tag{4.10}
\]

At the endpoints:

\[
\beta=\frac47:
\quad g_{BC}=\frac{11}{140},
\quad D_{BC}=\frac9{140},
\quad g_{BC}/(2\beta-1)=\frac{11}{20};
\tag{4.11}
\]

\[
\beta=\frac7{12}:
\quad g_{BC}=\frac1{12},
\quad D_{BC}=\frac1{12},
\quad g_{BC}/(2\beta-1)=\frac12.
\tag{4.12}
\]

Therefore the main G632 / Route299 theorem mapping and exponent ledger receive an independent **PASS** from G648.

### 4.2 What the PASS does not mean

The BC estimate remains

\[
Q^{D_{BC}}
\]
above the physical target `Q^2H`. Thus it does not supersede the critical conductor-large-sieve estimate (2.11); it is a transverse theorem attachment in the original reciprocal-fraction variables.

The natural future BC-side theorem would have to exploit the **special physical Möbius coefficient** on the modulus variable, or an equally strong signed modulus covariance, beyond the arbitrary `ell^2` coefficient treatment of the current theorem.

---

## 5. Other blind attacks

### 5.1 Additive reciprocity with `mu(d)` preserved

On units,

\[
e_d(Nh\overline{p_1p_2})
=
e_{p_1p_2}(-Nh\bar d)
 e\!\left(\frac{Nh}{dp_1p_2}\right).
\tag{5.1}
\]

This keeps the Möbius variable before positivity and changes the modulus to the semiprime `p1p2=P^2=QH`. The `d` interval is long relative to the square root of this modulus, but current prime-modulus Möbius/trace results do not literally attach to the semiprime modulus; CRT creates linked trace weights on the same `d`. G648 found no positive primary theorem for the exact family.

### 5.2 Bourgain--Garaev with `h` as a third reciprocal factor

On `(h,d)=1`,

\[
h\bar p_1\bar p_2
=\overline{p_1p_2\bar h}\pmod d.
\]
The three natural sets are the two prime sets and the inverse frequency interval. Bourgain--Garaev's general-modulus multilinear Lemma 1, however, asserts existence of a theorem-prescribed number `k=k(gamma)` of independent sets; it does not certify `k<=3`. Adding artificial independent factors changes the one-count packet. Hence no literal three-factor power theorem follows.

Primary source: Bourgain--Garaev, arXiv:1309.1124, cached PDF SHA

`3746ADB39E0A64BDBAB19F49596E9623BA943CA505211B95224ED0CA04D8D785`.

### 5.3 Wright II

Thomas Wright, arXiv:2608.27732, proves a subdyadic Bettin--Chandee refinement when the two relevant supports are intervals or consecutive points of one congruence class with genuine length reductions. The M2 semiprime support and full squarefree modulus family do not satisfy these hypotheses as single sets. Straight partition/restoration removes the advertised gain. No literal full-packet attachment is promoted.

---

## 6. Post-unblind comparison ledger

| Item | G648 verdict |
|---|---|
| strict blind fence before provisional freeze | **PASS** |
| frozen provisional SHA | `AC2F61298819BC5A11D30A04185E9C47840421E8C621E358909A40F42CDFF8BB` |
| exact induced Gauss formula / CRT cofactor weight | **proved independently + finite diagnostic** |
| complementary CRT factor may be discarded | **NO** |
| polynomial conductor drops are fixed-power small | **independently reproduced; matches hostile-certified Route194** |
| only `R=Q^(1-o(1))` remains conductor-critical | **independent Route194 PASS** |
| ordinary character large sieve supplies the negative log in target | **NO; only critical `L^{O(1)}` scale** |
| blind headline BC estimate was final best BC form | **NO; repaired after unblind** |
| G632 proof-level BC source formula exists | **PASS, directly located in primary source** |
| G632 exponents `E1`--`E4` | **independently reproduced** |
| `E3` dominates M2 strip | **PASS** |
| G632 saving `2beta/5-3/20` | **PASS** |
| G632 residual `8beta/5-17/20` | **PASS** |
| G632 / Route299 closes M2 | **NO** |
| Bourgain--Garaev three physical factors suffice by printed lemma | **NOT ESTABLISHED** |
| Wright II literally attaches to full M2 support | **NO / support mismatch** |
| complete Route249 `(t,c)` descendants automatically solved | **NO; must remain in successor theorem** |
| new whole-M2 deletion | **NONE** |
| Goldbach conjecture | **OPEN** |

---

## 7. Diagnostic checker

`outputs/G648/checker.py` / `checker.out` verifies:

1. the exact M2 exponent identities;
2. 60 finite induced-Gauss identities and the physical Möbius-sign cancellation;
3. 296 finite character-Fourier identities;
4. the three conductor-layer exponent regimes and near-primitive criticality;
5. the four post-unblind Bettin--Chandee proof-level exponents;
6. `E3` dominance throughout the endpoint/grid checks;
7. the exact BC saving and full-H residual;
8. endpoint relative recoveries `11/20` and `1/2`;
9. the high-conductor gain `Q^{-3(1-rho)/2}`;
10. complementary unit-mask Möbius inclusion--exclusion.

The final checker ends

`G648 FINAL CHECK PASS`.

These finite computations diagnose identities and exponent bookkeeping only. They do not prove an infinite cancellation theorem.

---

## 8. Source/provenance ledger

Blind-safe project inputs:

```text
461F5F5E3D972F7C2EDDE4126676A4470A1401F0584933730A09E77CBAE262FB  tasks/G648.md
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099  Route249
D04908BC6AED23CE5C6A2DB2BADA2C0FECA48A84D58572094D3DEC6185552DEA  Route268
5EA0D1DCD5509C53D1589A9FCD5B46A7C339FD794FE591585F745EE264A25BDE  Route285
```

Primary sources directly used:

```text
35D4AFB3260B4B1EA8134B62C3D45F8CF137D419D1908288CC47D5F3CE9FF91D  Vaughan character large sieve
6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E  Bettin--Chandee primary TeX
9FF5963EA621D44D980BD8D07A2994E93E9E0F66EF2A3E69C5A33EFC28B24769  Wright II primary TeX
3746ADB39E0A64BDBAB19F49596E9623BA943CA505211B95224ED0CA04D8D785  Bourgain--Garaev primary PDF
```

Opened only after the provisional freeze:

```text
9CFEB31179B5546765110D73DDFD3BFBAFCC6154AB34DF8A980F20469B02039F  outputs/G632/RESULT.md
E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58  Route194
C7FA80CEC7E303A534DEBDF0092A779EA4299ACEED840E7D70F03A239C72903A  Route299
20BAF3E3E96136C3233511C829A7E9C87BA84EE9F6B257A58E2B06AF13F7C93A  Route300
```

No withdrawn/corrected theorem is used positively. No Lean/lake was run. No push was performed.

---

## 9. Parent-facing reusable statement

> **G648 M2 blind/source certificate.** On the hostile-certified Route249/268/285 packet with `P=Q^beta`, `H=Q^(2beta-1)`, G648 independently reconstructs exact multiplicative character completion and induced-conductor CRT decomposition. For squarefree `d=rs`, an induced primitive character satisfies `mu(d) tau_d(chi)=mu(r) psi(s) tau_r(psi)`: the lift Möbius sign cancels but the complementary CRT weight `psi(s)` remains. Primitive-character large sieve with `2 x 4 x 4` Hölder gives the conductor-layer bound `R^(-1/2) sqrt(H(R^2+H)) P sqrt(R^2+P^2)`, hence every fixed polynomial conductor drop is power-small and only `R=Q^(1-o(1))` is critical. This blindly reproduces hostile-certified Route194; it is not a new deletion. After freezing the provisional, G648 independently audits G632's stronger Bettin--Chandee proof-level formula and confirms the grouped-semiprime attachment: dominant exponent `18 beta/5+3/20`, saving `2 beta/5-3/20`, residual full-H deficit `8 beta/5-17/20`, with relative H recovery from `11/20` down to `1/2`. Thus Route299's central source/exponent claim passes, but it remains weaker than the conductor-critical signed Gauss normalization at the physical target. The true maintained M2 theorem target remains an extra logarithmic (or any fixed-power) gain in the near-primitive signed Gauss/root-number cubic covariance, uniformly over the exact small-quotient and `(t,c)` descendant ledger. No current theorem supplies that gain.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
