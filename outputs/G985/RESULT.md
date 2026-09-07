# G985 RESULT - hostile full-restoration audit of the G926 bounded-omega M2 logarithm

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g985-260901`
Logical session: `s_c0635d4fbf116f2ad31f6237`

## Verdict

\[
\boxed{\textbf{G926'S FIXED-}\omega\textbf{ CONDUCTOR LOG IS REAL, BUT IT DOES NOT DELETE THE UNRESTRICTED BOUNDED-}\omega\textbf{ TOP SHELL.}}
\]

More precisely, on the balanced M2 top shell

\[
Q=N^{1/2},\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,
\qquad \frac47<\beta<\frac7{12},
\]

G926's one-count bound for squarefree conductors with fixed factor count survives the exact inducing-lift sum and the physical Route125 normalization. For fixed `k>=1`, before the remaining fixed tensor/endpoint/descendant bookkeeping budget is charged, the clean physical bound is

\[
\boxed{
\mathcal B_{\omega(r)=k}^{\rm clean}
\ll_k
\frac{N}{\log N}(\log\log N)^{k-1}.
}
\tag{0.1}
\]

For `omega(r)<=K`,

\[
\boxed{
\mathcal B_{\omega(r)\le K}^{\rm clean}
\ll_K
\frac{N}{\log N}(\log\log N)^{K-1}.
}
\tag{0.2}
\]

The exact restoration chronology is:

- G868 supplies the one prime-density factor `1/log P` inside the Parseval packet;
- Route125 contributes the physical macroscopic factor `asymp log N`, which consumes that prime-density logarithm;
- G926's conductor sparsity contributes the additional `1/log Q`, which is the single residual negative logarithm in (0.1);
- the exact `H^{-1}` Route125 normalization cancels the material-frequency power and costs no logarithm;
- the small inducing-lift family is absolutely summable after its exact `1/phi(s)` coefficient, while the large-lift tail is arbitrary-log negligible by the frozen lift compression;
- the G868 coherent divisor-shell restoration costs no logarithm;
- tensor/Fourier/Mellin/Abel/dyadic restoration and, in a post-Poisson organization, the exact G571/G718/G789 descendant families cost only a **fixed positive polylogarithmic budget**, but that budget has no frozen numerical exponent.

Let `C_rest>=0` denote the total fixed restoration exponent after the explicit Route125 macroscopic `+1` logarithm and the summable lift/divisor families have been separated. Then the strongest unconditional form supplied by the G926 mechanism and the frozen restoration interface is

\[
\boxed{
\mathcal B_{\omega(r)\le K}^{\rm full}
\ll_K
N\,L^{C_{\rm rest}-1}(\log L)^{K-1},
\qquad L=\log N,
}
\tag{0.3}
\]

up to arbitrary-log negligible tails and already power-small branches.

Thus the G926 logarithm remains a genuine negative logarithm relative to the critical `N` scale **if and only if the charged fixed restoration exponent satisfies `C_rest<1`** (modulo fixed powers of `loglog`). The project has not frozen such a numerical inequality, so even that promotion cannot currently be made for the whole restored bounded-`omega` packet.

There is a stronger hostile point. The actual deletion benchmark in the maintained M2/Goldbach ledger is **strictly below the boundary `N/L`**, i.e. one needs an `o(N/L)`-type contribution (or a stronger declared margin). G679 independently identifies `N/L` as the literal boundary and explicitly warns that it is not a deletion theorem. Therefore, even in the fictitious best bookkeeping case

\[
C_{\rm rest}=0,
\]

G926's density mechanism alone gives only `O(N/L)` for `k=1` and `O(N(\log\log N)^{k-1}/L)` for fixed `k>=2`. It does **not** certify `o(N/L)` for any unrestricted fixed-`omega` sector. This is stronger than merely saying that the unknown `L^C` restoration might consume the log.

So the correct promotion is:

\[
\boxed{
\begin{array}{c}
\text{G926 fixed-}\omega\text{ one-count logarithm: PASS},\\
\text{survival through exact lift + Route125 normalization: PASS},\\
\text{full restored negative log: CONDITIONAL on }C_{\rm rest}<1,\\
\text{unrestricted bounded-}\omega\text{ deletion to }o(N/L):\ \textbf{NOT PROVED},\\
\text{M2: OPEN},\qquad \text{Goldbach: OPEN}.
\end{array}
}
\tag{0.4}
\]

However, the answer to the task's last question is not simply "no bounded-omega subfamily can be deleted." A **strictly narrower scale-local bounded-factor-count subfamily is genuinely deleted** by the frozen G700 theorem. In its strict-blind `w=1` version, the primitive conductor has exactly `K` prescribed macroscopic prime factors, hence `omega(r)=K`, and the complete restored bound is

\[
\boxed{
\mathcal B_K^{\rm prescribed}
\ll_K
N L^{-K+C_*}(\log\log N)^{O_K(1)},
}
\tag{0.5}
\]

where `C_*` is the fixed tensor/descendant restoration exponent after the explicit Route125 `+1` has been separated. Consequently

\[
\boxed{K-C_*>1}
\tag{0.6}
\]

is sufficient for this prescribed-factor component to be `o(N/L)`. Since `C_*` is fixed, sufficiently large fixed `K` gives genuine deletion. No numerical smallest `K` is certified because `C_*` has not been numerically frozen.

This does **not** upgrade G926's unrestricted fixed-`omega` sector: the extra logarithms in G700 come from prescribed positive-power factor-scale windows and a prime-modulus true-order large-sieve input. Once those conductor-factor scales are released and integrated, the extra density logarithms are restored. The whole fixed-`omega` sector retains only G926's one conductor logarithm.

\[
\boxed{\textbf{The sharp distinction is bounded factor count versus bounded factor count plus scale entropy control.}}
\]

---

## 1. Exact starting packet and evidence gate

G985 is a hostile audit of the frozen G926 claim, not a new optimistic route. The mandated inputs G926 and G868 were read in full, including TRACE files. The following results used positively were independently freeze/hash checked before use:

- G926: bounded-`omega` one-count conductor sparsity;
- G868: hostile audit of the Parseval prime-density log and complete restoration ledger;
- G491: exact inducing-lift compression and legal Route125 tensor class;
- G571: repaired numerator/coprimality descendants and their harmonic restoration;
- G718: exact mask-aware lift/Ramanujan state;
- G789: complete post-Poisson descendant restoration and no-hidden-polynomial-loss ledger;
- G826: exact pre-/post-`h`-Poisson bridge, used to prevent double counting;
- G872: positive level-direct-sum sign blindness;
- G679: the maintained `N/L` boundary benchmark;
- G700: prescribed-factor component deletion.

All were read-only with matching `RESULT.sha256` sidecars at the G985 dependency gate.

No unfinished sibling is used positively. No target average is introduced: `N` is one fixed adversarial sufficiently large even integer throughout.

---

## 2. Re-derivation of the clean fixed-omega ledger

Fix one exact factor-count sector

\[
\omega(r)=k
\]

and one legal inducing lift `s`, with

\[
X:=Q/s,
\qquad r\asymp X.
\]

G926 proves elementarily

\[
\#\{r\asymp X:r\text{ squarefree},\ \omega(r)=k\}
\ll_k
\frac{X}{\log X}(\log\log X)^{k-1}.
\tag{2.1}
\]

This is one-count support density. It is not a tuple expansion and it is not a use of the sign `mu(r)`.

Frozen G868 gives on the same legal clean level packet

\[
|T_r|
\ll
\frac{P\sqrt{Hr}}{\log P}
\tag{2.2}
\]

up to fixed normalized cell constants. Therefore

\[
\sum_{r\asymp X\atop\omega(r)=k}|T_r|
\ll_k
\frac{X}{\log X}(\log\log X)^{k-1}
\frac{P\sqrt{HX}}{\log P}.
\tag{2.3}
\]

Now restore only the physical factors which are explicit at this stage: the exact lift coefficient `1/phi(s)`, Route125 `H^{-1}`, and the one macroscopic physical factor `L=log N`. Since

\[
P^2=QH,
\qquad X=Q/s,
\]

one obtains

\[
\begin{aligned}
&H^{-1}\frac{1}{\phi(s)}
\frac{X}{\log X}
\frac{P\sqrt{HX}}{\log P}
L\\
&\qquad=
\frac{Q^2}{s^{3/2}\phi(s)}
\frac{L}{\log X\log P}.
\end{aligned}
\tag{2.4}
\]

For every fixed lift cutoff `s<=L^B`,

\[
\log X=\log(Q/s)=\log Q+O(\log L)\sim\log Q.
\tag{2.5}
\]

Also

\[
\log Q=\frac{L}{2},
\qquad
\log P=\frac{\beta L}{2},
\tag{2.6}
\]

so the exact logarithmic conversion is

\[
\boxed{
\frac{L}{\log Q\log P}
=\frac{4}{\beta L}.
}
\tag{2.7}
\]

Thus for each fixed `k`,

\[
\mathcal B_{k,s}^{\rm clean}
\ll_k
\frac{N}{L}
\frac{(\log\log N)^{k-1}}{s^{3/2}\phi(s)}.
\tag{2.8}
\]

This independently reproduces G926's formula and, importantly, identifies exactly which logarithm survives: it is the **conductor-density `1/log Q`**, after the G868 prime-density `1/log P` has been consumed by the Route125 macroscopic `L`.

**Classification:** frozen analytic input + new hostile reassembly/algebra.

---

## 3. Inducing lifts do not consume the G926 logarithm

The small-lift sum is

\[
\sum_s\frac{1}{s^{3/2}\phi(s)}<\infty.
\tag{3.1}
\]

Hence summing (2.8) over all legal fixed-small/polylogarithmic lifts changes only the absolute constant (and harmless iterated-log bookkeeping already present in the frozen interface). There is no lost `log Q` here.

Frozen G491 additionally proves that for every requested logarithmic accuracy the complementary lift tail can be cut at `s>L^B` with arbitrary-log decay, after choosing the fixed `B` relative to the legal localizer seminorm budget. It also confirms that the physical prime box is not duplicated by the lift family and that the complete material-frequency polynomial remains inside the energy.

Therefore:

\[
\boxed{\text{the exact inducing-lift family preserves G926's single conductor logarithm.}}
\tag{3.2}
\]

The retained mask `(h,s)=1` is essential if one later performs `h`-Poisson; G718 shows it creates Ramanujan states. G985 never drops this mask.

**Classification:** frozen G491/G718 input + exact positive summation.

---

## 4. Route125: exactly one prime log is spent, the conductor log remains

G868's main logarithmic diagnosis is exact: the two physical prime supports contribute, after the Parseval/Cauchy square-root architecture, precisely one factor

\[
\frac{1}{\log P}.
\tag{4.1}
\]

The physical Route125 macroscopic coefficient contributes

\[
\frac{\log b\,\log f}{\log(mf)}\asymp L
\tag{4.2}
\]

on the maintained M2 support. Since `log P` is a fixed positive multiple of `L`, (4.2) consumes (4.1) up to a constant.

G926 then supplies the independent conductor count `1/log Q`. Equation (2.7) shows there is exactly one negative `L` after these explicit physical factors are restored.

The separate Route125 Poisson prefactor is the power normalization

\[
H^{-1};
\]

it is already used in (2.4) and creates no logarithmic debit.

Therefore the phrase "the G926 `1/log Q` survives Route125" is literally correct **at the clean physical level**.

It must not be strengthened to "Route125 plus all cells leaves an unconditional negative log": the remaining legal cell decomposition has a fixed positive logarithmic seminorm/tensor budget.

**Classification:** frozen G868/G418/G491 normalization + exact ledger.

---

## 5. Coherent divisor shells cost no logarithm

G868 records the exact large-divisor restoration identity behind the Parseval packet. The relevant divisor-shell mass is bounded uniformly, with no positive logarithm, after exploiting the exact squarefree Euler product. Small divisor shells are power-small and hence arbitrary-log harmless.

Therefore the coherent divisor expansion does not consume G926's conductor-density logarithm. This is an important separation: the only unresolved log debit is not hidden in the exact G867/G868 divisor shell.

**Classification:** frozen G868 input.

---

## 6. Tensor, endpoint and descendant restoration: the real fixed budget

The transformed Route125 localizer is not one literal pure tensor. Frozen G418/G491 certify a fixed normalized class that is representable by a `L^{C}`-controlled finite/tail-truncated Fourier-Mellin tensor superposition. Endpoint removal/Abel summation, dyadic partitions and the associated legal seminorms contribute a fixed positive polylogarithmic budget. The project has not frozen a numerical exponent smaller than one.

The exact descendants require a chronology guardrail.

### 6.1 Pre-Poisson organization

If one stays in the G868/G926 pre-`h`-Poisson coordinates, then the original physical lift/conductor/tensor cells are summed once. One must **not** multiply the post-Poisson G571/G718/G789 families on top as a new cardinality: that would double-count the same packet.

### 6.2 Post-Poisson organization

If one transports the packet through the exact G826 bridge and works in corrected post-Poisson coordinates, then the descendants are restored once in that representation. Frozen G571 and G789 show:

- target/numerator/coprimality factors such as `A,t,c` are at worst harmonic/fixed-log families;
- the exact Poisson amplitudes carry reciprocal factors which prevent polynomial restoration losses;
- the `v,g,w` projector/lift factors are absolutely summable in the relevant positive majorants;
- the mask-aware Ramanujan sign is a new physical state and is never reused after positivity.

Thus the whole exact descendant restoration is a **fixed logarithmic budget**, not a power of `N`. But no frozen theorem says that this budget is `<1` log.

Define `C_rest` to include exactly these remaining fixed tensor/endpoint/dyadic/descendant costs, counted once, and to exclude:

1. the explicit Route125 macroscopic `+1`, already paid in (2.7);
2. the convergent lift sum;
3. the no-log coherent divisor-shell sum;
4. arbitrary-log negligible or fixed-power-small tails.

Then (0.3) follows.

**Classification:** hostile restoration synthesis of frozen G491/G571/G718/G789/G826/G868.

---

## 7. Exact survival criterion for the G926 logarithm

For fixed `K`, fixed powers of `loglog` are `L^{o(1)}`. Equation (0.3) is therefore

\[
\mathcal B_{\omega(r)\le K}^{\rm full}
\ll_K
N L^{-(1-C_{\rm rest})+o(1)}.
\tag{7.1}
\]

Consequently:

- if `C_rest<1`, the G926 conductor log survives as a genuine negative power of `L` relative to the critical `N` scale;
- if `C_rest=1`, the current estimate is at best `N L^{o(1)}`;
- if `C_rest>1`, the fixed positive restoration budget dominates the one G926 log.

The maintained project has only certified that `C_rest` is finite and fixed. It has not certified `C_rest<1`. Therefore G926's statement "one real arithmetic log exists" is correct, but its whole low-factor-count sector is not currently promoted to a fully restored negative-log theorem.

This is the exact answer to the first half of G985's objective.

---

## 8. The stronger final-scale obstruction: one log is only the boundary

The maintained M2 bookkeeping does not regard `O(N/L)` as harmless deletion. Frozen G679 reaches exactly

\[
\mathcal B_{\rm prime}\ll N/L
\]

on the prime-conductor slice and explicitly classifies this as "the required boundary, not `o(N/L)`" and therefore not a whole-packet deletion theorem.

Apply that benchmark to G926.

Even if every remaining restoration cost were granted for free, so `C_rest=0`, (0.1) gives

\[
\omega(r)=1:
\qquad
\mathcal B\ll N/L,
\tag{8.1}
\]

which is only the boundary.

For fixed `k>=2`, the G926 count gives

\[
\mathcal B\ll
\frac{N}{L}(\log L)^{k-1},
\tag{8.2}
\]

which is an even weaker upper bound relative to the deletion benchmark. This does **not** prove that the true contribution is large; it proves that the G926 density mechanism, even with zero additional debit, does not certify the required `o(N/L)` estimate.

With the actual symbolic full budget, division of (0.3) by `N/L` gives

\[
\boxed{
\frac{\mathcal B_{\omega(r)\le K}^{\rm full}}{N/L}
\ll_K
L^{C_{\rm rest}}(\log L)^{K-1}.
}
\tag{8.3}
\]

Nothing in the frozen interface makes the right side tend to zero. In the ideal `C_rest=0,K=1` case it is merely constant-order.

Therefore:

\[
\boxed{\textbf{NO unrestricted bounded-}\omega\textbf{ top sector is deleted to the maintained final scale by G926's one-log argument.}}
\tag{8.4}
\]

This is a theorem-status statement about the present proof architecture, not a lower bound or an impossibility theorem for the true arithmetic contribution.

---

## 9. A genuine bounded-omega deletion exists after adding factor-scale structure

G985 separately audited the frozen G700 theorem because the task asks whether **any** bounded-factor-count subfamily is genuinely deleted.

G700's strict-blind model fixes one designated conductor prime and `K-1` further conductor primes in preassigned fixed-positive-power windows, with deterministic one-count ordering and no free residual cofactor (`w=1`). Thus literally

\[
\omega(r)=K.
\tag{9.1}
\]

It proves at the joint-moment level

\[
\mathfrak G_K
\ll
Q^2H L^{-(K+1)}(\log\log N)^{O_K(1)}
\tag{9.2}
\]

up to the declared fixed tensor/descendant budget. After Route125 `H^{-1}` and its one physical positive logarithm, G700's complete restoration ledger is

\[
\boxed{
\mathcal B_K^{\rm prescribed}
\ll_K
N L^{-K+C_*}(\log\log N)^{O_K(1)}.
}
\tag{9.3}
\]

Hence

\[
K-C_*>1
\tag{9.4}
\]

implies

\[
\mathcal B_K^{\rm prescribed}=o(N/L).
\tag{9.5}
\]

Because `C_*` is fixed, this gives genuine deletion for sufficiently large fixed `K`. A numerical least `K` is not available until the project numerically freezes `C_*`.

### Why this does not contradict Section 8

G700 is not using the unrestricted fixed-`omega` count (2.1) and pretending it gives `L^{-K}`. Each prescribed macroscopic prime-factor window is a genuine additional support restriction. The strict component also uses a source-legal prime-modulus true-order large sieve. Freeing the factor scales and integrating over them restores the extra logarithms, which is exactly why G700 itself refuses to cover unrestricted squarefree composite conductors.

Thus:

\[
\boxed{
\begin{array}{ll}
\text{unrestricted }\omega(r)=K:&\text{one conductor-density log only;}\\
\text{one-count prescribed K-factor scales}:&\text{K-scale density structure and genuine deletion for large K.}
\end{array}}
\tag{9.6}
\]

The second line is a true bounded-`omega` subfamily theorem, but it is strictly smaller than the first line.

---

## 10. Primary-source recheck for the G700 positive component

Because G700's positive component theorem is literature-dependent, G985 rechecked the external input rather than relying only on the project summary.

Primary source:

Henryk Iwaniec, *The large sieve with prime moduli*, Revista Matematica Iberoamericana 38 (2022), no. 7, 2337-2354, DOI `10.4171/RMI/1381`.

The current EMS Press publisher record was checked on 2026-09-01. It still lists the ordinary published article, submitted 16 Jan 2022 and published 23 Dec 2022. No correction/withdrawal notice was located on the current article record.

The primary Theorem 2 states the true-order prime-modulus large-sieve estimate with the `Q^2/log D` denominator under its stated short-length and rough-support conditions. The project-cached primary PDF has SHA-256

`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

