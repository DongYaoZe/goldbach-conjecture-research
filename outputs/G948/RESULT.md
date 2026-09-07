# G948 RESULT — subpower target-gcd tail deletion for the fixed-target H4 parity core

Date: 2026-09-01
Task: `G948`
Durable session: `s_20fd0e768c14aa6c9dacfcff`

## Executive verdict

\[
\boxed{\textbf{NEW GENUINE ARBITRARY-LOG H4 COMPONENT DELETION; THE CORE PARITY WALL REMAINS OPEN.}}
\]

G948 obtains a real fixed-target deletion on a previously live ordinary-H4 target-gcd sector.  The gain is not produced by target averaging, a fresh Möbius cancellation, or a spectral square-root trick.  It comes from combining two already-frozen structural facts that had not previously been used as a tail theorem:

1. G612 gives the **absolute per-state physical envelope**
   \[
   |T_{\tau;d,e}|\ll \frac{Y}{de}L^{O(1)},
   \qquad L:=\log N,
   \tag{948.1}
   \]
   uniformly on the material H4 Fourier range;
2. G672 proves that the reciprocal factor `1/(de)` is the true one-count target-state mass and must be preserved through restoration.

Let

\[
q:=de,
\qquad \ell:=\log L.
\]

For every requested final precision `A>0`, there is a fixed constant `D_A>0` such that, with

\[
\boxed{
H_A:=\exp\!\bigl(D_A(\log\log N)^2\bigr),
}
\tag{948.2}
\]

the complete maintained balanced H4 contribution from all legal target-gcd states satisfying

\[
\boxed{de\ge H_A}
\tag{948.3}
\]

is

\[
\boxed{
O_A\!\left(XY(\log N)^{-A}\right).
}
\tag{948.4}
\]

This is strictly stronger, in target-gcd range, than the old G612/G672 fixed-power deletion `de\ge Y^{\eta_g}`.  On every strict macroscopic cell `Y=N^{\delta+o(1)}` and every fixed `\eta_g>0`,

\[
H_A=N^{o(1)}<Y^{\eta_g}
\]

for all sufficiently large `N`.  Hence the whole previously live collar

\[
\boxed{
H_A\le de<Y^{\eta_g}
}
\tag{948.5}
\]

is now arbitrary-log negligible whenever it is physically populated.

The proof is elementary and sign-safe.  Legal `(d,e)` states are a subset of disjoint squarefree assignments of target primes to `d`, to `e`, or to neither.  For any `0<\theta\le1/2` and `H\ge1`,

\[
\boxed{
\sum_{\substack{\text{legal }(d,e)\\de\ge H}}
\frac1{de}
\le
H^{-\theta}
\prod_{p\mid c}\left(1+2p^{-1+\theta}\right).
}
\tag{948.6}
\]

Here `c` is the fixed physical row target.  Since every H4 row target is polynomially bounded in `N`, say `|c|\le N^{C_c}` with fixed `C_c`, choosing

\[
\theta=1/\ell
\]

gives the uniform bound

\[
\boxed{
\sum_{\substack{\text{legal }(d,e)\\de\ge H}}
\frac1{de}
\ll_{C_c}
L^{30}H^{-1/\ell}.
}
\tag{948.7}
\]

The exponent `30` is deliberately coarse; any fixed exponent larger than `4e^2` is enough in the elementary proof below.  Substituting `H=H_A` gives

\[
H_A^{-1/\ell}=L^{-D_A}.
\tag{948.8}
\]

After the fixed material-`\tau`, tensor, factor-cell and outer-one-count logarithmic budgets are restored, choosing `D_A` with enough spare logarithms proves (948.4).

No physical Möbius, kappa, root-number, exceptional-character, or Walsh sign is used in this deletion.  Therefore every such sign remains available on the surviving small-`q` core.

The resulting ordinary-H4 target-gcd survivor can be sharpened from G672 to

\[
\boxed{
 de<H_A,
 \qquad
 \frac d e<
 \frac{E_0^2}{Y}
 \left(\log\frac{Y}{de}\right)^{2B},
}
\tag{948.9}
\]

with the exact G672/G619 squarefree, target-sieve, gcd, localizer and one-count selectors retained.  The analytic `h_\tau(1)` face remains independently deleted as in G672; G948 does not reinterpret it as a literal `(d,e)` condition.

Combining (948.9) with the frozen G885/G947 Walsh anatomy gives a sharper parity-wall decomposition.  The `q=1` master lattice is untouched.  For `q>1`, only the subpower collar

