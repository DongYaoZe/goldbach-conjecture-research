# G531 RESULT — the exceptional M1 character is negligible inside the full covariance; in fact the whole low induced spectrum is negligible

Date: 2026-08-31  
Durable child: `goldbach-g531-260831`  
Logical session: `s_51ca87ec49abc2f908f7c704`

## Verdict

**Positive structural repair, not an M1 deletion and not a Goldbach proof.**

The possible Landau–Page/Siegel primitive quadratic character is **fixed-power negligible once it is projected inside the full `q`-dependent nonresonant covariance**. This does **not** follow merely from uniqueness of the exceptional character. The saving comes from the exact induced Gauss-sum normalization and the physical lift weight that are destroyed when Route207 is first replaced by the detached positive product energy `E_<K`.

More strongly, the same exact projection proves that **every induced primitive-conductor sector `2<=d<K` is collectively fixed-power negligible in the full covariance**, with no zero-free theorem at all. Thus the G496 low-conductor term is a genuine obstruction to the particular “separate positive `L^2` energies first” proof, but it is **not a genuine low-conductor obstruction to the whole signed covariance**.

On a strict M1 cell put

\[
Q=N^{1/2},\qquad M=PT_1T_2=N^\beta,\qquad
H=M/Q,
\]
\[
X:=PT_1=QK,\qquad K=H/T_2,\qquad
Y:=HT_2,\qquad XY=QH^2,
\qquad \frac47<\beta<\frac7{12}.
\tag{531.1}
\]

For a primitive nonprincipal character `psi mod d`, induced to a squarefree physical modulus

\[
q=ds\asymp Q,\qquad (d,s)=1,
\]
its exact contribution to the nonresonant character expansion has the form

\[
\boxed{
\mathcal D_{d,\psi}^{nr}
=\mu(d)\tau_d(\psi)\overline{\psi(N)}
\sum_{\substack{s:\,ds\asymp Q\\(s,d)=1}}^{sf}
\frac{\psi(s)}{\phi(ds)}
P_{\psi}^{(s)}T_{1,\psi}^{(s)}
\mathcal C_{ds,\psi}^{nr}.
}
\tag{531.2}
\]

The superscript `(s)` retains the exact local exclusions coming from induction; `C` retains the exact `q`-dependent `(h,t_2)` nonresonant packet. No `s`-sum is detached from that packet.

The key algebra is G497's exact induced Gauss identity

\[
\tau_{ds}(\chi_{\psi,s})
=\mu(s)\psi(s)\tau_d(\psi),
\qquad
\mu(ds)\tau_{ds}(\chi_{\psi,s})
=\mu(d)\psi(s)\tau_d(\psi).
\tag{531.3}
\]

Therefore `|tau_d(psi)|=sqrt(d)`, not `sqrt(q)`. Trivially but legally,

\[
|P_{\psi}^{(s)}T_{1,\psi}^{(s)}|\ll XN^{o(1)},
\qquad
|\mathcal C_{ds,\psi}^{nr}|\ll YN^{o(1)},
\tag{531.4}
\]

and the exact lift family satisfies

\[
\sum_{\substack{s:\,ds\asymp Q\\(s,d)=1}}^{sf}
\frac1{\phi(ds)}
\ll \frac{N^{o(1)}}d.
\tag{531.5}
\]

Hence one primitive character obeys the full-covariance bound

\[
\boxed{
|\mathcal D_{d,\psi}^{nr}|
\ll \frac{XY}{\sqrt d}N^{o(1)}.
}
\tag{531.6}
\]

This is the decisive projection estimate.

### Exceptional character

If a Landau–Page exceptional primitive quadratic character `psi_0 mod d_0` occurs anywhere in the physical modulus family, then (531.6) gives

\[
\frac{|\mathcal D_{exc}^{nr}|}{Q^2H}
\ll
\frac{H}{Q\sqrt{d_0}}N^{o(1)}
\le
\frac HQN^{o(1)}
=N^{\beta-1+o(1)}
\le N^{-5/12+o(1)}.
\tag{531.7}
\]

After the inherited Route125 factor `H^{-1}`, this component is at most