G700 already audits the M2 specialization, including the designated-prime length range and coefficient roughness. G985 does not strengthen that theorem; it uses only frozen G700's certified component consequence (9.3).

**Classification:** current primary-source status recheck + frozen source-interface theorem.

---

## 11. Sign and one-count chronology

The hostile sign audit is clean.

1. On squarefree fixed factor count,
   \[
   \mu(r)=(-1)^{\omega(r)},
   \]
   so the Möbius sign is constant on each exact `omega(r)=k` sector.
2. G926 obtains (2.1) by one-count support sparsity and then takes absolute values. No cross-level sign cancellation is credited.
3. Once this positivity is taken, the Möbius sign is never reused.
4. G872 independently proves that a positive orthogonal direct-sum treatment of the levels is exactly sign-blind anyway.
5. The inducing-lift Möbius chronology is not altered: the exact induced-character lift coefficient and the later Ramanujan-mask sign are distinct states as frozen by G491/G718.
6. If post-Poisson descendants are used, G826 is the exact bridge and the G571/G718/G789 signs are restored once only.
7. The prescribed-factor G700 component uses deterministic one-count support; prime-factor tuple permutations are not restored as a physical multiplicity.

No sign or factorization is spent twice in G985.

---

## 12. What is now proved and what remains open

### Proved / hostile-certified by G985

