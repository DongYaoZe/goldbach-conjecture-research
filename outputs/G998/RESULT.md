# G998 RESULT ? canonical M2 survivor and theorem-equivalence audit

Date: 2026-09-01
Durable child: `goldbach-g998-260901`
Logical session: `s_a3629bd0b5942401a9b60d0a`

## Verdict

**CANONICAL SURVIVOR + EQUIVALENCE DAG PROVED; THE APPARENT SUCCESSOR FAMILIES REDUCE TO TWO LIVE ANALYTIC BRANCHES. M2 AND GOLDBACH REMAIN OPEN.**

G998 integrates frozen G873/G874/G875/G926/G927/G928/G930/G932/G933/G935/G936/G937 and the frozen bridge/core G826/G867/G868/G876/G828/G871/G878. Writable G925/G929/G931/G934 were read only as provisional material; no final proved claim depends on them.

The main conclusions are:

1. **New G998 retained-v deletion.** From frozen G826 + G868 alone, the complementary divisor `v` has global main-shell weight `v^{-5/2}` and tail `V^{-3/2}`. Hence for every requested fixed `R` there exists a fixed `B_v(R)` such that
   \[
   v>(\log N)^{B_v(R)}\Longrightarrow O_R(Q^2(\log N)^{-R}).
   \]
   Thus the live coherent M2 family may be restricted to a polylogarithmic `v` collar. This independently reproduces the useful mathematical content of writable G925.

2. Frozen G873's older coherent-complement survivor `v<=H^{1/3}` with `P^+(v)<=H/v^3` is therefore subsumed on the minimal branch: fixed powers of `log N` are smaller than every positive power of `H`.

3. After the exact G826 Poisson/centering bridge, the frozen G875 active collar remains live. With
   \[
   q=\Gamma tcwxy\asymp Q,\qquad \Gamma=Avg,\qquad J=Q/H,
   \]
   one may restrict to
   \[
   \begin{cases}
   x<X_{KC}:&\Gamma x>JL^{-B},\quad tcwy\ll HL^B,\\
   x\ge X_{KC}:&\Gamma x^{1-\delta_K}>JL^{-B},\quad tcwy\ll HL^Bx^{-\delta_K},
   \end{cases}
   \]
   where `delta_K=(29-5 sqrt(33))/640=0.000433104...`. The literal clean full-active face `A=t=c=g=w=v=y=1`, `Gamma=1`, `x~Q` survives because `delta_K<eta` throughout M2.

4. The analytic theorem proposals reduce to three coordinate classes, of which only two are useful final branches:
   - **P:** completed positive fixed-level centered variance. `V_d`, the mixed same-character cross-fourth moment, the centered short shifted-product asymptotic, and the joint-large-spectrum target are the same theorem (exactly, or up to dyadic logarithms). Direct positive `h`-Poisson/Cauchy also returns the same `V_d` norm.
   - **R:** restricted inverse-prime Parseval sampling/matrix discrepancy before completion to all residues. This is a genuinely earlier norm and is not `V_d`.
   - **S:** signed cross-level centered M?bius covariance before a positive level norm. The common-space divisor matrix, whole-block Kloosterman pullback and same-character cross-conductor formulation are exact coordinates of this same branch.

5. **Class P is logarithmically saturated.** On symmetric legal prime cells, exact nonprincipal orthogonality forces
   \[
   V_d\gg P^2/\log^2P.
   \]
   A bound `V_d<<P^2L^{-B}` enters the linear packet only through a square root. Frozen G927's ledger requires more than two variance logarithms for a robust final negative log after the Route125 physical `+L` and fixed restoration, while the diagonal floor forbids a uniform `B>2` theorem on the legal class. Hence the generic self-fourth/diagonal-strength P theorem is not a minimal closure target.

6. **Only two nonredundant live analytic branches remain:**
   \[
   \boxed{\text{S: signed cross-level cancellation before positivity}}
   \]
   or
   \[
   \boxed{\text{R: restricted inverse-prime sampling/matrix cancellation before complete Parseval}.}
   \]
   A theorem strong enough to pay the complete fixed restoration budget in either branch would close the remaining maintained M2 top packet. Neither theorem is currently proved.

