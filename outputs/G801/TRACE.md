# G801 TRACE — Bado one-count and sign chronology audit

Date: 2026-09-01  
Durable session: `s_fc07a5b6fd95647abc06bea5`  
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`  
Write scope: `outputs/G801` only.

## 0. Assignment and protocol

Read:

- `tasks/G801.md`, SHA-256 `cc410ac5ae2b5d7debc02de228702a7fba950617b3abceb7c51213bef37b3a68`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Hard audit target extracted from the task packet:

- fixed adversarial even `N`;
- physical one-count chronology first, analytic upper/lower bounds second;
- retain the outer minus sign on every lower-sieved Buchstab correction;
- record the exact point where absolute values/norms destroy analytic signs;
- forbid any later reuse/recreation of signs after that positivity step;
- trace any switching operation;
- ambiguity is blocking;
- external positive theorem interfaces must be checked in primary/current sources;
- no Lean/lake; no push; only `outputs/G801` may be modified by this child.

Started a durable Local Shell Goal session and a five-step plan: source reading, research, write, audit, completion.

## 1. Pre-write workspace state

`git status --short` before creating `outputs/G801` showed unrelated pre-existing untracked paths:

- `outputs/G687/`
- `outputs/G696/`
- `outputs/G795/`
- `outputs/G797/`
- `tasks/G795.md`

`outputs/G801` did not exist. These paths were not modified.

Sibling classification before mathematical use:

- `G796`: no output directory at inspection time.
- `G797`: only an unfinished/provisional `bundle/` containing metadata query files; no `RESULT.md`/hash.
- `G798`: no output directory.
- `G799`: no output directory.
- `G800`: no output directory.

Thus no unfinished sibling conclusion was imported. Earlier frozen project material (notably G771/Route385) was used only as a locator for the Bado source and audit question, not as mathematical evidence for G801.

## 2. Primary-source acquisition and status checks

### 2.1 Bado primary source

Audited the author-uploaded full text:

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, dated 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

Primary URL:
`https://www.researchgate.net/publication/412685441_Restricted_almost-prime_representations_in_the_binary_Goldbach_problem`

ResearchGate exposed the full text as HTML text. The page states that the content was uploaded by the author on 19 Aug 2026 and labels it a preprint/early-stage item that may not have been peer reviewed.

Targeted status search on 2026-09-01 found no arXiv version, journal version, correction, or withdrawal. Therefore every use of Bado is treated as direct auditing of a candidate preprint, not as importing a verified theorem.

### 2.2 Runbo Li primary source