1. G926's one fixed-`omega` conductor-density logarithm is algebraically and analytically compatible with G868.
2. Exact inducing-lift summation does not consume it.
3. Exact Route125 `H^{-1}` costs no logarithm.
4. The Route125 macroscopic `+L` consumes G868's `1/log P`, leaving exactly G926's `1/log Q`.
5. Coherent divisor-shell restoration costs no logarithm.
6. Remaining tensor/endpoint/descendant restoration is a fixed logarithmic budget `L^{C_rest}`, counted once; its exponent is not numerically frozen.
7. Full bounded-`omega` estimate from this architecture is (0.3).
8. A negative log relative to `N` survives conditionally iff `C_rest<1`.
9. G926's one-log mechanism does not certify `o(N/L)` for any unrestricted fixed-`omega` sector, even if `C_rest=0`.
10. There nevertheless exist genuinely deleted bounded-`omega` **scale-local** subfamilies: the strict `w=1` prescribed-factor G700 component is `o(N/L)` whenever `K-C_*>1`.

### Not proved

- no numerical value of `C_rest` or `C_*`;
- no deletion of the whole `omega(r)<=K` top family for any fixed `K` by G926 alone;
- no covering of unrestricted fixed-`omega` conductors by finitely/polylogarithmically many prescribed factor-scale cells without paying back their logarithms;
- no new high-`omega` factor-entropy theorem;
- no signed cross-level theorem for the surviving unrestricted top shell;
- no M2 closure;
- no binary Goldbach proof.

