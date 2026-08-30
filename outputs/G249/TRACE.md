# G249 TRACE — complementary-divisor attack on Route118 post-BV large-d region

Date: 2026-08-30  
Durable child: `goldbach-g249-260830`  
Logical session: `s_6b2ce7b225d72b2afca65194`

## 0. Scope and protocol

Task: start from Route118/G243's exact post-BV residual
\[
\sum_q c_R(q)
\sum_{dk+qm=N,\ d/(d,q)>\sqrt{X_q}/\log^B X_q}
\mu(d)\mu(m)\log k,
\qquad X_q=N/q,
\]
and test whether the large actual divisor `d/(d,q)` makes the complementary divisor `k` short enough for another exact divisor/BV attack.

Constraints followed:

- read `00_RESEARCH_PROTOCOL.md` before substantive work;
- started a new durable logical session and bound it to `goldbach-g249-260830`;
- read task G249, Route116, Route118, and G243 independently;
- wrote only under `outputs/G249`;
- no Lean / lake;
- no push;
- preserved `TRACE.md` + `RESULT.md`;
- every claim below is marked as exact/proved, literature-dependent, finite sanity check, or open;
- Goldbach remains open.

Because the child is restricted to `outputs/G249`, no shared `audit/ACTIVITY.jsonl` file was edited.  This TRACE is the local audit record.

---

## 1. Source provenance

Observed SHA-256 hashes:

