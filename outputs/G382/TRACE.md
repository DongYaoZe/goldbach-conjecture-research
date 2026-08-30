# G382 TRACE — exact primitive H5 exponent integrator

Date: 2026-08-30
Status: provisional partition written **before reading G379**, as required by the task.

## T0. Scope / blind fence

Task: integrate Route149/G377 with Route139/Baker, Route143/Fouvry--Shparlinski giant-prime, and Route135 complete BC interior at `A=N^(1/2)`, only for the **primitive squarefree peeled-prime component**.

I have not read `outputs/G379/RESULT.md` or `TRACE.md` before this provisional partition.

Primitive exponent geometry used throughout:

\[
Q=A=N^{1/2},\qquad M=N^\beta,\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]
with exponent-level physical range `0<tau<=beta`. All theorem boundaries below require a fixed positive margin; equality lines are not claimed.

## T1. Sources independently read before provisional partition

Project sources:
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`;
- `synthesis/PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`;
- `synthesis/PARENT_ROUTE_149_FS_Lemma24_direct_signed_residual_candidate.md`;
- `outputs/G377/RESULT.md`.

Primary sources independently inspected:

1. Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2. Cached PDF SHA-256
   `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.
   Theorem 2 gives
   \[
   \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
   \ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
   \qquad Q^{1/2}\le x\le2Q.
   \]

