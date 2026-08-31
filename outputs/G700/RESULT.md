# G700 RESULT — strict-blind duplicate of the prescribed composite-conductor M2 deletion

Date: 2026-08-31
Durable child: `goldbach-g700-260831`
Logical session: `s_8e9035eec9e5908155ee5ff1`

## Verdict

\[
\boxed{\textbf{PASS / INDEPENDENTLY REPRODUCED POSITIVE COMPONENT THEOREM}}
\]

with one scope/notation clarification and **no whole-M2 closure**.

Before unblinding, G700 independently found a deterministic squarefree composite primitive-conductor cell with one designated prime factor and further prescribed prime-factor windows, proved the exact CRT primitive-character factorization, attached Iwaniec's 2022 prime-moduli large sieve at a fixed-power-valid length, and obtained a genuine logarithmic component saving.

The strict-blind provisional was frozen read-only before `outputs/G695`, Route350, Route352, or derivatives were read:

`PROVISIONAL.md` SHA-256

`33e82c037665d24e8b0378cf7ab9b1761e8b047a58e78a503f48201e1bd9859e`.

After unblinding, the G700 computation agrees with G695/Route354 after aligning the factor-count convention. G700's blind parameter `J` counted prescribed complementary primes **in addition to** the designated large prime, while G695's `J` counts the total number of prescribed conductor-prime windows. Writing
\[
K:=\text{total number of prescribed conductor-prime windows},
\]
both arguments give, on one normalized prescribed-factor cell,
\[
\boxed{
\mathfrak G_K
\ll
Q^2H\,L^{-(K+1)}(\log\log N)^{O_K(1)}
}
\tag{0.1}
\]
up to the fixed declared tensor/descendant log budget.

After the exact Route125 `H^{-1}` normalization and its one macroscopic positive logarithm, the clean physical ledger is
\[
\boxed{
\mathcal B_K
\ll
N\,L^{-K}(\log\log N)^{O_K(1)}
}
\tag{0.2}
\]
before the remaining fixed restoration budget. Hence sufficiently large fixed `K` deletes every such prescribed-factor component at `o(N/L)` and, with extra spare prescribed factors, at arbitrary fixed logarithmic accuracy.

A clean `K=2` cell has raw physical strength
\[
N(\log\log N)^{O(1)}L^{-2},
\]
which is already `o(N/L)` before any additional fixed descendant/tensor budget. No claim is made that `K=2` survives an unspecified arbitrary restoration budget; for the completely restored statement `K` must exceed that fixed budget.

The positive mechanism is real but component-only. It does **not** cover unrestricted squarefree composite near-primitive conductors, because freeing the conductor-factor scales restores the logarithms. The full composite M2 wall remains open.

Goldbach remains **OPEN**.

---

## 1. Hostile-certified M2 conductor starting point

Use
\[
Q=N^{1/2},\qquad
H=Q^{2\beta-1},\qquad
P=Q^\beta,\qquad
U=P^2=QH=Q^{2\beta},
\]
with
\[
\frac47<\beta<\frac7{12}.
\]

