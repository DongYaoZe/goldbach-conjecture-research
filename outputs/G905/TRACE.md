# G905 TRACE — limiting coefficient functional for iterated corrections

Date: 2026-09-01

Durable session: `goldbach-g905-260901`

Session id: `s_449655c5210bf6382f435ae0`

## 1. Task and protocol recovery

Read `tasks/G905.md` and `00_RESEARCH_PROTOCOL.md` directly.

Required invariants retained:

- one fixed adversarial sufficiently large even target `N`;
- deterministic one-count;
- exact physical Buchstab/Möbius/switching sign chronology;
- no sign reuse after an absolute discrepancy norm erases it;
- primary/current source check for any theorem used positively;
- no Lean/lake;
- no push;
- write only under `outputs/G905`;
- self-contained `RESULT.md` and `TRACE.md`;
- checker, hostile/scope/secret validation, SHA-256, read-only freeze, durable completion;
- Goldbach remains OPEN unless a complete independently audited proof is actually established.

At first continuation there was no `outputs/G905` directory. It was created by this child.

## 2. Frozen project inputs revalidated

Fresh hashes matched stored hashes, and each `RESULT.md` below was read-only:

- G796 `33b96003b023326fba3c3c0e47064c0f1fa5bd44cb62923cc0ca9605e77d6200`.
- G798 `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd`.
- G801 `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`.
- G803 `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`.
- G805 `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`.
- G856 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.

Load-bearing imported facts:

- G796: switched/well-factorable baseline local coefficient `4/L`.
- G798: ordinary transfer wall `rho>103/256`; repaired one-exposed level `vartheta(s)`; lower-sieve usefulness `vartheta(s)>3s`.
- G801: physical outer sign chronology and fixed-cutoff Buchstab identity.
- G805: independent classical BV fallback `8/L`.
- G856: repaired local coefficient `4/L-Delta(L)`, support `rho>21/50`, positivity, global coefficient, and interval-certified crossing `1.7510558011<a_*<1.7510558012`.

## 3. Primary/current source audit

### 3.1 Lichtman

Current primary record checked on 2026-09-01:

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

The record used in this task was active; no withdrawal/correction notice was found.

Local primary archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The extracted source was inspected around the definitions of `vartheta_alpha(t)` and `vartheta_alpha(t1,t2,t3)`, including the `w`/`psi` branches and Proposition `lvlalpha1` for well-factorable sieve weights.

### 3.2 Runbo Li published fixed-target paper