7. Frozen G926's high-`Omega` factor-entropy problem is not a third branch. It is a possible mechanism for proving S after additive reciprocity. High `Omega` alone does not imply the independent balanced factor entropy required by the general-modulus multilinear input.

8. G874/G928 is a shell-to-hard-active projection/bookkeeping theorem, not another analytic survivor. G931 is a provisional implementation proposal inside S; G934 is a provisional implementation/no-go inside R. They are not promoted as evidence.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Maintained normalization and exact coordinate chronology

Put
\[
Q=N^{1/2},\qquad H=Q^\eta,\qquad P=Q^\beta,
\qquad \beta=\frac{1+\eta}{2},\qquad \frac17<\eta<\frac16,
\]
so
\[
P^2=QH.
\tag{998.1}
\]

Frozen G826 gives the exact coherent shell
\[
r_{\rm core}=vD,
\tag{998.2}
\]
where `D` is the true incidence modulus and `v` its complementary primitive/projector factor. Mask-aware Poisson creates
\[
s=gw,\qquad k=g\ell,\qquad \Gamma=Avg,
\tag{998.3}
\]
and only after statewise centering does
\[
D=xy
\tag{998.4}
\]
appear. The full physical state is
\[
q=\Gamma tcwxy\asymp Q.
\tag{998.5}
\]
The final linear M?bius sign is
\[
\mu(A)\mu(t)\mu(v)\mu(w)\mu(x)\mu(y),
\tag{998.6}
\]
with the inherited `kappa`/root-number/localizer factors kept linearly until the estimate that spends them. This order forbids reusing a level sign after a positive norm.

---

## 2. New G998 lemma: retained-v shell tail

Frozen G868 supplies on one hard large-incidence shell
\[
|S_D|\ll \frac{P\sqrt{HD}}{\log P}L^{O(1)}.
\tag{998.7}
\]
Frozen G826 supplies the exact coefficient `1/phi(v)`, squarefree support, `(v,D)=1`, and `r=vD`. Restoring the pre-Poisson conductor/lift family once gives the normalized envelope
\[
\frac{\sqrt Q}{\log P}
\sum_s\frac1{\phi(s)}
\sum_v\frac1{\phi(v)}
\sum_{D\asymp Q/(sv)\atop(D,v)=1}\sqrt D,
\tag{998.8}
\]
because `P/sqrt(H)=sqrt(Q)`.

For `X>=1`, inclusion-exclusion gives
\[
\#\{n\le X:(n,v)=1\}=X\frac{\phi(v)}v+O(\tau(v)),
\tag{998.9}
\]
so on a dyadic interval
\[
\sum_{D\asymp X\atop(D,v)=1}\sqrt D
\ll X^{3/2}\frac{\phi(v)}v+X^{1/2}\tau(v).
\tag{998.10}
\]
Taking `X=Q/(sv)`, the main term after the exact `1/phi(v)` coefficient is
\[
\frac1{\phi(v)}X^{3/2}\frac{\phi(v)}v
=\left(\frac Qs\right)^{3/2}v^{-5/2}.
\tag{998.11}
\]
Therefore
\[
\mathcal B_{v>V}^{\rm main}
\ll \frac{Q^2}{\log P}
\sum_s\frac1{s^{3/2}\phi(s)}
\sum_{v>V}v^{-5/2}
\ll \frac{Q^2}{\log P}V^{-3/2}.
\tag{998.12}
\]
The `s` series is absolutely convergent.

For the error term, squarefree `v` has `phi(v)>=sqrt(v/2)` and
\[
\sum_{v\le Y}\frac{\tau(v)}v\ll(1+\log Y)^2,
\tag{998.13}
\]
so the globally restored inclusion-exclusion error is only
\[
\ll \frac Q{\log P}L^{O(1)},
\tag{998.14}
\]
a fixed power below `Q^2`.

