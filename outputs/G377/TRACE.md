# G377 TRACE — blind proof-level audit of FS/Vaughan joint prime × signed-kappa lower-prime component

Date: 2026-08-30
Durable child: `goldbach-g377-260830`
Logical session: `s_7caf5bc822d9e77736f02634`
Session run: `r_fda161685e3f044ecb81dde1`

## 0. Isolation / scope

Read first:

- `tasks/G377.md`;
- `00_RESEARCH_PROTOCOL.md`;
- authorized parent interfaces Routes125, 135, 139, 143, 146;
- authorized child evidence G349 and G355;
- the primary Fouvry–Shparlinski 2011 paper cached under G355.

Per the blind instruction, I did **not** read `outputs/G366/RESULT.md` or `outputs/G366/TRACE.md` before freezing this child's result. I only confirmed that those filenames exist; their contents were not opened.

No Lean/lake. No push. All project writes are confined to `outputs/G377`.

Goldbach remains OPEN.

## 1. Exact target reconstructed from Route139/146

Work in the primitive squarefree lower-prime layer after the Route139 gcd and square-part extraction:

\[
A=N^\alpha,\qquad Q=A=N^\alpha,
\qquad M=N^\beta,
\]

and in the root geometry eventually `alpha=1/2`. Write the peeled genuine prime and residual squarefree factor as

\[
p\asymp P=N^\tau,\qquad r\asymp R=N^\rho,
\qquad PR\asymp M,
\]
so

\[
\boxed{\rho=\beta-\tau.}
\tag{377.1}
\]

In this primitive layer `g=h=v=1`, `q=a`, `(q,rp)=1`, and the nonzero Route125 Poisson phase is

\[
e_q(K_j\overline{rp}),\qquad K_j=Nj.
\tag{377.2}
\]

The exact squarefree prime peel is

\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p,
\qquad \kappa=\mu*\mu,
\tag{377.3}
\]
with `u=rp`, `r` squarefree and `p\nmid r`. Thus a separated dyadic tensor mode of the Route146 target is schematically

\[
\mathcal T_j=
\sum_{q\sim Q}^{\rm sq.free}\mu(q)c_q
\sum_{p\sim P}^{\rm prime} c_p
\sum_{\substack{r\sim R\\r\ {
m sq.free}\\p\nmid r}}
\kappa(r)c_r\,e_q(K_j\overline{rp}),
\tag{377.4}
\]
where all displayed `c_*` have modulus at most a fixed polylogarithmic factor after the already-certified smooth/Mellin separation. Mellin phases have modulus one.

The Route125 nonzero Poisson prefactor is `N/(AM)` in this primitive layer and the material frequency length is

\[
H\asymp AM/N.
\]
For `H>=1`, summing the `j` family and multiplying by the prefactor cancels at power scale. In the root H5 region `alpha=1/2`, `beta>1/2`, this is the relevant branch. Consequently all exponents below are the final physical exponents after the usual Route125 frequency ledger.

## 2. Primary Fouvry–Shparlinski source audit

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314, DOI `10.4064/aa150-3-5`.

Cached PDF:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

The relevant proof-level source is earlier than Theorem 3.3 itself.

### 2.1 Lemma 2.3, printed p.294

For Cayley's reciprocal congruence count `J_K(q)`, the paper proves

\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
\tag{377.5}
\]

This is the averaging input used below.

### 2.2 Lemma 2.4, printed pp.294–295

The paper defines the double reciprocal sum

\[
S(a,q,\gamma,L,M,(M_\ell))
:=\sum_{\substack{1\le\ell\le L\\(\ell,q)=1}}
\left|\sum_{\substack{1\le m\le M_\ell\\(m,q)=1}}
\gamma_m e_q(a\overline{\ell m})\right|,
\tag{377.6}
\]
where `(a,q)=1`, `L,M<=q`, `M_ell<=M`, and **gamma is an arbitrary finite complex coefficient sequence**, entering only through its `l-infinity` norm.

Lemma 2.4 gives

\[
S\ll \|\gamma\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
\tag{377.7}
\]

This is the decisive interface: a signed residual coefficient is legal **inside the inner m-sum before the absolute value**.

### 2.3 Corollary 2.6, printed pp.295–296

Using the third branch of Lemma 2.4 plus Lemma 2.3 and Hölder, Fouvry–Shparlinski state

\[
\sum_{q\sim Q}\max_{(a,q)=1}
S(a,q,\gamma,L,M,(M_\ell))
\ll \|\gamma\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right),
\tag{377.8}
\]
for `L,M<=Q`.

