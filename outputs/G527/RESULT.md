# G527 RESULT — blind hostile PASS on the Route205 transition polylog collar, with a numerator-gcd repair

Date: 2026-08-31  
Durable child: `goldbach-g527-260831`  
Logical session: `s_0ecc89f7aaff8fd920f3228b`

## Executive verdict

**BLIND HOSTILE DUPLICATE PASS, with one proof-wording repair.**

Before reading G509 RESULT/TRACE, Route223, Route227, or any G509-derived synthesis, G527 independently derived and froze the following claims in read-only `PROVISIONAL.md`:

1. shrinking Route205 transition collars force a **unique near-giant prime** times an **arbitrary near-`lambda` cofactor**;
2. writing
   \[
   r=N^\lambda T,
   \]
   the only critical Irving branch is exactly
   \[
   N T^{-1/4};
   \]
3. reopening Irving's proof and keeping prime density plus fixed divisor moments reduces the relevant endpoint overhead from the printed `N^epsilon` shorthand to a **fixed polylogarithm**;
4. consequently all transition shells with
   \[
   r\ge N^\lambda(\log N)^C
   \]
   are `o(N/log N)` for sufficiently large fixed `C`;
5. exact equality and the innermost bounded-polylog collar remain live.

The blind provisional file was then frozen read-only with SHA-256

`193DD9465BBCF6AE49D26E524AE9E211DFE05246D94B120B19DFE4E2DCA2730F`

before unblinding.

After unblinding, these statements agree with G509 and Route223 at the level relevant to the requested duplicate gate. G527 therefore independently supports promotion of the **Route223 transition-polylog-collar core** from one-child candidate to hostile-certified component status.

There is one correction to G509's proof wording. G509 says the final numerator-coprimality epsilon source “disappears” on the primitive packet. Route216/G484 explicitly retains arbitrary nonprimitive material numerators, so that sentence is too strong as written. However the collar theorem survives with a cleaner source-level repair: in Irving's gcd decomposition, the critical branch gains summable powers `u^(-5/4)v^(-3/2)`, so the numerator-gcd layers cost an absolute constant on the critical branch; the first branch has fixed power slack and can still absorb a subpower divisor loss. Thus the polylogarithmic collar conclusion is robust for a fixed adversarial `N`.

**Goldbach remains OPEN.**

---

## 1. Setup and exact critical geometry

Work on the hostile-certified Route205/216 primitive squarefree residual-free U1 nonzero-frequency packet

\[
Q=N^{1/2},\qquad P=N^\beta,
\qquad
\frac9{16}+\eta_0\le\beta\le\frac7{12}-\eta_0
\]
for a fixed positive margin `eta_0`. Put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\]
Then

\[
\frac18<\lambda<\frac16,
\qquad
\frac13<\nu<\frac38,
\qquad
2\lambda<\nu.
\]

Route205 controls every fixed-margin factorization

\[
q=ab,
\qquad
N^{\lambda+\eta}\ll a\ll N^{\nu-\eta}.
\]
The unresolved physical moduli therefore consist of the strict structural giant-prime core plus endpoint/equality transition collars.

---

## 2. Exact transition-collar anatomy

Let `w=w(N)=o(1)` and assume, for all sufficiently large `N`,

\[
3w<\min\{\nu-\lambda,\nu-2\lambda\}.
\tag{2.1}
\]
Absorb the harmless dyadic `O(1/log N)` uncertainty in base-`N` exponents into `w`.

Suppose squarefree

\[
q\asymp N^{1/2}
\]
has at least one divisor exponent in `(lambda,nu)`, but every such divisor lies in

\[
(\lambda,\lambda+w]\cup[\nu-w,\nu).
\tag{2.2}
\]

### Theorem G527.A — exact iff anatomy

Condition (2.2) is equivalent to

\[
\boxed{
q=pr,
\qquad p\text{ prime and unique},
\qquad
\lambda\le\rho:=\log_Nr\le\lambda+w,
\qquad
\log_Np=\frac12-\rho\in[\nu-w,\nu].
}
\tag{2.3}
\]

Thus every genuine transition modulus is exactly a **near-giant prime times an arbitrary near-`lambda` cofactor**.

### Proof — forward direction

Complement a selected divisor if necessary and choose

\[
d\mid q,
\qquad
\log_Nd=\lambda+e,
\qquad
0\le e\le w.
\]
Put