Frozen G868 certifies that the physical Route125 factor is `asymp L`, `log P \asymp L`, and all remaining legal separation/end-point restoration is a fixed `L^{C_rest}`. Thus for every requested `R`, choose a fixed `B_v(R)` with
\[
\frac32B_v(R)>C_{\rm rest}+R+O(1).
\tag{998.15}
\]
Then
\[
\boxed{v>L^{B_v(R)}\Longrightarrow O_R(Q^2L^{-R}).}
\tag{998.16}
\]
There is no claim that one universal fixed `B_0` works for all `R`.

**Status:** new proved G998 component theorem from frozen G826/G868. Writable G925 is not used positively.

---

## 3. G873 and G874/G928 after the retained-v compression

G873's complementary divisor `e=r/D` is exactly G826's `v`. Frozen G873 proves fixed-power deletion for `v>H^{1/3}` and, after marking a complementary prime, restricts any residual `v>1` to
\[
P^+(v)\le H/v^3.
\tag{998.17}
\]
For `v<=H^{1/4}` this inequality is automatic; above that it is the genuine G873 smooth-complement restriction.

But for every fixed `B`, `L^B=o(H^c)` for each fixed `c>0`. Hence the new G998 survivor
\[
1\le v\le L^{B_v(R)}
\tag{998.18}
\]
automatically satisfies the G873 complement conditions for large `N`. Thus G873 remains a valid independent shell deletion, but its power collar is no longer the minimal surviving shell geometry.

Frozen G874/G928 gives the exact active projection
\[
C_D^\circ=S_B+H_B,\qquad H_B=C_D^\circ-S_B.
\tag{998.19}
\]
If a coherent shell aggregate is negligible and the G789 small-active part is negligible, then the hard-active projection is negligible without introducing a new `tau(D)` family loss. This is a proof-allocation identity, not a distinct analytic target.

The source-faithful chronology is therefore:

1. shell-level deletions first;
2. only surviving shells are transformed by exact Poisson/centering;
3. only then apply active-divisor deletions.

A shell saving is never assigned termwise to one active `x` unless a separate projection theorem justifies it.

---

## 4. Current geometric survivor after G875

Set
\[
J=Q/H,
\qquad \kappa=\frac{29-5\sqrt{33}}{160},
\qquad \delta_K=\frac\kappa4,
\qquad X_{KC}=(2P)^{\frac23(1+\kappa)}.
\tag{998.20}
\]
Frozen G875 deletes the G789 block first and then its new G829 block. The surviving descendants satisfy
\[
\boxed{
\begin{cases}
 x<X_{KC}:&\Gamma x>JL^{-B},\quad tcwy\ll HL^B,\\
 x\ge X_{KC}:&\Gamma x^{1-\delta_K}>JL^{-B},\quad tcwy\ll HL^Bx^{-\delta_K}.
\end{cases}}
\tag{998.21}
\]
Combined with (998.18), this is the canonical current geometric M2 survivor.

It contains the literal clean full-active state
\[
A=t=c=g=w=v=y=1,\qquad \Gamma=1,\qquad x\asymp Q.
\tag{998.22}
\]
Indeed a power-level G829 deletion there would require
\[
Q^{1-\delta_K}\le J=Q^{1-\eta},
\]
i.e. `delta_K>=eta`, while
\[
\delta_K=0.000433104\ldots<1/7<\eta.
\tag{998.23}
\]
So an actual top primitive/full-active core survives.

---

## 5. Class P: completed positive fixed-level centered variance

For one hard level `d`, put
\[
F_d(r)=\sum_{p_1p_2\equiv r\ (d)}b_1(p_1)b_2(p_2),
\qquad T_{12}=\sum_{p_1,p_2}b_1(p_1)b_2(p_2),
\]
and define
\[
V_d=\sum_{r\in(\mathbb Z/d\mathbb Z)^\times}
\left|F_d(r)-\frac{T_{12}}{\phi(d)}\right|^2.
\tag{998.24}
\]
Multiplicative Plancherel gives exactly
\[
\boxed{
V_d=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}
|P_1(\chi)P_2(\chi)|^2,
\quad P_i(\chi)=\sum_p b_i(p)\chi(p).
}
\tag{998.25}
\]
Thus centered semiprime variance and mixed same-character cross-fourth moment are literally identical.

