# G696 RESULT — composite near-primitive M2 has an exact centered CRT divisor projector; the ordinary principal baseline is arbitrary-log negligible

Date: 2026-08-31  
Durable child: `goldbach-g696-260831`  
Logical session: `s_8c287362582b0bb09fa07668`

## Verdict

\[
\boxed{\textbf{POSITIVE EXACT COMPOSITE-CONDUCTOR REDUCTION + PRINCIPAL-BASELINE DELETION; EXTRA LOG STILL OPEN}}
\]

G696 develops the h-Poisson/common-frequency form of the hostile-certified near-primitive M2 wall **without replacing squarefree composite primitive conductors by prime conductors**.

It proves two reusable statements.

### A. Exact composite-conductor common-frequency projector

After Route194 conductor decomposition and the hostile-certified G478/G490 lift compression, write the physical squarefree modulus as

\[
q=rs,
\qquad (r,s)=1,
\qquad 1\le s\le (\log N)^B,
\]

where `r` is the true primitive conductor and `s=q/r` is the inducing lift. The exact lift coefficient is `chi*(s)/phi(s)`; the lift Möbius sign has already cancelled and is **not** available.

For the primitive-character projector divisor `v|r`, put

\[
d=r/v.
\]

Applying the exact G462 primitive Gauss projector and then Poisson summation in the material frequency gives

\[
d\mid N-svkp_1p_2.
\]

The correct common physical frequency is

\[
\boxed{j:=svk.}
\]

Then

\[
\boxed{j\asymp J:=Q/H,\qquad d\mid N-jp_1p_2,}
\tag{696.1}
\]

and on exact primitive/unit support

\[
\boxed{v=(r,j).}
\tag{696.2}
\]

Because `s|j` and `(r,s)=1`,

\[
\boxed{(q,j)=s(r,j),
\qquad
\frac q{(q,j)}=\frac r{(r,j)}=d.}
\tag{696.3}
\]

Thus the complete clean near-primitive top-frequency arithmetic kernel is

\[
\boxed{
\frac{\mu(r)}{\phi((q,j))}
\mathbf 1_{\,q/(q,j)\mid N-jp_1p_2},
}
\tag{696.4}
\]

with the exact smooth/unit/localizer weights attached and with `s` still labelling the unique primitive-conductor state `r=q/s`.

For prime conductor `q=r` one has `s=1` and, since `j<Q/H<q`, `(q,j)=1`; (696.4) becomes exactly the G679 incidence

\[
\mu(q)\mathbf 1_{q\mid N-jp_1p_2}.
\]

So G679 is literally the prime specialization of (696.4), not a different geometry.

### B. Exact principal centering and deletion

Put

\[
g=(q,j),
\qquad d=q/g,
\qquad M=N-jp_1p_2.
\]

On exact unit support, multiplicative principal detection modulo `d` has density `1/phi(d)`. Since `q` is squarefree and `(g,d)=1`,

\[
\frac1{\phi(g)}\frac1{\phi(d)}
=\boxed{\frac1{\phi(q)}}.
\tag{696.5}
\]

Therefore (696.4) has the **exact pre-positivity decomposition**

\[
\boxed{
\frac{\mu(r)}{\phi(g)}1_{d\mid M}
=
\frac{\mu(r)}{\phi(q)}
+
\frac{\mu(r)}{\phi(q)}
\bigl(\phi(d)1_{d\mid M}-1\bigr).
}
\tag{696.6}
\]

The first term is the ordinary principal baseline. G696 proves that after summing the physical near-primitive family it is arbitrary-log negligible, using the surviving `mu(r)` **before any positive norm**.

The second term is the genuine remaining centered composite large-divisor projector:

\[
\boxed{
\mathscr R_{q,r,j}(M)
:=
\frac{\mu(r)}{\phi(q)}
\left(
\phi\!\left(\frac q{(q,j)}\right)
1_{\,q/(q,j)\mid M}-1
\right).
}
\tag{696.7}
\]

No theorem currently audited proves the required one-extra-log cancellation for the full squarefree-composite family in (696.7). Hence M2 remains open.

\[
\boxed{\text{M2 OPEN. Binary Goldbach OPEN.}}
\]

---

