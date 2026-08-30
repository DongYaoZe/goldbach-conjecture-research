# G518 TRACE — structured sub-BDH / product-difference attack on primitive M2

Date: 2026-08-31
Durable child: `goldbach-g518-260830`
Logical session: `s_5495f127a5edab0f8090842a`
Run: `r_e2dd1390f6f8e032304c8cb3`
Status before freeze: **new exact structural reductions / no fixed-power M2 deletion. Goldbach OPEN.**

## 0. Protocol and scope

- Read `tasks/G518.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.
- Fresh durable logical session started in Goal mode and bound to `goldbach-g518-260830`.
- Project writes confined to `outputs/G518`.
- Fixed adversarial Goldbach target `N` retained whenever working before the positive G477/G494 moment. Once the positive centered variance is formed, the disappearance of `N` is treated as an exact inherited structural fact, not as target averaging.
- No Lean/lake and no push.
- No shared synthesis edit.

Task target: Route218 primitive centered variance for

\[
c(n)=\sum_{hp_1p_2=n} a_hb_1(p_1)b_2(p_2),
\]

seeking a fixed-power gain below the critical `QX` scale at `Q=X^(3/4..7/9)`, or an equivalent four-variable centered product-difference theorem.

## 1. Project inputs and exact hashes

Read directly:

- `tasks/G518.md` — `9b46c091c76b47c1fa68940c3aa73799a88ebaea6af3251f0ef34207d641e990`;
- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route218 — `2d7124e02209cf6ef2af2fe83d549b0efa7401f293310083c1a2066fcf942096`;
- current Route220 — `ed113e081716b1f7a9725cdc702c779fd4bee79837868144c10f5cd9716e514b`;
- Route194 — `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- G477 — `f8d6c016ab58837aea4b5bf030ab88fc4be89bb459b62d78000a8897a4ace02f`;
- G493 — `190070563f96a7a44c7508088fe54b576e0339bfdae746d64ec697e37aeefa20`;
- G494 — `8896d604417d1a8f543fe83edcbf88451e7cd25a50f98beac765b3f80a207317`;
- G495 — `805a3c78232575a0ab3d1ed1f403930ee6442baac36d8b9296f0fb74613fbab3`;
- G418 — `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`.

No sibling-output blindness condition appears in G518.

## 2. Baseline geometry rebuilt

On a compact primitive balanced M2 strip

\[
4/7<\beta<7/12,
\]

put

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P=N^{\beta/2},\qquad P^2=QH.
\]

The G495 grouping `x=hp_1`, `y=p_2` is injective because `H<P`. Its lengths are

\[
R:=HP=N^{3\beta/2-1/2},\qquad P=N^{\beta/2}.
\]

The full product length is

\[
\boxed{X=RP=HP^2=QH^2=N^{2\beta-1/2}}.
\]

In `Q`-exponents:

\[
H=Q^{2\beta-1},\quad P=Q^\beta,\quad R=Q^{3\beta-1},\quad X=Q^{4\beta-1}.
\]

Hence

\[
Q=X^{1/(4\beta-1)},
\]

which ranges from `X^(7/9)` at beta=4/7 to `X^(3/4)` at beta=7/12. Also

\[
X/Q=H^2.
\]

The G494 target is

\[
\sum_{q\sim Q}^{prime}E_q(c)\ll QX N^{-2\eta}.
\]

The ordinary multiplicative large sieve gives only `QX N^o(1)`.

## 3. Exact same-character factorization of the centered variance

For a prime primitive modulus `q~Q`, all physical factors are units modulo q. For a separated Route125 packet define

\[
H_\chi=\sum_h a_h\chi(h),\qquad
P_{i,\chi}=\sum_{p_i}b_i(p_i)\chi(p_i).
\]

The compressed coefficient has character transform

\[
C_\chi=H_\chi P_{1,\chi}P_{2,\chi}.
\]