---

## 13. Minimal successor theorem after the audit

There are now two distinct successor targets, depending on what one wants to close.

### Target A - restore the whole bounded-omega sector

For a fixed chosen `K`, one needs an additional saving beyond G926's density log which survives all legal cell restoration and yields, directly,

\[
\boxed{
\mathcal B_{\omega(r)\le K}
\ll
\frac{N}{L^{1+\delta}}
}
\tag{13.1}
\]

for some fixed `delta>0`, or an arbitrary-log variant. Equivalently, before the final Route125 normalization one may formulate the exact corresponding joint packet theorem with enough logarithmic margin to pay `C_rest` **and still leave more than one final negative logarithm**.

A theorem merely reproducing one `1/log Q` is not enough.

### Target B - cover bounded omega by scale-local components

Alternatively, construct a one-count factor-scale decomposition of the entire fixed-`omega` sector whose total scale-restoration cost is `L^{o(1)}`, not the generic logarithmic volume which presently pays back the extra component logs. G700 shows what each prescribed component can do; the missing theorem is a covering/recombination theorem that preserves enough of those logs after integrating factor scales.

Neither theorem is currently proved.

The high-`omega` signed/factor-entropy problem isolated by G926 remains an additional independent survivor for the complete top shell.

---

## 14. Finite diagnostics