\[
1<q< H_A
\tag{948.10}
\]

remains.  In particular G947's sharp prime-transfer obstruction now needs to be solved only for physical prime target-gcd states

\[
p<H_A.
\tag{948.11}
\]

This is still a genuine obstruction because `p=2` can occur.  The exact center identity is

\[
\boxed{
\sum_{e\mid q}\mu(e)\log(e k_2)
=
\mathbf 1_{q=1}\log k_2-\Lambda(q)
}
\tag{948.12}
\]

for squarefree `q`.  Thus the lowest Walsh layers are exactly `q=1` and prime `q=p`; no amount of large-`q` tail deletion removes them.

Accordingly G948 does **not** close H4.  The minimum remaining ordinary-H4 parity theorem has two genuinely different gates:

1. a fixed-master reflection theorem on `q=1`;
2. a fixed-target prime-transfer commutator theorem on `q=p<H_A`, followed by the higher-Walsh material-frequency remainder for composite `1<q<H_A`.

The new result is nevertheless a genuine fixed-log component theorem: it removes a subpower-width target-gcd collar that was still present in the G672/G885/G947 frontier.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen dependency gate and scope

The positive project inputs were verified read-only and SHA-256-valid before use:

```text
G609  40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364
G612  6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe
G619  3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67
G672  60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966
G729  61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370
G834  48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b
G885  6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449
G947  d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27
```

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`10a6d8a9a904de0e9762dd72df58bf01eee69cb6ddf774a54891bd439f992dca`.

G943 and G945 were inspected as later frozen sibling evidence while G948 was in progress, but no theorem from those exceptional-branch tasks is needed for the proof of (948.4).  G948's positive theorem is confined to the ordinary balanced target-gcd H4 packet downstream of G612/G672 and then integrated with the ordinary G885/G947 frontier.

No external theorem is used positively in the new G948 estimate.  All new analytic content below is elementary Rankin/Euler-product bookkeeping applied to frozen project envelopes.  Hence there is no new external corrected/withdrawn-status dependency.

The Goldbach target `N` remains one fixed sufficiently large adversarial even integer throughout.  No target average is introduced.

---

## 2. Exact per-state absolute envelope

G612's target-gcd descent writes

\[
E=dE_1,
\qquad
k=e k_2,
\qquad
n=de\,n_2,
\qquad
c=de\,c_2,
\tag{948.13}
\]

with `(d,e)=1`, squarefree physical support and reduced equation

\[
k_2E_1+an_2=c_2.
\tag{948.14}
\]

The exact surviving sign is

\[
\mu(e)\mu(E_1)\mu(n_2),
\tag{948.15}
\]

up to the inherited outer physical signs.  The two `mu(d)` copies have already become `mu(d)^2=1` and are spent.

For one material Fourier frequency and one physical state, G612 proves absolutely

\[
\boxed{
|T_{\tau;d,e}|
\ll \frac{Y}{de}L^{C_T}
}
\tag{948.16}
\]

for one fixed logarithmic exponent `C_T` determined by the legal smooth cell budget.  The proof counts `O(K/e)` values of `k_2` and a solution interval of length at most `Y/(dK)`; it uses no Möbius cancellation.

G609/G672 then show that:

- the outer `u` family has natural one-count length `X`;
- `g=(Bu,C)` is deterministic and is not an independent divisor family;
- factor/tensor/localizer restoration costs only a fixed power of `L`;
- the material band has length `O(L^D)` for fixed `D` after the requested final precision is chosen;
- the central and far Fourier bands are already arbitrary-log negligible.

Therefore, after fixing the usual G609 material parameters for a requested final precision, there exists one fixed exponent `C_phys` such that any target-state subfamily `\mathcal Q` satisfies the positive majorant

\[
\boxed{
|\mathcal H(\mathcal Q)|
\ll
XY L^{C_{\rm phys}}
\sum_{(d,e)\in\mathcal Q}\frac1{de}
+O_A(XY L^{-A}),
}
\tag{948.17}
\]

where the displayed `O_A` contains the already-certified central/far Fourier errors.  No sign is used in (948.17).

**Classification:** frozen proved envelope + exact legal restoration.

---

## 3. G948-A: reciprocal two-assignment tail lemma

Let `c` be a nonzero integer.  Let `\mathcal S(c)` be any subset of pairs `(d,e)` such that

\[
d,e\text{ are squarefree},
\qquad (d,e)=1,
\qquad de\mid\operatorname{rad}(c).
\tag{948.18}
\]