Ordinary character orthogonality, with the principal character removed, gives the exact identity

\[
\boxed{
E_q(c)=\frac1{q-1}\sum_{\chi\ne\chi_0}
|H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2.
}
\tag{518.1}
\]

This is just the G494 centered residue variance in a theorem-facing factorized coordinate; no inequality has yet been used.

The finite checker verifies (518.1) for weighted toy data on prime groups with maximum numerical discrepancy below `2e-14`.

## 4. New all-separated Hölder saturation lemma

This is the main G518 structural result.

Suppose one attacks (518.1) by generalized Hölder after separating the three factors. Let `r_1,r_2,r_3>=1` satisfy

\[
1/r_1+1/r_2+1/r_3=1.
\]

Then

\[
\sum_\chi |H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2
\le
\prod_{j=1}^3
\left(\sum_\chi |S_{j,\chi}|^{2r_j}\right)^{1/r_j}.
\]

Grant the **best possible independent-moment scale**

\[
\sum_{\chi\bmod q}|S_{j,\chi}|^{2r_j}
\ll q\,L_j^{r_j}N^{o(1)},
\qquad (L_1,L_2,L_3)=(H,P,P).
\tag{518.2}
\]

This is rigorously a lower floor for any stand-alone positive moment at fixed-power scale, without treating a termwise congruence diagonal as a lower bound. Since each sequence has length `<q` and distinct residue representatives, exact character Parseval gives
\[
(q-1)^{-1}\sum_\chi|S_{j,\chi}|^2=\|s_j\|_2^2=L_jN^{o(1)}.
\]
Power-mean monotonicity then gives
\[
\sum_\chi|S_{j,\chi}|^{2r_j}\ge(q-1)\|s_j\|_2^{2r_j}=qL_j^{r_j}N^{-o(1)}.
\]
The same applies to the grouped `hp_1` sequence because its representation is injective and `R<q`.

Then after division by `q-1`, Hölder gives exactly

\[
\boxed{E_q(c)\ll H P^2N^{o(1)}=X N^{o(1)}.}
\tag{518.3}
\]

Indeed the q-powers cancel because `sum 1/r_j=1`, while every length contributes exactly once.

This includes:

- the three sixth-moment split `(r_1,r_2,r_3)=(3,3,3)`;
- mixed `(2,4,4)` and `(2,3,6)` splits;
- grouping `A_\chi=H_\chi P_{1,\chi}` and using two fourth moments, where the ideal diagonal scales `qR^2` and `qP^2` give `RP=X` after normalization.

The power-mean/Parseval floor in each independent positive moment is unavoidable at fixed-power scale. Therefore **improving only the separate H moment, separate prime moments, or separate grouped `hp` moment down to their ideal sizes can never by itself give a fixed power below X**.

Scope guardrail: this is an architecture no-go for proofs that fully separate the same-character product by Hölder/Cauchy and then use independent positive moments. It is not a lower bound for the true centered variance. A genuinely mixed theorem can still exploit anticorrelation among the three factors on the same character.

This sharpens G477/G495's diagonal warning into an arbitrary-Hölder statement.

## 5. Prime-supported ACZ / product-energy audit

The classical Ayyad–Cochrane–Zheng interval-box benchmark inherited and rechecked from G495 has square-root error

\[
\sqrt{R^2P^2}=RP=X,
\]

exactly the critical per-modulus scale. Hence a generic square-root box error cannot close G518; the task explicitly forbids claiming otherwise.

Prime support alone does not create a fixed power. Friedlander–Kurlberg–Shparlinski, *Products in Residue Classes* (Math. Res. Lett. 15 (2008), arXiv:0708.1562), Theorem 1 gives for prime moduli the mean-square bound

\[
R_\pi(x,M)\ll (M^{-1}x^4+Mx^2)(\log x)^{-2}.
\]

