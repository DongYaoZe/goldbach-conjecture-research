# G894 RESULT — hostile source audit of the `a*=1.7510558` support extension

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  
Task: `G894 — Hostile source audit of the a*=1.7510558 support extension`.  
Verdict: **REPAIR**.  
Goldbach status: **OPEN**.

## Executive verdict

G856's central mathematical conclusion survives hostile audit:

\[
\boxed{\frac12\le L<\frac{29}{50}}
\]

is the **maximal legal support supplied by the repaired Proposition 4.5^R interface**, and the full-support coefficient crossing

\[
\boxed{1.7510558011<a_*<1.7510558012}
\]

remains valid on that support.

However, G856 overstates the extension when it says that all elementary inequalities have been checked and that Proposition 5.3 extends "verbatim/unchanged." Two nonfatal repairs are needed.

1. **An implicit Lemma-5.1 condition was omitted from the written support proof.** The local lower-sieve setup also needs
   \[
   \sigma(L)<\frac L3,
   \qquad \sigma(L)=\max\left\{\frac19,2L-1\right\}.
   \]
   It remains valid on the whole proposed extension because `L>1/2` makes `1/9<L/3`, while
   \[
   2L-1<\frac L3 \iff L<\frac35.
   \]
   Since
   \[
   \frac{29}{50}<\frac35,
   \]
   the condition survives with the fixed wall margin
   \[
   \left.\left(\frac L3-(2L-1)\right)\right|_{L=29/50}
   =\frac1{30}>0.
   \]

2. **"Verbatim" is too strong at the theorem-quantifier level.** Repaired Proposition 4.5^R is source-legal uniformly on compact subranges of
   \[
   \frac{21}{50}<\rho<\frac12,
   \qquad L=1-\rho.
   \]
   Therefore, for each fixed `a>50/29` (or any fixed compact `L`-interval below `29/50`) one must choose fresh positive endpoint margins and then choose the source epsilon / Heath--Brown / separation parameters underneath those margins. One cannot literally reuse a parameter paragraph written only for `a=221/125` at the open endpoint. This changes **no principal exponent and no coefficient formula**, but it is a real proof-writing repair.

With those two insertions, the support extension is valid. The local correction `Delta(L)`, its sign, the one-count, the physical sign chronology, and the normalization all remain unchanged.

Hence G894 classifies G856 as:

\[
\boxed{\textbf{REPAIR, not FAIL: theorem survives after explicit endpoint/implicit-condition repair.}}
\]

Binary Goldbach remains OPEN.

---

## 1. Evidence gate and primary-source boundary

G894 directly checked the frozen/hash-valid G856 result and the repaired transfer chain it uses.

Frozen results re-hashed during this audit:

```text
G856  a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5
G851  3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988
G854  2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345
G855  57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a
```

All four `RESULT.md` files were read-only and their sidecar hashes matched.

Primary/current source files positively used by the repaired chain were re-hashed:

```text
A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F
  literature/lichtman_2309.08522_source.tar

2E0DF5EBE4D469CB8261AB9E167F46FAA655EBFA81DE7D88D48EFB03614B2E48
  outputs/G38/maynard_2006.07088.txt

BB1ACC7E2720360337FFD3E93C56AA4C76289DBE542CC29F72EC8EB6845E8A0E
  outputs/G806/sources/li_2026_published.pdf
```

The Bado August-2026 manuscript is treated as an **audit target**, not as established literature. The current status check used by this audit found no correction/withdrawal replacement that supersedes the text under examination.

No target averaging is used in G894.

---

## 2. What the source-legal repaired transfer actually gives

Frozen G851 hostilely reconstructs Proposition 4.5^R from primary Lichtman/Maynard interfaces. Its legal parameter domain is, with fixed positive endpoint margins,

\[
\frac{21}{50}<\rho<\frac12,
\]

\[
\max\left\{\frac19,1-2\rho\right\}<s<\frac{19}{96}.
\]

Writing

\[
L=1-\rho,
\]

this becomes

\[
\frac12<L<\frac{29}{50},
\qquad
\sigma(L):=\max\left\{\frac19,2L-1\right\}<s<\frac{19}{96}.
\]

The anatomy level is

\[
\vartheta(s)=\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\]

The strict lower endpoint `rho>21/50` is the first controlling support wall. Therefore the full legal extension is

\[
\boxed{\frac12\le L<\frac{29}{50}},
\]

where the `L=1/2` endpoint is harmless for the local coefficient, while `L=29/50` is **not** imported from Proposition 4.5^R.