### Shifted-product coordinate

Let
\[
c_n=\sum_{p_1p_2=n}b_1(p_1)b_2(p_2).
\]
Since the product length is `P^2=dH`, congruent products satisfy uniquely
\[
n_1-n_2=kd,\qquad |k|\ll H.
\]
Writing
\[
E_k=\sum_n c_{n+kd}\overline{c_n},
\]
one has exactly
\[
V_d=\sum_{|k|\ll H}E_k-\frac{|T_{12}|^2}{\phi(d)}.
\tag{998.26}
\]
Hence `V_d<<P^2L^{-B}` is exactly equivalent to
\[
\sum_{0<|k|\ll H}E_k
=\frac{|T_{12}|^2}{\phi(d)}-E_0+O(P^2L^{-B}).
\tag{998.27}
\]
This is the G932/G878 shifted-product formulation.

### Joint-large-spectrum coordinate

Let
\[
B_i=\sum_p|b_i(p)|^2,\qquad X_i(\chi)=|P_i(\chi)|^2/B_i.
\]
Then
\[
\frac{V_d}{B_1B_2}
=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}X_1(\chi)X_2(\chi).
\tag{998.28}
\]
For `S_i(t)={chi:X_i(chi)>=t}`, Markov gives
\[
|S_1(t)\cap S_2(u)|
\le\frac{\phi(d)V_d}{B_1B_2tu}.
\tag{998.29}
\]
Conversely dyadic decomposition of the nonnegative `X_i` turns a joint-tail estimate `<<phi(d)L^C/(tu)` into the corresponding variance bound with only fixed dyadic logarithms. Thus G935's joint-large-spectrum target is the same P family up to logarithms.

### Direct positive h-Poisson coordinate

Frozen G937 proves that sparse-selector centering removes only a power-small fraction of selector `L^2` mass and, on the primitive-lift face, positive Cauchy in the common frequency returns
\[
\boxed{|\mathcal T_d^\circ|\ll L^{C_{sp}}\sqrt{dH\,V_d}.}
\tag{998.30}
\]
So direct mask-aware `h`-Poisson followed by a positive selector norm is also P, not a new family.

---

## 6. P is diagonally saturated

For equal physical prime weights `b_1=b_2=b`, (998.25) is the self fourth moment
\[
M_4^\circ(d;b)=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}|P_b(\chi)|^4.
\tag{998.31}
\]
Because `P<d`, exact character orthogonality gives
\[
S_2^\circ(d;b)
=\sum_p|b(p)|^2-\frac{|\sum_pb(p)|^2}{\phi(d)}.
\tag{998.32}
\]
Cauchy over the nonprincipal characters yields
\[
M_4^\circ(d;b)
\ge\frac{\phi(d)}{\phi(d)-1}\bigl(S_2^\circ(d;b)\bigr)^2.
\tag{998.33}
\]
For a nondegenerate bounded smooth prime cell,
\[
S_2^\circ(d;b)\asymp P/\log P,
\]
so
\[
\boxed{V_d\gg P^2/\log^2P.}
\tag{998.34}
\]
A uniform theorem `V_d<<P^2L^{-B}` over a class containing such cells therefore cannot have `B>2+o(1)`.

But (998.30) square-roots the variance gain. Frozen G927's exact log ledger has the form
\[
|\mathcal T_d^\circ|\ll P^2L^{C_{sp}-B/2},
\tag{998.35}
\]
and the macroscopic Route125 coefficient consumes one full prime-density logarithm before the remaining fixed restoration budget. A robust final `L^{-delta}` needs schematically
\[
B\ge2+2(C_{sp}+\delta),
\tag{998.36}
\]
strictly beyond the physical self-fourth floor when `C_sp+delta>0`.