\[
\boxed{QH\,d_0^{-1/2}N^{o(1)}\le N^{7/12+o(1)},}
\tag{531.8}
\]

before any fixed polylogarithmic restoration. It is therefore harmless by a large fixed power.

The argument does **not** say “there is only one exceptional character, therefore it is small.” Uniqueness only says that there is at most one projection to consider. The actual saving in (531.7) is the `sqrt(d_0)/phi(q)` induced Gauss normalization together with the `q=d_0s` lift family count.

### Entire low induced spectrum

There are at most `phi(d)<=d` primitive characters of conductor `d`. Summing (531.6) absolutely gives

\[
\boxed{
\mathcal D_{2\le d<K}^{nr}
\ll XY\sum_{d<K}\sqrt d\,N^{o(1)}
\ll XYK^{3/2}N^{o(1)}.
}
\tag{531.9}
\]

Since `K<=H`,

\[
\frac{XYK^{3/2}}{Q^2H}
=rac{HK^{3/2}}Q
\le\frac{H^{5/2}}Q
=N^{\frac52(\beta-1/2)-1/2}
\le N^{-7/24+o(1)}.
\tag{531.10}
\]

Thus **all of `E_<K` disappears as a physical obstruction once its characters are projected before Cauchy**.

There is an even wider linear projection range. On a dyadic primitive-conductor block `d~D`, the same argument yields

\[
\boxed{
\mathcal D_D^{nr}
\ll XYD^{3/2}N^{o(1)}.
}
\tag{531.11}
\]

Relative to `Q^2H`, this is

\[
\frac{HD^{3/2}}Q N^{o(1)}.
\tag{531.12}
\]

Hence every block with fixed positive margin below

\[
\boxed{
D_{lin}:=\left(\frac QH\right)^{2/3}
=N^{\frac23(1-\beta)}
}
\tag{531.13}
\]

is fixed-power negligible. Across M1,

\[
\frac23(1-\beta)>\frac5{18},
\qquad
K<N^{1/12},
\tag{531.14}
\]

so the entire repaired low-conductor band lies very deeply inside the linear projection range.

For `d>=D_lin` one may revert to the already certified primitive large-sieve/product-variance estimate, because `D_lin>>K`. Combining the principal/Ramanujan deletion, (531.11), and the G496 high-conductor `L^2` estimate therefore recovers the **unconditional critical covariance bound**

\[
\boxed{
\mathcal D_{nr}\ll Q^2H N^{o(1)}.
}
\tag{531.15}
\]

This gives a character-side route to the same critical power scale that G514 reached independently by aggregate `h`-Poisson/divisor switching. It still gives no `K^{-eta}` and no arbitrary-log saving at the high-conductor primitive wall.

**Goldbach remains OPEN.**

---

## 1. Exact projection from the repaired Route207 covariance

Route207's live object is

\[
\mathcal D_{nr}
=\sum_{q\asymp Q}\mu(q)
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
\Delta_q(a)B_q(a).
\tag{1.1}
\]

On the primitive numerator layer, multiplicative Fourier inversion of the reciprocal phase gives

\[
 e_q\!\left(Nh\overline{pt_1t_2}\right)
=\frac1{\phi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline\chi(Nh)\chi(pt_1t_2).
\tag{1.2}
\]

The principal character is already the separately controlled Ramanujan packet. For a nonprincipal character induced from primitive `psi mod d`, write `q=ds` with `(d,s)=1`. Because physical `mu(q)` forces squarefree `q`, only primitive conductors actually dividing such a squarefree q occur in this sector.

The induced character is

\[
\chi_{\psi,s}(n)=\psi(n)\mathbf1_{(n,s)=1}.
\tag{1.3}
\]

Thus the `p,t_1` side is exactly

\[
P_{\psi}^{(s)}T_{1,\psi}^{(s)}
=
\left(\sum_{p\asymp P\atop p\nmid s}\alpha_p\psi(p)\right)
\left(\sum_{t_1\asymp T_1\atop t_1\nmid s}\beta_{t_1}\psi(t_1)\right),
\tag{1.4}
\]

while the remaining packet can be kept as the genuinely `q`-dependent quantity

\[
\mathcal C_{ds,\psi}^{nr}
=
\sum_{t_2\asymp T_2}
\sum_{h\asymp H\atop t_2\nmid h}
\gamma_{ds,h,t_2}
\overline\psi(h)\psi(t_2)
\mathbf1_{(ht_2,s)=1},
\tag{1.5}
\]

with the already inherited primitive/local gcd restrictions understood. This definition is intentionally not replaced by a fixed coefficient in `s`.

CRT gives (531.3), and substituting it into (1.2) gives (531.2), up to the harmless convention of conjugating every character consistently. This is an **exact component of the whole covariance**, not the positive energy `E_<K`.

---

## 2. Why the positive `E_<K` ledger looked dangerous

G496/G512 correctly show that after taking a separate positive product variance one obtains

\[
\mathcal E_{<K}
\asymp
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\psi\bmod d}^{*}
|P_\psi T_{1,\psi}|^2,
\tag{2.1}
\]