Its proof writes the prime-product discrepancy through nonprincipal character fourth moments and uses the multiplicative large sieve. At the G518 prime length `x=P`, the `MP^2` term is the same diagonal power scale; the prime restriction supplies logarithms, not the required `N^{-eta}`.

Consequently a useful “prime-supported ACZ refinement” for G518 cannot merely improve an interval theorem or an individual prime fourth moment. It must be a **mixed same-character / centered product theorem** that beats the combined diagonal scale.

## 6. Exact summed-prime large-prime-factor projector

A second new G518 reduction comes from the super-long modulus geometry itself.

Because

\[
X=Q^{4\beta-1}<Q^2
\]

throughout M2, every nonzero difference `d=n_1-n_2` with `|d|<<X` has at most one prime divisor `q~Q` once dyadic constants are fixed.

Define

\[
\mathcal C(d)=\sum_{n_1-n_2=d}c(n_1)\overline{c(n_2)},
\]

\[
\omega_Q(d)=\sum_{q\sim Q}^{prime}1_{q\mid d},
\qquad
\lambda_Q=\sum_{q\sim Q}^{prime}\frac1{q-1}.
\]

For `d!=0`, `omega_Q(d)` is `0` or `1`; for `d=0` it equals the number of selected prime moduli. Since

\[
|T|^2=\sum_d\mathcal C(d),
\]

summing the exact centered residue identity over q gives

\[
\boxed{
\sum_{q\sim Q}^{prime}E_q(c)
=
\sum_d \mathcal C(d)\bigl(\omega_Q(d)-\lambda_Q\bigr).
}
\tag{518.4}
\]

The checker verifies (518.4) exactly on weighted finite data.

Thus the two-dimensional `(q,k)` short-shift family may be replaced without loss by one centered **large-prime-factor projector on the difference variable**. This is a genuine coordinate compression, but not a family-size power saving: the selected differences are still exactly those `d=kq` with `|k|<=H^2`.

The new theorem-facing alternative is therefore a Titchmarsh/large-prime-factor correlation estimate for (518.4), with the diagonal retained inside the centered signed formula. No audited current Titchmarsh or prime-divisor theorem supplies a fixed-power saving for the structured coefficient `c`.

## 7. Harper 2025 comparison: natural BDH scale, not a refutation

Adam Harper, *Simple Barban–Davenport–Halberstam type asymptotics for general sequences*, J. London Math. Soc. 112 (2025), Theorem 1, works in the range

\[
\sqrt{2x}<Q\le x
\]

and, under its Progressions / Non-concentration / Hereditarily Sparse conditions, gives an all-moduli variance asymptotic with main term

\[
\frac Q2\sum_{n\le x}|a_n|^2
\]

plus explicit errors.

The G518 range lies deeply inside this super-long-modulus regime. The theorem is strong evidence that diagonal-sized `Q times L2-mass` variance is the natural generic scale here.

But it is **not** a lower bound for G518:

1. Harper averages all moduli in `(Q/2,Q]`, whereas G518 averages only prime moduli;
2. the theorem's sequence hypotheses have not been verified for the exact Route125 coefficient `c`, especially the progression condition up to the relevant `2X/Q~H^2` scale;
3. an all-moduli asymptotic does not force the prime-modulus subfamily to carry a fixed proportion of the main term.

Therefore Harper is recorded only as a natural-scale comparison. It does not refute the sub-BDH target.

## 8. q-van der Corput audit

The primitive G518 modulus is prime `q~Q`. The modern q-van der Corput progress most directly relevant to arithmetic progressions, e.g. Julia Stadlmann, *On primes in arithmetic progressions and bounded gaps between many primes* (Adv. Math.; arXiv:2309.00425v3), explicitly exploits **smooth moduli** and reaches exponent `1/2+1/40-epsilon`; the q-van der Corput modification is the main new ingredient.