Therefore the generic diagonal-strength self-fourth theorem is log-exhausted. This does not prove every mixed `V_d(b_1,b_2)` is large; a special mixed covariance could be smaller. But that would itself be a stronger new theorem, not the generic self-fourth target.

The shifted-product coordinate shows the same depth: the principal nonzero-shift mass is `~P^2H/log^4P`, so a diagonal `B=2` target requires relative precision `~L^2/H`, a fixed-power relative asymptotic.

---

## 7. Class R: restricted inverse-prime Parseval matrix

G867/G868 reaches critical scale by Cauchy in one prime and then enlarging its inverse-prime sample to all additive residues. R retains the actual sparse sample.

Define
\[
A_d(x)=\sum_h a_h\sum_{p_1}b_1(p_1)e_d(C_dh\bar p_1x),
\tag{998.37}
\]
and
\[
M_d^{\rm samp}=\sum_{p_2}|A_d(\bar p_2)|^2.
\tag{998.38}
\]
Let
\[
E_d=\sum_{h,p_1}|a_hb_1(p_1)|^2,
\qquad n_2=\#\{p_2\text{ in the sample}\}.
\]
Frozen G933 gives exactly
\[
\boxed{M_d^{\rm samp}=n_2E_d+\mathcal D_d.}
\tag{998.39}
\]
The density main is power-small relative to complete Parseval because
\[
\frac{n_2}{d}\asymp\frac{P}{d\log P}=d^{\beta-1+o(1)}.
\tag{998.40}
\]

If `c_u` is the `(h,p_1)` additive-frequency coefficient, put
\[
C_d(k)=\sum_u c_{u+k}\overline{c_u}.
\tag{998.41}
\]
For the centered inverse-prime sample measure `mu_d`, frozen G933 gives
\[
\boxed{\mathcal D_d=\sum_{k\ne0}C_d(k)\widehat\mu_d(k),}
\tag{998.42}
\]
with
\[
\sum_k|\widehat\mu_d(k)|^2=d n_2(1-n_2/d).
\tag{998.43}
\]
A sufficient matrix theorem recorded by G933 is
\[
\boxed{\sum_{k\ne0}|C_d(k)|^2
\ll\frac{dE_d^2}{n_2L^4}.}
\tag{998.44}
\]

There is an exact additive centered-fourth interpretation. Since
\[
|A_d(x)|^2-E_d=\sum_{k\ne0}C_d(k)e_d(kx),
\]
Parseval gives
\[
\boxed{
\sum_{x\bmod d}\bigl||A_d(x)|^2-E_d\bigr|^2
=d\sum_{k\ne0}|C_d(k)|^2.
}
\tag{998.45}
\]
Thus R is also a centered fourth moment, but it is the **additive `(h,p_1)` fourth moment before sparse inverse-prime sampling**, not the semiprime multiplicative-character fourth moment P.

R therefore occurs earlier in the chronology. Its density main is power-smaller than the complete norm, so the P diagonal `B<=2` obstruction does not forbid a fixed or arbitrary-fixed logarithmic gain in R. The theorem must merely be strong enough after the final square root to pay the complete fixed restoration budget.

---

## 8. Class S: signed cross-level covariance before positivity

The fixed-`d` Parseval step does not use the outer level sign. On the clean `v=1` top face the surviving linear packet has schematic form
\[
H^{-1}\sum_s\frac1{\phi(s)}
\sum_{d\asymp Q/s}^{sf}\mu(d)\rho_{s,d}S_d.
\tag{998.46}
\]
For polylogarithmic `v`, the same branch persists after factoring the exact fixed coefficient `mu(v)/phi(v)`.

Frozen G876 gives its exact common-physical-space coordinate:
\[
\boxed{
\mathscr A_{N,j}(p_1,p_2)
=\sum_d\mu(d)W_{d,j}
\left(1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}\right).
}
\tag{998.47}
\]
This is exactly the same object as the whole-block centered Kloosterman pullback and the same-character cross-conductor covariance. These are coordinate choices, not separate theorem families.