up to exact lift-dependent coprimality corrections. For one character,

\[
\frac{\mathcal E_\psi}{QX}
\asymp
\frac Kd
\left|\frac{P_\psi}{P}\right|^2
\left|\frac{T_{1,\psi}}{T_1}\right|^2N^{o(1)}.
\tag{2.2}
\]

An exceptionally biased low character can therefore look larger than the target by `K/d`, and the subsequent Cauchy step turns this into the apparent `sqrt(K/d)` covariance loss.

But (2.1) has erased the Gauss factor and the correlation with the exact `q`-dependent `C` packet. In the actual linear character projection the coefficient is not `1/d` times an energy; it is

\[
\tau_d(\psi)\sum_{s:ds\sim Q}\frac1{\phi(ds)}
\asymp d^{1/2}\cdot d^{-1}=d^{-1/2}
\tag{2.3}
\]

at absolute-value scale. This is the missing half conductor which makes (531.6) possible.

So both previous statements are simultaneously correct:

- `E_<K` is a real obstruction to the **separate-positive-energy proof architecture**;
- `E_<K` is not a real obstruction to the **whole signed covariance**, because the induced layers can be projected and bounded before that Cauchy step.

---

## 3. Exceptional character: exact arithmetic cases

Ford–Maynard–Tao's Landau–Page lemma says that at a chosen conductor scale there is at most one character violating the ordinary near-one zero-free alternative; if it exists, it is quadratic, and its conductor is squarefree apart from a factor at most `4`.

For G531 this only identifies the candidate. Its physical size is decided by (531.6).

There are three cases.

### 3.1 The conductor does not divide a physical squarefree q

Then that primitive character has no induced representative in the present squarefree-`q` covariance and contributes zero to this component. In particular, a conductor carrying a `4`-factor cannot divide a squarefree physical `q`.

### 3.2 `(d_0,N)>1` on the unit-character packet

The multiplicative Fourier expansion (1.2) is on the primitive/unit numerator sector. Here `psi_0(N)=0` or, equivalently, no physical `q` containing `d_0` belongs to the unit packet. The projected component is absent. Nonunit numerator sectors are separate project components and are not silently identified with this one.

### 3.3 `(d_0,N)=1`

Then

\[
|\psi_0(N)|=1.
\]

There is **no target-arithmetic cancellation** to claim. Nevertheless (531.7) proves fixed-power smallness.

This is the hostile-safe conclusion: target arithmetic can annihilate the component in a gcd case, but in the generic coprime case the fixed adversarial target gives no saving at all and none is needed.

---

## 4. Determinant coordinate: no hidden exceptional scarcity

G514's exact `h`-Poisson/divisor-switching coordinate gives on the main gcd face

\[
\boxed{ab-qr=N,}
\qquad
a\asymp Q/K,\quad b\asymp QK,\quad q\asymp Q,\quad |r|\ll Q.
\tag{4.1}
\]

If the character in (531.2) has primitive conductor `d` and `q=ds`, then every associated determinant point satisfies

\[
\boxed{d\mid ab-N.}
\tag{4.2}
\]

For `(d,N)=1` this condition is not sparse enough to explain (531.7): for every unit `b mod d` there is the unit solution

\[
a\equiv N\bar b\pmod d,
\]

so there are exactly `phi(d)` unit residue pairs modulo `d`. Thus the determinant surface itself does not force the exceptional slice to disappear.