These conditions contain the legal G672 target states.

### Lemma G948-A

For every `H\ge1` and every `0<\theta\le1/2`,

\[
\boxed{
\sum_{\substack{(d,e)\in\mathcal S(c)\\de\ge H}}
\frac1{de}
\le
H^{-\theta}
\prod_{p\mid c}\left(1+2p^{-1+\theta}\right).
}
\tag{948.19}
\]

### Proof

For `de\ge H`,

\[
\frac1{de}
\le
H^{-\theta}(de)^{-1+\theta}.
\]

Enlarge the legal family to **all** disjoint squarefree assignments of every prime `p\mid c` to one of three states: neither, `d`, or `e`.  The weighted sum then factors prime by prime.  The three local weights are

\[
1,
\qquad p^{-1+\theta},
\qquad p^{-1+\theta},
\]

so the complete Euler product is exactly

\[
\prod_{p\mid c}(1+2p^{-1+\theta}).
\]

This proves (948.19).  No arithmetic sign is used.  \(\square\)

**Classification:** `new proved_lemma`.

---

## 4. Fixed-log form of the tail lemma

Assume the physical row target satisfies

\[
|c|\le N^{C_c}
\tag{948.20}
\]

for one fixed polynomial exponent `C_c`.  This is the maintained G672 situation.

Put

\[
L=\log N,
\qquad
\ell=\log L,
\qquad
\theta=1/\ell,
\tag{948.21}
\]

for sufficiently large `N`, so `\theta\le1/2`.

Using `\log(1+x)\le x`,

\[
\log\prod_{p\mid c}(1+2p^{-1+\theta})
\le
2\sum_{p\mid c}p^{-1+\theta}.
\tag{948.22}
\]

Split the prime divisors at `p=L^2`.

### Small target primes

For `p\le L^2`,

\[
p^\theta\le (L^2)^{1/\ell}=e^2.
\]

Hence

\[
2\sum_{\substack{p\mid c\\p\le L^2}}p^{-1+\theta}
\le
2e^2\sum_{n\le L^2}\frac1n
\le
2e^2(1+2\ell).
\tag{948.23}
\]

### Large target primes

For `p>L^2` and `\theta\le1/2`,

\[
p^{-1+\theta}\le p^{-1/2}<L^{-1}.
\]

The number of such prime divisors is at most

\[
\frac{\log|c|}{\log(L^2)}
\le
\frac{C_cL}{2\ell}.
\]

Therefore

\[
2\sum_{\substack{p\mid c\\p>L^2}}p^{-1+\theta}
\le
\frac{C_c}{\ell}.
\tag{948.24}
\]

Combining (948.22)--(948.24),

\[
\prod_{p\mid c}(1+2p^{-1+1/\ell})
\ll_{C_c}
L^{4e^2}
\ll_{C_c}L^{30}.
\tag{948.25}
\]

Thus G948-A yields

\[
\boxed{
\sum_{\substack{\text{legal }(d,e)\\de\ge H}}
\frac1{de}
\ll_{C_c}
L^{30}H^{-1/\ell}.
}
\tag{948.26}
\]

This is the precise fixed-log target-gcd tail estimate.

**Classification:** `new proved_lemma`, elementary.

---

## 5. G948-B: arbitrary-log subpower target-gcd deletion

Fix the requested final `A>0` and first choose the usual G609 material Fourier/localizer parameters.  Let `C_phys` be the resulting fixed exponent in (948.17).

Choose any fixed

\[
D_A>A+C_{\rm phys}+35
\tag{948.27}
\]

and define `H_A` by (948.2).  Since

\[
H_A^{-1/\ell}
=\exp(-D_A\ell)
=L^{-D_A},
\]

(948.17) and (948.26) give

\[
\begin{aligned}
|\mathcal H_{de\ge H_A}^{\rm mat}|
&\ll
XYL^{C_{\rm phys}+30-D_A}\\
&\ll_A
XYL^{-A-5}.
\end{aligned}
\tag{948.28}
\]

Adding the already-certified central/far Fourier errors gives

\[
\boxed{
\mathcal H_{de\ge H_A}
=O_A(XY L^{-A}).
}
\tag{948.29}
\]

This is Theorem G948-B.

### Sign chronology

The proof restricts to `de\ge H_A` and then takes absolute values.  It never invokes cancellation from

\[
\mu(e),\quad \mu(E_1),\quad \mu(n_2),
\]

or from the inherited outer `\mu(u)`, `\mu(g)`, kappa/orientation/root-number or Walsh signs.  Therefore none of these signs is spent and then reused.