Frozen G930 explains why any successful S theorem must precede level positivity. For squarefree `d,e`, `g=(d,e)`,
\[
\mathbb E\Delta_d\Delta_e
=\frac{\phi(g)-1}{\phi(d)\phi(e)},
\tag{998.48}
\]
and if `d=ga,e=gb`, the shared `mu(g)` squares away:
\[
\mu(d)\mu(e)=\mu(a)\mu(b).
\tag{998.49}
\]
The exact primitive-conductor diagonalization is
\[
\boxed{
\mathbb E|S_W|^2
=\sum_{r>1}\frac{\phi^*(r)}{\phi(r)^2}
\left|\sum_{b:rb\in\mathcal D}
\frac{\mu(b)W_{rb}}{\phi(b)}\right|^2.
}
\tag{998.50}
\]
On an odd dyadic top shell the primitive `r=d` state has only lift `b=1`; a proper odd lift `b>=3` would leave the shell. Thus there is an isolated positive primitive floor with no lift-sign cancellation.

Equivalently G876 proves that while level spaces remain orthogonal, block multiplication by `mu(d)` is a unitary gauge and changes no operator or Schatten norm. The sign becomes meaningful only after levels are identified through common physical variables, where estimating (998.47) is precisely a new signed fixed-target theorem.

---

## 9. G926 factor entropy belongs inside S

Frozen G926 applies additive reciprocity to the top signed branch. The reciprocal level variable has length `Q` against a composite modulus of scale
\[
u\asymp P^2=Q^{2\beta},
\]
so
\[
Q=u^{1/(2\beta)},\qquad \frac1{2\beta}\in(6/7,7/8).
\tag{998.51}
\]
For each fixed `K`, levels with `omega(d)<=K` have sparse count
\[
\ll_K\frac{Q(\log\log Q)^{K-1}}{\log Q}.
\tag{998.52}
\]
This is a real sparsity log, not M?bius cancellation: `mu(d)` is constant on fixed `omega`.

For high `omega`, a source-legal general-modulus multilinear theorem would require a theorem-prescribed number of independent anti-concentrated factors and, necessarily,
\[
2\beta\gamma k<1.
\tag{998.53}
\]
High `omega` alone does not guarantee that balanced one-count factorization. Therefore the valid implication is
\[
\boxed{\text{legal factor entropy + suitable multilinear theorem}\Rightarrow\text{S},}
\tag{998.54}
\]
not `high omega => M2 deletion`.

So ?high-Omega factor entropy? is an implementation subproblem of S and is removed from the list of independent canonical theorem families.

---

## 10. Provisional G929/G931/G934

At the G998 evidence gate G925, G929, G931 and G934 were writable/nonfrozen.

- G925's retained-`v` conclusion is reproved independently in Section 2.
- G929's shell-first integration rule is obtained directly from frozen G826/G873/G875/G928 and is not used as evidence.
- G931 is naturally a provisional gcd/shared-old-spectrum relative-trace implementation of S. No G931 analytic claim is promoted.
- G934 is naturally a provisional Bettin--Chandee/TT* implementation test inside R. No G934 analytic claim is promoted.

Thus G998's canonical theorem graph is independent of all four writable outputs.

---

## 11. Exact implication / redundancy table

| Formulation | Relation | Canonical status |
|---|---|---|
| centered semiprime variance `V_d` | definition | **P** |
| mixed same-character cross-fourth | exactly `V_d` | **P / same object** |
| short shifted-product centered asymptotic | exactly equivalent via (998.26)-(998.27) | **P / coordinate** |
| joint large-spectrum incidence | equivalent to P up to dyadic logs | **P / coordinate** |
| direct positive h-Poisson + k-Cauchy | returns `sqrt(dHV_d)` | **P / no new family** |
| same-weight self fourth | sufficient for mixed P; equals P for identical weights | **stronger saturated surrogate** |
| restricted inverse-prime sample | earlier sparse norm | **R** |
| difference-spectrum matrix | exact R coordinate | **R** |
| additive centered fourth moment of `A_d` | exactly `d sum|C_d(k)|^2` | **R sufficient norm** |
| signed centered divisor level sum | physical linear family | **S** |
| common-space whole-block Kloosterman operator | exactly same S object | **S / coordinate** |
| same-character cross-conductor covariance | exactly same S object | **S / coordinate** |
| positive direct-sum level norm | `mu(d)` is unitary gauge | **not live S** |
| positive CRT conductor energy | primitive `b=1` floor | **not live S** |
| high-Omega factor entropy | possible method to prove S | **subproblem of S** |
| G874/G928 active projection | proof-allocation identity | **bookkeeping** |
| G931 relative trace | provisional S implementation | **not independent** |
| G934 BC+TT* | provisional R implementation | **not independent** |