Equivalently, because the global coefficient for fixed `a` reaches

\[
L_{\max}=\frac1a,
\]

the full correction is source-legal for every fixed

\[
\boxed{a>\frac{50}{29}}.
\]

No statement is justified at the exact support endpoint `a=50/29` from this chain.

---

## 3. Hostile audit of every local support inequality

G856 explicitly checked four families of inequalities. G894 rechecked them and added the omitted fifth family.

### 3.1 Nonempty favorable `s` corridor

At the open wall,

\[
2L-1<2\frac{29}{50}-1=\frac4{25}<\frac{19}{96},
\]

with exact margin

\[
\frac{19}{96}-\frac4{25}=\frac{91}{2400}>0.
\]

So `sigma(L)<19/96` remains valid throughout the extension.

### 3.2 `vartheta(s)>L`

For `s<=25/128`,

\[
\vartheta(s)=\frac{1+s}{2},
\]

and `s>2L-1` gives `(1+s)/2>L`.

For `25/128<=s<19/96`, monotonicity on the relevant branches gives

\[
\vartheta(s)\ge \vartheta(19/96)=\frac{19}{32}.
\]

At the proposed wall,

\[
\frac{19}{32}-\frac{29}{50}=\frac{11}{800}>0.
\]

Hence this inequality has a fixed reserve.

### 3.3 `vartheta(s)>3s`

Each branch is valid up to the strict upper `s` endpoint:

\[
\frac{1+s}{2}>3s \iff s<\frac15,
\]

\[
\frac{32-34s}{39}>3s \iff s<\frac{32}{151},
\]

\[
\frac{57}{64}-\frac{3s}{2}>3s \iff s<\frac{19}{96}.
\]

Since `19/96<1/5` and `19/96<32/151`, all branches pass.

### 3.4 Explicit lower-sieve parameter range `u<=4`

Let

\[
u_0=\frac Ls-1.
\]

If `L<=5/9`, then `s>=1/9`, so

\[
u_0\le9L-1\le4.
\]

If `L>=5/9`, then `s>=2L-1`, so

\[
u_0\le\frac{1-L}{2L-1}.
\]

The latter decreases from `4` at `L=5/9`; at the wall it equals

\[
\frac{1-29/50}{2(29/50)-1}=\frac{21}{8}<4.
\]

For

\[
u_1=\frac{\vartheta(s)}s-1,
\]

the first branch has maximum `4` at `s=1/9`; at `s=25/128`, the other two displayed branch values are

\[
\frac{757}{325}<4,
\qquad
\frac{103}{50}<4,
\]

and then decrease in `s` on the relevant interval.

Thus the explicit `h(u)` formula used by the local correction remains legal.

### 3.5 Omitted inherited condition: `sigma(L)<L/3`

This is the one support inequality missing from G856's written claim that "every elementary inequality" had been checked.

Because `L>=1/2`,

\[
\frac19<\frac L3.
\]

For the moving branch,

\[
2L-1<\frac L3
\iff
L<\frac35.
\]

The proposed support wall satisfies

\[
\frac{29}{50}<\frac35,
\]

and at `L=29/50` the formal margin is

\[
\frac{29}{150}-\frac4{25}=\frac1{30}.
\]

Therefore the omitted condition is **not an obstruction**; it is a proof-completeness repair.

`outputs/G894/CHECKER.py` verifies all exact rational margins diagnostically.

---

## 4. Endpoint openness and compact-uniformity repair

This is the main theorem-quantifier correction to G856.

Repaired Proposition 4.5^R is not a closed-endpoint statement. It is proved on compact subranges of

\[
\frac{21}{50}<\rho<\frac12.
\]

Hence the correct use for a fixed `a>50/29` is:

1. observe
   \[
   \frac1a<\frac{29}{50};
   \]
2. choose a fixed margin, for example
   \[
   \delta_a:=\frac12\left(\frac{29}{50}-\frac1a\right)>0;
   \]
3. work on a compact `rho,s` packet whose endpoint margins are bounded below in terms of `delta_a`;
4. only then choose the source epsilon, the Heath--Brown medium threshold, the level shrinkage, the moving-cutoff packet width, and the separation losses sufficiently small relative to that fixed margin.

This is exactly compatible with G851's parameter hierarchy. But it means "the proof extends verbatim" should be replaced by:

> **the coefficient argument extends with the same local formula after reselecting the fixed endpoint/source parameters on each compact subrange.**

No additional logarithmic or power loss enters the principal coefficient.