After exact conductor decomposition of the squarefree physical modulus `q=rs`, the primitive-numerator packet is
\[
\boxed{
\begin{aligned}
\mathfrak G
={}&
\sum_{rs\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\times H_{\chi^*}^{(s)}C_{\chi^*}^{(s)}.
\end{aligned}}
\tag{1.1}
\]
Here
\[
C_{\chi}=P_{1,\chi}P_{2,\chi}
=\sum_{u\asymp U}c_u\chi(u).
\]
The lift coefficient is exactly `chi*(s)/phi(s)`: the lift Möbius sign has cancelled in the induced Gauss formula. Physical `mu(r)` and root-number phases remain intact until a positive norm is actually taken.

Route206 hostile-certifies that, for every requested logarithmic accuracy, the near-primitive lift family may be compressed to
\[
1\le s\le L^B,
\qquad L=\log N,
\tag{1.2}
\]
with the tail arbitrary-log negligible.

**Classification:** hostile-certified project input.

---

## 2. Independent deterministic conductor cell

The blind construction chose, for each small lift `s`, conductor scale
\[
R=Q/s
\]
and split
\[
\boxed{r=\ell d,}
\tag{2.1}
\]
where
\[
\ell\asymp R^{3/5}
\]
is a designated prime and `d` is the complementary conductor factor.

The strict blind provisional took the fully prescribed model
\[
d=t_1\cdots t_J,
\tag{2.2}
\]
with every `t_j` prime in a preassigned fixed-positive-power window whose product has scale `R^{2/5}`. A deterministic ordering gives one-count support.

This is slightly more restrictive than G695. Post-unblinding, the same proof allows
\[
d=q_2\cdots q_K w,
\tag{2.3}
\]
where `K-1` complementary prime factors are prescribed and one residual squarefree cofactor `w` is left unrestricted in the forced complementary interval. The factor-count identities below then use `K` as the **total** number of prescribed conductor-prime windows including `ell`.

Elementary prime upper bounds give
\[
\#\mathcal F_K\ll_K QL^{-K},
\tag{2.4}
\]
and, writing `d=r/ell` and letting `phi^*(d)` denote the number of primitive complementary characters,
\[
\sum_{d\text{ in the cell}}\phi^*(d)
\ll_K D^2L^{-(K-1)},
\qquad D\asymp R/\ell.
\tag{2.5}
\]
No cancellation is used in these support estimates.

**Classification:** proved elementary component-count lemma.

---

## 3. Exact CRT primitive-character preservation

For squarefree `r=d ell`, `(d,ell)=1`, every primitive character modulo `r` factors uniquely as
\[
\boxed{
\chi^*=\psi\xi,
\qquad
\psi\bmod d\text{ primitive},
\qquad
\xi\bmod\ell\text{ primitive}.
}
\tag{3.1}
\]
For prime `ell`, primitive `xi` means nonprincipal.

CRT gives exactly
\[
\boxed{
\tau_{d\ell}(\psi\xi)
=\psi(\ell)\xi(d)\tau_d(\psi)\tau_\ell(\xi).
}
\tag{3.2}
\]
The proof is direct: the additive character splits into its `d` and `ell` components, and the two primitive Gauss sums evaluate with unit twists.

Thus the complementary primitive character `psi` survives literally inside the varying-`ell` coefficient. It is never replaced by a principal character or an arbitrary random phase.

For the same-orientation two-prime product,
\[
C_{\psi\xi}
=\sum_uc_u\psi(u)\xi(u).
\tag{3.3}
\]
For fixed `(d,psi)`, the coefficient sequence `c_u psi(u)` is independent of the varying designated prime modulus `ell`. This is the legal prime-large-sieve interface.

By contrast, the opposite-orientation product `H_chi P_chi` is not a modulus-independent ordinary Dirichlet polynomial because it contains `chi(p)\bar\chi(h)=chi(p\bar h)`. G700 therefore does not use that illegal grouping.

**Classification:** proved exact interface lemma.

---

## 4. Primary-source prime-modulus large sieve

Positive external input:

Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337--2354, Theorem 2.

Primary PDF SHA-256:

`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

For prime moduli of size `V`, a coefficient sequence of length `X` in the theorem's range satisfies a true-order bound of scale
\[
\frac{V^2}{\log(V/\sqrt X)}
\]
up to the theorem's explicit small-prime factor. For coefficients supported away from the prescribed small primes, that factor is bounded; taking `P=1` instead still leaves only an iterated-log loss.

In G700
\[
V=R^{3/5}=Q^{3/5}L^{-O(1)},
\qquad
X=U=Q^{2\beta}.
\]
At the hostile top endpoint,
\[
\boxed{
\frac{V^2}{U}
\ge Q^{6/5-7/6}L^{-O(1)}
=Q^{1/30}L^{-O(1)}.
}
\tag{4.1}
\]
Equivalently
\[
\boxed{3/5-\beta\ge1/60.}
\tag{4.2}
\]
Hence the printed subpower/crop requirement is dominated by a fixed power and
\[
\log(V/\sqrt U)\asymp L.
\]
The standard multiplicative Fourier transform in the reduced residues converts Iwaniec's additive prime-modulus estimate into the nonprincipal character estimate needed for `xi`.

The two-prime product coefficient has bounded representation multiplicity, so
\[
\boxed{
\sum_u|c_u|^2\ll U L^{-2+C_{coef}},
}
\tag{4.3}
\]
where `C_coef=0` on a clean normalized prime box and a fixed declared value on a restored tensor.

Therefore, for fixed complementary `(d,psi)`,
\[
\sum_{\ell\sim V}^{prime}\sum_{\xi\ne1}
|C_{\psi\xi}|^2
\ll
V^2U\,L^{-3+C_{coef}}(\log\log N)^{O(1)}.
\tag{4.4}
\]
The three negative logs are: one genuine prime-modulus true-order log and two physical prime-density logs in the coefficient norm.

**Classification:** literature-dependent proved component moment.

---

## 5. The material-frequency moment

Because `H<ell` by a fixed power, for fixed complement `psi` exact character orthogonality modulo prime `ell` is diagonal on the material `h` interval. Summing over the designated prime moduli gives
\[
\sum_{\ell\sim V}^{prime}\sum_{\xi\ne1}
|H_{\psi\xi}|^2
\ll
V^2H L^{-1+C_H}.
\tag{5.1}
\]

Equivalently, on the broader G695-style cell one may sum full primitive characters modulo each conductor first and use the sparse conductor support (2.4), obtaining
\[
M_H(\mathcal F_K)
\ll
Q^2H L^{-K+C_H}.
\tag{5.2}
\]
Both organizations lead to the same final log ledger.

No root-number or Möbius cancellation enters these positive moments.

**Classification:** proved moment bound.

---

## 6. Exact power/log ledger

After the CRT split, the normalized Gauss factors satisfy
\[
\frac{|\tau_r(\chi)|}{\phi(r)}
\asymp
r^{-1/2}\frac r{\phi(r)}.
\]
On a prescribed macroscopic factor cell the totient ratio is bounded apart from, at worst, an iterated-log factor from an unrestricted squarefree cofactor.

Using Cauchy after the factorization and combining (4.4) with the material moment yields
\[
\boxed{
\mathfrak G_K
\ll
Q^2H\,L^{-(K+1)+C_{tens}}
(\log\log N)^{O(1)}.
}
\tag{6.1}
\]
The power identity is exact:
\[
Q^{-1/2}\sqrt{Q^2H\cdot Q^2U}=Q^2H,
\qquad U=QH.
\tag{6.2}
\]
The clean negative-log ledger is:

1. `K-1` from the additional prescribed complementary conductor-prime windows;
2. one from the designated prime-modulus true-order large sieve;
3. one from the two-prime coefficient `L2` density after the final square root;
4. one more prescribed-prime density appears on the material/conductor side, giving total `K+1` at joint-moment level.

Equivalently, in the strict-blind notation with `J=K-1` complementary prescribed primes and no free residual cofactor, the direct fixed-complement calculation gave
\[
Q^2H L^{-(J+2)}=Q^2H L^{-(K+1)}.
\]
Thus the two derivations coincide exactly after reindexing.

Now restore:

- the exact physical Poisson normalization `H^{-1}`: no logarithmic cost;
- the one macroscopic Route125 lifted coefficient: `+1` log;
- small conductor lifts `s<=L^B`: summable/iterated-log cost after the exact `1/phi(s)` conductor factor and conductor drop;
- tail `s>L^B`: arbitrary-log negligible by Route206;
- exact numerator/coprimality descendants `(a,m,t,c)` from Route249/G571: fixed logarithmic restoration only;
- smooth/tensor/dyadic/frequency families: fixed declared logarithmic budget.

Let
\[
C_*:=C_{tens}+C_{desc}
\]
denote the total fixed restoration exponent **after** the explicit Route125 `+1` has been separated. Then
\[
\boxed{
\mathcal B_K
\ll_K
N\,L^{-K+C_*}(\log\log N)^{O_K(1)}.
}
\tag{6.3}
\]
Consequently every sufficiently large fixed `K` gives arbitrary requested logarithmic deletion of this prescribed component. A numerical smallest `K` is not certified until the project freezes `C_*` numerically.

**Classification:** proved component theorem, literature-dependent only through Iwaniec's theorem.

---

## 7. Exact descendant compatibility

Post-unblind comparison with hostile-certified Route249/G571 was used only to audit restoration, not to derive the blind component.

The complete descendant retains exact `(a,m,t,c)` layers; the corrected common gcd identity is
\[
(q/(tc),j)=am,
\]
not the earlier unqualified formula without `c`.

These descendants do not invalidate the designated conductor prime mechanism:

- every surviving quotient/descent factor is fixed or polylogarithmic on the theorem-facing family;
- the designated prime `ell\asymp Q^{3/5}` exceeds the physical prime factor length `Q^beta` by a fixed power;
- `ell` cannot divide a material `h` or one of the physical prime variables on the critical support;
- if `ell` divides the fixed target or a descended numerator, there are only `O(1)` giant-prime possibilities, hence a power-negligible exceptional family;
- all remaining unit/gcd masks depend on the fixed complementary coordinate or only reduce coefficient support.

Thus Iwaniec's varying-prime coefficient remains independent of the varying prime modulus after fixing the complementary CRT state. Any smooth modulus dependence is handled by the same fixed tensor/Abel partition budget already recorded in `C_*`.

No descendant sign is used after positive Cauchy.

**Classification:** hostile-audited compatibility statement.

---

## 8. Strict-blind comparison with G695 / Route354

The frozen blind provisional was opened for comparison only after its SHA-256 was fixed.

### Agreement

G700 independently reproduced all essential points later found in G695/Route354:

- the correct legal grouping is the two same-orientation physical prime polynomials of length `U=P^2`;
- a designated conductor prime at exponent `3/5` has fixed top-end margin `1/30` in the square-length condition;
- exact CRT retains complementary primitive characters;
- Iwaniec's prime-modulus theorem contributes a genuine logarithm;
- prescribed conductor-prime windows contribute genuine support-density logarithms;
- the component becomes arbitrary-log small for sufficiently many fixed prescribed factors;
- no Möbius/root-number cancellation survives a later positive norm;
- unrestricted composite conductor coverage is not obtained.

### Notation difference

G700 blind provisional used
\[
K=J+1
\]
where `J` counted complementary prescribed primes and the `+1` is the designated prime. G695 uses `J` for the total prescribed-prime count. After this reindexing, the exponents are identical.

### Scope difference

The blind provisional prescribed *all* complementary conductor factors. G695 allows a residual unrestricted squarefree cofactor `w`. G700's post-unblind hostile check confirms that this stronger scope is legal: the free `w` enters only the complementary primitive-character coordinate/count and does not alter the varying designated-prime coefficient sequence. Its positive count restores no negative log but causes no polynomial loss.

Therefore the broader G695/Route354 component theorem **survives** the strict-blind duplicate.

**Classification:** PASS.

---

## 9. Why unrestricted composite M2 remains open

The component saving is tied to prescribed factor scales. If a conductor-prime factor is allowed to roam over all macroscopic scales, the harmonic/dyadic scale sum restores the logarithm obtained by fixing that scale. Repeating this for all factors destroys the `L^{-K}` support gain.

A fixed-`Omega(r)` sector does not rescue the situation: there
\[
\mu(r)=(-1)^{\Omega(r)}
\]
is constant, so no within-sector Möbius cancellation exists.

Primitive-character sparsity also has no uniform negative log: for squarefree `r`,
\[
\frac{\phi^*(r)}{\phi(r)}
=\prod_{p\mid r}\left(1-\frac1{p-1}\right)
\]
can be arbitrarily close to one on rough conductors.

Finally, positive vector large sieves are invariant under unit root-number/Möbius phases; once positivity is taken they cannot extract a new signed log from those phases.

Thus the remaining full theorem must sum conductor factor scales jointly **before positivity**, or prove an equivalent centered cross-conductor covariance theorem.

**Classification:** architecture no-go for this covering mechanism, not an impossibility theorem for new technology.

---

## 10. Claim classification

| Claim | G700 verdict |
|---|---|
| strict blind fence before provisional | **PASS** |
| provisional frozen before G695/Route350/Route352 comparison | **PASS** |
| exact squarefree CRT primitive-character factorization | **proved independently** |
| designated prime `Q^(3/5)` is source-legal on whole M2 strip | **proved; fixed margin** |
| legal grouped polynomial is `P1 P2`, length `U=P^2` | **proved / independently identified** |
| group `H P1` as ordinary modulus-independent polynomial | **NO** |
| Iwaniec 2022 prime-modulus large sieve gives a genuine log | **literature-dependent PASS** |
| complementary primitive character may be retained exactly | **PASS** |
| two-prime coefficient norm gives one further log after square root | **PASS** |
| each additional prescribed conductor-prime scale gives one density log | **PASS** |
| normalized prescribed `K`-prime component has joint scale `Q^2H L^-(K+1)` | **proved** |
| physical clean scale after Route125 lift is `N L^-K` | **proved ledger** |
| sufficiently large fixed K beats every fixed restoration budget | **proved component consequence** |
| numeric smallest K presently certified | **NO** |
| G695 broader free-cofactor component | **PASS after unblind audit** |
| prescribed cells cover unrestricted squarefree composite conductors | **NO** |
| full near-primitive composite M2 gains extra log | **OPEN** |
| whole M2 deleted | **NO** |
| Goldbach | **OPEN** |

---

## 11. Provenance

### Blind-phase project sources

- protocol SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G700 task SHA-256 `e925887f345addc460b4fba3a848106d69f513822052cdd4c1d806ed62d284ca`;
- Route194 SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- Route206 SHA-256 `3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1`;
- G446 RESULT SHA-256 `1dcd32763acb578102130560f25877883c01e732d75287d6f0878b678edb0ad9`;
- G448 RESULT SHA-256 `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`.

### Positive primary source

- Iwaniec 2022 prime-moduli large sieve PDF SHA-256 `86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

### Post-provisional comparison only

- G695 RESULT SHA-256 `492530726645317a9817a6ef7a7a758e9f24279d5e1c50f581b3cdfcfdd0b76a`;
- late-parent Route350 M2 candidate SHA-256 `514834795f1d49db0b5ed85d22b8d63703c964f89af8637108577d50ce50a8cb`;
- Route354 SHA-256 `83a075cbd350313028579c4a98b0b8280d8553b3d2512a62eb4ae31bdec0958d`;
- Route352 partial frontier SHA-256 `909509a41346a1bc5331eafc21483c479a6177207a40b59fa48deb0186d2bff0`;
- Route249 SHA-256 `11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099`;
- G571 RESULT SHA-256 `b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624`;
- G696 RESULT SHA-256 `a5d822b476709932cdcc3124f8b50b38bed3b67ed347f8c34589a9c82d3fc814`.

`checker.py` returned

`CHECK=PASS crt_gauss_checks=12 margin_top=0.033333333333`

and is diagnostic only.

No Lean/lake was run. No push was performed.

## Bottom line

The prescribed composite-conductor factor deletion is real. The exact CRT factorization preserves the complementary primitive character long enough for a designated prime conductor factor of size `Q^(3/5)` to expose Iwaniec's true-order prime-modulus logarithm on the legal semiprime polynomial of length `U=P^2`. Prescribed additional conductor-prime scales then contribute further density logarithms. The strict-blind duplicate independently lands on the same exponent ledger as G695/Route354 and confirms the broader free-cofactor version after unblinding.

But the theorem remains a **component deletion**. Releasing the factor scales restores the logarithms, and the unrestricted squarefree composite near-primitive M2 family still needs a new cross-scale signed covariance theorem.

\[
\boxed{\textbf{M2 OPEN. Goldbach OPEN.}}
\]