That factorization resource is absent on the primitive prime modulus. Replacing the physical prime modulus by a factorization of an inner variable is not a legal substitution for the theorem's modulus factorization. Near-primitive polylog lifts also provide only subpower factors and cannot generate a fixed-power q-vdC split.

Verdict: no black-box q-van der Corput attachment to primitive G518. This is a hypothesis mismatch, not a claim that every possible van der Corput differencing argument fails.

## 9. Delta/Kuznetsov and product-difference audit

The exact four-variable equation is

\[
x_1y_1-x_2y_2=kq,
\qquad |k|\ll H^2,
\]

with `x_i~R=HP`, `y_i~P`, `q~Q` prime.

A delta-symbol treatment can manufacture auxiliary Kloosterman sums after transforming some variables. But a routine invocation must simultaneously handle:

- the physical prime `q` family;
- all short shifts `k`;
- the structured `x=hp` coefficients;
- the second prime support in `y`;
- the exact centered baseline rather than only an absolute solution count.

Generic Cauchy after completing these variables returns the same positive energy scale already exposed by (518.1). No current delta/Kuznetsov theorem was found whose literal hypotheses are the complete centered G518 family.

This direction remains a possible **new theorem**, not a certified black-box closure.

## 10. Modern complete-Kloosterman audit and the rough-prime completion obstruction

Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (27 Jul 2026), Theorem 1.1 gives a new arbitrary-modulus bilinear Kloosterman bound and saves `c^{-1/32}` over trivial size in the square-root critical range. Pascadi's 2025/2026 non-abelian amplification and related Milićević–Qin–Wu work give further strong complete-Kloosterman interfaces.

These are genuinely stronger current tools; G518 does **not** reject them by exponent size. The obstruction is the map from the physical prime-supported incomplete reciprocal sum to their complete Kloosterman form.

For any coefficient `gamma_y` on units modulo a prime q,

\[
\boxed{
\sum_y\gamma_y e_q(a\bar y)
=
\frac1q\sum_{s\bmod q}\widehat\gamma(s)S(a,s;q),
}
\tag{518.5}
\]

where

\[
\widehat\gamma(s)=\sum_y\gamma_y e_q(-sy).
\]

Parseval gives exactly

\[
\boxed{
\sum_{s\bmod q}|\widehat\gamma(s)|^2
=q\sum_y|\gamma_y|^2.
}
\tag{518.6}
\]

For a smooth interval coefficient one may obtain rapid Fourier localization. The actual prime coefficient is a smooth cutoff **times prime support**, so ordinary integration by parts does not localize (518.5) to `q/P` frequencies. Without an additional prime-exponential theorem, the completed coefficient is a full q-length array with the norm (518.6).

The G518 checker verifies (518.5)-(518.6) exactly on finite prime groups.

Thus a routine completion followed by Theorem 1.1 of Blomer–Pascadi has lost the short prime length before the modern Kloosterman saving is applied. No legal fixed-power G518 gain follows from that black-box sequence of steps.

A deeper Vaughan/Heath-Brown plus spectral argument which keeps prime factorization visible could still be new mathematics; G518 does not rule it out.

## 11. Direct signed Gauss alternative

The positive centered variance (518.1) has already erased the fixed target and the outer Möbius/Gauss signs. Route194/G418 supplies the transverse signed coordinate before this loss:

\[
\mathfrak G_{near}
=
\sum_q \frac{\mu(q)}{\varphi(q)}
\sum_\chi \tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\]

with exact conductor decomposition on near-primitive lifts.

The critical known bound is `Q^2 H N^o(1)`. Any theorem

\[
\boxed{
\mathfrak G_{near}\ll Q^2H N^{-\eta}
}
\tag{518.7}
\]

for fixed `eta>0` deletes M2 after the unchanged Route125 `H^{-1}` prefactor.

G518's positive-moment audits strengthen the strategic case for (518.7): every route that first fully separates the positive character moments is provably stuck at the diagonal power scale, while the signed coordinate still retains `mu(q)`, the Gauss phase and fixed adversarial `N`.