`outputs/G985/checker.py` verifies only the algebra/log bookkeeping:

- `L/(log Q log P)=4/(beta L)` on the M2 normalization;
- the fixed-`omega` full-bound ratio to `N/L` is `L^{C_rest}(log L)^{k-1}`;
- the conditional `C_rest<1` criterion gives a negative logarithm relative to `N` modulo fixed loglog powers;
- G700's prescribed-factor bound is `o(N/L)` once `K-C_*>1`.

Recorded output:

```text
G985 CHECK PASS
route125: L/(logQ logP) = 4/(beta L)
unrestricted fixed-omega: one residual conductor log only
required o(N/L): not certified by G926 density log, even at C_rest=0
prescribed factor windows: deleted for sufficiently large fixed K
```

The checker is diagnostic only. The analytic statements come from the frozen results and the exact restoration derivation above.

---

## 15. Claim ledger

| Claim | G985 hostile verdict |
|---|---|
| G926 fixed-`omega` count has one `1/log Q` | **PASS** |
| fixed `omega=k` gives `log^{-k}` without factor-scale restrictions | **NO** |
| `mu(r)` cancels inside fixed `omega=k` | **NO; sign is constant** |
| G868 prime-density `1/log P` survives Route125 as a spare log | **NO; Route125 `+L` consumes it** |
| G926 conductor-density `1/log Q` survives exact Route125 clean normalization | **YES** |
| Route125 `H^{-1}` costs a log | **NO** |
| small inducing lifts spend the conductor log | **NO; convergent weighted sum** |
| large lift tail is an obstruction | **NO; arbitrary-log negligible after fixed cutoff** |
| coherent divisor shells spend a log | **NO** |
| post-Poisson descendants should be multiplied on top of pre-Poisson packet | **NO; double count** |
| descendants/tensors have no cost at all | **NO; fixed positive polylog budget** |
| frozen project certifies `C_rest<1` | **NO** |
| full unrestricted bounded-`omega` negative log relative to `N` | **CONDITIONAL: requires `C_rest<1`** |
| one G926 log certifies `o(N/L)` when `C_rest=0` | **NO; `k=1` is only `O(N/L)` boundary** |
| any whole unrestricted `omega<=K` sector is deleted by G926 alone | **NO / NOT PROVED** |
| a narrower prescribed-scale exact-`omega=K` component can be deleted | **YES; frozen G700, sufficiently large fixed `K`** |
| sufficient prescribed-component condition | **`K-C_*>1` for `o(N/L)`** |
| numerical minimal prescribed `K` | **NOT CERTIFIED** |
| high-`omega` survivor removed | **NO** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 16. Provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
71aba0db89e1c86dbcf5ba3d64b8ac3d27d91f879030bbb325a0eed46bcb2407  tasks/G985.md
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  outputs/G926/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
d5e881a5a9b7bcdbacc7f4acebbacf38e8ca0b5b113a4012215d5feb1c8eaecc  outputs/G700/RESULT.md
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  outputs/G679/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624  outputs/G571/RESULT.md
56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  outputs/G718/RESULT.md
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  outputs/G789/RESULT.md
10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1  outputs/G826/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b  literature/iwaniec_2022_large_sieve_prime_moduli.pdf
```

No Lean/lake was used. No push was performed.

---

## Parent-facing reusable statement

> **G985 hostile audit.** G926's bounded-factor-count logarithm is real but must be classified more narrowly. For fixed squarefree `omega(r)=k`, combining the G926 one-count conductor estimate `#r << (Q/s)/log(Q/s) * (loglog Q)^(k-1)` with G868's per-level Parseval bound `P sqrt(Hr)/log P`, then restoring the exact `H^-1/phi(s)` factor and the physical Route125 `L`, gives `N/L * (loglog N)^(k-1)/(s^(3/2)phi(s))`; the lift sum converges. Thus the `1/log P` from the two physical primes is consumed by Route125's `+L`, while the new `1/log Q` survives exactly as one residual conductor logarithm. Coherent divisor shells cost no log. The remaining tensor/Mellin/Abel/dyadic and exact descendant restoration is only known to cost a fixed `L^(C_rest)`, counted once via either the pre-Poisson packet or the exact G826 post-Poisson bridge. Hence the full G926 mechanism gives `N L^(C_rest-1)(loglog N)^(K-1)` for `omega(r)<=K`; a negative log relative to `N` survives only conditionally if `C_rest<1`, which is not numerically certified. More importantly, the maintained deletion benchmark is `o(N/L)`: frozen G679 explicitly identifies `N/L` as the boundary. Even with fictitious `C_rest=0`, G926 gives only `O(N/L)` for prime conductors and a weaker `O(N(loglog N)^(k-1)/L)` bound for `k>1`, so no unrestricted bounded-omega sector is deleted to the final scale by the one-log argument. There are nevertheless genuine bounded-omega deletions after extra scale structure: frozen G700's strict `w=1` one-count component has exactly `K` prescribed positive-power conductor-prime windows and fully restores to `N L^(-K+C_*)(loglog N)^(O_K(1))`; therefore `K-C_*>1` implies `o(N/L)`, and sufficiently large fixed `K` works. Those extra logs come from prescribed factor scales and a prime-modulus true-order large sieve; releasing the factor scales pays them back, so this does not cover G926's unrestricted fixed-omega sector. M2 and Goldbach remain open.