**Classification:** `new proved component theorem`.

---

## 6. Strict improvement over the old large-target-gcd cutoff

G612/G672 previously deleted

\[
de\ge Y^{\eta_g}
\tag{948.30}
\]

for any fixed `\eta_g>0`, using the fixed-power scale `Y=N^{\delta+o(1)}` to absorb an `N^{o(1)}` state count.

G948-B instead works at logarithmic precision using the actual reciprocal target-state mass.  Since

\[
\log H_A=D_A(\log\log N)^2=o(\log Y),
\]

one has

\[
H_A<Y^{\eta_g}
\]

for every fixed `\eta_g>0` and all sufficiently large `N`.

Therefore the range (948.5) was not covered by the old large-`de` theorem and is genuinely new.  The statement is conditional only on physical population: if the fixed target has no legal divisor state in that collar, the theorem is vacuous there; if it does, the complete collar is arbitrary-log negligible.

---

## 7. Integration with the G672 ratio survivor

G672's hostile-certified target-sieved ratio deletion leaves only states satisfying

\[
\frac d e<
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}
\tag{948.31}
\]

in addition to its old large-`de` cutoff.

Because G948-B is a positive absolute deletion independent of the ratio theorem, the two reductions may be intersected without double-spending a sign.  Hence the ordinary target-gcd survivor can be sharpened to (948.9):

\[
 de<H_A,
 \qquad
 d/e<\frac{E_0^2}{Y}
 \left(\log\frac{Y}{de}\right)^{2B}.
\]

All exact G672/G619 selectors and the two residual Möbius signs remain attached.

The Route302 `h_\tau(1)` analytic-face deletion is also compatible at the aggregate level, exactly under G672's existing non-commutation guardrail.  G948 does not turn it into a false literal divisor predicate.

---

## 8. Integration with fixed-master reflection and top-Walsh structure

Frozen G834/G885 write the ordinary-H4 target-gcd family at one fixed adversarial master target and identify `\mu(e)` as the top Walsh character on the `d/e` assignment cube.

G948-B deletes every Walsh block with

\[
q=de\ge H_A
\]

**before** any Walsh sign is used.  Therefore G885's Gate B need only be solved on

\[
1<q<H_A.
\tag{948.32}
\]

The `q=1` master lattice is untouched, exactly as G885 warns.

G947 further shows that a prime divisor toggle acts by

\[
T_p:(k,E,n)\mapsto(pk,E/p,n)
\]

and that the smallest nontrivial Walsh cube `q=p` has a nonzero central logarithmic term.  The elementary identity (948.12) makes this especially transparent.  For squarefree `q>1`,

\[
\sum_{e\mid q}\mu(e)=0,
\qquad
\sum_{e\mid q}\mu(e)\log e=-\Lambda(q),
\]

so only prime `q=p` survives at the exact center.  After G948-B these primes satisfy `p<H_A`, but `p=2` remains possible.  Thus the tail theorem narrows the prime-transfer problem; it does not solve it.

The sharp ordinary parity frontier after G948 is therefore:

\[
\boxed{
\begin{array}{ll}
\mathbf{Q0}:&q=1\text{ fixed-master reflection autocorrelation};\\
\mathbf{Q1}:&q=p<H_A\text{ physical prime-transfer commutator};\\
\mathbf{Q\ge2}:&1<q<H_A,\ \omega(q)\ge2,\text{ higher-Walsh material-frequency remainder}.
\end{array}}
\tag{948.33}
\]

No current frozen theorem gives the required fixed logarithm on all three pieces.

---

## 9. Why discriminant/spectral repackaging does not upgrade this to a full parity break

G948's positive theorem is deliberately independent of the quadratic-discriminant/Salié/theta route.  The ordinary q-tail is removed before any such transform is needed.

The unresolved `q=1` and small-`q` master-reflection packets are still the same fixed-target arithmetic objects isolated by G729/G834/G885.  A coordinate change to a square-discriminant or spectral root variable would need a new coefficient-specific theorem; the q-tail estimate supplies no such theorem and does not claim one.

Similarly, G947's prime-transfer obstruction is a genuine first-order physical commutator, not a large-`q` counting artifact.  The subpower cutoff (948.32) therefore cannot by itself be iterated into H4 closure.

This is why G948 is a **component breakthrough**, not a proof of Goldbach.

---

## 10. Sharp successor theorem

After G948, a minimal ordinary-H4 theorem package can be stated as follows.

### Gate A — fixed-master `q=1`