---

## 12. Minimal maintained survivor and successor theorem

For each desired final logarithmic exponent `R`, choose the fixed `v` collar `B_v(R)` from (998.15). Up to arbitrary-log negligible shell components, the maintained M2 packet is restricted to
\[
\boxed{1\le v\le L^{B_v(R)}}
\tag{998.55}
\]
and, after the exact G826 transform,
\[
\boxed{q=\Gamma tcwxy\asymp Q,\qquad \Gamma=Avg,}
\tag{998.56}
\]
with the piecewise active inequalities (998.21). It includes the literal primitive/full-active face (998.22).

Only two nonredundant analytic interfaces have unspent resources:

### S ? signed cross-level theorem

Uniformly for legal polylogarithmic `v,s` and all exact descendants, prove before a positive level norm a fixed logarithmic improvement strong enough to pay the complete restoration budget, schematically
\[
\boxed{
\left|\sum_{d\asymp Q/(sv)}^{sf}\mu(d)\rho_{s,v,d}S_d\right|
\le (\text{G868 critical local scale})L^{-A_0},
}
\tag{998.57}
\]
with fixed `A_0` beyond all restored log costs. Equivalently prove the corresponding common-space covariance (998.47).

### R ? restricted-sampling matrix theorem

Before completing inverse-prime samples to all residues, prove a sampled estimate such as
\[
\boxed{M_d^{\rm samp}\ll dE_dL^{-2A_0}}
\tag{998.58}
\]
or an equivalent discrepancy/matrix theorem, uniformly for every hard level and physical cell, with `A_0` large enough for the square-root gain to survive restoration.

A sufficiently strong S or R theorem would close the remaining maintained M2 packet. P can replace R only through a genuinely stronger mixed covariance that beats the saturated self-fourth mechanism; the generic diagonal-strength P theorem itself is insufficient.

No current certified theorem proves S or R.

---

## 13. Claim ledger

| Claim | G998 status |
|---|---|
| G826 shell/active dictionary | **frozen exact input** |
| retained-v main `v^{-5/2}` | **NEW G998 proof** |
| retained-v tail `V^{-3/2}` | **NEW G998 proof** |
| `v>L^{B_v(R)}` arbitrary-log deletion | **NEW G998 component theorem** |
| one universal `B_0` works for all R | **NO** |
| G873 power complement collar | **frozen; subsumed by G998 polylog collar on this branch** |
| G875 active survivor | **frozen input** |
| clean full-active top survives | **proved power comparison** |
| `V_d` = mixed cross-fourth | **exact** |
| `V_d` = shifted-product centered target | **exact** |
| joint-large-spectrum target | **equivalent to P up to logs** |
| direct positive h-Poisson is new family | **NO; P** |
| self-fourth floor `P^2/log^2P` | **frozen + rederived** |
| generic P leaves robust final log | **NO; saturated** |
| restricted sampling matrix = P | **NO; distinct earlier norm** |
| R has structural room for fixed-log gain | **YES; theorem OPEN** |
| signed common-space formulations | **one exact S branch** |
| positive level norm exploits `mu(d)` | **NO** |
| high-Omega alone gives factor entropy | **NO** |
| factor entropy is a possible S mechanism | **YES** |
| G925/G929/G931/G934 used positively | **NO** |
| full M2 | **OPEN** |
| Goldbach | **OPEN** |