Immediately after this corollary the authors explicitly note that they formulated it only in a convenient form and that using the **full power of Lemma 2.4** gives further estimates. G377 uses exactly one such companion estimate below, derived from the second branch of (377.7) by the same one-line Hölder argument.

### 2.4 Theorem 3.3 / Vaughan location, printed pp.301–303

Theorem 3.3 states

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
\qquad 1\le x\le Q^{3/2}.
\tag{377.9}
\]

But its proof first defines

\[
\Sigma=\sum_{q\sim Q}\max_{(a,q)=1}|\widetilde S_q(a;x)|
\tag{377.10}
\]
**before** Vaughan decomposition. It then chooses

\[
\boxed{U=Q^{1/2},\qquad V=x^{1/2}Q^{-1/4}}
\tag{377.11}
\]
with `UV=x^(1/2)Q^(1/4)`, and decomposes into `W1+W2+W3+W4`.

Hence a black-box reading of Theorem 3.3 cannot retain the sign of an additional residual `kappa(r)` family placed outside the prime sum: the theorem-level absolute value has already destroyed that interaction before Vaughan is used.

The positive G377 attachment therefore occurs **one layer earlier**, at Lemma 2.4/Corollary 2.6. This is not the claim “Theorem 3.3 already contains kappa(r)”; it is a new legal application of the primary pre-Vaughan double-sum engine.

Also note that Theorem 3.3's proof only needs Vaughan nontrivially after reducing to `x>=Q^(3/4)`. The direct Lemma-2.4 attachment below has no such lower-prime restriction, which is why it reaches substantially below the theorem-3.3 prime scale.

## 3. Put the signed residual kappa in the legal inner coefficient

Remove the condition `p\nmid r` temporarily and define

\[
\gamma_r
:=1_{r\sim R}\,1_{r\text{ squarefree}}\,\kappa(r)w(r/R)(r/R)^{it_r}.
\tag{377.12}
\]

For squarefree `r`,

\[
|\kappa(r)|=2^{\omega(r)}\le\tau(r),
\]
so for every fixed `epsilon>0`, uniformly on `r\asymp R`,

\[
\|\gamma\|_\infty\ll_\varepsilon R^\varepsilon(\log N)^{O(1)}.
\tag{377.13}
\]

Inside every fixed-margin cell below, `R<=Q`, so this is absorbed into the source `Q^epsilon` loss.

For a fixed primitive `j`-sector, `(K_j,q)=1`. Take absolute values only after the signed r-sum:

\[
|\mathcal T_j^*|
\le (\log N)^{O(1)}
\sum_{q\sim Q}\max_{(a,q)=1}
\sum_{p\sim P}^{\rm prime}
\left|\sum_{r\sim R}\gamma_r e_q(a\overline{pr})\right|.
\tag{377.14}
\]

Now enlarge the outer prime set to all integers `ell<=2P` coprime to q. This loses prime cancellation, but not a power-sized family beyond the already-present outer length. For fixed power margin, `2P,2R<=Q`, so (377.14) is bounded by the Fouvry–Shparlinski double sum (377.6) with

\[
\boxed{L\asymp P,\qquad M\asymp R,\qquad \gamma_m=\kappa(m)1_{m\rm\ sq.free}\times(\text{smooth Mellin mode}).}
\tag{377.15}
\]

Thus the signed `kappa(r)` stays **inside** the inner sum to which the reciprocal-sum cancellation applies.

No Vaughan identity is required in this successful route. The outer variable is allowed to be all integers, so prime powers are not introduced at all.

## 4. First joint bound: the published Corollary 2.6 orientation

Insert `L=P`, `M=R` into (377.8):

\[
\mathcal T_j^*
\ll N^{o(1)}
\left(Q^{5/4}P^{1/2}R^{3/4}+QPR^{3/4}\right).
\tag{377.16}
\]

Write `Q=N^alpha`, `P=N^tau`, `R=N^(beta-tau)`. The two powers are

\[
\boxed{
E_{3,1}=\frac54\alpha+\frac34\beta-\frac14\tau,
\qquad
E_{3,2}=\alpha+\frac34\beta+\frac14\tau.
}
\tag{377.17}
\]

Thus this branch is power-saving precisely when, with fixed margin,

\[
\boxed{
5\alpha+3\beta-4<\tau<4-4\alpha-3\beta,
}
\tag{377.18}
\]
plus the source length conditions `P,R<Q`.