## 1. Starting scales and source-legal conductor packet

Use the balanced M2 scales

\[
\frac47<\beta<\frac7{12},
\qquad Q=N^{1/2},
\qquad H=N^{\beta-1/2},
\qquad P=N^{\beta/2},
\]

so

\[
P^2=QH,
\qquad
J:=Q/H,
\qquad
JP^2=N.
\tag{696.8}
\]

Route194/G448 gives, on the primitive numerator layer and after exact conductor decomposition `q=rs`,

\[
\boxed{
\begin{aligned}
\mathfrak G
={}&
\sum_{rs\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\times H_{\chi^*}^{(s)}P_{1,\chi^*}P_{2,\chi^*},
\end{aligned}}
\tag{696.9}
\]

with all exact lift/unit exclusions retained.

The crucial sign ledger is

\[
\mu(q)\tau_q(\chi)
=\mu(r)\chi^*(s)\tau_r(\chi^*)\times(\text{target phase}).
\]

Thus there is no `mu(s)` in (696.9). G696 never reintroduces one.

Hostile-certified G478/G490 proves that for every requested logarithmic accuracy all

\[
s>(\log N)^B
\]

are already arbitrary-log negligible. Therefore the theorem-facing family may be restricted to

\[
\boxed{1\le s\le L^B,\qquad L=\log N,}
\tag{696.10}
\]

for a fixed `B` chosen from the restoration budget.

---

## 2. Open the primitive family exactly before positivity

Write `u=p_1p_2`. The exact G462 squarefree primitive Gauss identity says

\[
\boxed{
\frac1{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(a)\overline{\chi^*(b)}
=
\sum_{v\mid r}
\frac1{\phi(v)}
 e_{r/v}(b\bar a\,\bar v).
}
\tag{696.11}
\]

Insert

\[
a=su,\qquad b=Nh.
\]

Then (696.9) becomes, before any Cauchy/positive moment,

\[
\boxed{
\sum_s\frac1{\phi(s)}
\sum_r\mu(r)
\sum_{v\mid r}\frac1{\phi(v)}
\sum_{h,u} A_{s,r,h,u}
 e_{d}(Nh\overline{suv}),
\qquad d=r/v,
}
\tag{696.12}
\]

where `A` denotes only the inherited legal smooth tensor/localizer and prime-supported coefficient class.

Every physical Möbius/root-number sign has therefore been accounted for before any absolute value.

---

## 3. h-Poisson and the common frequency `j=svk`

Smooth Poisson summation in `h` gives a factor `H`, dual variable

\[
k\asymp d/H,
\]

and the exact congruence

\[
k\equiv N\overline{suv}\pmod d,
\]

equivalently

\[
\boxed{d\mid N-svku.}
\tag{696.13}
\]

Define

\[
\boxed{j=svk.}
\tag{696.14}
\]

Because

\[
q=sr=svd,
\]

the Fourier localizer transforms exactly as

\[
\boxed{\frac{Hk}{d}=\frac{Hj}{q}.}
\tag{696.15}
\]

Hence every lift `s` and every primitive projector divisor `v` has the same physical top frequency

\[
\boxed{j\asymp Q/H=J.}
\tag{696.16}
\]

Equation (696.13) becomes the common incidence

\[
\boxed{d\mid N-ju.}
\tag{696.17}
\]

This is the exact composite-conductor analogue of G679's `q|N-ju`.

---

## 4. Exact gcd recovery and one-count conductor state

On the primitive/unit support,

\[
(Nsuv,d)=1.
\]

From the Poisson congruence, `(k,d)=1`. Since `r=vd` is squarefree, `(v,d)=1`; also `(s,r)=1`. Therefore

\[
(r,j)
=(vd,svk)
=v.
\]

This proves (696.2). Since `s|j`,

\[
(q,j)=(svd,svk)=sv(d,k)=sv=s(r,j),
\]

and therefore (696.3).

There is no hidden projector multiplicity inside one conductor state: for fixed primitive conductor `r` and physical `j`, the divisor `v` is uniquely

\[
v=(r,j).
\]

Different lifts `s=q/r` correspond to genuinely different primitive-conductor character states and are not falsely identified with one physical tuple. The conductor decomposition itself supplies their exact one-count.

Collapsing `v` gives the clean top packet

\[
\boxed{
H
\sum_{\substack{q=rs\asymp Q\\s\le L^B}}^{sf}
\mu(r)
\sum_{\substack{j\asymp J\\s\mid j}}
\frac{1}{\phi((q,j))}
\sum_{u=p_1p_2}
A_{q,r,s,j,u}
1_{\,q/(q,j)\mid N-ju}.
}
\tag{696.18}
\]

The original Route125 factor `H^{-1}` later cancels the displayed Poisson amplitude `H`.

---

## 5. Exact local CRT centering

Let

\[
g=(q,j),\qquad d=q/g,\qquad M=N-ju.
\]

On the exact unit packet `(Nju,d)=1`. The principal multiplicative character modulo `d` gives the exact uniform density

\[
\frac1{\phi(d)}.
\]

Thus (696.6) is an identity, not a heuristic expected value.

For an even more local form, define for every prime `p|d`

\[
\boxed{
\Delta_p(M):=1_{p\mid M}-\frac1{p-1}.
}
\tag{696.19}
\]

Then

\[
(p-1)1_{p\mid M}=1+(p-1)\Delta_p(M),
\]

so CRT gives the exact factorization

\[
\boxed{
\frac1{\phi(g)}1_{d\mid M}
=
\frac1{\phi(q)}
\prod_{p\mid d}
\left(1+(p-1)\Delta_p(M)\right).
}
\tag{696.20}
\]

Consequently the centered remainder is

\[
\boxed{
\frac1{\phi(q)}
\left[
\prod_{p\mid d}
(1+(p-1)\Delta_p(M))-1
\right].
}
\tag{696.21}
\]

Equivalently,

\[
\boxed{
\frac1{\phi(q)}
\sum_{\substack{a\mid d\\a>1}}
\phi(a)
\prod_{p\mid a}\Delta_p(M).
}
\tag{696.22}
\]

This formula explains exactly why prime-conductor sparsity cannot be substituted for composite control:

- prime `d=q`: there is one centered factor `Delta_q`;
- composite `d`: all nonempty products of centered local factors occur, with exact CRT weights;
- the all-centered composite terms carry no prime-family `1/log Q` sparsity for free.

---

## 6. New positive component: the all-principal baseline is arbitrary-log negligible

The principal term in (696.6) retains the physical sign `mu(r)`:

\[
\boxed{\frac{\mu(r)}{\phi(q)}
=\frac1{\phi(s)}\frac{\mu(r)}{\phi(r)}.}
\tag{696.23}
\]

Crucially, after (696.15) the top Poisson weight depends on `r` only smoothly through

\[
q=sr,\qquad Hj/q,
\]

and is independent of the projector gcd `v`. Therefore ordinary one-dimensional Möbius cancellation can be used **before positivity**.

### Lemma 6.1 — target-uniform `mu/phi` Mertens

Let `W` be a fixed smooth dyadic weight with polylogarithmically bounded derivatives. For every fixed `A,K>0`, uniformly for nonzero integers `C` with `|C|<=X^K`,

\[
\boxed{
\sum_{n}
\frac{\mu(n)}{\phi(n)}
1_{(n,C)=1}W(n/X)
\ll_{A,K,W}(\log X)^{-A}.
}
\tag{696.24}
\]

**Proof.** On Möbius support `n` is squarefree and

\[
\frac n{\phi(n)}
=\sum_{d\mid n}\frac1{\phi(d)}.
\]

Hence exactly

\[
\frac{\mu(n)}{\phi(n)}
=
\sum_{\substack{dm=n\\(d,m)=1}}
\frac{\mu(d)\mu(m)}{d\phi(d)m}.
\tag{696.25}
\]

After imposing `(n,C)=1`, the dyadic sum equals

\[
\sum_d
\frac{\mu(d)1_{(d,C)=1}}{d\phi(d)}
\sum_{\substack{m\\(m,dC)=1}}
\frac{\mu(m)}m W(dm/X).
\tag{696.26}
\]

For `d<=X^{1/2}`, the inner length is at least `X^{1/2}`. The target `dC` is still polynomial in that inner scale. The hostile-certified target-uniform Mertens lemma G644.B, whose bare Möbius input is Murty--Vatwani Proposition 3, gives an arbitrary requested logarithmic saving for the cumulative inner Möbius sum. Partial summation yields

\[
\sum_{m,(m,dC)=1}\frac{\mu(m)}m W(dm/X)
\ll_R (\log X)^{-R}.
\]

The outer series

\[
\sum_d\frac1{d\phi(d)}
\]

converges. For `d>X^{1/2}`, absolute summation gives a fixed-power tail `X^{-1/2+o(1)}`. Taking `R` larger than the derivative/target bookkeeping proves (696.24). ∎

### Application to the G696 baseline

Fix `s,j,p_1,p_2` and all exact descendant/localizer states. The excluded-prime target entering the `r`-sum has polynomial size in `N`; `s<=L^B`. Apply (696.24) at scale

\[
r\asymp Q/s.
\]

The family restoration can be checked explicitly. For fixed `s`, the condition `s|j` leaves `O(J/s)` common frequencies, while the two separated prime boxes contribute `O(U/L^2)` pairs at the natural counting scale. Hence, before the inherited macroscopic Route125 logarithm, the total baseline is bounded schematically by

\[
H\sum_{s\le L^B}\frac1{\phi(s)}\frac Js\frac U{L^2}\,L^{-A}
\ll
H\,Q^2L^{-A-2},
\tag{696.26a}
\]

because `JU=Q^2` and
\[
\sum_{s\ge1}\frac1{s\phi(s)}<\infty.
\]
Restoring the exact Route125 factor `H^{-1}` cancels the displayed Poisson `H`; restoring its single macroscopic positive logarithm leaves `N L^{-A-1}`. Smooth tensor/localizer and exact descendant bookkeeping have only a fixed logarithmic budget. Since (696.24) is available with arbitrarily large fixed `A`, the whole ordinary principal term is therefore arbitrary-log negligible.

Thus

\[
\boxed{\text{the ordinary principal baseline is not the near-primitive M2 wall.}}
\tag{696.27}
\]

This deletion is legal precisely because `mu(r)` has not yet been erased by a positive norm.

**Classification:** literature-dependent proved component, based on directly inspected Murty--Vatwani Proposition 3 plus the certified target-sieved convolution argument of G644.

---

## 7. G679 prime boundary is recovered exactly

Take

\[
s=1,\qquad r=q\sim Q\text{ prime}.
\]

Because

\[
j\asymp J=Q/H<q,
\]

one has `(q,j)=1`, so `d=q`. Formula (696.6) becomes

\[
\boxed{
\mu(q)
\left(
1_{q\mid M}-\frac1{q-1}
\right)
+
\frac{\mu(q)}{q-1}.
}
\tag{696.28}
\]

The centered part is exactly G679/G518's large-prime-factor projector, with the constant prime-conductor sign `mu(q)=-1`.

G679's source-legal Iwaniec prime-moduli large sieve and its h-Poisson count place this prime slice at the literal physical

\[
\boxed{N/\log N}
\]

boundary. G696 does not change that benchmark.

What changes for the full family is that squarefree composite primitive conductors are not `Q/log Q`-sparse. The prime-family logarithm therefore cannot be inserted into (696.7) by density bookkeeping.

---

## 8. The exact remaining one-extra-log theorem

In the G679 counting normalization, the two prime supports already contribute the natural factor

\[
(\log P)^{-2}\asymp L^{-2}.
\]

The h-Poisson amplitude `H` cancels the inherited physical `H^{-1}`. The macroscopic Route125 coefficient restores one positive logarithm. Therefore:

- the boundary-scale uncentered/absolutely counted common-frequency family is `Q^2L^{-2}` before the physical positive log;
- after restoring that positive log it is `N/L`, exactly critical;
- any additional `L^{-delta}` in the centered composite packet gives `o(N/L)` on this core;
- a clean “one full extra logarithm” target is `Q^2L^{-3}` before physical restoration.

Define schematically, with every exact unit/smooth/descendant selector retained,

\[
\boxed{
\begin{aligned}
\mathcal T_{\rm comp}(N):={}&
\sum_{\substack{q=rs\asymp Q\\s\le L^B}}^{sf}
\frac{\mu(r)}{\phi(q)}
\sum_{\substack{j\asymp J\\s\mid j}}
\sum_{p_1,p_2\asymp P}
A_{q,r,s,j,p_1,p_2}\\
&\times
\left[
\phi\!\left(\frac q{(q,j)}\right)
1_{\,q/(q,j)\mid N-jp_1p_2}-1
\right].
\end{aligned}}
\tag{696.29}
\]

A sufficient new theorem is, for some fixed `delta>0`,

\[
\boxed{
\mathcal T_{\rm comp}(N)
\ll
Q^2L^{-2-\delta}
}
\tag{696.30}
\]

uniformly in the fixed adversarial target and the exact Route249 descendant/localizer class. A clean one-log version is

\[
\boxed{
\mathcal T_{\rm comp}(N)
\ll Q^2L^{-3}.
}
\tag{696.31}
\]

An arbitrary-log version would of course absorb every fixed descendant restoration.

G696 does **not** prove (696.30) or (696.31).

---

## 9. Full descendant guardrail

Route249/G571 hostile-certifies that numerator-gcd and h-coprimality descendants retain a common physical frequency even after the exact repaired `t,c` ledger. Schematically the reduced incidence is

\[
ar\mid N-jp_1p_2
\]

with the corrected reduced gcd identity

\[
(q/(tc),j)=am.
\]

G696 does not silently identify those descendant variables with the conductor-lift `s` or the primitive-projector divisor `v` used above. They are different exact coordinates.

The new algebra (696.11)--(696.22) is local to the squarefree primitive-character modulus after the certified descent. Hence a whole-family theorem must be uniform through the existing `(a,m,t,c)` masks and retain their exact Möbius/kappa signs. Their known restoration costs are logarithmic, but G696 makes no claim that a theorem proved only for the clean layer automatically covers them without such uniformity.

This guardrail is essential for parent promotion.

---

## 10. Current literature/interface audit

G696 checked the maintained current source/interface audits through 2026-08-31 for a literal theorem matching (696.30). The only external theorem used positively in G696 itself is the Möbius maximal-BV/Mertens input audited directly below; the remaining literature items in this section are no-attachment comparisons.

### Iwaniec prime-moduli large sieve

Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), gives the true `1/log` sparse-modulus gain used by G679. G679's source audit directly inspected the printed theorem and endpoint crop; G696 uses it only as the already-established prime-boundary comparison, not as a positive input to the composite theorem. It remains a **prime-modulus** theorem and does not provide the same logarithm for the positive-density squarefree composite conductor family.

### Assing--Blomer--Li uniform Titchmarsh machinery

Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, Adv. Math. 393 (2021), handles genuinely large shifts and powerful Kloosterman/prime-AP interfaces. But the literal theorem is not the fixed-target three-variable centered kernel (696.29): treating one `p_i` as the prime AP variable leaves modulus scale `Q` far beyond its prime-variable length, exactly the mismatch already audited in G580.

### Drappeau--Topacogullari / almost-prime Titchmarsh results

The Titchmarsh divisor problem for multiplicative functions and almost-prime variants supplies asymptotics in different averaging geometries. It does not state a coefficient-uniform fixed-adversarial-target theorem with:

- common frequency `j~Q/H`;
- two physical prime factors `p_1,p_2`;
- squarefree near-primitive conductor `q/(q,j)`;
- the surviving `mu(r)` sign;
- exact CRT centering (696.21);
- full small-lift and numerator/coprimality descendants.

### 2025--26 large-prime-factor / triple-convolution work

Recent shifted-prime large-factor and triple-convolution results likewise average different variables or target one-prime shifted structures. No literal specialization to (696.29) with one additional fixed logarithm was located.

No withdrawn/corrected result is used positively.

---

## 11. Finite diagnostics

`outputs/G696/checker.py` verifies only exact finite algebra/bookkeeping. Current output:

```text
PASS primitive composite Gauss projector: 784 unit pairs; maxerr 6.466036496704425e-14
PASS lift+projector common-frequency map: 9 cases
PASS exact composite principal/centered CRT factorization: 1629 cases
PASS G679 prime-boundary specialization
ALL G696 DIAGNOSTIC CHECKS PASS
```

The checker explicitly tests squarefree composite primitive conductors, nontrivial lift `s`, nontrivial projector gcd `v`, the identity `v=(r,j)`, the common localizer `Hk/d=Hj/q`, and the exact local principal factorization. These finite checks are diagnostic only and are not evidence for Goldbach.

---

## 12. Claim classification

| Claim | G696 status |
|---|---|
| exact Route194 lift coefficient is `chi*(s)/phi(s)` with no `mu(s)` | **hostile-certified input** |
| lift family may be compressed to `s<=L^B` | **hostile-certified G478/G490 input** |
| primitive Gauss projector (696.11) | **proved project lemma / G462, finite rechecked** |
| common change `j=svk` | **proved_lemma** |
| common scale `j~Q/H` for every lift/projector divisor | **proved_lemma** |
| exact gcd identity `v=(r,j)` | **proved_lemma** |
| exact physical identity `q/(q,j)=r/(r,j)` | **proved_lemma** |
| composite physical incidence (696.4) | **proved_lemma** |
| exact principal baseline is `mu(r)/phi(q)` | **proved_lemma** |
| local CRT centered factorization (696.20)--(696.22) | **proved_lemma** |
| target-uniform smooth `mu/phi` Mertens (696.24) | **proved, literature-dependent** |
| all-principal G696 baseline | **arbitrary-log negligible component** |
| G679 prime projector recovered exactly | **PASS / exact specialization** |
| prime sparsity may substitute for composite control | **NO** |
| existing Titchmarsh/large-factor theorem proves (696.30) | **NO literal source found** |
| full centered composite one-extra-log theorem | **OPEN** |
| whole M2 deletion | **NO** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

Project inputs read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G696.md`;
- Route194 exact conductor decomposition;
- hostile-certified Route249 common-frequency descendant geometry;
- G448 conductor factorization;
- G478/G490 hostile-certified polylog lift compression;
- G462 primitive Gauss projector;
- G566/G571 common-frequency/gcd repair;
- G580 direct unified M2 attack;
- G518 prime centered large-factor projector;
- G679 prime-boundary benchmark / Route338.

Positive external source used in G696:

- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123. Proposition 3 records the maximal-endpoint, all-residue Bombieri--Vinogradov estimate for the Möbius function used by the target-uniform Mertens infrastructure. G696 directly inspected the primary text. Task-owned copies:
  - `outputs/G696/sources/murty_vatwani_chowla.pdf`, SHA-256 `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`;
  - `outputs/G696/sources/murty_vatwani_chowla.txt`, SHA-256 `3FCDA2C3E936D66AE4280565D9FC0783B6A41A21F2A721DFC15C872FE28ACF61`.

No external theorem is used positively for the new CRT/common-frequency identities; those are exact algebra.

---

## Parent-facing conclusion

G696 supplies the requested composite-conductor version of the G679 h-Poisson wall.

After exact conductor decomposition, primitive Gauss projection and h-Poisson, the correct common frequency is

\[
\boxed{j=svk\asymp Q/H,}
\]

where `s=q/r` is the inducing lift and `v|r` is the primitive projector divisor. Exact support forces

\[
\boxed{v=(r,j),
\qquad
\frac q{(q,j)}=\frac r{(r,j)},}
\]

and the physical composite incidence is

\[
\boxed{
\frac{\mu(r)}{\phi((q,j))}
1_{\,q/(q,j)\mid N-jp_1p_2}.
}
\]

Its exact principal baseline is `mu(r)/phi(q)`. Because that baseline still carries the pre-positivity Möbius sign, a source-legal target-uniform Mertens argument removes it with arbitrary logarithmic saving. What remains is the genuinely centered squarefree CRT projector

\[
\boxed{
\frac{\mu(r)}{\phi(q)}
\left[
\phi\!\left(\frac q{(q,j)}\right)
1_{\,q/(q,j)\mid N-jp_1p_2}-1
\right].
}
\]

For prime `q` this is exactly the G679 centered large-prime-factor projector. For composite `q` it expands into nonempty products of local centered prime-divisor factors; there is no prime-family `1/log Q` sparsity to borrow. A new theorem giving any extra `L^{-delta}` beyond the natural two-prime density, cleanly one full `L^{-1}`, remains necessary.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