Current primary/publication status checked on 2026-09-01:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), 1–2 (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

No correction/retraction affecting the used statements was found.

Local published PDF:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Theorem 1.1 supplies the fixed-target lower bound `1.9728` already imported by G856.

A second local PDF/text extraction was inspected for Section 2:

`outputs/G128/runbo_li_chen_2026.pdf`

SHA-256:

`1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15`.

Section 2 explicitly states fixed-target distribution lemmas with:

- general `b=p_1...p_r`;
- an `r=2` clause `b=p_1p_2`;
- total modulus `q=bc<=D` with a rough/sieve factor `c`;
- a strengthened multi-variable level depending on the leading prime exponents;
- separate lemmas corresponding to nonswitched and Chen-switching use.

This source reread changed the G905 conclusion materially.

### 3.3 Additional current Runbo Li archive

Read as a current related multi-variable distribution reference:

`literature/runbo_li_2602.20917v6.tar`

SHA-256:

`b0fc912e5fa29b6d14a6d17de487e67c703a9cad87888ab39e9464a3d97ae392`.

No new fixed-target coefficient is promoted from this source in G905.

## 4. Initial provisional conclusion and hostile correction

The first G905 draft concluded that after the first G856 correction the positive second-generation Buchstab child had no matching two-exposed fixed-target distribution theorem in the frozen/current theorem library, and therefore wrote a theorem-limited fixed point `C_m=C_1` for `m>=1`.

That claim was deliberately left unfrozen.

A hostile source reread then found the `r=2`, `b=p_1p_2` clauses in Runbo Li's published Section 2. Therefore the statement “no multi-exposed theorem exists” was false.

The old `RESULT.md` was overwritten before freeze. The final result explicitly withdraws the immediate-fixed-point assertion.

This is the main audit event of G905.

## 5. Sign reconstruction

Load-bearing exact identity:

`S(A_ell,Y)-S(A_ell,ell)=sum_{Y<=p<ell} S(A_{ell p},p)`.

With the physical outer minus sign in the bad-semiprime upper bound:

`-S(A_ell,ell)=-S(A_ell,Y)+sum_{Y<=p<ell} S(A_{ell p},p)`.

Thus the newly exposed second-generation children have positive sign.

Consequences:

- a lower bound for `S(A_ell,ell)` gives the first G856 saving;
- one cannot subtract `Delta` a second time;
- positive children require upper certificates;
- if a further exact Buchstab/switching identity creates a fresh negative leaf, that leaf can be improved using a lower certificate;
- this necessitates a coupled upper/lower recursion.

No sign erased inside a discrepancy absolute value or norm is allowed to re-enter later algebra.

## 6. Bellman functional derivation

Represent each exact physical leaf by a state containing its sign, disjoint cell/history, and valid upper/lower certificates `U,L`.

For a positive leaf the terminal upper envelope uses `+U`; for a negative leaf it uses `-L`.

From an exact Buchstab identity

`X(z2)=X(z1)-sum child`,

we get the coupled updates:

- upper certificate: `U(z2) <= U(z1)-sum L(child)`;
- lower certificate: `L(z2) >= L(z1)-sum U(child)`.

Taking the best source-compatible exact action while retaining the old certificate as an option gives a Bellman iteration with `U_m` nonincreasing and `L_m` nondecreasing.

Therefore the global signed coefficient `K_m(a)` is nonincreasing. The natural fixed point is the closure at which no legal exact action improves any certificate.

This replaces the invalid scalar iteration `C -> C-Delta`.

## 7. Two-exposed exponent interface

If exposed prime exponents are `s>t>0` and the total available modulus exponent is `Theta_2(s,t)`, then after including the exposed primes the remaining lower-sieve level exponent is

`Theta_2-s-t`.

At sifting cutoff exponent `t`,

`u_2=(Theta_2-s-t)/t`.

Dimension-one lower sieve is nontrivial only for `u_2>2`, hence

`Theta_2>s+3t`.

General `j`-exposed version:

`Theta_j > sum_i s_i + 2 s_j`.

This is a theorem-interface threshold only. It does not alter the physical sign of a leaf.

## 8. Exact Runbo Li source-interface diagnostic

Using the source formula with Goldbach parameters

`alpha=1`, spectral `theta=7/32`, roughness `u=1/500`,

choose exact exponents

`s=9/50`, `t=3/25`.

The strengthened-branch balance endpoint is

`mu=25/128`,

and `9/50<25/128`.

The exact multi-variable formula gives

`vartheta_1(9/50,3/25,1/500)=19101/32000`.

The one-variable level at `s=9/50` is

`vartheta_1(9/50)=59/100`.

Exact gain:

`19101/32000 - 59/100 = 221/32000 > 0`.

The two-exposed lower-sieve threshold is

`s+3t=27/50`.

Exact margin:

`19101/32000 - 27/50 = 1821/32000 > 0`.

Thus

`u_2=(Theta_2-s-t)/t = 2.47421875... > 2`.

This proves only that modulus exponent is not automatically the obstruction on this test cell. It does not prove that the G856 second-generation physical leaf on that cell matches the source theorem with the required sign, coefficient class, roughness, order constraints, and one-count.

## 9. Exact wall calculations

Checker verifies:

- `rho>21/50` iff `a>50/29` for current G856 first-correction support;
- `rho>103/256` iff `a>256/153` for current ordinary `4/L` baseline;
- current `vartheta` branch equality `57/64-3s/2=3s` gives `s=19/96`;
- with geometry `s>1-2rho`, nonempty current-formal corridor needs `rho>77/192`, hence `a>192/115`;
- ideal total exponent `Theta=1` yields lower-sieve `s<1/3`, hence under the same outer geometry `rho>1/3` and `a>3/2`.

Order:

`3/2 < 192/115 < 256/153 < 50/29 < a_*`.

The `192/115` wall is formal geometry/current-vartheta only, not a certified coefficient extension.

## 10. Exact checker

`outputs/G905/CHECKER.py` uses only rational arithmetic (`fractions.Fraction`) for all exact walls and for the Runbo Li/Lichtman multi-variable diagnostic.

Latest run output:

`G905_EXACT_CHECK=PASS`

with

- `Li_test_mu=25/128`;
- `Li_test_theta1(s)=59/100`;
- `Li_test_Theta2=19101/32000`;
- `Li_test_gain_over_1var=221/32000`;
- `Li_test_threshold=27/50`;
- `Li_test_margin=1821/32000`;
- `Li_test_u2=2.47421875`.

Output saved to `CHECKER.txt`.

## 11. Final mathematical verdict before mechanical validation

The strongest source-honest conclusion is:

- no repeated scalar `Delta` correction is legal;
- the correct iteration is a coupled sign-aware Bellman functional;
- current multi-exposed distribution theory is stronger than the provisional first draft recognized;
- an immediate fixed point after one correction is **not proved**;
- no second numerical coefficient is certified because the exact leaf-to-source switching/distribution attachment over the full cell partition remains open;
- therefore the strongest numerical exponent remains frozen G856's `a_*` bracket;
- under unchanged first-stage geometry, even ideal one-layer distribution cannot pass `a=3/2`.

Goldbach remains OPEN.

## 12. Finalization checklist

After writing the final result/trace:

1. run exact checker again;
2. remove temporary extracted source directories from `outputs/G905` after their facts/hashes are recorded;
3. hostile grep for superseded fixed-point language and sign mistakes;
4. scope audit via `git status --short -- outputs/G905` and ensure no out-of-scope writes;
5. secret scan on `outputs/G905`;
6. write `VALIDATION.txt`;
7. full reread of `RESULT.md`;
8. compute `RESULT.sha256`;
9. mark `RESULT.md` read-only;
10. recompute hash and compare;
11. finish Goal plan and durable session.

No Lean/lake and no push are used.