Likewise, after setting `q=ds`, the residual `psi(s)` is attached to divisors `s` of `(ab-N)/d`; because that divisor set changes with `(a,b)`, no standalone character-sum theorem in `s` is invoked here.

The determinant geometry is therefore consistent with, but not responsible for, the exceptional deletion. The deletion is already complete at the induced-Gauss/lift normalization level.

---

## 5. Full conductor decomposition after G531

The covariance can now be organized in three layers.

1. **Principal conductor `d=1`:** already Route207's Ramanujan packet,
   \[
   \ll QH^2N^{o(1)},
   \]
   fixed-power small.
2. **Induced primitive conductors `2<=d<D_lin` with fixed margin:** linearly projected by (531.11), fixed-power small. In particular the whole repaired `d<K` spectrum and the unique possible exceptional character lie here unless the exceptional conductor is larger; even a larger single exceptional character remains small by the per-character bound (531.7).
3. **Remaining high conductors `d>=D_lin`:** because `D_lin>>K`, G496's primitive large-sieve block already controls the product-side variance at `QX`. Cauchy with the certified frequency energy `Q^2Y` gives the raw critical `Q^2H` scale.

Thus the character architecture reaches criticality without ever proving the false/overstrong intermediate demand

\[
\mathcal E_{<K}\ll QX
\]

as a standalone positive energy.

What remains genuinely hard is the high-conductor joint signed component. This agrees with G497/G514: after all easy induced pieces are removed, the theorem-facing wall is the high-order complex primitive/full-conductor Gauss packet, equivalently the signed complementary-length determinant incidence. No argument above gives the required `K^{-eta}`.

---

## 6. Nonexceptional mesoscopic conductors from zero-free regions

Although zero-free input is no longer needed to delete the low spectrum in the **full covariance**, the task asks for the strongest range it can prove on the detached prime-product side. This also supplies a hostile comparison with G513.

Let

\[
L:=\log N.
\]

For a primitive **nonexceptional** character `psi mod d`, combine:

- the classical low-height Landau–Page/de la Vallée Poussin zero-free alternative; and
- Khale's Vinogradov–Korobov zero-free region for Dirichlet `L`-functions at `|t|>=10`, whose denominator is of size
  \[
  \log d+(\log |t|)^{2/3}(\log\log |t|)^{1/3}.
  \]

A standard truncated explicit formula with `T=e^z`, optimized in `z`, gives for either physical prime length `Z in {P,T_1}` (both fixed positive powers of `N` on a strict M1 cell)

\[
\boxed{
\frac{|Z_\psi|}{Z}
\ll
L^C\exp\{-c\mathcal R(L,d)\},
}
\tag{6.1}
\]

where

\[
\boxed{
\mathcal R(L,d)
:=
\min\left\{
\frac{L}{\log(2d)},
\frac{L^{3/5}}{(\log L)^{1/5}}
\right\}.
}
\tag{6.2}
\]

Here `c,C>0` are absolute/fixed-cell constants; smooth prime weights cost only fixed logarithms. Equation (6.1) is a zero-free/explicit-formula consequence, not a density theorem.

For a dyadic nonexceptional block `d~D`, counting `O(D^2)` primitive characters and retaining the induced `1/D` multiplicity gives

\[
\mathcal E_D^{ne}
\ll
D X^2L^C\exp\{-c\mathcal R(L,D)\}.
\tag{6.3}
\]

Since `QX=X^2/K`,

\[
\boxed{
\frac{\mathcal E_D^{ne}}{QX}
\ll
KD\,L^C\exp\{-c\mathcal R(L,D)\}.
}
\tag{6.4}
\]

Therefore a source-safe direct zero-free closure, with arbitrary requested logarithmic saving, is exactly obtained whenever there is a strict margin

\[
\boxed{
\log(KD)+(A+C)\log L
\le c_1\mathcal R(L,D)
}
\tag{6.5}
\]

for some fixed `c_1<c`. This is the cleanest range statement because it does not pretend that unspecified zero-free constants equal one.

Useful asymptotic corollaries are:

- if
  \[
  \log K=o(\sqrt L),
  \]
  then (6.5) holds uniformly for every `D<=K`, with arbitrary fixed logarithmic saving;