---

## 14. Diagnostics

`outputs/G998/CHECKER.py` checks finite/exponent sanity only. Recorded output:

```text
G998 exact/exponent diagnostics PASS
delta_K= 0.00043310432392165146
canonical classes: S=signed-level, R=restricted-Parseval, P=centered-variance/fourth-moment
```

It verifies `P^2=QH`, the `v^{-5/2}` exponent and `Q^2` scale, a numerical `V^{-3/2}` tail bound, `delta_K<eta`, the `B>2` post-square-root requirement, the shifted-product relative-error exponent, primitive `b=1` top-shell isolation, and a finite countermodel showing signed cancellation can coexist with large positive per-level energies. Diagnostics are not proof.

---

## 15. Provenance

Requested frozen/read-only inputs at the G998 dependency gate:

```text
43d63c38c30594a7c8bb9bf8df0e6742d8e74c2f3ead1946cfeb7a3dc35a0b46  G873
a8d8f6c274473198dc89cb630154fa287135a77167b96083cd8cddf806f73b2f  G874
3e053cca908fe3ecd3f822ce504b68bb1ce8a3633c98a25b5883584299b962af  G875
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  G926
a7f89ea04ec8343071527ff3a21eb520eaaf3837d3d4e6e2b6a75d53ee2704e3  G927
6ff67d81cca6e343797387e7ded92f4b1dad067805a5d84bd6302f4801e19b93  G928
b1fe1b7d87901dfb2d6d266e4c3f45433b37b352c2171a4955a081d9c4746924  G930
fe509b690f41372e258d488ffdfedc253c092a395228d280f2f32f15f9efa507  G932
4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4  G933
36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2  G935
c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3  G936
efc76d90d4301907bad10ee35f80566e27b5dfaa0d4f641d985dbb7c45fde74f  G937
```

Requested writable/provisional inputs:

```text
b2a8169586fe9bfa1f8e855c93d460b6cafe86422ed2554efc224c6432611c09  G925
1057c32c3f629049c88b6c50d7e8e33db775decc3da37ebba641729dc80dfbc4  G929
4af1b4ba150c114f89bdd59a95fe08b9270b077566f08933d9e2889fc16e1048  G931
0f85cd7e6f3f7d403d32afe48b72b4c68b50510195cfc9a2b95f331615d95845  G934
```

Additional frozen bridge/equivalence inputs:

```text
10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1  G826
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  G867
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  G868
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  G876
b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9  G828
ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b  G871
4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1  G878
```

Protocol/task:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
2c8db0c8c7c5d3633d14577141183ad7499f444705e133f772884eb083816e21  tasks/G998.md
```

No new external theorem is used positively in G998. New G998 mathematics consists of elementary summation, exact Fourier/character identities, and logical integration of frozen project theorems. No target averaging. No Lean/lake. No push.

---

## Parent-facing canonical statement

> G998 reduces the maintained M2 frontier to a canonical form. The exact coherent shell has complement `v` and incidence `D`; retaining the exact `1/phi(v)` coefficient and coprime one-count while applying frozen G868's fixed-`D` Parseval estimate gives a new independent `v^{-5/2}` shell weight, so for each final log demand all `v>(log N)^{B(R)}` are arbitrary-log negligible. This subsumes G873's power-size complement collar on the live branch. After exact G826 Poisson/centering the remaining descendants satisfy G875's piecewise hard-active collar and still contain the literal `v=1`, full-active `x~Q` core. All completed fixed-level positive formulations ? centered semiprime variance, mixed same-character fourth moment, shifted-product asymptotic, joint large-spectrum incidence and direct positive h-Poisson ? are one saturated class P. The only genuinely distinct live analytic branches are S, a signed cross-level centered M?bius covariance theorem before level positivity, and R, a restricted inverse-prime sampling/matrix theorem before complete Parseval. High-Omega factor entropy is a proposed mechanism inside S, not a third theorem family. Neither S nor R is currently proved. M2 and Goldbach remain OPEN.