The exact endpoint

\[
L=\frac{29}{50}
\]

remains unavailable. This is why the maximal legal support is open.

---

## 5. Does Proposition 5.3 extend with the same coefficient?

**Yes, after the two repairs above.**

The source-relevant local formula is

\[
\Delta(L)
=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds.
\]

The hostile audit finds no new term when the cap `125/221` is replaced by a compact interval below `29/50`:

- the same `s` corridor is used;
- the same anatomy function `vartheta(s)` is used;
- both `h` arguments remain in the same explicit legal range;
- `vartheta(s)>L` preserves the ordering of those arguments;
- the inherited `sigma(L)<L/3` condition also remains valid;
- the repaired Proposition 4.5^R provides the same discrepancy transfer on each compact subrange.

Thus the **coefficient formula is unchanged**.

What is not unchanged is the bookkeeping paragraph: the support statement must remain open and source parameters must be reselected below the chosen margin.

Accordingly G894 distinguishes:

- "same `Delta(L)` / same Proposition-5.3 coefficient": **PASS**;
- "literally verbatim proof with no extra endpoint/implicit-condition sentence": **REPAIR**.

---

## 6. Sign chronology and one-count audit

The support extension introduces no new physical sign and does not reuse a sign after positivity.

The maintained chronology is:

1. orient each physical bad semiprime once by `r<=q`;
2. Buchstab writes the terminal upper-bound expression as an initial term minus nonnegative exposed-prime layers;
3. on each exposed layer, a stronger lower bound yields a larger quantity being subtracted, hence a **negative correction** to the bad-count upper coefficient;
4. moving-cutoff freezing creates the positive error identified in G851 and keeps it with the correct sign;
5. lower-sieve / Heath--Brown signed coefficients remain signed until their discrepancy box is placed inside an absolute-value theorem;
6. after that positivity/absolute value, their internal signs are not reused.

Changing only the legal `L` support from the printed `125/221` cap to compact subranges below `29/50` does not alter this chronology.

The physical one-count is also unchanged: the first exposed sieve prime and the `r<=q` orientation are the same objects as before. The extension does not duplicate a semiprime or a sieve layer.

**Verdict on sign chronology / one-count:** PASS.

---

## 7. Coefficient normalization audit

G856 compares

\[
K(a)
\]

against Runbo Li's published fixed-target lower coefficient

\[
1.9728
\]

in the common normalization

\[
C(N)\frac{N}{(\log N)^2}.
\]

Frozen G855 independently audited the scalar endgame and found no missing ordered-pair factor, no `2C(N)` conversion, and no surviving prime logarithm after the repaired deweighting. G854 repairs the application-specific prime-power/deweighting and terminal-survivor interfaces.

The support extension changes neither orientation nor normalization. Therefore the comparison remains in the same units.

**Verdict on coefficient normalization:** PASS.

---

## 8. Primary theorem interface audit

G894 re-read the primary local source interfaces used positively by G851.

### Lichtman

From `literature/lichtman_2309.08522_source.tar`:

- Proposition 3.2 gives the divisor-function/AP fallback with `sup_{a!=0}` and the stated `Q<=(x/M)^(2/3-3eps)` range.
- Lemma 4.1 is the divisor-function residue-class bound.
- Lemma 4.2 separates finitely many coupled inequalities uniformly in the residue.
- Lemma 4.3 only preserves Siegel--Walfisz under divisor truncation; it is not used as a tail estimate.
- Proposition 5.2 has the required growing-residue uniformity
  \[
  \sup_{0<|a|<x^{1+\varepsilon}},
  \]
  and the four factor-size conditions audited in G851.
- the proof itself discards divisor-bounded coefficient tails before normalizing to 1-bounded sequences.
- the anatomy function specializes at `alpha=1`, `theta=7/32` to exactly the three branches used above.
- modified Iwaniec linear-sieve weights retain the sieve bounds and are well-factorable.

No source statement imposes the artificial `125/221` cap.

### Maynard

Maynard Proposition 5.2 gives the divisor-function/AP estimate and explicitly permits a `log n1` factor. Its proof separates both large variables into arbitrary intervals and replaces each by its own smooth factor. Thus the repaired chain's two-variable Abel/smooth-factor argument for two physical logs costs only fixed logarithmic powers and has no special dependence on `L<=125/221`.

### Runbo Li

The preserved published PDF states Theorem 1.1 with the fixed-even-target coefficient

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}.
\]

G894 imports this as a published literature theorem, not as an internally reproved sieve theorem.