\[
b=q/d,
\qquad
\log_Nb=\nu-e.
\]

For each prime `t|b` write `sigma=log_N t`. Then `dt|q` has exponent

\[
\lambda+e+\sigma.
\]
If

\[
w-e<\sigma<\nu-\lambda-w-e,
\]
then `dt` lies in the forbidden interior `(lambda+w,nu-w)`. Hence every prime factor of `b` is either

\[
\sigma\le w-e
\]
or

\[
\sigma\ge\nu-\lambda-w-e.
\]

Let `s` be the product of all small prime factors. If

\[
\log_Ns>w-e,
\]
then multiplying those small primes until first crossing `w-e` gives a divisor `c|s` with exponent in

\[
(w-e,2(w-e)].
\]
Then `dc` lies in `(lambda+w,nu-w)` by (2.1), contradiction. Therefore

\[
\log_Ns\le w-e.
\]

The remaining part of `b` must contain a large prime. There cannot be two, since two large primes would have total exponent exceeding `nu-e` by `nu>2lambda` and (2.1). Thus exactly one large prime `p` exists. Set

\[
r=ds.
\]
Then

\[
\lambda\le\log_Nr\le\lambda+w,
\]
and complementarity gives

\[
\log_Np=\frac12-\log_Nr\in[\nu-w,\nu].
\]
Uniqueness is automatic.

### Proof — converse

Suppose (2.3). Every divisor of `q=pr` is either `c|r` or `pc` with `c|r`.

If `c|r` has exponent larger than `lambda`, then

\[
c\le r\le N^{\lambda+w},
\]
so `c` lies in the lower collar.

If `pc<N^nu`, write `x=log_Nc`. Since

\[
\log_Np=\nu-(\rho-\lambda),
\]
we must have

\[
x<\rho-\lambda\le w,
\]
so `pc` lies in the upper collar `[nu-w,nu)`.

All other divisors lie outside `(lambda,nu)`. Hence (2.2) holds.

### Structural consequence

No further anatomy of `r` is forced. In particular `r` may be prime, semiprime, or have many small squarefree factors. This directly blocks any claimed **uniform** second-divisor selector or smooth-number deletion of the complete transition family.

---

## 3. Exact multiplicative endpoint parameter

Use the canonical factorization from Theorem G527.A and write

\[
r=N^\lambda Z,
\qquad
p\asymp N^\nu Z^{-1},
\qquad
Z=N^{o(1)}.
\tag{3.1}
\]

Orient Irving exactly as Route205:

\[
L=R\asymp r,
\qquad
M=G\asymp p,
\qquad
Q_{\rm Irving}=P=N^\beta.
\]

The two restored Route205 branches are

\[
P R G^{1/2}
\asymp
N^{2\beta-1/4}Z^{1/2},
\tag{3.2}
\]

\[
P^{1/2}R^{5/4}G^{3/2}
\asymp
N Z^{-1/4}.
\tag{3.3}
\]

Equivalently, if

\[
\rho=\lambda+\delta,
\qquad
Z=N^\delta,
\]
then Route205's exponent slopes are

\[
E_1=2\beta-\frac14+\frac\delta2,
\]

\[
\boxed{E_2=1-\frac\delta4.}
\tag{3.4}
\]

The first branch has fixed gap

\[
1-E_1(\lambda)
=\frac54-2\beta
>0
\tag{3.5}
\]
on every compact strict beta substrip. Hence only the second branch is genuinely endpoint-critical.

The exact collar gain is therefore

\[
\boxed{Z^{-1/4}.}
\tag{3.6}
\]

---

## 4. Prime-sensitive reopening of Irving's proof

Irving's printed no-maximum bilinear lemma gives

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}L^{5/4}M^{3/2}
\right)(aQ)^\epsilon.
\]

The printed `epsilon` is harmless for fixed-power margins but unusable when the only gain is `Z^{-1/4}` with `Z=(log N)^C`. G527 independently reopened the proof before unblinding and found that the special transition anatomy allows the critical branch to be rewritten with fixed logarithmic overhead.

### 4.1 Forced prime density

The large reciprocal variable is the unique giant prime

\[
p\sim G.
\]
Keep this support instead of enlarging it to all integers. Then

\[
\pi(2G)-\pi(G)\ll \frac G{\log G}.
\tag{4.1}
\]

