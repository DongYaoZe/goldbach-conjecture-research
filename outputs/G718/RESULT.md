# G718 RESULT — mask-aware hostile repair of the M2 composite-state collapse

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g718-260831`  
Logical session: `s_17024a9373fafd362830ce71`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND REPAIR / CENTRAL ROUTE365 COLLAPSE REFUTED; M2 STILL OPEN}}
\]

G718 obeyed the task's strict blind fence. Before reading `outputs/G696`, `outputs/G712`, or Route365 it independently derived and froze a mask-aware common-frequency state space. The frozen blind provisional has SHA-256

```text
587034ba84aaa5c72ccd6aaacdda390e3602a19d551f87e55f8827e16e738c6a
```

After unblinding, G718 found a fatal exact-algebra omission shared by frozen G712 and unfinished G696:

> the hostile-certified near-primitive lift packet retains the **essential** coprimality mask
> \[
> (h,s)=1,
> \]
> but G696/G712 perform h-Poisson as if that mask were absent.

Exact Poisson with the mask has period `ds`, produces a Ramanujan factor `c_s(k)`, and cancels the lift `s` from the Poisson congruence. On the clean conductor/projector state the correct common frequency is

\[
\boxed{j=vk,}
\]

not `j=svk`. On the corrected Route249/G571 descendant packet the corresponding common variable remains the no-lift variable `j=amk`, with the lift represented by an additional gcd/Ramanujan state rather than multiplied into `j`.

Consequently the frozen G712/Route365 claims

\[
(q,j)=sv,
\qquad
\frac q{(q,j)}=d,
\]

and the ensuing exact cancellation of every `g>1` composite reduced-modulus interior are false for the literal hostile-certified lift packet.

A parametric fixed-small-lift counterexample already exists. The finite representative

\[
q=105,\qquad j=3
\]

has two composite primitive-conductor states which G712 predicts to cancel. Exact mask-aware weights are instead

\[
-\frac12,\qquad +\frac13,
\]

so their sum is

\[
\boxed{-\frac16\ne0.}
\]

The same construction persists for arbitrarily large squarefree `q=3p_1p_2` and any top-frequency `j` divisible by `3` but coprime to `p_1p_2`; the lift `s=3` is fixed and therefore is never removed by the Route206 polylogarithmic lift-tail deletion.

Thus:

- G712's **central new exact composite-state cancellation theorem is refuted** and Route365 requires repair;
- unfinished G696's `j=svk` common-frequency kernel and statewise baseline `mu(r)/phi(q)` are not exact for `s>1`; its baseline-deletion claim remains provisional and does not apply to the corrected packet as stated;
- the `s=1` primitive-lift slice is unaffected, so the G679 prime-conductor boundary benchmark survives;
- the corrected composite family remains a multi-state centered divisor covariance. No extra logarithm is proved.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence status and blind fence

The task required strict blindness before a provisional freeze.

Before freezing, G718 read only the protocol, hostile-certified pre-G696/G712 M2 ancestry, and the older G679 benchmark. In particular it did **not** read the contents of:

- `outputs/G696/**`;
- `outputs/G712/**`;
- Route365.

The blind provisional was then written and made read-only. Only afterward were the comparison artifacts opened.

Post-freeze evidence validation found:

- G712 `RESULT.md` is frozen read-only and its `RESULT.sha256` matches:
  `8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca`;
- G696 `RESULT.md` and `TRACE.md` were still writable and no `RESULT.sha256` existed, so every G696-only statement is treated as **provisional planning evidence**, not certified evidence;
- Route365 is a writable candidate synthesis and cannot override a hostile audit.

No external analytic theorem is used positively for the new G718 repair/refutation. The decisive claims below are exact Fourier/CRT/Mobius algebra. Hence no new positive literature theorem requires import.

---

## 2. Hostile-certified lift input that cannot be dropped

Write the physical squarefree modulus as

\[
q=sr,
\]

where `r` is the true primitive conductor and `s=q/r` is the inducing lift. Route194 gives the exact induced Gauss identity: the apparent lift Möbius sign cancels, leaving the lift coefficient

\[
\boxed{\frac{\chi^*(s)}{\phi(s)}}
\]

and not `mu(s)chi*(s)/phi(s)`.

More importantly, hostile-certified Route206/G478/G490/G491 retains the exact lift coprimality

\[
\boxed{(h,s)=1.}
\tag{718.1}
\]

G490 writes the lift-frequency polynomial literally as

\[
\sum_s \frac{W_r(s)\chi(s)}{\phi(s)}
\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)},
\]

and G491's hostile audit explicitly classifies retained `(h,s)=1` as **essential**. It is the mechanism making the lift-frequency energy diagonal.

Therefore an h-Poisson transform which suppresses (718.1) is not the same physical packet.

---

## 3. Exact mask-aware Poisson lemma

Work first on the clean squarefree conductor/projector state used by G696/G712. Let

\[
r=vd,
\qquad (s,r)=1,
\]

where `v|r` is the primitive Gauss-projector divisor and `d=r/v`. Put `u=p_1p_2`. After the exact primitive Gauss projector, the h-sum has the form

\[
\sum_{h\in\mathbb Z\atop(h,s)=1}
W(h/H)
 e_d\!\left(Nh\overline{suv}\right).
\tag{718.2}
\]

For `(d,s)=1` and any integer `A`, the periodic function

\[
1_{(h,s)=1}e_d(Ah)
\]

has period `ds`. Its exact finite Fourier transform is

\[
\boxed{
\sum_{x\bmod ds\atop(x,s)=1}
 e_d(Ax)e_{ds}(-kx)
=
 d\,1_{\,k\equiv As\ (d)}\,c_s(k),
}
\tag{718.3}
\]

where `c_s(k)` is the Ramanujan sum. This follows directly by CRT: the `d`-coordinate gives the congruence, while the reduced `s`-coordinate gives a Ramanujan sum; multiplication by a unit modulo `s` does not change `c_s`.

Applying (718.3) to (718.2), with

\[
A\equiv N\overline{suv}\pmod d,
\]
gives

\[
\boxed{k\equiv N\overline{uv}\pmod d,}
\qquad
\boxed{d\mid N-vku.}
\tag{718.4}
\]

The lift `s` has disappeared from the congruence. The Poisson amplitude and localizer are

\[
\boxed{
\frac Hs\,c_s(k),
\qquad
\widehat W\!\left(\frac{Hk}{ds}\right).
}
\tag{718.5}
\]

Define

\[
\boxed{j:=vk.}
\tag{718.6}
\]

Because `q=svd`,

\[
\boxed{
\frac{Hk}{ds}=\frac{Hj}{q},
}
\tag{718.7}
\]

so the physical common-frequency scale is still

\[
\boxed{|j|\asymp Q/H}
\]
(up to the inherited polylog/subpower top collar), and the true incidence is

\[
\boxed{d\mid N-ju.}
\tag{718.8}
\]

This proves the central repair:

\[
\boxed{j=vk\text{, not }svk.}
\]

**Classification:** proved_lemma, exact Fourier/CRT algebra.

---

## 4. Correct all-gcd state space at fixed physical `(q,j)`

Let

\[
G:=(q,j),
\qquad
R_0:=q/G.
\tag{718.9}
\]

Since `q` is squarefree, `(G,R_0)=1`. Every exact lift/projector state in (718.2)--(718.8) is parameterized uniquely by

\[
\boxed{v\mid G,\qquad w\mid R_0,}
\tag{718.10}
\]

through

\[
\boxed{
 s=(G/v)w,
\qquad
 d=R_0/w,
\qquad
 r=vd,
\qquad
 k=j/v.
}
\tag{718.11}
\]

Indeed

\[
sr=q,\qquad j=vk,\qquad (s,r)=1,\qquad(d,k)=1.
\]

The lift gcd is

\[
\boxed{(s,k)=G/v,}
\tag{718.12}
\]

and therefore the passive lift cofactor is exactly

\[
\boxed{w=\frac{s}{(s,k)}=\frac{s}{(s,j)}.}
\tag{718.13}
\]

The physical reduced modulus and the true incidence modulus are different:

\[
\boxed{
\frac q{(q,j)}=R_0=w d,
}
\tag{718.14}
\]

where only

\[
\boxed{d=R_0/w}
\tag{718.15}
\]

appears in the divisibility condition `d|N-ju`.

Thus the complete gcd state has two independent pieces:

1. the projector/common-frequency divisor `v|G`;
2. the passive lift divisor `w|R_0` produced by the exact `(h,s)=1` Fourier transform.

G696/G712 force `s|j` by defining `j=svk`; equivalently they keep only the special state `w=1`. Fixed small states `w>1`, such as `w=3`, are genuine critical lift states and are not in the arbitrary-log tail.

**Classification:** proved one-count bijection.

---

## 5. Exact state weight and Ramanujan collapse

For squarefree `s`, put

\[
g_s:=(s,k)=G/v,
\qquad
w=s/g_s.
\]

The Ramanujan sum is

\[
\boxed{c_s(k)=\mu(w)\phi(g_s),}
\tag{718.16}
\]

hence

\[
\boxed{
\frac{c_s(k)}{\phi(s)}=\frac{\mu(w)}{\phi(w)}.
}
\tag{718.17}
\]

After factoring out the common Poisson amplitude `H` and inherited smooth/localizer weights, the exact state coefficient is

\[
\boxed{
\omega_{v,w}
:=
\frac{\mu(r)c_s(k)}{s\phi(s)\phi(v)}
=
\frac{\mu(R_0)}{G}
\frac{\mu(v)v}{w\phi(v)\phi(w)}.
}
\tag{718.18}
\]

The second formula follows from `R_0=wd`, `r=vd`, and squarefreeness.

This exposes both errors in the unmasked state formula:

- the lift does not merely force `s|j`;
- even on a state with `w=1`, the exact lift-coprimality density changes the coefficient by the factor `phi(s)/s` relative to the unmasked `1/phi((q,j))` normalization unless `s=1`.

The old physical lift Möbius sign is **not** restored. The `mu(w)` hidden in (718.17) is a new Ramanujan-state sign from the coprimality mask.

**Classification:** proved exact weight/sign ledger.

---

## 6. Exact principal baseline and centered divisor projector

For each corrected state the true multiplicative detection modulus is `d`, not `q/(q,j)=wd`. On the exact unit support

\[
(d,N)=(d,ju)=1,
\]

so

\[
1_{d\mid N-ju}
=
\frac1{\phi(d)}
\sum_{\psi\bmod d}
\psi(N)\overline{\psi(ju)}.
\tag{718.19}
\]

Therefore the exact **statewise principal baseline** is

\[
\boxed{\frac1{\phi(d)},}
\tag{718.20}
\]

and the centered divisor projector is

\[
\boxed{
\Pi_d^\circ(N;j,u)
:=
1_{d\mid N-ju}-\frac1{\phi(d)}.
}
\tag{718.21}
\]

Including the exact state weight, the centered contribution is

\[
\boxed{\omega_{v,w}\Pi_d^\circ(N;j,u).}
\tag{718.22}
\]

For `d=1`, `Pi_1^circ=0`; that state is purely principal/deep. For prime `d` one recovers a prime-divisor centered benchmark. For squarefree composite `d`, the genuine composite centered divisor problem remains.

The G696 formula `mu(r)/phi(q)` is not the statewise baseline of the literal `s>1` lift packet. Its corrected statewise baseline is

\[
\boxed{
\frac{\omega_{v,w}}{\phi(d)}.
}
\tag{718.23}
\]

When `s=1`, the lift mask is vacuous and the G696/G679 formula is recovered. For `s>1`, G696's baseline deletion therefore requires a fresh derivation; the underlying Mertens lemma may remain useful, but it does not establish deletion of (718.23) as presently written.

**Classification:** proved exact baseline/centering identity; G696 baseline deletion **provisional / non-attached to corrected packet**.

---

## 7. Frozen G712 / Route365 exact cancellation is refuted

G712 claims that at fixed physical `(q,j)`, conductor states are indexed only by `s|G`, with common coefficient denominator `phi(G)`, and proves

\[
\sum_{s\mid G\atop q/s\,\mathrm{composite}}\mu(q/s)=0
\]

when `G>1` and `q/G` is composite. This is the algebra behind Route365's removal of every `g>1` composite reduced-modulus interior.

The exact mask-aware states (718.10)--(718.18) do not have those weights.

### Explicit counterexample

Take

\[
q=105=3\cdot5\cdot7,
\qquad
j=3.
\]

Then

\[
G=(q,j)=3,
\qquad
R_0=q/G=35
\]
is composite. Consider the two fixed-small-lift composite primitive-conductor states with `w=1`:

1. `s=1`, `r=105`, `v=3`, `d=35`, `k=1`. Its exact coefficient is
   \[
   \frac{\mu(105)}{\phi(3)}=-\frac12.
   \]
2. `s=3`, `r=35`, `v=1`, `d=35`, `k=3`. Since
   \[
   c_3(3)=\phi(3)=2,
   \]
   its exact coefficient is
   \[
   \frac{\mu(35)c_3(3)}{3\phi(3)}=+\frac13.
   \]

Therefore

\[
\boxed{-\frac12+\frac13=-\frac16,}
\tag{718.24}
\]

where G712 predicts zero.

This is not an endpoint artifact. Replace `35` by any product of two sufficiently large distinct primes and choose a legal top-frequency `j` divisible by `3` but coprime to those primes. Both lifts `s=1,3` are fixed, so Route206's `s>L^B` tail cannot remove them.

Hence

\[
\boxed{\text{G712 Theorem 4.1 / Route365 composite-interior cancellation is REFUTED.}}
\]

**Classification:** exact counterexample + symbolic family; finite checker is diagnostic only.

---

## 8. Correct linear reassembly of composite primitive-conductor states

The mask-aware state space still admits a useful exact reassembly, but it is weighted and does **not** vanish on composite interiors.

At fixed `(q,j)`, let `G=(q,j)`, `R_0=q/G`, and for each `w|R_0` put

\[
d=R_0/w.
\]

Modulo the hostile-certified arbitrary-log lift tail, the exact centered sum over states whose true primitive conductor `r=vd` is composite is

\[
\boxed{
\begin{aligned}
\mathscr C_{\rm comp}(q,j;M)
={}&
\frac{\mu(R_0)}G
\sum_{w\mid R_0}
\frac{1}{w\phi(w)}\\
&\times
\sum_{v\mid G\atop vd\,\mathrm{composite}}
\frac{\mu(v)v}{\phi(v)}
\left(
1_{d\mid M}-\frac1{\phi(d)}
\right),
\qquad M=N-ju.
\end{aligned}
}
\tag{718.25}
\]

For the literal truncated lift family `s<=Y=L^B`, one retains the exact additional selector

\[
(G/v)w\le Y.
\]

Route206 permits extending the tail only after paying its certified arbitrary-log error; no pointwise replacement is allowed without that tail control.

Define

\[
F(G):=\sum_{v\mid G}\frac{\mu(v)v}{\phi(v)}
=\boxed{\frac{\mu(G)}{\phi(G)}}.
\tag{718.26}
\]

Then the inner **full-state** composite-conductor coefficient is

\[
\boxed{
S_G(d)=
\begin{cases}
F(G),& d\text{ composite},\\
F(G)-1,& d\text{ prime},\\
F(G)-1+\displaystyle\sum_{p\mid G}\frac{p}{p-1},& d=1.
\end{cases}}
\tag{718.27}
\]

For a composite incidence modulus `d`, the coefficient is therefore

\[
\boxed{S_G(d)=\mu(G)/\phi(G)\ne0.}
\tag{718.28}
\]

This is the correct replacement for G712's zero.

Thus the surviving state space is broader than Route365's “gcd-one composite core + prime boundary”: it includes genuine composite incidence moduli on nontrivial common-gcd states, with explicit inverse-totient/Ramanujan lift weights.

**Classification:** proved exact reassembly formula.

---

## 9. Descendant compatibility

The fatal defect is already present on the clean layer, so no target/numerator descendant can repair Route365's claimed exact identity.

Nevertheless the blind G718 derivation also checked compatibility with the hostile-certified Route249/G571 descendants. After exact target/numerator descent and corrected h-coprimality expansion, the no-lift state has schematically

\[
R=a t c m D,
\qquad
h=tcy,
\qquad
j=amk,
\qquad
 aD\mid N-jp_1p_2,
\]

with

\[
(q/(tc),j)\text{ recovering }am
\]
only after the exact certified reductions.

Restoring an inducing lift `s` retains `(y,s)=1`. Applying the same lemma (718.3) produces an extra Ramanujan state

\[
\frac{c_s(k)}{\phi(s)}
=\frac{\mu(w)}{\phi(w)},
\qquad
w=s/(s,k),
\]

while the common physical frequency remains the no-lift one

\[
\boxed{j=amk.}
\]

The true incidence modulus remains the reduced `D`; the physical reduced modulus acquires the passive lift factor `w`. The `(a,t,c,m)` signs and one-count structure must be retained exactly.

A future whole-family theorem therefore has to cover the corrected lift-gcd state jointly with the Route249/G571 descendants; it may not set `w=1` silently.

---

## 10. What remains analytically hard

Several earlier conclusions survive the repair:

1. the primitive lift slice `s=1` is unchanged, so G679's prime-conductor `N/log N` boundary remains a valid benchmark;
2. the exact scale identity
   \[
   J P^2=Q^2=N
   \]
   remains unchanged;
3. absolute divisor switching has no new fixed-power room merely because the state coordinate is repaired;
4. prime sparsity cannot cover the positive-density composite near-primitive family;
5. no current audited theorem is known to give the needed extra logarithm while retaining the exact physical signs and descendants.

What does **not** survive is Route365's claimed exact elimination of most composite states. The analytic successor must now control the larger mask-aware family (718.25), not only a gcd-one physical composite core and prime boundary.

A suitable theorem would give an extra fixed negative logarithm for the signed, centered sum of

\[
\omega_{v,w}
\left(
1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}
\right),
\]

uniformly through the legal near-primitive lift and Route249/G571 descendant coordinates, **before** a positive norm erases the surviving Möbius/Ramanujan signs.

No such theorem is proved here.

---

## 11. Post-freeze comparison with unfinished G696

G696 was unfinished at comparison time: `RESULT.md` and `TRACE.md` were writable and there was no `RESULT.sha256`. Its read-time RESULT SHA-256 was

```text
a5d822b476709932cdcc3124f8b50b38bed3b67ed347f8c34589a9c82d3fc814
```

G696-only statements are therefore provisional by task rule.

### Parts that remain useful

- exact conductor decomposition `q=sr` and cancellation of the lift Möbius sign;
- the need to Poisson before positivity;
- the prime `s=1` specialization and G679 benchmark;
- the strategic conclusion that an extra logarithm, not a new fixed power, is the relevant near-primitive target.

### Parts requiring repair

G696 writes

\[
d\mid N-svku,
\qquad j=svk,
\qquad q/(q,j)=d,
\]

and then centers the state with baseline `mu(r)/phi(q)`. Those formulas omit the essential `(h,s)=1` mask and are exact only on the lift-trivial `s=1` slice. They do not describe the full fixed-small-lift family certified by Route206.

G696's Mertens input itself is not refuted by G718. What fails is its attachment to the claimed statewise baseline. The principal baseline for the literal mask-aware state is (718.23); whether its complete signed family is arbitrary-log negligible requires a new, correctly normalized proof.

---

## 12. Exact checker

`outputs/G718/CHECKER.py` preserves finite diagnostics for the algebra above. Final output:

```text
crt_fourier_cases 66 PASS
fixed_qj_state_cases 23138 PASS
G712_counterexample_weights [Fraction(-1, 2), Fraction(1, 3)] sum -1/6
G712_claimed_composite_interior_sum 0
G712_composite_cancellation REFUTED
v_reassembly_formula PASS
centered_true_incidence_modulus PASS
G718 EXACT DIAGNOSTICS PASS
finite checks are diagnostic only
```

The finite checks are not proofs of infinite asymptotics. The Fourier identity, state bijection, reassembly formula, and counterexample are proved algebraically in the text.

---

## 13. Claim classification

| Claim | G718 status |
|---|---|
| strict blind fence before provisional | **PASS** |
| blind provisional frozen before G696/G712/Route365 | **PASS** |
| exact lift coefficient `chi*(s)/phi(s)` | **hostile-certified input** |
| retained `(h,s)=1` is essential | **hostile-certified Route206/G490/G491 input** |
| masked CRT-Fourier identity (718.3) | **proved_lemma** |
| correct clean common frequency `j=vk` | **proved_lemma** |
| correct descendant common frequency remains `j=amk` | **proved structural consequence** |
| fixed `(q,j)` states parameterized by `v|G,w|R0` | **proved_lemma** |
| true incidence modulus is `d`, physical reduced modulus is `wd` | **proved_lemma** |
| exact Ramanujan state weight (718.18) | **proved_lemma** |
| state principal baseline `1/phi(d)` | **proved_lemma** |
| centered projector (718.21) | **proved_lemma** |
| G712 `j=svk`, `(q,j)=sv` for full lift family | **REFUTED** |
| G712/Route365 cancellation of every `g>1` composite interior | **REFUTED by exact counterexample** |
| corrected weighted composite reassembly (718.25)--(718.28) | **proved_lemma** |
| G696 exact kernel for all fixed-small lifts | **REQUIRES REPAIR / unfinished** |
| G696 principal-baseline deletion on corrected packet | **NOT ESTABLISHED; G696-only and provisional** |
| G679 prime `s=1` benchmark | **UNAFFECTED** |
| full one-extra-log composite theorem | **OPEN** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance

Controlling project inputs used before blind freeze include:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G718.md`, SHA-256 `9f6615b7fa32750373b0caae8de708331055df8bb7abd01895c03bc27dd3083f`;
- Route194 exact conductor decomposition;
- Route201 primitive divisor-projector;
- Route204 root-number/projector no-free-lunch;
- Route206 hostile-certified lift compression;
- Route237/243/249 fixed-small projector and common-frequency geometry;
- G478/G490/G491 exact lift twist and essential `(h,s)=1` mask;
- G571 hostile repair of the full descendant common frequency;
- G679 prime-conductor logarithmic boundary;
- Route358 only as a scope guardrail for composite near-primitive conductors.

Post-freeze comparison evidence:

- frozen G712 RESULT SHA-256 `8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca`;
- writable candidate Route365 SHA-256 at read time `a13699640281876b5007f1b7dc4e3709bb004f24d61100e559fd782012f3c75c`;
- unfinished G696 RESULT SHA-256 at read time `a5d822b476709932cdcc3124f8b50b38bed3b67ed347f8c34589a9c82d3fc814`.

No external theorem is used positively for the new G718 exact repair/refutation. No Lean/lake command was run. No push was performed.

---

## Parent-facing reusable statement

> **G718 repairs/refutes Route365's central composite-state collapse.** The near-primitive inducing lift `s=q/r` carries the hostile-certified exact mask `(h,s)=1`. When the primitive Gauss-projector state `r=vd` is h-Poisson transformed without dropping this mask, the period is `ds` and the exact Fourier transform contributes a Ramanujan sum `c_s(k)`. The congruence becomes `d|N-vkp_1p_2`, so the physical common frequency is `j=vk`, not `svk`. At fixed physical `(q,j)`, with `G=(q,j)` and `R0=q/G`, exact states are indexed by `v|G,w|R0` via `s=(G/v)w`, `d=R0/w`, `r=vd`, `k=j/v`; the true incidence modulus is `d`, while the physical reduced modulus is `wd`. The state weight is `mu(R0)/G * mu(v)v/[w phi(v)phi(w)]`. Hence G712's equal-weight divisor selector is not the literal packet. For `q=105,j=3`, the composite states `(s,r,v,d)=(1,105,3,35)` and `(3,35,1,35)` have weights `-1/2` and `+1/3`, summing to `-1/6`, whereas G712/Route365 predicts zero. Therefore the claimed exact cancellation of all nontrivial-gcd composite interiors is false. The corrected centered packet retains genuine composite incidence moduli with Ramanujan lift weights; G696's unfinished principal-baseline deletion also needs rederivation on this corrected packet. The prime `s=1` benchmark survives, but the full one-extra-log composite covariance remains open. M2 and Goldbach remain open.