**Primary-source verdict:** no theorem-interface defect forces support below `29/50`.

---

## 9. Independent numerical recheck

G894 reran G856's load-bearing interval certificate with the same Anaconda Python environment required by its `sympy` dependency.

The first attempt with the default project Python failed before computation because that interpreter does not contain `sympy`; this was an environment failure only. The rerun with

```text
D:\Program Files\anaconda\python.exe
```

completed and reproduced the certified signs.

At

\[
a_-=1.7510558011,
\]

\[
K(a_-)-1.9728>0.
\]

At

\[
a_+=1.7510558012,
\]

\[
K(a_+)-1.9728<0.
\]

Hence

\[
\boxed{1.7510558011<a_*<1.7510558012}.
\]

The lower root endpoint has

\[
\frac1{a_-}<\frac{29}{50}
\]

with exact rational support margin recorded by `CHECKER.py` as

\[
\frac{7806182319}{875527900550}
\approx0.00891597208278.
\]

Thus the numerical crossing is comfortably away from the open transfer endpoint.

The rerun also reproduces

\[
1.9728-K(1.752)>0.0086151358569807952,
\]

so the explicit theorem-friendly point `a=1.752` is unaffected by the support repair.

The interval computation is a finite certificate for the explicit coefficient integral; it is not evidence for binary Goldbach itself.

---

## 10. Maximal legal support

There are two different questions:

1. **How far do the elementary Lemma-5.1/5.2 inequalities themselves survive?**  
   They survive past `29/50` at least locally; in particular the newly checked `sigma(L)<L/3` only reaches its own wall at `L=3/5`.

2. **How far does the current repaired transfer theorem justify the correction?**  
   Only to the strict source range
   \[
   L<\frac{29}{50}.
   \]

The second question controls Proposition 5.3. Therefore the maximal legal support in the current audited chain is exactly

\[
\boxed{\frac12\le L<\frac{29}{50}}.
\]

Any extension beyond `29/50` would require a new distribution-transfer theorem extending Proposition 4.5^R; elementary manipulation of Lemma 5.2 is insufficient.

---

## 11. PASS / REPAIR / FAIL ledger

| Item | G894 verdict |
|---|---|
| printed cap `L<=125/221` is a true analytic wall | **NO** |
| G856 extension of elementary displayed Lemma-5.2 inequalities to `L<29/50` | **PASS** |
| omitted inherited `sigma(L)<L/3` condition | **REPAIR; condition itself passes with margin `1/30`** |
| favorable `s` corridor to the transfer wall | **PASS, margin `91/2400`** |
| `vartheta(s)>L` to the wall | **PASS, margin `11/800`** |
| lower-sieve arguments stay in explicit `u<=4` range | **PASS** |
| endpoint `L=29/50` itself | **FAIL as an imported endpoint; theorem is strict/open** |
| full support `L<29/50` on compact subranges | **PASS after endpoint-parameter re-selection** |
| "Proposition 5.3 extends literally verbatim" | **REPAIR** |
| same local correction `Delta(L)` after repair | **PASS** |
| sign chronology / one-count | **PASS** |
| coefficient normalization versus Li `1.9728` | **PASS** |
| interval root `1.7510558011<a_*<1.7510558012` | **FINITE VERIFIED, rerun PASS** |
| `a=1.752` coefficient margin | **FINITE VERIFIED, rerun PASS** |
| support beyond `29/50` from current sources | **OPEN / requires new transfer theorem** |
| binary Goldbach | **OPEN** |

---

## 12. Corrected theorem-facing statement

The sharp statement supported by the current source/audit chain is:

> Let `a>50/29` be fixed. Choose a positive margin below `L=29/50` containing the entire interval `1/2<=L<=1/a`, and choose the repaired Proposition-4.5^R source parameters below that margin. Then the improved local bad-semiprime coefficient of Proposition 5.3 is valid with the **same** correction `Delta(L)` for every `L` in that interval. Consequently the global coefficient `K(a)` is valid. The endpoint `a=50/29` is not included.

Together with the independently rerun interval certificate,

\[
1.7510558011<a_*<1.7510558012,
\]

so every fixed `a>a_*` lies strictly inside the current support geometry. In particular `a=1.752` remains a safe explicit coefficient point in the repaired project chain.

This is a theorem about the repaired reconstructed bad-semiprime architecture, not a certification of the Bado preprint verbatim and not a proof of binary Goldbach.

\[
\boxed{\textbf{G894 verdict: REPAIR. Goldbach remains OPEN.}}
\]