At the root `alpha=1/2`, (377.18) becomes

\[
\boxed{
3\beta-\frac32<\tau<2-3\beta.
}
\tag{377.19}
\]

For every `beta>1/2` in this interval, the inequalities themselves force `P,R<Q` with fixed power margin.

## 5. Second joint bound: the unused symmetric Lemma-2.4 branch

Use instead the second branch of (377.7):

\[
S(a,q,\gamma,P,R)\ll
\|\gamma\|_\infty q^{1/4+\varepsilon}P^{3/4}J_R(q)^{1/4}.
\]

Sum `q~Q`, take the primitive maximum (the right side is independent of a), and use Hölder plus Lemma 2.3:

\[
\begin{aligned}
\sum_{q\sim Q}\max_a S
&\ll \|\gamma\|_\infty Q^{1+\varepsilon}P^{3/4}
(R^2Q+R^4)^{1/4}\\
&\ll \|\gamma\|_\infty Q^\varepsilon
\left(Q^{5/4}P^{3/4}R^{1/2}+QP^{3/4}R\right).
\end{aligned}
\tag{377.20}
\]

This is exactly one of the “series of other estimates” promised after Corollary 2.6; no new external theorem is used.

Its powers are

\[
\boxed{
E_{2,1}=\frac54\alpha+\frac12\beta+\frac14\tau,
\qquad
E_{2,2}=\alpha+\beta-\frac14\tau.
}
\tag{377.21}
\]

Hence it saves a fixed power when

\[
\boxed{
4\alpha+4\beta-4<\tau<4-5\alpha-2\beta.
}
\tag{377.22}
\]

At `alpha=1/2`:

\[
\boxed{
4\beta-2<\tau<\frac32-2\beta.
}
\tag{377.23}
\]

Again `P,R<Q` follows automatically in the root H5 range.

The first branch of Lemma 2.4 can also be averaged, but in the root geometry its resulting region is contained in the union of (377.19) and (377.23), so it adds no cells.

## 6. Exact root-scale joint region

Combining (377.19) and (377.23), G377 obtains a **proved component lemma** for

\[
\boxed{
\tau\in I_3(\beta)\cup I_2(\beta),
}
\tag{377.24}
\]
where

\[
I_3(\beta)=\left(3\beta-\frac32,\,2-3\beta\right),
\qquad
I_2(\beta)=\left(4\beta-2,\,\frac32-2\beta\right).
\tag{377.25}
\]

Each interval is nonempty exactly when

\[
\boxed{\beta<\frac7{12}.}
\tag{377.26}
\]

The common ceiling follows from adding the two binding inequalities; equivalently the leading averaged Lemma-2.4 scale has condition `9alpha+6beta<8`, which at `alpha=1/2` is `beta<7/12`.

The overlap condition is

\[
4\beta-2<2-3\beta
\iff
\beta<\frac47.
\tag{377.27}
\]

Therefore:

- if `1/2<beta<4/7`, the union is one continuous interval
  \[
  \boxed{3\beta-\frac32<\tau<\frac32-2\beta;}
  \tag{377.28}
  \]
- at `beta=4/7`, the two open intervals touch at the unproved boundary point `tau=2/7`;
- if `4/7<beta<7/12`, two disjoint fixed-power intervals remain, separated by the central gap
  \[
  2-3\beta\le\tau\le4\beta-2.
  \tag{377.29}
  \]

Exact checkpoints:

- at the old BC wall `beta=10/19`, the two intervals are
  \[
  I_3=(3/38,8/19),\qquad I_2=(2/19,17/38),
  \]
  so their union is `(3/38,17/38)`;
- at `beta=13/24`, their union is
  \[
  \boxed{1/8<\tau<5/12;}
  \tag{377.30}
  \]
- the joint mechanism itself remains nonempty strictly beyond `13/24`, up to `beta<7/12`.

Thus there is a large nonempty fixed-power component beyond the hostile-certified BC wall `10/19`.

## 7. The omitted p|r restriction is harmless in the joint region

The artificial unrestricted sum in (377.14) includes pairs with `p|r`; these must be subtracted.

Because `r` is squarefree, write `r=ps` with `p\nmid s`. Then

\[
\kappa(r)=\kappa(p)\kappa(s)=-2\kappa(s).
\]

Taking absolute values and summing the complete q family gives

\[
\mathcal T_{p\mid r}\ll N^{o(1)}QR.
\tag{377.31}
\]

