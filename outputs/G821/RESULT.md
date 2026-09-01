# G821 RESULT — strict-blind joint h × p1 × p2 reciprocal theorem after G794

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g821-260901`  
Logical session: `s_8b8ef0dd9222b5a07a08124f`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND PASS: the joint }h\times p_1\times p_2\textbf{ transform pays the full missing }H\textbf{ power}}
\]

but

\[
\boxed{\textbf{IT LANDS EXACTLY BACK ON THE CRITICAL LOGARITHMIC WALL; NO M2 DELETION}}
\]

G821 was carried out under the required strict-blind fence. Before reading `outputs/G795/**` or any G795 derivative, it started only from the certified G742/G754 coherent-shell algebra, the physical pre-`h`-Poisson packet, and the hostile G794 diagnosis. It retained `h,p_1,p_2` jointly and independently derived a quantitative mask-aware transform.

The main proved statement is elementary and uniform. On one legal separated Route125 cell, let

\[
P_1P_2=QH,\qquad H=Q^{2\beta-1},\qquad \frac47<\beta<\frac7{12},
\]

let `q=rs` with the exact inducing-lift factor `1/phi(s)` and mask `(h,s)=1`, and let `d>1` be any divisor shell in the G790 coherent contraction. On inherited unit support the complete phase is

\[
\boxed{e_d\!\left(C_d h\overline{p_1p_2}\right)},
\qquad
C_d\equiv \overline{r/d}\,N\bar s\pmod d.
\tag{821.1}
\]

For a normalized smooth physical `h`-localizer `W` and normalized prime weights `b_i`, define

\[
\mathcal T_d
:=H^{-1}
\sum_{h:(h,s)=1}W(h/H)
\sum_{p_1,p_2}b_1(p_1)b_2(p_2)
 e_d(C_dh\overline{p_1p_2}).
\tag{821.2}
\]

Then, uniformly for every legal nontrivial shell,

\[
\boxed{\mathcal T_d\ll Q^{1+o(1)}L^{O(1)},\qquad L=\log N.}
\tag{821.3}
\]

The naive normalized positive size is `P_1P_2=QH`. Hence (821.3) saves the entire factor

\[
\boxed{H=Q^{2\beta-1}},
\tag{821.4}
\]

which is exactly the fixed-power restoration deficit exposed by G794. After restoring the coherent divisor shells, the near-primitive conductor family, and the polylogarithmic lift family, the result is

\[
\boxed{Q^{2+o(1)}L^{O(1)}}
\tag{821.5}
\]

at fixed-power scale. Thus the G794 `H` defect is repaired.

However G679's hostile-certified logarithmic ledger says that the physical M2 problem is already critical at this scale and needs an additional genuine negative logarithm. G821 does not produce that logarithm. Its short-window counting step is precisely where the logarithmic information is lost.

After the blind provisional was frozen and SHA-256 hashed, G795 was opened. The comparison is a clean compatibility PASS: G795 proves that G790 followed by exact mask-aware `h`-Poisson is exactly the G718/G789/G791 state space. G821's short inverse-residue window is a quantitative absolute-value form of that same return. It pays the missing `H` but does not make the hard collar easier.

Therefore

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Blind fence and permitted starting data

The strict-blind provisional was completed, frozen read-only, and hashed before any G795 material was opened:

```text
54b444eaaa523262705e14097f58872d2a6e0a407db781c49363abcf8a4d1d37  PROVISIONAL.md
```

The pre-freeze derivation used frozen G742/G754, hostile G794, and the certified physical/lift facts from G418/G491/G718/G790 that are upstream of the stated task:

1. fixed adversarial even `N`; no target average;
2. physical Route125 factor `H^{-1}`;
3. legal normalized localizers tensor-separate into one-variable smooth weights in `q,h,p_1,p_2` with only fixed logarithmic cost;
4. `q=rs`, `(r,s)=1`, exact lift coefficient `chi*(s)/phi(s)` before character contraction;
5. exact retained mask `(h,s)=1`;
6. balanced geometry `P_1P_2=QH`;
7. G790/G794 coherent primitive-character contraction, with exact shell coefficient mass.

No G795 result or derivative influenced the strict-blind proof.

---

## 2. Exact coherent phase before h-Poisson

For odd squarefree primitive conductor `r`, G790's exact coherent kernel, independently hostile-audited in G794, is

\[
\mathcal K_r(u)
=\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}\tau_r(\chi)\chi(u)
=\mu(r)\sum_{d\mid r}\frac1{\phi(r/d)}
 e_d\!\left(\overline{r/d}\,\bar u\right).
\tag{821.6}
\]

In the physical packet

\[
u=s p_1p_2\overline{Nh}\pmod r.
\]

On inherited unit support `(Nhsp_1p_2,r)=1`, every `d|r` therefore has

\[
\overline{r/d}\,\bar u
\equiv
\overline{r/d}\,Nh\,\overline{s p_1p_2}
\equiv
C_dh\overline{p_1p_2}\pmod d,
\]

where

\[
C_d:=\overline{r/d}\,N\bar s\pmod d,
\qquad (C_d,d)=1.
\tag{821.7}
\]

This proves (821.1). The phase is complete in the three physical variables `h,p_1,p_2`; no one of them has yet been frozen or normed.

**Classification:** exact algebra from frozen coherent contraction plus the literal physical substitution.

---

## 3. Exact mask-aware smooth h transform

Fix `d>1`, `(d,s)=1`, `(A,d)=1`, and one legal normalized smooth `h`-weight `W`. Put

\[
J_d(A;s)
:=H^{-1}\sum_h W(h/H)1_{(h,s)=1}e_d(Ah).
\tag{821.8}
\]

Use exact Möbius inclusion-exclusion

\[
1_{(h,s)=1}=\sum_{\ell\mid s\atop \ell\mid h}\mu(\ell).
\tag{821.9}
\]

Writing `h=ell m` and applying ordinary Poisson summation in `m` gives

\[
\boxed{
J_d(A;s)
=\sum_{\ell\mid s}\frac{\mu(\ell)}{\ell}
\sum_{k\in\mathbb Z}
\widehat W\!\left(\frac H\ell\left(k-\frac{\ell A}{d}\right)\right).
}
\tag{821.10}
\]

This is an exact transform; no positive norm has yet been used.

Let `|x|_d` denote the least absolute residue modulo `d`. Since `s` is only polylogarithmic while `H` is a fixed power, the Schwartz decay of `W_hat` gives, for every fixed `J`,

\[
|J_d(A;s)|
\ll_J
\sum_{\ell\mid s}\frac1\ell
\left[
\left(1+\frac{H|\ell A|_d}{\ell d}\right)^{-J}
+\left(\frac\ell H\right)^J
\right].
\tag{821.11}
\]

The second term is a harmless Poisson-tail allowance. For `d>1`, `(ell A,d)=1`, so `|ell A|_d` is never zero.

For the physical phase take

\[
A=C_d\overline{p_1p_2}\pmod d.
\]

Thus only prime pairs whose reciprocal product lies in a short residue window of width about `d/H` can contribute substantially.

The signs `mu(ell)` in (821.10) are not the old physical lift sign. They arise freshly from exact inclusion-exclusion of the hostile-certified mask `(h,s)=1`, equivalently from the Ramanujan structure seen in G718.

**Classification:** new strict-blind proved exact transform; equivalent after reassembly to the known mask-aware Fourier state.

---

## 4. Short inverse-product window: deterministic counting lemma

Fix one `ell|s`. For a prime pair on inherited unit support define the signed least residue

\[
\rho(p_1,p_2)
:=\operatorname{lres}_d\!\left(\ell C_d\overline{p_1p_2}\right),
\qquad
0<|\rho|\le d/2.
\tag{821.12}
\]

### Lemma 4.1

For `1<=R<=d/2`, let `M_ell(R)` count ordered legal prime pairs with `|rho(p_1,p_2)|<=R`. Then

\[
\boxed{
M_\ell(R)
\ll
\left(1+\frac{RP_1P_2}{d}\right)Q^{o(1)}L^{O(1)}.
}
\tag{821.13}
\]

### Proof

Every counted pair satisfies

\[
\rho p_1p_2\equiv \ell C_d\pmod d.
\tag{821.14}
\]

Hence the integer

\[
m:=\rho p_1p_2
\]

lies in one fixed residue class modulo `d` and has

\[
|m|\ll RP_1P_2.
\]

There are therefore

\[
O\!\left(1+\frac{RP_1P_2}{d}\right)
\]

possible integers `m`. For each fixed nonzero `m`, the number of representations

\[
m=\rho p_1p_2
\]

with the prescribed dyadic size restrictions is at most a fixed divisor function such as `tau_3(|m|)`, hence `Q^{o(1)}` uniformly on the present polynomial ranges. The fixed normalized localizer coefficient bounds contribute only `L^{O(1)}`.

This proves (821.13). No distribution theorem for primes, no target averaging, and no finite computation is used in the proof.  ∎

The price of this deterministic argument is important: it gives the correct fixed-power scale but no negative logarithm reflecting the expected density of two prime factors. That loss is exactly the remaining wall.

**Classification:** new strict-blind proved lemma.

---

## 5. Joint h × p1 × p2 theorem paying H

### Theorem 5.1

Under the legal G821 M2 hypotheses, for every nontrivial shell `d|r`, `d>1`,

\[
\boxed{
\mathcal T_d\ll Q^{1+o(1)}L^{O(1)}.
}
\tag{821.15}
\]

### Proof

Insert (821.11) with

\[
A=C_d\overline{p_1p_2}.
\]

Fix `ell|s`. Group prime pairs dyadically according to

\[
1+\frac{H|\rho|}{\ell d}\asymp 2^j.
\tag{821.16}
\]

Before the window saturates at `|rho|=d/2`, Lemma 4.1 with

\[
R\ll 2^j\frac{\ell d}{H}
\]

gives

\[
\#\mathcal P_j
\ll
\left(1+2^j\ell\frac{P_1P_2}{H}\right)Q^{o(1)}L^{O(1)}
=
\left(1+2^j\ell Q\right)Q^{o(1)}L^{O(1)},
\tag{821.17}
\]

because `P_1P_2=QH` exactly at fixed-power scale.

The Poisson weight contributes `ell^{-1}2^{-Jj}`. Choosing `J>3` and summing the unsaturated shells therefore gives

\[
\ll Q^{1+o(1)}L^{O(1)}.
\tag{821.18}
\]

Once `2^j ell d/H` reaches `d/2`, use the trivial total number of prime pairs `O(QH L^{O(1)})`. The remaining geometric tail is

\[
\ll
\frac{QH}{\ell}
\left(\frac{\ell}{H}\right)^J L^{O(1)}
=o(Q)
\]

for fixed sufficiently large `J`, because `ell<=s` is polylogarithmic and `H` is a fixed power of `Q`. The explicit Poisson-tail term in (821.11) is handled identically.

Finally sum over `ell|s`; this costs only `s^{o(1)}=L^{O(1)}`. This proves (821.15).  ∎

The positive normalized size without joint oscillation is

\[
H^{-1}\cdot H\cdot P_1P_2=P_1P_2=QH.
\]

Thus Theorem 5.1 has fixed-power saving

\[
\frac{Q}{QH}=H^{-1}=Q^{-(2\beta-1)}.
\tag{821.19}
\]

This is precisely the full power that G794 found missing after pointwise `h` freezing.

**Classification:** new strict-blind proved theorem for the physical smooth localizer class.

---

## 6. The trivial d=1 shell

The theorem above deliberately assumes `d>1`; when `d=1`, the reciprocal phase is identically `1` and there is no oscillation to exploit.

In the coherent kernel (821.6), its coefficient is

\[
\frac{1}{\phi(r)}.
\]

For fixed `(r,s)`, the normalized `h,p_1,p_2` contribution is at most `QH L^{O(1)}`. Since `r\asymp Q/s`, summing over the `O(Q/s)` legal primitive conductors and multiplying by the exact lift weight `1/phi(s)` gives

\[
\ll QH L^{O(1)}
\]

after the standard `sum_s 1/(s phi(s))` restoration. Because `H<=Q^{1/6+o(1)}`, this is power-smaller than `Q^2`.

Hence the trivial shell cannot recreate the G794 `H` obstruction.

**Classification:** proved deterministic bound.

---

## 7. Restore all coherent shells, conductors, and lifts

For squarefree `r`, the exact coherent coefficient identity is

\[
\boxed{
\sum_{d\mid r}\frac1{\phi(r/d)}=\frac r{\phi(r)}=Q^{o(1)}.
}
\tag{821.20}
\]

Therefore Theorem 5.1 gives, for fixed legal `(r,s)` and after the physical `H^{-1}` normalization,

\[
\ll Q^{1+o(1)}L^{O(1)}.
\tag{821.21}
\]

Restoring `r\asymp Q/s` and the exact lift factor `1/phi(s)` yields

\[
\begin{aligned}
\sum_{s\le L^B}
\frac1{\phi(s)}
\sum_{r\asymp Q/s}^{sf}
Q^{1+o(1)}L^{O(1)}
&\ll
Q^{2+o(1)}L^{O(1)}
\sum_{s\le L^B}\frac1{s\phi(s)}\\
&\ll
\boxed{Q^{2+o(1)}L^{O(1)}}.
\end{aligned}
\tag{821.22}
\]

The legal tensor/localizer and fixed descendant restoration has only the inherited fixed logarithmic budget; no new fixed power is created.

Thus the exact conclusion is:

\[
\boxed{\text{G821 repairs G794's fixed-power }H\text{ deficit, but does not improve the logarithmic boundary.}}
\tag{821.23}
\]

---

## 8. Where the missing logarithm now sits

At the principal Poisson scale, substantial mass requires roughly

\[
|\rho|\ll \frac{\ell d}{H}L^{O(1)},
\qquad
\rho p_1p_2\equiv \ell C_d\pmod d.
\tag{821.24}
\]

Equivalently

\[
\rho p_1p_2=\ell C_d+dn
\]

with an effective `n`-range of order `Q` at the central window, since

\[
\frac{(d/H)P_1P_2}{d}=Q.
\]

The deterministic proof counts only `O(Q)` admissible integers in that progression and then uses divisor multiplicity. It does not recover the heuristic prime-factor density. This is the exact point at which an additional `L^{-delta}` theorem would have to enter.

This agrees with G679's older logarithmic boundary from the post-Poisson incidence `d|N-jp_1p_2`: absolute divisor switching gets the fixed-power scale but not the extra density logarithm.

A successful refinement of G821 therefore must intervene **before** the absolute values in Sections 4--7. Examples of genuinely new information that could suffice are:

- a fixed-target logarithmic saving in the short inverse-semiprime residue window (821.24);
- a centered/divisor-incidence estimate after exact reassembly;
- a cross-conductor theorem retaining the physical `mu(r)` sign;
- a Ramanujan-state theorem retaining the mask signs before the `ell`-triangle inequality;
- a coherent cross-shell or Route125/`kappa` signed estimate.

The final positive G821 bound itself has already spent these signs, so they cannot be reused after (821.22).

No external theorem is used positively in Sections 3--8: only exact Poisson/Fourier inversion, Möbius inclusion-exclusion, and standard divisor-function bounds. Therefore there is no new external theorem-status dependency in the G821 positive result.

---

## 9. Post-freeze comparison with G795

Only after `PROVISIONAL.md` was frozen read-only and hashed was G795 opened.

G795 proves the exact reindexing `v=r/d` and shows that (821.1) is literally the G718 pre-Poisson state:

\[
 e_d\!\left(C_dh\overline{p_1p_2}\right)
=
 e_d\!\left(Nh\overline{s p_1p_2v}\right).
\tag{821.25}
\]

Its exact mask-aware finite Fourier transform gives

\[
k\equiv N\overline{p_1p_2v}\pmod d,
\qquad
d\mid N-vkp_1p_2,
\tag{821.26}
\]

and with `j=vk` recovers the G718/G789 physical incidence and exactly the same Ramanujan state coefficient.

This comparison does not refute G821. It identifies what G821's elementary short-window count is measuring. Formula (821.10) is an inclusion-exclusion Poisson coordinate for the same mask-aware state family; the least-residue variable `rho` selects precisely the short dual-frequency neighborhood. G821 then estimates that state family absolutely enough to recover `H^{-1}`.

Therefore the post-freeze classification is:

\[
\boxed{
\begin{array}{c}
\text{G795 exact state-space equivalence: PASS},\\
\text{G821 independent quantitative }H\text{-payment: PASS},\\
\text{new easier post-Poisson geometry: NO},\\
\text{extra logarithm: OPEN}.
\end{array}}
\tag{821.27}
\]

G795 also correctly warns that the pointwise Korolev--Changa saving from G790/G794 and the exact `h`-Poisson saving cannot simply be multiplied as two independent gains: they are estimates in different representations of the same oscillation. G821 does not double-count them; its proof of (821.15) uses no Korolev--Changa input.

---

## 10. Sign, mask, and one-count ledger

| Item | G821 treatment |
|---|---|
| fixed adversarial `N` | retained pointwise; no target average |
| physical `mu(r)` | retained through exact coherent contraction; spent when the final cross-`r` absolute restoration is taken |
| root-number/Gauss phase | used only through the exact G742/G790 coherent contraction; not modeled as random and not reused after positivity |
| inducing lift | exact `1/phi(s)` retained |
| old physical lift `mu(s)` | does not reappear |
| lift mask `(h,s)=1` | retained exactly and expanded by (821.9) |
| new `mu(ell)` | exact inclusion-exclusion/Ramanujan-mask sign, not the old lift sign; spent in the `ell` absolute sum in Theorem 5.1 |
| Route125 / `kappa` sign | remains an external legal tensor-cell coefficient through the exact transform; spent only when cells are restored positively |
| `h` | transformed once; never frozen before the joint estimate |
| `p_1,p_2` | each physical prime counted once; no duplicated Fourier copy |
| divisor shells | all retained; `d=1` handled separately, `d>1` restored with exact mass (821.20) |
| descendants/localizers | fixed legal cell data through the theorem; restored only with inherited logarithmic budget |
| positive norm chronology | no sign is reused after the corresponding triangle/absolute-value step |

---

## 11. Finite diagnostics

`outputs/G821/CHECKER.py` checks three finite identities/maps independently:

1. Möbius reconstruction of `(h,s)=1` and the exact finite mask-aware Fourier identity;
2. the reciprocal-window congruence/factorization map on small squarefree moduli;
3. the exact divisor-shell `l1` identity.

Preserved successful output:

```text
PASS mask Möbius + finite Fourier identity cases=19320 maxerr=6.363e-12
PASS reciprocal-window congruence/factorization diagnostics cases=520
PASS divisor-shell l1 identity sum_{d|r}1/phi(r/d)=r/phi(r)
G821_DIAGNOSTICS_PASS
finite computations are diagnostic only
```

The first checker invocation encountered only a Windows GBK console encoding failure while printing the word `Möbius`; rerunning with UTF-8 output passed. No mathematical assertion failed. The infinite claims above are proved analytically; the checker is diagnostic only.

---

## 12. Claim ledger

| Claim | G821 status |
|---|---|
| strict blindness before provisional freeze | **PASS** |
| complete phase `e_d(C h overline(p1p2))` | **PROVED exact attachment** |
| exact `(h,s)=1` retained | **PASS** |
| mask-aware smooth Poisson identity (821.10) | **PROVED** |
| short inverse-product counting lemma (821.13) | **PROVED** |
| joint nontrivial-shell theorem `T_d << Q^(1+o(1)) L^O(1)` | **PROVED** |
| full G794 missing `H` power paid | **PROVED at fixed-power scale** |
| trivial `d=1` shell is power-small globally | **PROVED** |
| coherent divisor restoration creates no fixed power | **PROVED via exact `r/phi(r)` mass** |
| G821 yields smaller post-Poisson state space than G718/G795 | **NO** |
| G790 pointwise prime saving may be multiplied independently by G821 h-Poisson gain | **NO** |
| fixed negative logarithm beyond the critical wall | **OPEN** |
| whole near-primitive M2 deletion | **NOT PROVED** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

Pre-freeze controlling files:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
e5dff428e1d8f2a46f5c253c1cbf952c27df174d972348edbd7dfb18517066d3  tasks/G821.md
7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07  outputs/G418/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  outputs/G718/RESULT.md
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e  outputs/G742/RESULT.md
91251cdeb7fb07a5e462c99423ef85b45afbb7fd23bf15806e346d8898f9b71c  outputs/G754/RESULT.md
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  outputs/G790/RESULT.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
54b444eaaa523262705e14097f58872d2a6e0a407db781c49363abcf8a4d1d37  outputs/G821/PROVISIONAL.md
```

Log-boundary comparison input:

```text
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  outputs/G679/RESULT.md
```

Post-freeze comparison only:

```text
5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c  outputs/G795/RESULT.md
```

No external literature theorem is used positively by the new G821 proof. No target averaging, Lean/lake, or push was used.

---

## Parent-facing bottom line

G821 supplies the exact repair requested by G794 at the **fixed-power** level.

Do not freeze `h`. Keep the three-variable reciprocal phase, apply the exact lift mask, and Poisson-transform the physical smooth `h` variable. The surviving mass is confined to a short inverse-product window. A direct factorization count then proves

\[
H^{-1}\sum_h\sum_{p_1,p_2}e_d(C h\overline{p_1p_2})
\ll Q^{1+o(1)}L^{O(1)},
\]

instead of the positive `QH` size. This recovers exactly the whole `H` power that G794 showed G790 had lost.

The result does **not** produce a new Goldbach-saving margin. After all shells and near-primitive conductors are restored, one is back at the existing critical `Q^2` / `N/log N` logarithmic frontier. Post-freeze G795 confirms why: faithful `h`-Poisson is exactly a return to the G718/G789/G791 hard collar. G821 adds a clean quantitative proof that this return pays the fixed-power restoration debt, while pinpointing the still-missing input as a logarithmic theorem for the short inverse-semiprime residue/incidence before the surviving signs are normed away.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