In Irving's Cauchy expansion:

- the diagonal `p_1=p_2` count gains `1/log G`, hence after square root the first branch gains `1/sqrt(log G)`;
- the square-root Kloosterman term is summed over pairs of primes, so the pair count gains `(log G)^(-2)` and after square root the **critical second branch gains a full `1/log G`**.

Thus the prime-sensitive power/log skeleton is

\[
\boxed{
\frac{P R G^{1/2}}{(\log G)^{1/2}}
+
\frac{P^{1/2}R^{5/4}G^{3/2}}{\log G},
}
\tag{4.2}
\]
up to fixed divisor/logarithmic factors and fixed-power-smaller pieces.

No deep prime-pair distribution theorem is needed for the critical square-root branch; the cardinality bound (4.1) is enough. Gcd-type off-diagonal pieces are power-smaller and can be handled with the same divisor-moment bookkeeping below.

### 4.2 Grouped Vaughan coefficient

Route216/G484 gives, on each fixed material-frequency/gcd/smooth cell,

\[
\eta_n
=\sum_{d\ell k=n}\mu(d)\Lambda(\ell)c(k),
\]
with

\[
|\eta_n|\ll \tau_3(n)(\log N)^{O(1)}.
\tag{4.3}
\]
Therefore for some fixed `K_eta`,

\[
\sum_{n\sim P}|\eta_n|^2
\ll P(\log N)^{K_\eta}.
\tag{4.4}
\]

Irving's first outer Cauchy step can be rerun with this weighted modulus sequence. Replacing the unweighted `P^{1/2}` factor by the square root of (4.4) costs only a fixed polylogarithm.

### 4.3 Divisor factors stay inside averaging variables

The primary proof's incomplete Kloosterman and gcd estimates produce only fixed-order divisor functions. For every fixed `j,k`, standard divisor moments give

\[
\sum_{n\le X}\tau_k(n)^j
\ll X(\log X)^{C(j,k)}.
\tag{4.5}
\]

Because `p_1,p_2` are giant primes, their divisor multiplicity is bounded; the nonconstant divisor factors live on the freely summed cofactor `r` or the grouped modulus `n`, where (4.5) applies.

This replaces the relevant pointwise `X^epsilon` uses by a fixed power of `log N`.

---

## 5. Numerator-gcd hostile repair

This is the one place where G527 modifies G509's wording.

### 5.1 What G509 says

G509 states that the third source of the printed epsilon — Irving's final removal of coprimality with the fixed numerator — disappears on the primitive Route205 packet.

### 5.2 Why that sentence is too strong

Route216/G484 explicitly keeps **nonprimitive material numerator layers**. For `h!=0`, the fixed numerator is

\[
K=Nh,
\]
and Irving Lemma 3.2 is used precisely because it permits arbitrary integer numerator after decomposing common-factor states. Therefore one should not globally assert `(rp,K)=1` for every material frequency.

This is a wording/proof-ledger issue, not a failure of the collar estimate.

### 5.3 Correct critical-branch treatment

Irving removes numerator common factors by writing

\[
(l,K)=u,
\qquad l=uk,
\]
then

\[
(m,K/u)=v,
\qquad m=vj.
\]
The transformed lengths are

\[
L/u,
\qquad
M/v.
\]

For the **critical second branch**, the size term becomes

\[
Q^{1/2}(L/u)^{5/4}(M/v)^{3/2}
=
Q^{1/2}L^{5/4}M^{3/2}
\,u^{-5/4}v^{-3/2}.
\tag{5.1}
\]

Therefore summing all possible numerator-gcd states costs at most

\[
\sum_{u\ge1}u^{-5/4}
\sum_{v\ge1}v^{-3/2}
=
\zeta(5/4)\zeta(3/2)
<\infty.
\tag{5.2}
\]

This is stronger than a fixed polylogarithmic bound and is uniform in the fixed adversarial numerator `K=Nh`.

For the first branch one gets only

\[
u^{-1}v^{-1/2},
\]
whose unrestricted sum is not absolutely convergent. But that branch already has the fixed positive power gap (3.5), so the source's existing `K^{o(1)}`/divisor-bound treatment is harmless there. The endpoint theorem needs fixed-polylog precision only on the critical branch.

Thus **nonprimitive numerator layers do not obstruct the G509/Route223 collar deletion** even though they do not literally disappear.