At the root this exponent is

\[
\frac12+\rho=\frac12+\beta-\tau.
\tag{377.32}
\]

Both G377 branch lower bounds imply `rho<1/2` for every `beta>1/2`, hence (377.31) has a fixed power saving throughout the claimed region. There is no hidden diagonal obstruction.

## 8. Prime powers / Vaughan guardrail

The successful proof never replaces the outer prime indicator by `Lambda`; it simply enlarges primes to all outer integers **after** taking the absolute value of the signed r-sum. Hence no prime powers enter the proof.

For comparison only, if one insists on following the Theorem-3.3 Vaughan route and first replaces primes by `Lambda`, the extra prime-power contribution after restoring q and r is at most

\[
QRP^{1/2}N^{o(1)},
\tag{377.33}
\]
with root exponent

\[
\frac12+\beta-\frac12\tau.
\]
The G377 lower bounds imply `tau>2beta-1`, so even this optional correction is power-saving. Thus prime powers do not conceal a failure, but the direct Lemma-2.4 route is cleaner and does not create them.

The `kappa(p^2)=1` square-part layers of the original Route139 decomposition are a different issue: G377 is explicitly the **primitive squarefree** `v=1` target. Those square-part/gcd layers are not promoted by this child.

A transient finite checker verified the squarefree prime-peel identity for 6,626 prime-divisor terms with `u<5000`, and rechecked

\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^3)=0.
\]

## 9. Smooth/Mellin coefficient audit

G349 already certifies legal smooth tensor separation of the Route125 coupled weights. In the current proof the theorem-facing residual coefficient may be multiplied by any polylogarithmic Mellin twist

\[
(r/R)^{it_r},\qquad |t_r|\le(\log N)^C,
\]
without changing its modulus. Lemma 2.4 has **no derivative hypothesis** on `gamma_m`; only its sup norm occurs. The outer p and q Mellin factors have modulus one and disappear after the outer absolute values.

The normalized prime-peel factor `2 log p/log(rp)` and all standard dyadic/tensor partitions cost only powers of `log N`. Hence all smooth and Mellin families are absorbed by the fixed power margin. No polynomial restoration is missing.

## 10. Fixed target / primitive numerator / modulus averaging

The source lemmas require `(a,q)=1`. Here `a=K_j=Nj` modulo q in the primitive layer. Therefore the exact condition is

\[
\boxed{(N,q)=1,\qquad (j,q)=1,}
\tag{377.34}
\]
which gives `(Nj,q)=1`.

For each q the numerator may depend adversarially on the fixed target and the frequency because Lemma 2.4/Corollary 2.6 are uniform in the primitive numerator and the q-average contains a maximum over it.

The squarefree q restriction and the coefficient `mu(q)` cost nothing: after taking the q-level absolute value, the restricted signed family is bounded by the complete `q~Q` source average. No target average is used.

Nonprimitive frequency sectors `(j,q)>1`, or nonreduced `(N,q)>1` layers, are **not** part of the G377 theorem. Descent to `q/(K_j,q)` can shrink the modulus below P or R, so it requires a separate collar analysis and is not silently imported from G355's giant-prime argument.

## 11. Combination with the pre-G366 Baker/FS interfaces

For the same primitive squarefree layer, Route139's Baker ledger before setting `P~Q` gives at `alpha=1/2`

\[
E_{B,1}=\frac{11}{20}+\beta-\frac15\tau,
\qquad
E_{B,2}=\frac12+\beta-\frac1{12}\tau.
\tag{377.35}
\]

Thus, within Baker's legal `Q^(1/2)<=P<=Q` window, its exact lower threshold is

\[
\boxed{
\tau>\tau_B(\beta):=
\max\left(5\beta-\frac94,\,12\beta-6\right).
}
\tag{377.36}
\]

The two thresholds cross at

\[
\boxed{\beta=15/28.}
\tag{377.37}
\]

At the BC wall `beta=10/19`, this gives the corrected Baker threshold

\[
\tau_B=29/76,
\]
matching the pre-G366 Route146 ledger.

For `10/19<beta<15/28`, the G377 continuous interval ends at `3/2-2beta`, while Baker begins below that endpoint; the two overlap. Route143/G355 then handles `P>=Q` through `beta<13/24`. Therefore, in the combined pre-G366 primitive squarefree anatomy,

\[
\boxed{
10/19<\beta<15/28
\quad\Longrightarrow\quad
\text{all peeled-prime powers }\tau>3\beta-3/2
\text{ are power-saving.}
}
\tag{377.38}
\]

