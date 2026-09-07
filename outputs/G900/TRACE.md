# G900 TRACE

Date: 2026-09-01  
Task: `tasks/G900.md`  
Current durable logical session: `s_7a9bb603a72b12788436f12e` (`goldbach-g900-260901`)  
Goal: test a genuinely branch-sensitive Chen/double/weighted-sieve refinement of the repaired Bado bad-semiprime upper bound, seeking a rigorous fixed `a<1.751` theorem or the sharp missing theorem interface.

## 0. Scope and protocol

Task SHA-256:

`1e8f04994913615f8ab1748e1028b63dba8d2319f15fbfa482548428427c0f25  tasks/G900.md`

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md`

Hard constraints observed:

- fixed adversarial sufficiently large even `N` throughout;
- no target averaging used;
- physical prime/semiprime branch labels preserved;
- one-count orientation `r<=q` preserved;
- Bado Buchstab minus signs kept visible until the existing absolute-discrepancy firewall;
- no sign re-used after an absolute norm;
- no Lean/lake;
- no push;
- writes confined to `outputs/G900`;
- external positive theorem use read from a primary source;
- no unfinished sibling promoted.

The shared `audit/ACTIVITY.jsonl` was not edited because the child-write fence permits writes only under `outputs/G900`; this `TRACE.md` is the task-local substantive trace.

## 1. Frozen dependency gate

All dependencies used positively were checked read-only and their `RESULT.sha256` files matched the live `RESULT.md` hashes.

- G856:  
  `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`  
  Used for the full repaired coefficient `K(a)`, support `L<29/50`, and interval-certified root `1.7510558011<a_*<1.7510558012`.

- G851:  
  `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`  
  Used for repaired Proposition 4.5^R and its fixed-target distribution range.

- G801:  
  `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`  
  Used for one-count/sign chronology and exceptional-set repairs.

- G802:  
  `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`  
  Used for normalization and the local classical coefficient `4/L`.

- G806:  
  `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf`  
  Used for the source audit of Runbo Li's published `1.9728` lower bound.

- G763:  
  `04f884b0b6be69facc063ed4d9cc1df3f13bcf1a866be2c9014bfd452282fa43`  
  Used only for prior source provenance/comparison with weighted switching; no Li--Liu scalar branch architecture is imported into the Bado subtraction.

No unfinished result is used positively.

## 2. Primary source archive and current-status audit

### 2.1 Wu

Copied into this child output:

- `sources/wu_0709.3764.txt`  
  SHA-256 `2e6bd146e686a5f263e5a8a024dc949b33c116036843814004290a802cd218ec`
- `sources/wu_0709.3764.pdf`  
  SHA-256 `6715a00765161e566df6cf12a8155474e9bcb07a3b2f198395a8334e35a42392`

Identity: J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), 367--387, DOI `10.4064/aa131-4-5`, arXiv:0709.3764.

Primary-source interfaces re-read:

1. Section 3 defines `Phi(N,sigma,s)`, `Theta(N,sigma)`, `A(s)`, `a(s)` and the sequence-specific double-sieve corrections `H,h` through inequalities uniform over `sigma in U_k(N)` for the fixed Chen sequence `A={N-p}`.
2. Lemma 3.1 states `H,h>=0`; `H` is decreasing on `[1,10]`.
3. Table 1 records in particular `H(2.2)>=0.0223939` for Wu's own sequence.
4. Proposition 4.1 is the delicate double sieve only for exposed primes below `N^(1/4)`.
5. Proposition 4.4 is the simplified large-exposed-prime version for `1/4<=1/2-s kappa<phi`, with `2<=s<=3`; source text explicitly says it is weaker than Proposition 4.1.
6. Table 3 records `Psi_2(2.3)>=0.015247971`, then smaller displayed values at `2.4,2.5`; `Psi_1(2.6),...,Psi_1(2.9)` are also smaller and the displayed `3.0` value is zero.

Current-status check performed 2026-09-01: the current Acta Arithmetica/IMPAN record still lists the 2008 article with the same DOI and the arXiv record remains available.  A targeted correction/withdrawal search surfaced no notice affecting Proposition 4.4.  This is a negative search result, not proof that no private correction exists.

### 2.2 Matomäki--Zuniga Alterman

Copied into this child output:

- `sources/matomaki_zuniga_2405.19063.txt`  
  SHA-256 `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`
- `sources/matomaki_zuniga_2405.19063.pdf`  
  SHA-256 `d647614df18640e77156c0b2c89cce15024ee4db30aead5b205d565d05f47e12`

Identity: K. Matomäki and S. Zuniga Alterman, *Weighted sieves with switching*, Math. Proc. Cambridge Philos. Soc. 179 (2025), 351--372, DOI `10.1017/S0305004125000258`, arXiv:2405.19063.

Primary-source interfaces re-read around Assumption 3.1:

- `(A1)` is level of distribution for the original sequence `a_n`.
- the bad term is replaced by a squarefree nonnegative switched term using `|mu| W^+`;
- `(A4)` separately requires level of distribution for the switched sequence `b_{x^alpha,ell}`;
- `(A5)` separately requires comparison of switched and original main terms.

Thus the repaired G851 distribution theorem for Bado's existing prime-product progression family does not automatically imply the MZA switched hypotheses.

Current-status check performed 2026-09-01: Cambridge lists the paper in volume 179 (2025), the arXiv record is current, and Kaisa Matomäki's current publication list points to the same journal article.  No correction/withdrawal surfaced in the targeted check.

## 3. Physical branch/sign audit before inserting a new sieve

Imported audited architecture:

`D_{1,2}=prime branch + good semiprime branch + bad semiprime branch`, up to the separately repaired `O(1)` endpoint convention.

The bad branch uses the unique orientation

`N=p+r q`, `r<=q`, `r>q^(a-1)`.

Bado's bad-count proof has no Chen switching of its own.  Its physical chronology is

`terminal = initial - positive Buchstab layers`.

The initial term is upper-sieved.  Every extracted layer is lower-sieved while its physical outer sign remains negative.  Increasing the lower-sieve level therefore subtracts the positive `Delta(L)` saving.  Heath--Brown/Mobius signs are erased only inside an absolute discrepancy norm and are never reused later.  G900 introduces no root-number/kappa sign into the physical main term.

This sign ledger was kept fixed in all formulas below.

## 4. Legal direct-Wu route

Take a physical bad-semiprime slice

`N^u <= r < N^v`, `1/4<=u<v<1/2`,

and remove the negligible `r|N` set already audited in G801.  Since `N-p=rq` and `q` is prime, `q` belongs to `A_r`.  Choose `2<=s<=3` and

`kappa=(1/2-u)/s`.

Then `N^kappa<r<=q`, so the physical semiprime contributes to

`S(A_r;P(N),N^kappa)`.

Wu Proposition 4.4 is therefore a legal upper bound for the physical bad slice.

With `phi=v` and `A(t)=1` for `t<=3`, the source integral is

`8(1-Psi) int_{(1/2-v)/kappa}^s dt/[t(1-2 kappa t)]`.

Exact antiderivative:

`log(t/(1-2 kappa t))`.

Using `kappa=(1/2-u)/s` gives the exact coefficient

`C_W(u,v;s,Psi)=8(1-Psi) log( v(1/2-u) / [u(1/2-v)] )`.

Differentiating in the upper endpoint gives

`dC_W/drho = 4(1-Psi)/[rho(1/2-rho)]`.

G802's classical Bado density is

`dK0/drho = 4/[rho(1-rho)^2]`.

Hence their ratio is

`R=(1-Psi)(1-rho)^2/(1/2-rho)`.

The geometric factor is increasing because

`d/drho [(1-rho)^2/(1/2-rho)] = rho(1-rho)/(1/2-rho)^2 >0`.

At the lower threshold `rho=tau(a)=(a-1)/a`, direct Wu could beat even the uncorrected Bado baseline only if

`Psi > 1-a(2-a)/2`.

For `a=1.751` this is exactly

`Psi>0.7820005`.

The strongest explicitly tabulated Proposition-4.4 value used in Wu Table 3 is

`Psi_2(2.3)>=0.015247971`.

Thus the needed saving is `51.2855...` times that displayed value.  The actual direct-Wu coefficient / Bado-baseline coefficient ratio at the lower endpoint is

`4.5172215028... > 4.5`,

and grows toward the diagonal.  Since repaired Bado subtracts `Delta(L)>=0`, it is smaller still.  Therefore this legal direct insertion is quantitatively useless for improving the current threshold.

Scope warning: this only rules out the source-ready Proposition-4.4 insertion with the published explicit corrections used here.  It does not prove a universal impossibility theorem for all future Chen-double-sieve refinements.

## 5. Reverse-sequence route and exact successor functional

The place where a double-sieve correction would actually help is Bado's initial sieve of

`N-rq`.

At local exponent `L=1-rho`, the classical initial coefficient is `4/L`, while the already-legal lower-Buchstab correction is `-Delta(L)`.

Introduce a new theorem-defined normalized reverse correction `H_B(s)>=0` by the upper-sieve replacement

`A(s)=1 -> 1-H_B(s)`

for Bado's reverse prime-product sequence, uniformly for the fixed target and required boxes.

Since the Bado upper-sieve parameter is `s=2L+o(1)`, exact algebra gives

`c_DS(L)=4(1-H_B(2L))/L - Delta(L)`.

In `L`-coordinates, the global improvement is

`E_H(a)=4 int_{1/2}^{1/a} H_B(2L)/[(1-L)L^2] dL`,

so

`K_DS(a)=K(a)-E_H(a)`.

If `H_B>=h0` uniformly, then

`E_H>=h0 J(a)`,

where

`J(a)=4 int_{1/2}^{1/a} dL/[L^2(1-L)] = 4(2-a-log(a-1))`.

This is exact algebra conditional only on the new reverse-sequence theorem.

## 6. Root-bracket-only rigorous threshold calculation

To avoid a new delicate quadrature of `Delta`, the checker uses only G856's frozen root bracket.

For `a<a_*`,

`K(a)-1.9728=K(a)-K(a_*)`.

Since `K=K0-correction` and the nonnegative correction decreases as `a` increases,

`-K'(x) <= -K0'(x) = 4(1+1/(x-1))`.

The right side decreases in `x`.  Since `a_*<1.7510558012`,

`K(a)-1.9728 <= 4(1+1/(a-1)) (1.7510558012-a)`.

For `1/2<=L<=1/a<2/3`, `1/[L^2(1-L)]` decreases, giving

`J(a) >= 2 a^2 (2-a)/(a-1)`.

These two elementary inequalities yield fully conservative sufficient `H_B` thresholds without evaluating `Delta` again.

`check_g900.py` uses only the standard-library `decimal` module at precision 70.

Final certified run (`check_g900.txt`):

```text
G900 CHECK PASS
root_bracket 1.7510558011 1.7510558012
tau_1.751 0.4288977727013135351227869788692175899486007995431182181610508280982296
direct_Wu_Psi_required_at_tau_1.751 0.7820005
Wu_Table3_best_explicit_Psi 0.015247971
required/table_ratio 51.28554481117520488463678216596818029100396374048717694964136539871436
direct_Wu_to_Bado_baseline_ratio_at_tau_1.751 4.517221502801611930302592437138617290406629373003149089791490347454925
a_1.75099_deficit_upper 0.0006136819035566385704203784338007163877015672645441350750342880730768719
a_1.75099_J_lower 2.033199346741503881543029867241907348966031505079961117990918654043329
a_1.75099_uniform_H_sufficient 0.0003018306613860331054001504597031422199917200414775011228945117688863565
a_1.7509_deficit_upper 0.001453148600772406445598614995338926621387668131575442801970968171527500
a_1.7509_J_lower 2.033968882064189639099746970302303901984285524037821281129311492875216
a_1.7509_uniform_H_sufficient 0.0007144399373984851376199964970701882995586899977963962285473922352119925
a_1.7509_margin_if_H=0.001 0.000580820281291783193501131974963377280596617392462378479158343321347716
```

Consequences:

- `a=1.75099`: uniform `H_B>0.000301831` is sufficient.
- `a=1.7509`: uniform `H_B>0.000714440` is sufficient.
- clean target: `H_B>=0.001` uniformly implies `(1+1.7509)` with conservative coefficient margin `>0.0005808202812917`.

These are conditional theorem targets.  No current theorem supplies `H_B` for Bado's reverse sequence.

## 7. Why MZA does not close the new theorem automatically

MZA switching explicitly requires a distribution theorem for the switched sequence `(A4)` and a main-term comparison `(A5)`, after the bad term has been converted to a nonnegative squarefree weight involving `|mu|W^+`.

G851's repaired Bado Proposition 4.5^R controls the original Bado prime-product/progression discrepancy after the existing Buchstab/lower-sieve setup.  It does not construct MZA's switched sequence and does not prove the corresponding `(A4)/(A5)` pair.

Therefore the current legal implication is:

`G851 original progression distribution`  DOES NOT IMPLY  `reverse H_B>0`.

A new switched/reverse-sequence theorem is the exact missing input.

## 8. Files produced

- `RESULT.md` — self-contained verdict and theorem target.
- `TRACE.md` — this provenance/derivation ledger.
- `check_g900.py` — standard-library reproducibility checker.
- `check_g900.txt` — persisted successful checker output.
- `sources/wu_0709.3764.{txt,pdf}` — primary Wu source copy.
- `sources/matomaki_zuniga_2405.19063.{txt,pdf}` — primary MZA source copy.

A temporary `STATUS_NOTE.tmp` was created during the resumed worker and is deleted before final scope validation.

## 9. Validation ledger before freeze

Final pre-freeze validation performed from the Goldbach workspace:

1. deleted temporary `STATUS_NOTE.tmp`;
2. `python -m py_compile outputs/G900/check_g900.py` — PASS;
3. ran `check_g900.py` twice and compared complete stdout — identical;
4. persisted the deterministic checker stdout to `check_g900.txt`;
5. placeholder scan over `RESULT.md`, `TRACE.md`, `check_g900.py` for `TODO|TBD|FIXME|XXX|???` — none;
6. `git status --short -- outputs/G900` showed only the new child-owned `outputs/G900/` tree;
7. `git diff --check -- outputs/G900` emitted no whitespace error;
8. Local Shell secret scan over `outputs/G900/**/*` — zero findings;
9. Python bytecode cache created by `py_compile` is removed before final hash/scope listing.

After this ledger is written, the final sequence is: remove `__pycache__`, rerun the checker once, compute SHA-256 of `RESULT.md`, write `RESULT.sha256`, mark `RESULT.md` read-only, verify the hash again, bind the durable child to the logical session, mark the child complete with the verified hash, finish the Goal plan, and finish the logical session.

## 10. Final logical status before freeze

- Direct Wu physical branch bound: **proved from primary Proposition 4.4**, quantitatively worse than repaired Bado.
- Reverse successor functional: **proved algebra conditional on a new theorem**.
- `H_B>=10^-3 => (1+1.7509)`: **proved conditional implication from frozen G856 + elementary bounds**.
- Existence of the required reverse `H_B`: **open**.
- Unconditional `a<1.751` result from G900: **not obtained**.
- Goldbach: **OPEN**.

## 11. Freeze and durable completion

Final `RESULT.md` SHA-256:

`2e14631bd7ebf1df08aab299ff99a62f075f17f7f0af78568d581691f3c08e96`

`RESULT.sha256` contains exactly that digest with filename `RESULT.md`.  The digest was recomputed after setting `RESULT.md` read-only and matched.  Final Local Shell secret scan returned zero findings.

LWS durable child operations:

- `child-bind-session goldbach-g900-260901 --session-id s_7a9bb603a72b12788436f12e` — PASS.
- `child-complete goldbach-g900-260901 --completion-ref 2e14631bd7ebf1df08aab299ff99a62f075f17f7f0af78568d581691f3c08e96` — PASS.
- durable task status returned `completed`; legacy task state returned `COMPLETED`.

This completes the G900 child record.  The mathematical verdict remains the one frozen in `RESULT.md`: no unconditional `a<1.751` theorem, but a quantified reverse-sequence double-sieve target sufficient for `(1+1.7509)`.