2. E. Fouvry and I. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011). Cached PDF SHA-256
   `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.
   Printed pp.294--296: Lemmas 2.3--2.4 and Corollary 2.6. Lemma 2.4 allows arbitrary complex inner coefficients controlled by `||beta||_infty`, with `L,M<=q`; Lemma 2.3 gives the modulus-average Cayley energy. Printed p.301: Theorem 3.3 gives
   \[
   \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
   \ll (Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
   \qquad 1\le x\le Q^{3/2}.
   \]

## T2. Re-derive each deletion mechanism at alpha=1/2

### Complete BC interior

Route135 gives complete box deletion for
\[
\boxed{\beta<10/19}
\]
with fixed margin. This deletes the whole primitive peeled-prime component before any `tau` partition is needed.

### Direct FS Lemma-2.4 signed residual

Route149/G377 gives two branches:
\[
I_1=(L_1,U_1)=\left(3\beta-\frac32,\,2-3\beta\right),
\]
\[
I_2=(L_2,U_2)=\left(4\beta-2,\,\frac32-2\beta\right).
\]
Each is nonempty iff `beta<7/12`. For `beta>1/2`, `L1<L2` and `U1<U2`. They overlap iff
\[
U_1>L_2\iff 2-3\beta>4\beta-2\iff \boxed{\beta<4/7}.
\]
Hence for `1/2<beta<4/7` their union is the continuous interval
\[
\boxed{L_1<\tau<U_2}.
\]
At `beta=4/7` they touch at `tau=2/7`; the equality line is not covered. For `4/7<beta<7/12` they are disjoint and leave the middle gap `[U1,L2]`.

### Baker window

In the primitive squarefree layer Route139's exact fixed-`tau` exponents are
\[
E_{B,1}=\frac{11}{20}+\beta-\frac15\tau,
\qquad
E_{B,2}=\frac12+\beta-\frac1{12}\tau.
\]
Thus saving requires
\[
\tau>B_1:=5\beta-\frac94,
\qquad
\tau>B_2:=12\beta-6,
\]
inside Baker's theorem range
\[
\frac14<\tau<\frac12
\]
(with fixed margin). The thresholds cross at
\[
5\beta-\frac94=12\beta-6
\iff \boxed{\beta=15/28},
\]
where both equal `3/7`. Hence
\[
B(\beta)=\max(B_1,B_2)=
\begin{cases}
5\beta-9/4,&\beta<15/28,\\
12\beta-6,&\beta>15/28.
\end{cases}
\]
The Baker saving window is nonempty only while `B(beta)<1/2`; on the binding second branch this is exactly
\[
\boxed{\beta<13/24}.
\]

### Route143 giant-prime P>=Q, retaining exact tau dependence

Do not collapse Route143 to its beta-uniform `beta<13/24` corollary. Before maximizing over the residual family, the primitive exponents with `rho=beta-tau` are
\[
E_{G,1}=\frac{13}{20}+\frac35\tau+(\beta-\tau)
       =\beta+\frac{13}{20}-\frac25\tau,
\]
\[
E_{G,2}=\frac{13}{24}+\frac56\tau+(\beta-\tau)
       =\beta+\frac{13}{24}-\frac16\tau.
\]
Thus, for `tau>=1/2`, saving requires
\[
\tau>G_1:=\frac52\beta-\frac78,
\qquad
\tau>G_2:=6\beta-\frac{11}{4}.
\]
The two thresholds cross at the same rational
\[
\boxed{\beta=15/28}.
\]
For `beta>15/28`, the binding threshold is `G2`. It reaches `1/2` at
\[
6\beta-\frac{11}{4}=\frac12
\iff \boxed{\beta=13/24},
\]
which explains the beta-uniform Route143 corollary. But a **partial** giant saving window survives beyond `13/24` as long as
\[
G_2<\beta
\iff 6\beta-\frac{11}{4}<\beta
\iff \boxed{\beta<11/20}.
\]
Hence for
\[
13/24<\beta<11/20
\]
Route143 still deletes
\[
\boxed{6\beta-11/4<\tau\le\beta},
\]
with fixed margin from the lower boundary. This partial extension is essential for an exact `(beta,tau)` map.

## T3. Crossover ledger re-derived exactly

The critical beta rationals are
\[
\boxed{
\frac{10}{19}<\frac{15}{28}<\frac{13}{24}<\frac{11}{20}<\frac47<\frac7{12}.
}
\]
They arise independently as follows:

- `10/19`: complete BC wall at `alpha=1/2`;
- `15/28`: Baker branch crossover, giant-FS branch crossover, and `U2=B` contact;
- `13/24`: Baker threshold reaches `tau=1/2`; giant threshold reaches `tau=1/2`;
- `11/20`: giant-FS threshold reaches the physical top `tau=beta`;
- `4/7`: direct-FS intervals stop overlapping (`U1=L2=2/7`);
- `7/12`: each direct-FS interval collapses (`L1=U1=1/4`, `L2=U2=1/3`).

Useful exact checkpoints:

At `beta=10/19`:
\[
L_1=3/38,\quad U_2=17/38,\quad B_1=29/76.
\]
At `beta=15/28`:
\[
U_2=B=3/7.
\]
At `beta=13/24`:
\[
L_1=1/8,\quad U_2=5/12,\quad B=G=1/2.
\]
At `beta=11/20`:
\[
L_1=3/20,\quad U_2=2/5,\quad G_2=\beta=11/20.
\]
At `beta=4/7`:
\[
U_1=L_2=2/7.
\]
At `beta=7/12`:
\[
L_1=U_1=1/4,\qquad L_2=U_2=1/3.
\]

## T4. Provisional disjoint primitive partition (written before G379)

Every boundary below is understood with a fixed positive margin. Equality lines and fixed-width boundary collars are **not** claimed deleted.

### A. beta < 10/19

Complete BC deletes the entire transformed box, hence all primitive squarefree peeled-prime `tau` cells.

### B. 10/19 < beta < 15/28

Direct FS deletes
\[
L_1<\tau<U_2,
\]
Baker overlaps it and deletes from `tau>B(beta)` up to `1/2`, and Route143 deletes `tau>=1/2`. Since `U2>B` in this interval, the union deletes every cell
\[
\boxed{\tau>L_1=3\beta-3/2}.
\]
Survivor:
\[
\boxed{0<\tau\le3\beta-3/2.}
\]

### C. 15/28 < beta < 13/24

Direct FS deletes `L1<tau<U2`. Baker deletes `B2<tau<1/2`, where `B2=12beta-6`, and Route143 deletes `tau>=1/2`. Since now `U2<B2`, survivors are
\[
\boxed{0<\tau\le3\beta-3/2}
\]
and the medium collar
\[
\boxed{3/2-2\beta\le\tau\le12\beta-6}.
\]

### D. 13/24 < beta < 11/20

Baker has no saving window. Direct FS still has the continuous union `L1<tau<U2`. Route143 still deletes only the **upper part**
\[
G_2=6\beta-11/4<\tau\le\beta.
\]
Survivors:
\[
\boxed{0<\tau\le3\beta-3/2}
\]
and
\[
\boxed{3/2-2\beta\le\tau\le6\beta-11/4}.
\]
This is the corrected medium/upper collar; it is smaller than the collar obtained by discarding Route143 completely at `beta=13/24`.

### E. 11/20 < beta < 4/7

Route143 has no nonempty giant saving interval and Baker is gone. Direct FS remains continuous because `beta<4/7`.

Survivors:
\[
\boxed{0<\tau\le3\beta-3/2}
\]
and the full upper collar
\[
\boxed{3/2-2\beta\le\tau\le\beta}.
\]

### F. 4/7 < beta < 7/12

Only the two separated direct-FS intervals remain:
\[
3\beta-3/2<\tau<2-3\beta,
\]
\[
4\beta-2<\tau<3/2-2\beta.
\]
Thus the three surviving collars are
\[
\boxed{0<\tau\le3\beta-3/2},
\]
\[
\boxed{2-3\beta\le\tau\le4\beta-2},
\]
\[
\boxed{3/2-2\beta\le\tau\le\beta}.
\]

## T5. Does Route149 reach below the old all-small threshold tau=1/4?

Yes, sharply throughout its full fixed-power beta range. The first direct-FS interval straddles `tau=1/4` exactly when
\[
L_1<\frac14<U_1.
\]
Both inequalities are equivalent to
\[
\boxed{\beta<7/12}.
\]
Thus for every fixed-margin `beta<7/12`, Route149 deletes genuine prime-divisor cells **below** the old Baker/all-small threshold `tau=1/4`. At the old BC wall `beta=10/19`, it reaches down to
\[
\boxed{\tau>3/38},
\]
far below `1/4`. The remaining very-small collar is `tau<=3beta-3/2`.

## T6. Why component deletion is not modulus-anatomy deletion

For squarefree `u>1`, the exact prime peel is
\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\]
This is a sum over **all prime divisors** of `u`, not a choice of one distinguished prime. Splitting the `p`-sum into dyadic `tau` cells gives an exact sum of component contributions. Controlling one or several `tau` cells only deletes those summands. The complementary prime-divisor cells remain in the exact identity.

In particular, it is not enough that a given modulus `u` has *some* prime divisor in a controlled cell: the same `u` also contributes through every uncontrolled prime divisor. Without a separate exact recombination, cancellation among the complementary terms, or a new identity supported only on controlled divisors, component deletion does **not** imply deletion of the whole squarefree modulus anatomy.

The G382 partition is therefore a component map only.

## T7. Next step under the blind protocol

The provisional partition above is now durable. It is therefore legal to inspect G379 only as an independent comparison, not as a source of the arithmetic. Any change after that comparison will be explicitly recorded rather than silently replacing this derivation.

## T8. Post-provisional comparison with G379

Only after T4--T7 were durably written did I read `outputs/G379/RESULT.md` (SHA-256 `c015392f9ecfc5c56a43ff270fe602cc8f5a319e45e56e020a68e626a318c774`). It studies the **different G366 collar**, whose primitive lower line is `7 beta-7/2`, not Route149's `3 beta-3/2`. Therefore G379's crossover `17/32` is not part of the requested Route149/G377 partition and must not be imported here.

This comparison causes **no change** to the provisional G382 partition. It independently reinforces only the conceptual bookkeeping point that the exact kappa peel is a tagged `(u,p)` sum and partial tag control is not whole-`u` deletion.

Numerically the distinction is substantial: at `beta=10/19`, Route149 reaches `tau>3/38`, whereas the G366 line in G379 starts at `7/38`; at `beta=13/24`, Route149 starts at `1/8`, whereas G366 starts at `7/24`.

## T9. Extra anatomy-level sanity check

For a strict all-small squarefree `u~N^beta` with every prime factor exponent `<1/4` and `beta>1/2`, there are at least three prime factors, so the smallest tagged exponent satisfies `tau_min<=beta/3`.

Comparing with Route149's deep-small boundary `L1=3 beta-3/2` gives
\[
\frac\beta3=L_1\iff \boxed{\beta=9/16}.
\]
Hence for `beta>9/16` every strict all-small `u` has at least one tag in the unresolved `tau<=L1` region. For `10/19<beta<=9/16`, this simple smallest-factor argument no longer forces such a tag for every `u`; nevertheless the whole all-small anatomy still cannot be declared deleted because the prime-peel identity contains all tags and the global partition retains an uncontrolled very-small tagged component.

Conversely, a specially restricted sub-anatomy on which **every** prime divisor lies in certified tau cells could be deleted after summing its `N^{o(1)}` tags. What fails is the inference "one controlled prime divisor => whole modulus deleted."

## T10. Exact checker

`outputs/G382/checker.py` uses exact `fractions.Fraction` arithmetic. It verifies:
- the ordered beta breakpoints `10/19,15/28,13/24,11/20,4/7,7/12`;
- all crossover identities recorded in T3;
- Route149's penetration below `tau=1/4` up to `beta=7/12`;
- the reference endpoint values;
- on rational grids in each open beta interval, the complement of the union of BC/direct-FS/Baker/Route143 deletion regions is exactly the survivor partition in T4.

Execution ended with:

```text
GRID_PARTITION_CHECK=PASS
ALL_ASSERTIONS_PASSED
```

## T11. Freeze / scope evidence

- RESULT.md frozen read-only after final content write.
- RESULT.md SHA-256: $h.
- Sidecar: RESULT.sha256.
- Exact checker rerun at freeze and passed.
- Scoped Git status/diff validation restricted to outputs/G382.
- No Lean/lake commands and no push were run.