Only the very-small peeled-prime collar

\[
\boxed{\tau\le3\beta-3/2}
\tag{377.39}
\]
remains in that beta strip (besides nonprimitive/gcd/squarepart issues).

At `beta=15/28`, the G377 and Baker boundaries meet at `tau=3/7`, but neither source gives a fixed power saving on the equality line.

For

\[
15/28<\beta<13/24,
\]
Baker is governed by `tau>12beta-6`, whereas G377's continuous interval ends at `tau<3/2-2beta`. Hence the combined primitive squarefree lower-prime map leaves two collars:

\[
\boxed{\tau\le3\beta-3/2}
\tag{377.40}
\]

and the new middle-high gap

\[
\boxed{
\frac32-2\beta\le\tau\le12\beta-6.
}
\tag{377.41}
\]

Above the second boundary Baker reaches `P<Q`, and Route143 reaches `P>=Q`, all with fixed margin below `beta=13/24`.

At and beyond `beta=13/24`, the old upper/giant component no longer has a fixed power margin. G377 still proves its own medium-prime cells up to `beta<7/12`, but no claim of complete prime-peel coverage is made there.

## 12. Final verdict before unblinding

**POSITIVE.** The signed residual `kappa(r)` can legally be retained inside the Fouvry–Shparlinski proof infrastructure, but the correct attachment is the primary Section 2 double-reciprocal lemma, not Theorem 3.3 as a black box and not a modified theorem-level maximum.

The precise new root-scale component is (377.24)–(377.25), nonempty exactly for `beta<7/12`. It gives a genuine fixed-power region beyond the BC wall, including the continuous interval `(1/8,5/12)` at `beta=13/24`.

This does not prove a full Route125 exterior box and does not prove Goldbach. The surviving collars are listed in Sections 10–11.

Goldbach remains OPEN.


## 13. Post-freeze unblind comparison with G366

The G377 RESULT was frozen first at SHA-256

`821644d6dc4eed3b9a2d7f063e3fe60e9918bcaee25d7e5fe6557315c342e997`.

Only after that freeze I read `outputs/G366/RESULT.md` and `TRACE.md`. G366's frozen RESULT hash is recorded there as

`7514f0e1bd20f9e5e12dc01a5c4a0085b5a325bb499dc75ff68b99e439590022`.

The two blind derivations are strongly concordant on the source/interface diagnosis:

1. both independently locate the Route146 linear `R` loss at freezing `r` before the primitive numerator maximum;
2. both independently identify FS Lemma 2.4 as the legal arbitrary-coefficient slot that can contain signed `kappa(r)` before the relevant absolute value;
3. both independently use FS Lemma 2.3 to average the Cayley energy over q;
4. both retain the fixed-target primitive condition and separately audit `p|r`, prime powers, coefficient divisor bounds, and smooth separation;
5. both conclude that a genuine fixed-power lower-prime component beyond the BC wall exists and Goldbach remains open.

G366 follows the more elaborate route requested by its task: it re-runs Vaughan with variable parameters, uses a symmetric Lemma-2.4 average for W2/W3, and groups `t=rm` in W4. Its sufficient root collar is

\[
7\beta-\frac72<\tau<2-3\beta,
\qquad \beta<13/24.
\]

This collar is a strict subset of G377's first direct interval (377.19), because for every `beta>1/2`,

\[
\left(7\beta-\frac72\right)-\left(3\beta-\frac32\right)=4\beta-2>0,
\]

while the upper endpoint `2-3beta` is identical.

Thus there is no contradiction. G377 is stronger because it notices an additional simplification that G366 did not use: Vaughan need not be entered at all. Once `kappa(r)` is placed in the inner coefficient slot, one may take the absolute value of that signed r-sum, enlarge the **outer prime** set to all integers, and invoke Lemma 2.4 directly with `(ell,m)=(p,r)`. This removes the extra W1/W2/W4 compatibility constraints responsible for G366's lower boundary `7beta-7/2`.

G366 also derives the symmetric **first** branch of Lemma 2.4. G377 instead exploits the published **third** branch (Corollary 2.6) and the unused **second** branch; those two asymmetric estimates are exactly what generate the larger union (377.24).

Post-unblind conclusion: G366 independently confirms the key legality claim and supplies a narrower Vaughan-based subregion inside the frozen G377 theorem. The frozen G377 RESULT is unchanged.