- more generally, if
  \[
  \log K=o\!\left(\frac{L^{3/5}}{(\log L)^{1/5}}\right)
  \]
  and `D` is much smaller than `K` so that
  \[
  \log D=o(L/\log K),
  \]
  then (6.5) also holds;
- for fixed-power `K=N^kappa`, `kappa>0`, the factor `K` in (6.4) is exponential in `L`, whereas `R(L,D)=o(L)` for every growing uniformly treated conductor range. Thus **zero-free regions alone do not prove the required `QX` positive-energy bound on fixed-power K cells, even when D is only polylogarithmic**.

The last point repairs an overstatement in G513. Siegel–Walfisz certainly gives arbitrary fixed logarithmic saving for each prime character sum at polylogarithmic conductor, but arbitrary powers of `log N` cannot pay the fixed factor `K=N^kappa` in (2.2). Hence the implication

\[
\text{polylog conductor} \Longrightarrow
\mathcal E_D\ll QX\log^{-A}N
\]

is not source-legal on a fixed-power-K cell merely from Siegel–Walfisz. G531 does not need that implication: the same polylogarithmic characters are already fixed-power small in the full covariance by (531.6)–(531.10).

For completeness, projecting a nonexceptional dyadic block directly in the **full covariance** and inserting (6.1) gives

\[
\frac{|\mathcal D_D^{ne}|}{Q^2H}
\ll
\frac{HD^{3/2}}Q
L^C e^{-c\mathcal R(L,D)}.
\tag{6.6}
\]

The zero-free factor can improve logarithmic/subpower boundaries, but it does not push the fixed-positive power frontier (531.13), because for `D=N^delta` the classical low-height conductor term makes `R(L,D)=O_delta(1)`. Thus (531.13) is the honest fixed-power linear-projection frontier from present inputs.

---

## 7. Why Landau–Page uniqueness alone is insufficient

The task's warning is essential. There are three logically distinct assertions:

1. **Landau–Page:** at most one very-near-one primitive character exists at the chosen scale, and it is quadratic.
2. **Detached positive energy:** one such character could have `|P_psi T_psi|` near its trivial size, producing a formal `K/d` excess in `E_<K`.
3. **Full physical covariance:** after exact induced Gauss reassembly the same character has coefficient `d^{-1/2}`, giving (531.7).

Only the combination of (1) with the exact physical projection proves an exceptional-component statement. Statement (1) by itself gives no smallness whatsoever.

Deuring–Heilbronn repulsion is likewise not invoked to manufacture a fixed-power margin. It may strengthen zero-free information for other characters when an extremely exceptional zero exists, but no uniform fixed-positive power saving needed by fixed-power M1 is asserted from that phenomenon here.

---

## 8. Relation to G514 and the remaining theorem

G514 proved independently that aggregate Poisson in the smooth material frequency reaches

\[
Q^2H N^{o(1)}
\]

without first repairing `E_<K`, and turns the hard remainder into

\[
\boxed{ab-qr=N,\qquad
 a\asymp Q/K,\ b\asymp QK,\ q\asymp Q,\ |r|\ll Q.}
\tag{8.1}
\]

G531 explains the same phenomenon on the character side: low induced conductors are not the critical physical mass once their Gauss/lift normalization is retained. The critical character mass is forced into much larger primitive conductors; G514 additionally proves that every fixed-order full-conductor primitive family is small, so the plausible hard character mass is high-order complex.

The surviving theorem remains, in either coordinate:

\[
\mathcal D_{high}^{nr}
\ll Q^2H K^{-\eta}N^{o(1)}
\tag{8.2}
\]

on fixed-power K, or a sufficiently strong arbitrary-log analogue on a subpower K packet, with all Route125 weights and fixed adversarial target dependence retained; equivalently, a signed high-conductor/full-determinant theorem for the exact `ab-qr=N` coefficient class.

No existing result audited here supplies (8.2).

---

## 9. Classification