- `00_RESEARCH_PROTOCOL.md`  
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G249.md`  
  `eb529e7ac93c5c05ca718d115ee00c1f6bfd1fd5c87d94fd9b855b3f2ddef242`
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`  
  `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`  
  `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
- `outputs/G243/RESULT.md`  
  `6873a685a3ddefc493688c77b9ab928680ecfa1d6b99d89749aee7abfc0de04c`
- `outputs/G243/TRACE.md`  
  `f0f14b7987c5e7e6878b554d29c64518e43c2de9850890940d4006a2cd846e17`
- `literature/murty_vatwani_chowla.pdf`  
  `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`

Primary literature additionally checked via current arXiv pages:

- K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121.
- T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv:1509.05422.
- P. Letendre, *Truncated convolution of Möbius function and multiplicative energy of an integer n*, arXiv:1903.05629.

Murty–Vatwani Proposition 3 was independently extracted from the cached PDF with `pdftotext -layout`.  The proposition indeed sums moduli through `x^(1/2)/(log x)^B` and takes both `max_{a mod q}` and `max_{y<=x}`, so it is the all-residue/maximal-endpoint theorem required by Route118.

---

## 2. Imported exact starting point

Route118/G243 gives, for every prescribed final log saving `A`, a subpower cutoff
\[
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}
\]
and removes all `q>Q_A`, all `2<=q<=R`, and the complete actual-modulus Type-I sector.  Thus it is legitimate to start from
\[
T=
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\a_d>D_q}}
\mu(d)\mu(m)\log k,
\]
where
\[
a_d=d/(d,q),\qquad
D_q=X_q^{1/2}/(\log X_q)^B,
\qquad X_q=N/q.
\]

Selector facts retained throughout:

- `c_R(1)=1`;
- `c_R(q)=0` for `2<=q<=R` and, more generally, whenever `q>1` and `rad(q)<=R`;
- surviving `q>1` are `R`-smooth, `rad(q)>R`, and `q<=Q_A`;
- `sum |c_R(q)| tau(q)/q << (log R)^4`.

---

## 3. Exact gcd normalization

Set
\[
g=(d,q),\quad d=ga,\quad q=gb.
\]
If `mu(d)!=0`, then `d` is squarefree.  Therefore:

1. `g` is squarefree;
2. `(a,g)=1`, else a square divides `d`;
3. `(a,b)=1` by the definition of `g`;
4. hence `(a,q)=1`.

The equation becomes
\[
g(ak+bm)=N,
\]
so `g|N` and with `M=N/g`,
\[
ak+bm=M.
\]
Conversely these conditions reconstruct the exact gcd slice.  This gives formula (G249.2) in RESULT.

The complementary bound is sharper than the one stated in G243:
\[
k<M/a<M/D_q
=\frac{\sqrt{Nq}}g(\log X_q)^B.
\]

This `1/g` is real.  It does not by itself create a polylogarithmic `k` range because `g<=q=N^{o(1)}` while the leading scale is `sqrt N`.

Claim status: **proved algebraically**.

---

## 4. First attempt: fixed `k` and the actual complementary modulus

Fix `q,g,k`; write `b=q/g`, `M=N/g`, and `h=(b,k)`.  Solvability requires `h|M`.  After
\[
b=hb_1,\quad k=hk_1,\quad M=hM_1,
\]
with `(b_1,k_1)=1`, the equation is
\[
k_1a+b_1m=M_1.
\]
Choose one solution `(a_0,m_0)`.  Every solution is
\[
a=a_0+b_1t,\qquad m=m_0-k_1t.
\]
The summand is
\[
\mu(a_0+b_1t)\mu(m_0-k_1t),
\]
plus the interval cutoff `a>D_q`, positivity, and the periodic exclusion `(a,q)=1`.

This is the key obstruction: the complementary modulus does put each variable in a progression, but **both sequences are Möbius simultaneously**.  Murty–Vatwani Proposition 3 controls one Möbius progression against deterministic bounded-variation weights; it does not permit the second Möbius factor as an arbitrary coefficient.

Cauchy in `t` replaces one sign by `mu^2<=1` and yields only the trivial order of the interval.  No log saving appears.

Claim status: exact reduction; closure **open**.

---

## 5. Endpoint test: `k=1` versus `k=2`

### `k=1`

Exactly zero because `log 1=0`.  This endpoint must not be carried as an apparent hard singleton.

### `q=1,k=2`

Here `g=b=1` and for even `N=2M`,
\[
T_{1,2}=\log2\sum_{d>D_1}\mu(d)\mu(2(M-d)).
\]
The identity
\[
\mu(2r)=-\mu(r)1_{r\text{ odd}}
\]
gives
\[
T_{1,2}
=-\log2\sum_{1\le r<M-D_1,\ r\text{ odd}}
\mu(r)\mu(M-r).
\]

Thus the first nonzero complementary layer is already a long additive Möbius self-correlation.  The missing segment has length `D_1=sqrt(N)/log^B N`, which is smaller than `N/log^A N` for every fixed `A`.

This killed the optimistic sub-idea “all fixed or polylog `k` should be arbitrary-log negligible by one-Möbius BV.”  `k=2` is not a short sum in the true correlation parameter; it is length `asymp N`.

The current Chowla results checked do not supply the needed uniform natural-weight moving-target estimate.  The Matomäki–Radziwiłł–Tao theorem averages over many shifts, while Tao's two-point theorem is logarithmically weighted for fixed affine forms.  Our target changes with `M` and has no logarithmic weight.

Claim status: exact reduction + literature-status no-go; no assertion that the correlation is large.

---

## 6. Additive-share split: a real region can be deleted

The task also requested splitting by additive share.  This produced the positive result of G249.

Let `I subset [1,N]` be any interval of length at most `H`.  I proved the elementary uniform estimate
\[
\sum_{n\in I,\ n\equiv N(q)}\tau(n)
\ll \frac{H}{q}\tau(q)L+\sqrt N.
\]

Proof details:

- use `tau(n)<=2 sum_{u<=sqrt N,u|n}1`;
- for fixed `u`, `uv=N (mod q)` is soluble only if `(u,q)|N`;
- when soluble, `v` occupies one class modulo `q/(u,q)`;
- count at most `H(u,q)/(uq)+1` values of `v`;
- sum `(u,q)/u` using
  \[
  (u,q)=\sum_{r|(u,q)}\varphi(r),
  \]
  obtaining `<<tau(q)L`.

Now for `n=N-qm`,
\[
\sum_{dk=n}|\mu(d)|\log k\le L\tau(n).
\]
Therefore the contribution with `n<=H` or `n>=N-H` is, for fixed `q`,
\[
\ll H\tau(q)L^2/q+\sqrt N L.
\]

Summing the first term uses G243's harmonic selector budget.  The second uses
\[
|c_R(q)|\le\tau(q),\qquad
\sum_{q<=Q_A}\tau(q)\ll Q_A\log Q_A=N^{o(1)}.
\]
Thus the total is
\[
\ll H L^2(\log R)^4+N^{1/2+o(1)}.
\]
With `H=N/L^C` and `C` large in terms of the requested `A`, this is `O_A(N/L^A)`.

Interpretation:

- `n=dk<=H` means the prime-side/divisor share is very small;
- `qm=N-n<=H` means the reflected Möbius share is very small.

Both logarithmic endpoint collars are rigorously disposable.

Claim status: **proved lemma**, new strengthening of the Route118 residual.

---

## 7. Re-test `k=2` after deleting the collars

The central corridor imposes
\[
2d>H,\qquad N-2d>H.
\]
For `N=2M`, this is
\[
H/2<d<M-H/2.
\]
Because `H=N/L^C >> sqrt N/L^B=D_1` asymptotically, the original Type-II cutoff is redundant on this fixed layer.  Thus the central `q=1,k=2` contribution becomes exactly
\[
-\log2\sum_{H/2<r<M-H/2,\ r\text{ odd}}
\mu(r)\mu(M-r).
\]

Extending to the full interval costs only `O(H)` terms.  Hence the new positive collar deletion does not dissolve the no-go; it isolates the hard correlation away from all endpoints.

This is the sharpest structural certificate produced by G249.

---

## 8. Second exact divisor identity

To test the task's suggestion of “another exact divisor identity,” use
\[
\log k=\sum_{r|k}\Lambda(r).
\]
Write `k=r ell` and set `e=d ell`.  For fixed `e`, all representations correspond to divisors `d|e`; the Type-II indicator still refers to that original `d`.  Therefore
\[
T_q=\sum_{er+qm=N}\mu(m)\Lambda(r)A_q(e;D_q),
\]
with
\[
A_q(e;D)=\sum_{d|e,\ d/(d,q)>D}\mu(d).
\]

For `e>1`, full Möbius inversion gives
\[
A_q(e;D)
=-\sum_{d|e,\ d/(d,q)<=D}\mu(d).
\]

This looked promising because it removes the explicit `mu(d)` variable.  It did not close for two reasons:

1. the new coefficient is a deterministic **truncated Möbius divisor sum**, not a smooth sequence;
2. the other factor becomes `Lambda(r)` on the fixed-target equation `er+qm=N`.

At `q=1`, the truncated coefficient is exactly the object
\[
M(e,D)=\sum_{d|e,d<=D}\mu(d)
\]
studied by Letendre.  His theorem controls moments as the cutoff varies for a fixed integer `e`; here the cutoff is one fixed `D_q` while `e` runs through a coupled additive equation.  No averaging variable matches.

Trying to apply Murty–Vatwani to `m` also fails because `Lambda(r)A_q(e;D_q)` is not the monotone total-variation-`O(L)` weight used in Route118's successful Type-I step.

Claim status: exact identity; no applicable closure theorem found.

---

## 9. Prime-power and gcd endpoints

Checked separately as requested.

### Selector `q`

If `q>1` is a prime power, `rad(q)=p<=R`; hence `c_R(q)=0` exactly.  No prime-power slope survives Route118.

### Gcd `g`

Any nonzero term has `g` squarefree and `g|gcd(q,N)`.  Prime powers in `q` can still occur, but `g` contains each shared prime at most once because `d` is squarefree.

### Complementary `k=p^j`

No general vanishing.  For `q=1`,
\[
T_{1,p^j}=j\log p\sum_{d>D_1}\mu(d)\mu(N-p^jd),
\]
again a two-linear-form Möbius correlation.  Thus prime-power `k` is not a hidden easy endpoint.

### Second-identity `e=p^j`

Only the squarefree divisors `1,p` contribute, so
\[
A_q(p^j;D_q)=-1
\]
exactly when `p/(p,q)>D_q`, and is zero otherwise.  In particular it vanishes when `p|q`.

No missed singular endpoint was found.

---

## 10. Signed `q` / reciprocal-zeta test

The task explicitly asked to keep `c_R(q)` signed before triangle inequality.

For the **full** divisor expansion, fixing `y=N-dk` gives
\[
\sum_{q|y}c_R(q)\mu(y/q)=\nu_R(y).
\]
So exact selector recombination is available before Type-I deletion.

In the **post-BV** residual, however, the retained set depends on
\[
d/(d,q)>D_q.
\]
This is not a smooth dependence on `log q`; it changes at divisibility/gcd thresholds.  After the second identity the same issue is encoded by `A_q(e;D_q)`.  Hence the reciprocal-zeta moments of `c_R` cannot simply be paired with a Taylor expansion of the kernel in `q`.

This does not prove that signed `q` cancellation is impossible.  It proves the narrower no-free-lunch statement relevant to G249: **complementary-divisor reparameterization alone does not convert the actual survivor kernel into the smooth test class on which reciprocal-zeta cancellation is automatic.**

---

## 11. Finite sanity checks

A dependency-free local Python script was run without writing project files.

For every tested even `N=12..40`, `q=1..6`, and an artificial integer cutoff `D=2`, it verified numerically that:

1. the original residual sum over `d,k,m`;
2. the gcd-normalized formula over `g,a,k,m`;
3. the second-divisor formula over `e,r,m` with `A_q(e;D)`

all agree to floating-point tolerance.

A second check for even `N<50` verified the exact `q=1,k=2` transformation and that its difference from the full parity-restricted convolution is bounded by `D log 2`, as predicted.

These checks are algebraic sanity checks only, not evidence for any asymptotic estimate.

---

## 12. Failed / non-closing approaches

1. **“Large d means k is short, so sum fixed k by Möbius BV.”**  False as a mechanism: fixed `k` leaves two Möbius signs; `k=2` is already a length-`N` additive correlation.
2. **Cauchy after fixing k.**  Removes the second sign and gives only the trivial interval length.
3. **Treat k/(k,q) as the new BV modulus.**  The companion coefficient is another Möbius value on an affine form, not bounded variation.
4. **Open log k and group e=d ell.**  Exact, but yields truncated Möbius divisor coefficient times a resurrected `Lambda` factor.
5. **Use Letendre's truncated-convolution moments.**  Wrong averaging variable: his cutoff varies for fixed `e`; ours is one deterministic cutoff along a fixed-target additive family.
6. **Use only reciprocal-zeta moments of c_R.**  The survivor indicator is a divisor/gcd spike in `q`, not a smooth profile.
7. **Hope the endpoint collars contain the obstruction.**  They can indeed be removed, but the `q=1,k=2` correlation remains in the central corridor.

---

## 13. Durable claim ledger

### New proved content

- gcd-normalized Route118 residual;
- sharper complementary bound with factor `1/g`;
- elementary divisor-in-AP lemma uniform for arbitrary residue class;
- arbitrary-log deletion of both additive endpoint collars;
- exact central-corridor reduction;
- fixed-k two-linear-form parameterization;
- `k=1` exact zero;
- `q=1,k=2` central additive Möbius self-correlation identity;
- second exact divisor identity and prime-power endpoint formulas.

### Literature inputs checked

- Murty–Vatwani / Siebert–Wolke maximal all-residue Möbius BV;
- Matomäki–Radziwiłł–Tao averaged Chowla;
- Tao logarithmically averaged two-point Chowla/Elliott;
- Letendre truncated Möbius divisor-convolution moments.

### Open

- pointwise natural-weight cancellation of the central `k=2` atom;
- cancellation after averaging over `k` or the signed selector family strongly enough to include that atom;
- the central Route118 Type-II aggregate;
- Goldbach.

No proof of Goldbach is claimed.


---

## 14. Durable completion

`RESULT.md` was frozen with SHA-256

`715bdec1b9a4661a94f213babb632b4b5f91e7f40d29a899d84012b8eb40fb07`.

The first `child-complete` call was blocked by an old initial-spawn record `spawn_2f1e747dc5514339` still in state `ARMED`.  Its durable record had `window_handle=null`, `browser_pid=null`, `conversation_url=null`, and `worker_id=null`, proving that this particular spawn record had never acquired browser mutation authority or prompt-delivery evidence.  LWS `child-spawn-reconcile` exposed a state-machine inconsistency (`ARMED -> RECONCILE_REQUIRED` is attempted by reconciliation but forbidden by the registry transition table).  No browser open or Send was attempted.

The stale pre-send record was therefore terminalized through the registry's explicitly allowed typed transition `ARMED -> FAILED`, only after asserting all four browser/conversation identity fields were null.  The already-bound durable logical session remained the G249 worker.

`child-complete` then accepted the frozen RESULT hash and returned:

```text
child_task_id: goldbach-g249-260830
durable_task_status: completed
completion_ref: sha256:715bdec1b9a4661a94f213babb632b4b5f91e7f40d29a899d84012b8eb40fb07
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after hashing.