Audited the official journal PDF and publication metadata for:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78), no. 1–2 (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Official PDF:
`https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf`

The PDF was visually inspected at the theorem/definition pages. It supplies the fixed-target lower-bound interface used by Bado:

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`

for sufficiently large even `N`, where the theorem is about the physical prime-plus-`P_2` count. Current-status checking found the published article and no correction/withdrawal.

G801 does **not** unpack Li's proof. The paper's internal Chen switching/weighted-sieve machinery is behind a theorem boundary; no internal sign from it is permitted to interact with Bado's later Buchstab signs.

### 2.3 Lichtman primary source

Audited Jared Lichtman's primary arXiv source:

Jared Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1, submitted 30 Aug 2023.

Primary URL:
`https://arxiv.org/abs/2309.08522`

Checked the theorem interfaces actually relevant to sign chronology:

- Proposition 5.2 accepts bounded complex coefficient sequences and estimates a signed/complex well-factorable discrepancy.
- Proposition 3.2 permits divisor-bounded complex coefficients and places an absolute value on the discrepancy to be bounded.
- Definition 2.1 supplies the Siegel–Walfisz class used by Bado.

This is enough for the G801 sign question: Bado may carry signed `lambda^-`, Mobius, and Heath–Brown coefficients algebraically into the discrepancy theorem and only then take an absolute error norm. The source does not force a positive replacement of the physical lower-sieve weight.

Source anomaly recorded: Lichtman arXiv-v1 Lemma 3.3 displays a Heath–Brown coefficient `(-1)^j binom(k,j)`. The `k=1` check against the classical Mobius-log identity shows the standard sign is `(-1)^(j-1) binom(k,j)`. Bado writes the standard `(-1)^(j-1) binom(3,j)`. Lichtman's later use is termwise under norm bounds; no Bado main-term saving depends on the apparent displayed overall sign. No formal corrigendum was located, so this remains an observed apparent display typo rather than an officially corrected statement.

## 3. Bado physical-count trace

### 3.1 Baseline `D_{1,2}`

Bado introduction defines

`D_{1,2}(N):=#{p in P:p<N, Omega(N-p)<=2}`.

Immediate adversarial check: `Omega(1)=0`. Therefore if `N-1` is prime, the term `p=N-1` is literally counted although its complement is neither prime nor a product of two primes.

Bado Lemma 3.1 states that every representation counted by `D_{1,2}` has a complement that is prime or `rq`, then writes the prime case as `1*q`. This misses complement `1`.

Classification: **literal one-count gap, repairable O(1)**.

Repair tested:

`D^*_{1,2}(N):=#{p:p<N, 1<N-p, Omega(N-p)<=2}`.

Then `D^*>=D-1`, and `B_a+1<D` suffices for the intended pigeonhole implication. The fixed positive coefficient gap in Section 7 dominates `1` for sufficiently large `N`.

### 3.2 Semiprime orientation

For a genuine semiprime complement, factorization into primes is unique up to order. Bado imposes `r<=q`; hence there is exactly one physical ordered pair `(r,q)`, including `r=q`. No factor two occurs.

Definition of an `a`-bad representation: `r>q^(a-1)`. `B_a` counts only these semiprime cases. Prime complements correspond to `r=1` in Proposition `(1+a)` and do not enter `B_a`.

### 3.3 Small product and rho decomposition

Lemma 3.2 removes `rq<N/(log N)^K` at `o(N/log^2N)`. It is an excluded exceptional set, not a duplicated component.

Lemma 3.4 gives a lower location for `rho=log r/log N`. Each physical bad representation has one unique `rho` because `r` is already the uniquely oriented smaller prime.

Lemma 3.5 counts physical prime pairs in a short `rho` block. Proposition 5.4 partitions the rho interval into finitely many sufficiently short blocks, applies the local upper bound, and passes to a Riemann integral. Half-open block conventions make one-count literal. The diagonal band near `rho=1/2` is split off and bounded separately by Lemma 4.2, so it is not also included in the interior transfer sum.

Conclusion: no `r,q` permutation double count and no rho-block double count found.

## 4. Terminal-sieve identity check

Bado Section 5 defines

`S_rho(z)=sum_{r,q} 1_{(N-rq,P_N(z))=1}`,
`P_N(z)=prod_{p<z,p not|N}p`.

The paper explicitly absorbs `N-rq=1` as negligible and then says `S_rho(N^{1/2})` consequently counts prime complements up to negligible error.

Adversarial check found another survivor class because `P_N` omits primes dividing `N`.

Let `m=N-rq>1` be composite and survive at `z=N^{1/2}`. Let `t=P^-(m)`. Then `t<=sqrt(m)<sqrt(N)`. If `t not|N`, then `t` appears in `P_N(N^{1/2})`, contradiction. Hence `t|N`. Since `t|N` and `t|N-rq`, `t|rq`; with `r,q` prime, `t=r` or `t=q`.

Therefore

`composite survivor => r|N or q|N`.

Negligibility check:

- In the transferred range `r>=N^{21/50+o(1)}`, the number of prime divisors `r|N` is `N^{o(1)}` and for each such `r` there are at most `N/r` possible `q`; total `N^{29/50+o(1)}`.
- For `q|N`, there are `N^{o(1)}` choices of `q` and at most `N^{1/2}` possible `r`; total `N^{1/2+o(1)}`.

Both are `o(N/log^2N)`.

After excising `r|N` or `q|N`, the least-prime-factor argument proves the terminal survivors with `m>1` are prime. The existing `m=1` exception is then the only remaining nonprime terminal complement.

Classification: **literal Section-5 identification gap, locally repairable with negligible cost, but blocking under G801's exactness rule**.

## 5. Exact Buchstab sign chronology

Bado equation (32):

`S_rho(N^(1/2)) = S_rho(N^sigma) - sum_{N^sigma<=ell<N^(1/2), ell not|N} S_{rho,ell}(ell)`.

Physical meaning:

- `S_rho(N^sigma)` is a positive initial sifted count.
- Each `S_{rho,ell}(ell)` is a positive physical layer.
- The outer sign of every layer is negative.
- Buchstab's first-eligible-prime condition assigns each removed complement to one `ell`, so the identity is one-count.

To upper-bound the terminal count:

- apply an **upper** linear sieve to the positive initial term;
- apply a **lower** linear sieve to every positive layer because it is preceded by `-`.

Abstract lemma checked:

If `S=U-sum_j L_j`, `U<=UB`, and `L_j>=LB_j`, then
`S<=UB-sum_j LB_j`.

Thus the lower-sieve main terms must remain negative in the final upper bound.

Bado Lemma 5.1 follows this: equation (34), the positive lower-sieve layer contribution, is explicitly subtracted from equation (33), the initial upper-sieve contribution.

For the baseline range where the lower-sieve function is zero, Bado omits positive Buchstab layers. Since those layers have outer sign `-`, replacing their lower bound by zero is a legal weakening of the upper bound.

## 6. Fixed-cutoff chronology

Bado Lemma 4.3 proves for `Y<ell`:

`S(A_ell,Y)-S(A_ell,ell)=sum_{Y<=p<ell} S(A_{ell p},p)`.

All terms on the right are nonnegative. Define `E_freeze>=0` as this difference. Then exactly

`S(A_ell,Y)=S(A_ell,ell)+E_freeze`,

and because the layer is globally subtracted,

`-S(A_ell,ell)=-S(A_ell,Y)+E_freeze`.

This direction matters. Replacing `-S(A_ell,ell)` simply by `-S(A_ell,Y)` would make an upper bound artificially smaller. Bado bounds the total cutoff change in absolute magnitude by an arbitrarily strong logarithmic saving. Therefore a correct certified rewrite is

`-S(A_ell,ell) <= -S(A_ell,Y)+|E_freeze|`,

with total `|E_freeze|=o(main)`.

Classification: the analytic magnitude argument is sufficient to repair the passage, but the physical sign of the freeze error is not explicit in the later coefficient prose. G801 requires it to be carried explicitly; otherwise the chronology is ambiguous and blocking.

## 7. Lower-sieve weight and signed discrepancy trace

Bado Proposition 4.5 fixes the cutoff so that the modified lower-sieve weight `lambda^-_d` no longer depends on the individual outer Buchstab prime. `lambda^-` is signed; that sign is not replaced by positivity in the main term.

The well-factorable decomposition expresses `lambda^-` algebraically as convolutions of bounded coefficient sequences. Lichtman's Proposition 5.2 accepts bounded complex coefficients, so signed factors are legal inputs.

After applying Heath–Brown's identity separately to `Lambda(r)` and `Lambda(q)`, Bado obtains products of Mobius factors and one logarithmic factor. The coefficient in Bado is

`c_j=(-1)^(j-1) binom(3,j)`,

the standard Heath–Brown sign.

Two analytic branches are then used:

1. Type-II boxes: divisor-bounded coefficients are normalized by a logarithmic envelope to fit a 1-bounded sequence class and Lichtman Proposition 5.2 bounds the resulting discrepancy.
2. Two-large-variable boxes: Lichtman Proposition 3.2 bounds the discrepancy with an absolute value and divisor-bounded coefficients.

The point at which individual Mobius/HB/factor signs cease to be available is therefore the **absolute discrepancy/norm estimate**. From that point onward only an error statement `|Err|<=...` is used. Inspection of Bado Sections 5–7 found no subsequent appeal to those discarded signs to obtain a negative main term.

The negative main correction in Proposition 5.3 instead comes from the still-physical outer Buchstab minus sign.

Classification: **no post-norm sign resurrection found**.

## 8. Improved-level correction sign

Proposition 5.3 starts from the baseline lower-sieve level and then restores the larger anatomy-dependent level `N^{theta(s)-o(1)}` on the favorable Buchstab range.

The lower-sieve parameter changes from

`u0=L/s-1`

to

`u1=theta(s)/s-1`.

Because `theta(s)>L` in this range, `u1>u0`, and the lower-sieve main contribution increases by a nonnegative quantity proportional to

`h(u1)-h(u0)`.

The underlying Buchstab terms still carry their original outer minus sign. Therefore the improved positive lower bound **lowers** the final upper coefficient. Bado states this explicitly and obtains

`4/L - Delta(L)`.

No sign inversion was found. The “positive correction” terminology means a positive saving `Delta(L)` subtracted from the upper-bound coefficient.

## 9. Switching audit

Searched the Bado argument for an independent switching stage. None occurs.

Bado imports the scalar lower bound from Runbo Li and independently upper-bounds the bad semiprime subset by Buchstab + linear sieve + distribution transfer. Chen switching appears inside Li's proof architecture, not inside Bado's new upper-bound chronology.

Audit rule imposed: once Li's theorem is imported as a scalar lower inequality, all internal switching signs are dead at the Bado boundary. No term from Li's internal decomposition may be combined with Bado's Buchstab/lower-sieve terms. Bado does not attempt such a combination.

Result: **number of switching steps inside the Bado route = 0**.

## 10. Root-number / kappa audit

No spectral root-number or `kappa` sign appears as a manipulated quantity in Bado's bad-count proof. Such signs, if present in the analytic proof of Lichtman's distribution results, remain internal to that primary theorem.

At the theorem interface Bado receives an absolute discrepancy estimate for bounded complex coefficient sequences. Hence no root-number/kappa sign crosses into Bado's physical count and no such sign is later reused.

## 11. Final one-count reconstruction

After the two physical-count repairs:

1. delete `N-p=1` from the baseline count or pay `+1`;
2. excise pairs with `r|N` or `q|N` before identifying `S_rho(N^{1/2})` with prime complements;

an individual retained bad representation has the chronology

`one p`
`-> one semiprime N-p=rq`
`-> one orientation r<=q`
`-> one rho block`
`-> one exact terminal-sieve membership`
`-> one one-step Buchstab identity`
`-> one local upper coefficient`
`-> one global rho integral contribution`.

There is no second bad-count upper bound added on top of the first and no hidden permutation multiplicity.

## 12. Result classification

Verdict chosen: **REPAIR / BLOCKING AS WRITTEN**.

Reasons blocking rather than PASS:

- literal `Omega(1)=0` exception in Lemma 3.1 interface;
- literal composite survivor possibility from primes dividing `N` in the Section-5 terminal sieve;
- fixed-cutoff replacement must explicitly retain a positive error after the global Buchstab minus sign.

Reasons REPAIR rather than FAIL:

- each defect has an explicit local repair of negligible size;
- none changes the main coefficient `Delta(L)`, `4/L-Delta(L)`, or the global integral structure;
- the main physical negative-sign chronology is correct;
- no post-absolute-value sign resurrection was found;
- no double count of the bad semiprime subset was found after the explicit exceptional-set cleanup.

Scope limitation: this task does not independently certify the distribution-range polytope, all Lichtman substitutions, singular-series normalization, or final numerical inequalities. Therefore Bado remains `candidate_breakthrough`, not verified. Goldbach remains OPEN.

## 13. Final filesystem audit

Child-owned files written:

- `outputs/G801/RESULT.md`
- `outputs/G801/TRACE.md`
- `outputs/G801/RESULT.sha256`

Final `RESULT.md` SHA-256:

`38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`

`RESULT.sha256` was re-read and matched a fresh `Get-FileHash` computation. `RESULT.md` was then frozen with the Windows read-only attribute.

`secret_scan` on `outputs/G801/**/*` returned zero findings.

A forbidden-command text check found no `lake build`, `lake env lean`, or `git push` traces in the child markdown files. No Lean/lake command and no push was run.

Post-write `git status --short` showed `outputs/G801/` together with multiple unrelated concurrently appearing child directories. The pre-write baseline already contained unrelated untracked outputs/tasks, and additional sibling outputs appeared while G801 was running. This child invoked write/edit/hash/freeze operations only under `outputs/G801`; it did not modify those sibling paths.

The research output is therefore frozen and scope-valid. Durable session completion is performed after this trace update.