| Claim | G531 status |
|---|---|
| induced Gauss identity (531.3) | **proved algebraically / finite-checked** |
| exact exceptional projection inside q-dependent covariance | **proved** |
| uniqueness alone makes exceptional term small | **refuted as an inference** |
| exceptional component in full covariance | **fixed-power negligible**, (531.7) |
| target `(d_0,N)>1` unit packet | **absent** |
| target `(d_0,N)=1` supplies extra cancellation | **no; modulus one factor only** |
| determinant condition `d_0|ab-N` is sparse enough by itself | **no** |
| all primitive conductors `2<=d<K` in full covariance | **collectively fixed-power negligible**, (531.9)–(531.10) |
| linear projected conductor range | **`D<(Q/H)^(2/3)` with fixed margin** |
| critical covariance `D_nr<<Q^2H N^o` | **recovered unconditionally by conductor splitting** |
| zero-free prime twist bound (6.1) | **literature-dependent consequence of Landau–Page + Khale + explicit formula** |
| exact zero-free positive-energy criterion | **(6.5)** |
| uniform all-`D<K` zero-free closure when `log K=o(sqrt(log N))` | **proved consequence** |
| G513 fixed-power-K polylog `E_D<<QX log^-A` from SW alone | **not justified; repaired** |
| fixed-power conductor frontier extended by zero-free region alone | **no** |
| high-conductor `K^-eta` / arbitrary-log subcritical covariance | **OPEN** |
| M1 deletion | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Primary/project provenance

Project inputs independently read:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G531.md` — byte SHA-256 `EC8462ADBEB51F413088FE9A050B1B08BE6141746C13A749A8C60C02C3F101F7`.
- repaired Route207 — SHA-256 `DBF34C4CA0DE5B2AE0DB1BCA1B498EE7F3103ACEFDC402568DC0D7871CCD429D`.
- G496 RESULT — `E7833AF41BC74EB4E419738C1CA8CE2CB423037C9DED5B50D8F1EF6297BD6887`.
- G497 RESULT — `E0A220EC043347E408935EDEFA55FD43631AAABE73078E933CCB3DFEDABCC0D1`.
- G511 RESULT — `77C80ED8A5A5716BA1A9119ABB1AE1DF022A7000217E66CF11490B6499C271B5`.
- G512 RESULT — `BA26878353CCBB8C52C29B1A15ED74E542490E0FDB0077734CE0DD818ED04CC5`.
- G513 RESULT — `C7EE4DB874A8F0065CB7AFB6451ED00255FAF8E5DA09D8602E2ECF405BB41065`.
- G514 RESULT — `3AAE7CB86F0C85BCD28249205529C1BDAA50A2BABACDADE41E0D89230D279BB6`.

Primary/author sources preserved under `outputs/G531/sources/`:

1. Robert C. Vaughan, *Math 571 Chapter 6: The Bombieri–Vinogradov Theorem*, author notes, 13 Jan 2025. Theorem 1/2 give the ordinary and character Siegel–Walfisz forms; Theorem 4 is the Basic Mean Value theorem used for comparison. PDF SHA-256 `18300E405C75B766987C43F755156C3CCF346C5743176623F484E872490DB9EE`.
2. Kevin Ford, James Maynard, Terence Tao, *Chains of large gaps between primes*, arXiv:1511.04468. Lemma 2.1 states the Landau–Page alternative, uniqueness/quadratic nature, and conductor shape of the exceptional character. PDF SHA-256 `4C5709180F4B427EAC3525411618534A6D5AB03C1A79D3FAEEE3318D2AD7ECCE`.
3. Tanmay Khale, *An explicit Vinogradov–Korobov zero-free region for Dirichlet L-functions*, arXiv:2210.06457 / QJM 75 (2024). Theorem 1.1 gives the explicit high-height region with denominator `10.5 log q + 61.5(log|t|)^(2/3)(loglog|t|)^(1/3)`; Section 2 records the classical low-height region with a possible real zero. PDF SHA-256 `E232E295F93E4B3BE4E33D4A0043145645832316FD765FDE89EADFC7B735C136`.

`outputs/G531/checker.py` independently finite-checks the induced quadratic Gauss identity, the `-5/12` exceptional margin, the `-7/24` all-low-spectrum margin, the `D_lin>=N^(5/18)` frontier, and representative zero-free range asymptotics.

No Lean/lake command was run. No push was performed.