This repair also avoids any hidden assumption about the divisor count of an adversarial `N`.

---

## 6. Fixed-polylog critical estimate

Combining:

- prime density on the giant reciprocal variable;
- the `eta_n` second moment (4.4);
- fixed divisor moments (4.5);
- summable numerator-gcd weights (5.2);
- the already-certified bounded conductor factor and material-frequency restoration of Route205/216;

one obtains, for some fixed constant `C_0`,

\[
\boxed{
\mathcal T_{\rm crit}(Z)
\ll
N Z^{-1/4}(\log N)^{C_0}
+N^{1-c_\beta},
}
\tag{6.1}
\]
for some fixed `c_beta>0` on every compact strict beta substrip.

If one tracks the forced prime factor in (4.2), its `1/log G` cancels the one positive Route125 lift logarithm on the critical branch; any remaining fixed bookkeeping is absorbed into `C_0`. The collar deletion itself is robust even under a more pessimistic log ledger: changing `C_0` only changes the final fixed collar exponent.

No `epsilon=epsilon(N)` is chosen. No nonuniform implied constant is hidden.

---

## 7. Genuine polylogarithmic collar deletion

From (6.1), if

\[
Z\ge(\log N)^{C_1}
\]
with

\[
\boxed{C_1=4(C_0+2)}
\tag{7.1}
\]
then

\[
N Z^{-1/4}(\log N)^{C_0}
\ll
\frac{N}{(\log N)^2}
=o\!\left(\frac N{\log N}\right).
\]

Hence the complete selected transition subfamily satisfying

\[
\boxed{
r\ge N^\lambda(\log N)^{C_1}}
\tag{7.2}
\]
is logarithmically negligible on the Route205/216 nonzero-frequency component.

Equivalently, since

\[
p\asymp N^\nu/Z,
\]
the same deletion can be read from the upper endpoint.

The corresponding exponent width is

\[
\delta
=\frac{\log Z}{\log N}
\asymp
\frac{\log\log N}{\log N},
\]
which is a genuine multiplicative polylog collar and is much thinner than the earlier coarse `1/loglog N` proof-level shoulder.

---

## 8. Exact survivors

G527 confirms that the following must remain separate.

### 8.1 Strict structural core

The family

\[
p\ge N^\nu,
\qquad
r\le N^\lambda
\]
may have no divisor in the Route205 open window. It belongs to the Route205/216 structural giant-prime core and is not deleted by the transition-collar argument.

### 8.2 Exact equality

At

\[
\rho=\lambda,
\qquad
Z=1,
\]
the critical branch has raw power size exactly `N`. No power saving is available.

The forced giant-prime density improves the log ledger, but current source-level bounds do not establish the required

\[
o(N/\log N)
\]
at equality. Equality remains live.

### 8.3 Bounded-polylog inner collar

For

\[
1<Z<(\log N)^{C_1},
\]
the available factor `Z^{-1/4}` is only a bounded log power and need not dominate the full fixed logarithmic bookkeeping. This entire inner collar remains open.

Thus the certified transition nucleus after G527 is

\[
\boxed{
q=pr,
\qquad
p=N^{\nu+O((\log\log N)/\log N)}\text{ prime},
\qquad
1\le \frac r{N^\lambda}\le(\log N)^{C_1},
}
\tag{8.1}
\]
with exact equality explicitly retained.

---

## 9. Sharp next theorem target

A sufficient post-restoration input for the remaining inner collar is any estimate

\[
\boxed{
\mathcal T_{\rm inner}(Z)
\ll
\frac{N Z^{-1/4}}{(\log N)^{1+\eta}}
}
\tag{9.1}
\]
for some fixed `eta>0`, uniformly for

\[
1\le Z\le(\log N)^{C_1}.
\]

At equality `Z=1`, (9.1) is already `o(N/log N)`.

This is only a **logarithmic** strengthening of the certified critical architecture, not a new fixed-power theorem.

The missing gain must survive before coefficient-blind Cauchy destroys the signed cofactor structure. Plausible theorem interfaces remain a signed reciprocal-Mobius estimate or a centered prime-times-cofactor dispersion estimate; no such theorem is proved here.

---

## 10. Blind comparison with G509 / Route223

The frozen blind G527 provisional and the later-unblinded G509 result agree as follows.