This is a strategic preference, not a proof of (518.7).

## 12. Sharp successor theorem interfaces

### Positive centered mixed-character theorem

For some fixed `eta>0` on every compact M2 strip,

\[
\boxed{
\sum_{q\sim Q}^{prime}\frac1{q-1}
\sum_{\chi\ne\chi_0}
|H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2
\ll QHP^2 N^{-2\eta}.
}
\tag{518.8}
\]

Since `HP^2=X`, this is exactly the G494 sub-BDH theorem, now expressed so that the indispensable feature is explicit: **the gain must be mixed on the same character**. Independent moment bounds cannot supply it.

### Equivalent large-prime-factor difference theorem

\[
\boxed{
\sum_d\mathcal C(d)(\omega_Q(d)-\lambda_Q)
\ll QX N^{-2\eta}.
}
\tag{518.9}
\]

Here the diagonal and all selected large-prime-factor differences must remain in the centered signed aggregate.

### Signed alternative

(518.7), requiring only any fixed positive power beyond the critical joint Gauss bound.

No one of (518.7)--(518.9) is proved by G518.

## 13. Checker

`outputs/G518/checker.py` currently verifies:

1. exact centered multiplicative-character identity (518.1);
2. exact Kloosterman completion and full-q Parseval (518.5)-(518.6);
3. all scale identities at beta=4/7, 23/40, 7/12;
4. two-factor fourth-moment and three-factor/generalized-Hölder criticality;
5. `X<Q^2` Q-sized prime-divisor uniqueness;
6. exact summed-prime large-prime-factor projector (518.4).

Current output ends with `ALL G518 CHECKS PASS`.

## 14. Claim classification before freeze

- Same-character variance identity: **proved_lemma**.
- All-separated Hölder moment saturation: **proved architecture no-go**, not an impossibility theorem.
- Summed-prime large-prime-factor projector: **proved_lemma**.
- Generic ACZ square-root error is critical: **proved exponent ledger / inherited theorem benchmark**.
- FKS prime-product fourth-moment route gives only natural power scale: **literature-dependent theorem audit**.
- Harper all-moduli theorem proves prime-modulus G518 lower bound: **NO; explicitly not claimed**.
- q-van der Corput smooth-modulus theorem attaches to primitive prime q: **NO / hypothesis mismatch**.
- Blomer–Pascadi 2026 complete-Kloosterman theorem attaches after routine prime completion: **NO / completion-interface mismatch**.
- A deeper new spectral/Vaughan theorem is impossible: **NOT CLAIMED**.
- Fixed-power sub-BDH / mixed-character gain: **OPEN**.
- Direct signed Gauss fixed-power gain: **OPEN**.
- M2 deleted: **NO**.
- Goldbach conjecture: **OPEN**.

## 15. Freeze/completion audit

- Final RESULT passed UTF-8/key-marker inspection and the exact structural checker before freeze.
- Froze `outputs/G518/RESULT.md` read-only.
- Frozen RESULT SHA-256: `afa23892a58a1f3564aba62e181463fb923769eb2c41f0492b62183188d572cd`; recorded in `outputs/G518/RESULT.sha256`.
- Immediate hash recomputation matched the sidecar exactly.
- `outputs/G518/checker.py` rerun after freeze: PASS.
- Secret scan of the owned output subtree: clean.
- Owned tree contains exactly four files: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`.
- Path/reparse audit: zero violations.
- Scoped git status contains only untracked `outputs/G518/*`; scoped `git diff --check` has no diagnostics.
- Current Route220 hash at the final pre-freeze checkpoint remained `ed113e081716b1f7a9725cdc702c779fd4bee79837868144c10f5cd9716e514b`.
- No Lean/lake, push, reset/rebase/clean, or shared-synthesis edit was performed.
- RESULT is frozen and must not be edited after this point.
