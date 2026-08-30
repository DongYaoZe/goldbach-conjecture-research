# G448 TRACE — conductor-lift decomposition of the M2 joint Gauss moment

Date: 2026-08-30  
Durable child: `goldbach-g448-260830`  
Logical session: `s_5d5280bee496870a43ec12f1`  
Session run: `r_5d90815921afca40c01392d1`

## 1. Task / protocol / isolation

Read independently before substantive derivation:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G448.md`, SHA-256 `D92F388E9C6756F85629866E751E5F6BBB92B0F7D20022AFDA2DF548C08AE71E`.
- Route125, SHA-256 `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`.
- Route162, SHA-256 `F59E827CE58928B8C8F1CD55132967BEEEED5D185DB73386BAACCD4CC1757A5D`.
- Route190, SHA-256 `92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707`.
- frozen `outputs/G418/RESULT.md`, SHA-256 `7005A9EF592FDC99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07`.

Also read Route192 / G443 only as an analogous conductor-lift warning after the M2 task had been reconstructed; no sibling-independent blindness fence applied to G448.

Pre-write scope check showed `outputs/G448` absent. All task writes are under `outputs/G448` only.

No Lean/lake command was run. No push was performed.

## 2. Exact Route190 state reconstructed

Balanced residual-free M2:

\[
4/7<\beta<7/12,\qquad Q=N^{1/2},\qquad
P_1,P_2=N^{\beta/2+o(1)},
\]
\[
H=N^{\beta-1/2+o(1)},\qquad U=P_1P_2=N^{\beta+o(1)}=QH.
\]

The separated primitive-numerator joint moment is

\[
\mathfrak G=
\sum_{q\sim Q}^{sf}\frac{\mu(q)}{\phi(q)}
\sum_{\chi\bmod q}\tau_q(\chi)\bar\chi(N)
H_\chi P_{1,\chi}P_{2,\chi}.
\]

Route125 restores `H^{-1}` after estimating this moment. Standard character Cauchy + multiplicative large sieve gives the critical wall `Q^2 H N^{o(1)}`.

G418 already makes every numerator-gcd layer `d=(Nh,q)>1` power-saving, so the only fixed-power worst layer is `(Nh,q)=1`. Fixed adversarial `N` is retained throughout.

## 3. Induced-character Gauss calculation

Let `chi mod q` be induced by primitive `chi* mod r`, and write squarefree `q=rs`. CRT gives for arbitrary additive frequency `A`

\[
\tau_q(\chi;A)
=c_s(A)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]

Here `c_s(A)` is the Ramanujan sum. This records the exact vanishing law too: the primitive factor vanishes when `(A,r)>1`.

On `(A,q)=1`, `c_s(A)=mu(s)`, hence

\[
\tau_q(\chi;A)=\mu(s)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]

Multiplying by the physical modulus coefficient `mu(q)=mu(r)mu(s)` gives

\[
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]

**Critical finding:** the lift Möbius sign `mu(s)` cancels exactly. The proposed source of cancellation in the lift quotient does not survive the correct Gauss formula.

The conductor-decomposed primitive packet therefore contains the lift coefficient `chi*(s)/phi(s)`, not `mu(s)chi*(s)/phi(s)`.

## 4. Finite exact/numerical checker

Created task-local `conductor_lift_checker.py` and ran it. Output saved in `checker.txt`:

- 4,088 induced-character / additive-frequency cases checked;
- maximum complex numerical error `2.191e-12`;
- primitive-numerator `mu(s)` cancellation separately verified;
- exact rational exponent transition identities checked;
- calibration `delta=1/100`: moment gain `Q^(-3/200)`, final Route125 gain `N^(-3/400)`.

No computational check is used as proof of the infinite theorem; it is a hostile sanity check for the algebra and exponent ledger.

## 5. Principal-character audit

Principal conductor `r=1`, lift `s=q`. On the primitive numerator layer,

\[
\tau_q(\chi_0)=\mu(q),
\]
so the outer `mu(q)` removes the sign.

Using only trivial Dirichlet-polynomial lengths,

\[
\mathfrak G_{princ}\ll HU=QH^2N^{o(1)}.
\]
After the Route125 factor `H^{-1}`:

\[
\mathcal B_{princ}\ll QH=U=N^{\beta+o(1)}.
\]

Since `beta<7/12`, the principal character is power-negligible and cannot be the critical M2 obstruction.

## 6. Dyadic lift/conductor theorem

Localize `s~S`, `r~R=Q/S`. For a fixed lift `s`, exact Gauss magnitude is `sqrt(r)` and Cauchy + multiplicative large sieve gives

\[
|\mathfrak G_s|
\ll \phi(s)^{-1}R^{-1/2}
\sqrt{(R^2+H)H}\sqrt{(R^2+U)U}N^{o(1)}.
\]

The `s`-coprimality exclusions only decrease the coefficient norms. Summing a dyadic lift block by triangle costs

\[
\sum_{s\sim S}\phi(s)^{-1}=N^{o(1)},
\]
not a polynomial factor `S`. Therefore

\[
\mathfrak G(S)
\ll R^{-1/2}\sqrt{(R^2+H)H}\sqrt{(R^2+U)U}N^{o(1)}.
\]

Using `H=Q^{2beta-1}` and `U=Q^{2beta}`, the exact three regions are:

1. `1<=S<=Q^(1-beta)`:
   \[
   \mathfrak G(S)\ll Q^2H S^{-3/2}N^{o(1)}.
   \]
2. `Q^(1-beta)<=S<=Q^(3/2-beta)`:
   \[
   \mathfrak G(S)\ll Q^2H Q^{-(1-beta)}S^{-1/2}N^{o(1)}.
   \]
3. `Q^(3/2-beta)<=S<=Q`:
   \[
   \mathfrak G(S)\ll Q^2H Q^{-(5/2-2beta)}S^{1/2}N^{o(1)}.
   \]

The formulas agree at both transitions. Since `1-beta>5/12` on the whole M2 strip, every fixed `0<delta<5/12` gives uniformly

\[
\mathfrak G_{S\ge Q^\delta}
\ll Q^2H Q^{-3\delta/2+o(1)}.
\]

Restoring `H^{-1}` and `Q=N^(1/2)` gives

\[
\mathcal B_{S\ge Q^\delta}
\ll N^{1-3\delta/4+o(1)}.
\]

This is the literal positive G448 theorem: all polynomially imprimitive character lifts are deletable throughout the open M2 strip.

## 7. Near-primitive obstruction

The conductor theorem does not improve the primitive slice `s=1`:

\[
\sum_{r\sim Q}^{sf}\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}\tau_r(\chi^*)\bar\chi^*(N)
H_{\chi^*}P_{1,\chi^*}P_{2,\chi^*}.
\]

Standard Cauchy + large sieve is still `Q^2H N^{o(1)}`. Fixed or subpower `s` gives at most constant/subpower conductor improvement and therefore cannot produce an `N^{-eta}` margin by this mechanism alone.

Summing lifts before Cauchy gives a weighted `chi*(s)/phi(s)` sum. It may help for genuinely long lift ranges, but it cannot address `s=1`, and there is no `mu(s)` sign left to exploit.

Thus complete M2 closure requires a new **near-primitive joint Gauss theorem**. For any fixed `delta0<5/12`, a sufficient target is

\[
\mathfrak G_{near}(\delta_0)
\ll Q^2H Q^{-\eta}
\]
for some fixed `eta>0`, uniformly in fixed adversarial `N` and all legal Route125 localizers, where `G_near` is the exact conductor sum restricted to `s<=Q^delta0`.

The primitive `s=1` theorem is an indispensable subtarget.

## 8. Primary-source audit

Classical provenance independently checked:

1. H. Riesel and R. C. Vaughan, *On sums of primes*, Arkiv för Matematik 21 (1983), 45–74, DOI `10.1007/BF02384300`. The primary PDF, printed p.65, decomposes Gauss energy by primitive conductor and records `|tau(chi)|^2=q*` when the quotient `q/q*` is squarefree and coprime to the conductor, zero otherwise. This cross-checks the conductor magnitude/vanishing ledger. The source PDF page was visually inspected.
2. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, DOI `10.1112/S0025579300004708`. Classical multiplicative character large sieve used for the two second moments.

The phase-sensitive factorization and lift-sign cancellation are derived directly in G448, not inferred from energy heuristics.

## 9. Route125 restoration

Restored/retained explicitly:

- full `h~H` material-frequency polynomial;
- physical `H^{-1}` Poisson factor;
- semiprime product length `U=QH` and its bounded ordered representation multiplicity;
- fixed adversarial target `N`;
- all smooth tensor/Fourier–Mellin localizers at `N^{o(1)}` total cost;
- task physical logarithms, absorbed only when a fixed-power gain exists;
- numerator gcd descent from G418 rather than falsely applying the primitive `mu(s)` identity on nonprimitive additive frequencies.

No target averaging and no random-sign assertion occurs.

## 10. Final research status

- Exact conductor/Gauss law: **proved lemma**.
- Lift `mu(s)` survives after multiplication by physical `mu(q)`: **refuted**.
- Principal characters: **power-negligible**.
- `s>=Q^delta` for fixed `delta<5/12`: **proved fixed-power deletion theorem**.
- Near-primitive `s<=Q^delta`, especially `s=1`: **open**.
- Full M2 deletion: **not proved**.
- Goldbach conjecture: **open**.

## 11. Final RESULT identity / freeze

- `RESULT.md` was set read-only before the final identity was recorded.
- Final `RESULT.md` SHA-256: `339B6DB84BCFA3E115449BE68B82DEA7755DF177019DE0573C0016B218339D0C`.
- Durable completion reference: `sha256:339B6DB84BCFA3E115449BE68B82DEA7755DF177019DE0573C0016B218339D0C`.
- `RESULT.md` is not modified after this hash.
- Final scoped Git status shows only `?? outputs/G448/` for this child-owned path.