| Claim | Blind G527 | G509 / Route223 | Final G527 audit |
|---|---|---|---|
| unique near-giant prime forced | independently proved | proved | **PASS** |
| near-`lambda` cofactor arbitrary | independently proved | proved via converse | **PASS** |
| critical slope `Z^(-1/4)` | independently derived | same | **PASS** |
| fixed-polylog Irving overhead | independently derived qualitatively | explicit prime-sensitive reproof | **PASS** |
| prime critical branch gains `1/log G` | anticipated but not needed in frozen proof | explicit | **source-checked PASS** |
| delete `r>=N^lambda log^C N` | independently derived | same | **PASS** |
| equality / bounded-polylog inner collar survives | independently retained | same | **PASS** |
| numerator gcd layers disappear | not assumed | asserted in G509 wording | **REPAIR: they need not disappear; critical gcd-layer sum is absolutely convergent by (5.2)** |
| Goldbach closed | no | no | **OPEN** |

The numerator-gcd repair strengthens rather than weakens the duplicate gate: the positive collar theorem no longer depends on a primitive-numerator shortcut.

---

## 11. Certification status

G527 is the dedicated blind hostile duplicate requested by Route223/Route227.

Accordingly, within the exact scope below, the transition-polylog-collar result is now independently duplicated:

- fixed adversarial `N`;
- fixed compact `9/16<beta<7/12` substrip;
- primitive squarefree residual-free U1 atom;
- complete grouped asymmetric-Vaughan `B` packet as in Route216;
- nonzero material frequencies only, with zero mode left globally to Route135/216;
- exact physical one-count modulus selector and Mobius sign retained until Irving's absolute estimate;
- fixed logarithmic/divisor families restored;
- strict equality not included by continuity.

Therefore G527 supports promotion of Route223's core statement to

**HOSTILE-CERTIFIED TRANSITION-POLYLOG-COLLAR COMPONENT THEOREM, with the numerator-gcd wording repair of Section 5.**

It remains a component theorem, not a whole-U1 or Goldbach theorem.

---

## 12. Reproducibility and provenance

### Blind sources read before provisional freeze

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`;
- `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`;
- Route200/125 only for inherited scale and frequency normalization;
- primary A. J. Irving TeX from `outputs/G506/sources/irving_kloost_paper2.tex`.

### Blind freeze

`outputs/G527/PROVISIONAL.md`

SHA-256:

`193DD9465BBCF6AE49D26E524AE9E211DFE05246D94B120B19DFE4E2DCA2730F`

The file was marked read-only before any blinded sibling/synthesis was opened.

### Post-freeze comparison sources

- `outputs/G509/RESULT.md`;
- `outputs/G509/TRACE.md`;
- `synthesis/PARENT_ROUTE_223_candidate_U1_transition_polylog_collar.md`;
- `synthesis/PARENT_ROUTE_227_reopened_wave19_live_frontier.md`;
- `outputs/G483/RESULT.md` for Irving numerator-gcd source audit;
- `outputs/G484/RESULT.md` for full grouped Vaughan coefficient and arbitrary-numerator restoration.

### Finite sanity check

Before unblinding, a discretized exponent-partition stress test was run at representative beta values `0.565`, `0.575`, `0.58`. It found thousands of central-free configurations and zero violations of the unique near-giant-prime classification. The process exceeded the tool's nominal timeout after printing its completed counts; no finite computation is used as proof.

No Lean/lake command was run. No push was performed.

---

## Final bottom line

The shrinking Route205 transition collar is now independently duplicated at proof level:

\[
\boxed{
q=pr,
\quad p\text{ unique prime near }N^\nu,
\quad r\text{ arbitrary near }N^\lambda.
}
\]

On the canonical parameter

\[
Z=r/N^\lambda,
\]
the critical Route205 branch is exactly

\[
\boxed{N Z^{-1/4}.}
\]

The forced prime support and average divisor moments convert the critical proof overhead to a fixed polylogarithm. Arbitrary material-numerator gcd layers do not invalidate this: their critical-branch weights are absolutely summable after Irving's own gcd decomposition.

Therefore, for sufficiently large fixed `C`,

\[
\boxed{
r\ge N^\lambda(\log N)^C
}
\]
is deleted from the Route205/216 transition component, while

\[
\boxed{
1\le r/N^\lambda\le(\log N)^C
}
\]
and exact equality remain live.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