Prove for some fixed `\delta>0` the G885 master-lattice estimate

\[
|\mathcal H_1|
\ll
\mathfrak S_1L^{-\delta}.
\tag{948.34}
\]

### Gate B1 — small-prime transfer

For the complete physical prime target-gcd family

\[
p\mid c,
\qquad p<H_A,
\]

prove G947's sign-preserving first-order commutator estimate, including exact cell-boundary states,

\[
\boxed{
\sum_{p<H_A}
\sum_{\omega\in\Omega_p^{\rm match}}
\bigl(\mathcal A_\omega-\mathcal A_{T_p\omega}\bigr)
+\mathcal B_{\rm boundary}
\ll
\mathfrak S_{\rm prime}L^{-\delta}.
}
\tag{948.35}
\]

### Gate B2 — composite small-q Walsh remainder

For `1<q<H_A` with `\omega(q)\ge2`, exploit the exact G947 Walsh-Fourier factors together with the actual integrated ratio kernel and prove a fixed logarithm after all physical localizers are restored.

G948-B has removed the entire complementary `q\ge H_A` family, so no theorem is needed there.

**Status:** Gates A, B1 and B2 remain open.

---

## 11. Diagnostics

`outputs/G948/CHECKER.py` is standard-library only.  It checks:

1. exact enumeration of the three-way disjoint `(d,e)` assignment Euler product at exponent `1`;
2. the Rankin tail inequality (948.19) over many finite squarefree target examples;
3. the conversion
   \[
   H=\exp(D\ell^2)\Longrightarrow H^{-1/\ell}=L^{-D};
   \]
4. the exact center identity (948.12) on squarefree `q`.

Finite diagnostics are only checks of the algebra.  The asymptotic theorem is proved in Sections 2--5.

---

## 12. Claim ledger

| Claim | G948 status |
|---|---|
| G612 absolute per-state `Y/(de)` envelope | **frozen proved input** |
| G672 reciprocal target-state restoration | **frozen proved input** |
| legal target states are a subset of three-way squarefree prime assignments | **frozen exact input** |
| reciprocal tail lemma (948.19) | **NEW PROVED LEMMA** |
| fixed-log tail bound (948.26) | **NEW PROVED LEMMA** |
| `de>=exp(D_A(loglog N)^2)` arbitrary-log negligible | **NEW PROVED COMPONENT THEOREM** |
| old `de>=Y^eta` cutoff is the sharpest target-gcd deletion | **NO; strictly improved** |
| new survivor may impose `de<H_A` | **PROVED INTEGRATED REDUCTION** |
| tail theorem spends `mu(e)` / Walsh sign | **NO** |
| tail theorem spends residual two-Möbius signs | **NO** |
| tail theorem uses target averaging | **NO** |
| q=1 master lattice deleted | **NO / OPEN** |
| prime q=p commutator deleted | **NO / OPEN** |
| all `1<q<H_A`, `omega(q)>=2` deleted | **NO / OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G948 subpower target-gcd tail theorem.**  On the maintained strict macroscopic balanced H4 packet at one fixed adversarial even target, retain the exact G612/G672 target-gcd descent `q=de`.  G612 gives the absolute state envelope `Y/(de)` before any Möbius/Walsh cancellation, and G672 proves that `1/(de)` is the true reciprocal target-state mass.  For legal disjoint squarefree target assignments, Rankin gives `sum_{de>=H}1/(de) <= H^-theta prod_{p|c}(1+2p^(-1+theta))`.  With `theta=1/loglog N`, the Euler product is `<< (log N)^30` for polynomial-size row target `c`.  Therefore for every requested `A`, choosing `H_A=exp(D_A(loglog N)^2)` with sufficiently large fixed `D_A` makes the complete family `de>=H_A` contribute `O_A(XY log^-A N)` after the fixed material-frequency, tensor/localizer and outer-one-count restoration.  No physical sign is spent.  Since `H_A=N^o(1)`, this strictly enlarges the old G672 large-target-gcd deletion from `de>=Y^eta` down to a subpower threshold.  The ordinary target-gcd survivor is now `de<H_A` together with G672's ratio inequality.  In the G885/G947 fixed-master/Walsh frontier, Gate B only remains for `1<q<H_A`; the q=1 master lattice and small-prime `q=p` first-order transfer commutator remain genuine parity walls.  H4 and binary Goldbach remain open.

\[
\boxed{\textbf{G948: genuine arbitrary-log H4 component deletion; Goldbach remains OPEN.}}
\]
