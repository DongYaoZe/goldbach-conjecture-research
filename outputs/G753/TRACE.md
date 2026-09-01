# G753 TRACE

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g753-260901`  
Logical session: `s_f5570897bd585dfa0f305dac`  
Write scope: `outputs/G753/` only

## T00 鈥?acquisition, protocol, durable session

User supplied `G753`, continuing the established Goldbach child protocol.

Started a new Local Shell durable logical session in Goal mode:

```text
session=s_f5570897bd585dfa0f305dac
label=goldbach-g753-260901
```

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G753.md`, SHA-256 `e0cc7f247d282e6f1bea16ac45ac5bd5f3b14709e77fac270897e03a3e303e13`.

Located and read:

- `tasks/BATCH_24_G746_G793_MANIFEST.md`, SHA-256 `2a576586a90f3da456ba15963d7c71d412d96a017f1e97bf2872d45fe1dfa06a`;
- `tasks/G753_PROMPT.txt`, SHA-256 `104c15129ddb34fcf2b644ade7270b79b95aa5c932f4f33f54c4b0e8812a21eb`.

The prompt defines durable child id `goldbach-g753-260901`. Bound the Local Shell session through LWS:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g753-260901 --session-id s_f5570897bd585dfa0f305dac
```

Binding succeeded.

Created a five-step Goal plan: controlling evidence; exact algebra; primary source; descendant uniformity; closeout.

## T01 鈥?controlling frozen evidence

Read:

- frozen G718 RESULT, controlling mask-aware corrected state;
- frozen G740 RESULT and TRACE, object of hostile audit;
- Route249 repaired common-frequency descendant geometry;
- Route243 repaired fixed-small-m Poisson/coprimality descendant;
- frozen G571 hostile repaired descendant common-frequency result.

Independently validated frozen evidence before relying on it:

```text
G718 RESULT sha256 56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  read-only=True  stored hash matches
G740 RESULT sha256 cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72  read-only=True  stored hash matches
G571 RESULT sha256 b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624  read-only=True  stored hash matches
```

Relevant synthesis hashes:

```text
Route249 11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099
Route243 810e612796e112c59d042662e88a7f4e759b0786876514d43923fc55213a659b
```

No unfinished sibling result is needed for the final verdict.

## T02 鈥?clean G718 packet reconstructed

Controlling clean state:

```text
G=(q,j), R0=q/G,
v|G, w|R0,
s=(G/v)w, d=R0/w, r=vd, k=j/v.
```

Exact state weight:

```text
omega_vw = mu(R0)/G * mu(v)*v / [w phi(v) phi(w)].
```

Centered projector:

```text
Pi_d = 1_{d|M} - 1/phi(d),  M=N-j p1 p2.
```

Composite primitive-conductor condition is `omega(vd)>=2` on this clean state.

This confirms G740 correctly started from G718 rather than obsolete Route365.

## T03 鈥?independent algebra audit

Created `outputs/G753/CHECKER.py` independently rather than reusing G740's checker.

Reproved algebraically and finite-checked:

```text
F(G)=sum_{v|G} mu(v)v/phi(v)=mu(G)/phi(G).
```

For clean composite primitive conductor:

```text
S_G(d)=F(G)    if d composite,
S_G(d)=F(G)-1  if d prime.
```

The `d=1` expression agrees with G718; centered `Pi_1=0`.

Derived clean unweighted Boolean divisor-shell zero mode:

```text
Z_G(M)=sum_{d|M,d>1} mu(d) S_G(d)
      = omega_eligible(M)-F(G).
```

This identity is exact under the stated complete eligible divisor-lattice model.

## T04 鈥?fixed-q sign audit

At fixed `(q,j)`, `R0=wd` is fixed and squarefree. Therefore exactly

```text
mu(w)mu(d)=mu(R0).
```

Thus the apparent Ramanujan/lift `mu(w)` is not an independent second sign once the complementary conductor sign is restored. G740's warning against reusing this sign passes.

Scope qualifier from G571: descendant signs such as `mu(a),mu(t),mu(r),mu(m)` are separate physical signs. G740's pass is only about the extra fixed-q `w` sign, not about every descendant M枚bius factor.

## T05 鈥?hostile scope counterexample for the hard zero mode

Checked whether G740's parent-facing phrase 鈥渃omplete corrected hard zero mode鈥?could literally mean the full fixed-`(q,j)` corrected packet.

The literal hard fixed-`q` state before principal subtraction is

```text
mu(R0)/G * sum_{w|R0,d=R0/w>1} S_G(d)/(w phi(w)) * 1_{d|M}.
```

This is not the unweighted `Z_G(M)`.

Exact example:

```text
G=1, R0=30, M=30, F(1)=1.
```

Then

```text
clean shell Z = omega(30)-1 = 2.
```

But prime d have S=0 and composite d=30,15,10,6 produce

```text
fixed-q hard sum
= mu(30) * [1 + 1/(2phi(2)) + 1/(3phi(3)) + 1/(5phi(5))]
= -103/60.
```

Therefore:

- G740 Section 6 identity itself PASS;
- interpretation as literal fixed-q complete hard state FAILS;
- correct label is clean/unlocalized cross-conductor d-shell diagnostic.

This became the main hostile repair.

## T06 鈥?descendant boundary-shift audit

Route249/G571 exact descendant:

```text
q=a m t c r,
j=a m k,
ar | N-j u,
(q/(tc),j)=a m.
```

Hence clean `G=(q,j)` is not the literal full descendant gcd coordinate.

Also fixed descendant factors enter the primitive conductor. To test the effect independently, introduced a fixed squarefree primitive-conductor cofactor `B` and defined

```text
S_{G,B}(d)=sum_{v|G, omega(B v d)>=2} mu(v)v/phi(v).
```

Exact algebra gives

```text
S_{G,B}(d)=F(G)    if omega(Bd)>=2,
S_{G,B}(d)=F(G)-1  if omega(Bd)=1,
```

with the obvious `Bd=1` correction.

The extended checker verified this over many squarefree triples.

Consequence: the clean 鈥減rime d gets F-1鈥?boundary is not invariant under descendants. If the fixed descendant primitive cofactor is already nontrivial, the boundary moves; if it already has at least two prime factors, every state is composite and the prime correction disappears.

G740 itself stated descendants were not restored. G753 confirms that this restriction is essential.

## T07 鈥?primary Lee--Leong source audit

Directly inspected local primary source:

```text
outputs/G357/sources/lee_leong_2208.06141v4.pdf
SHA256 5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6
```

Theorem 1.1 states: for `x>=x0>=e^363.11`, computable positive constants `c1(x0),c2(x0)` satisfy

```text
|M(x)| < c1(x0) x exp(-c2(x0) sqrt(log x)).
```

Also checked current arXiv metadata on 2026-09-01:

- active current version: v4, 26 Jul 2024;
- v3 in the submission history is withdrawn;
- v3 is not used anywhere in G753's positive argument.

Thus the source is admissible under the task's withdrawn-result rule.

## T08 鈥?independent `mu/phi` convolution and smooth theorem

Let

```text
f(n)=mu(n)/phi(n), h(n)=mu(n)/n.
```

Derived exact convolution

```text
f=h*g,
g(p^k)=-1/[p^k(p-1)] for k>=1.
```

For every fixed `0<theta<1`, prime-local weighted mass is `O(p^{-2+theta})`, so

```text
sum_n |g(n)| n^theta < infinity.
```

For fixed smooth compact support W:

```text
sum_n f(n)W(n/X)
 = sum_d g(d) sum_m mu(m)/m W(dm/X).
```

Split `d<=X^1/2` and `d>X^1/2`.

- Small d: Lee--Leong plus partial summation gives `exp(-c sqrt(log(X/d)))`, hence arbitrary fixed negative logarithms uniformly.
- Large d: the inner sum is absolutely `O_W(1)` and the weighted g-tail is fixed-power small.

Therefore

```text
sum mu(n)/phi(n) W(n/X) <<_{A,W} (log X)^(-A)
```

for every fixed A.

For the clean composite restriction, remove the prime contribution. An elementary internal Chebyshev argument yields `pi(x)<<x/log x`, so

```text
sum_p W(p/X)/(p-1) <<_W 1/log X.
```

Hence the clean composite-only sum is `O_W(1/log X)`.

G740's source-dependent principal-mode theorem passes.

## T09 鈥?Mertens descendant scope

The analytic weighted theorem transfers to uniformly smooth conductor-weight families with controlled seminorms.

It does not by itself control sharp arithmetic masks such as

```text
mu(d) 1_{d|N-jp1p2} W(d/X),
```

nor did G740 prove uniformity through all Route249/G571 target/numerator/coprimality masks.

The clean composite `1/log` boundary is also not uniform because descendant primitive cofactors alter which states are non-composite.

Final scope classification:

- all-squarefree smooth `mu/phi`: PASS as a component once the varying coordinate is genuinely smooth;
- clean composite prime boundary: PASS clean layer only;
- hard target incidence: OPEN;
- whole descendants: not established.

## T10 鈥?final mathematical verdict

G740 is not refuted. Its important clean-layer exact algebra and its smooth principal Mertens component are correct.

Required repairs:

1. call `omega_eligible(M)-F(G)` the unweighted clean `d`-shell zero mode, not the literal full fixed-q physical packet;
2. do not promote clean `S_G(d)` prime/composite coefficients to Route249/G571 descendants without restoring exact descendant primitive factors and corrected gcd coordinates;
3. retain the fixed-q no-reused-w-sign guardrail, but do not erase other descendant physical signs;
4. keep the smooth Mertens theorem separate from the hard divisor incidence.

M2 remains OPEN. Binary Goldbach remains OPEN.

## T11 鈥?diagnostics preserved

Final checker output preserved in `outputs/G753/checker.txt`:

```text
PASS F(G)=mu(G)/phi(G) and clean S_G(d) incidence coefficients
PASS descendant boundary shift: S_{G,B}(d) classified by omega(B*d)
PASS clean d-shell Z_G(M)=omega(M)-F(G)
PASS fixed-R0 sign recombination mu(w)mu(d)=mu(R0)
PASS scope guardrail: fixed-(q,j) full w-sum != clean d-shell zero mode -103/60 2
PASS exact convolution mu/phi=(mu/n)*g through n<500
G753 EXACT DIAGNOSTICS PASS
```

Finite checks are diagnostics only; RESULT contains the algebraic proofs.

## T12 鈥?protocol guardrails before closeout

No Lean/lake command was run. No push was performed. No shared synthesis or sibling output was edited. All writes are confined to `outputs/G753/`.

Closeout still to perform after writing this TRACE:

- rerun checker;
- marker/scope scan;
- secret scan;
- freeze RESULT read-only;
- write RESULT.sha256;
- verify hash/read-only;
- mark durable child complete with the final RESULT hash.


## T13 — final closeout

Final exact diagnostic rerun passed all checks. Marker scan for `TODO|TBD|PLACEHOLDER|FIXME` is clean after removing the checklist word itself. Owned-path git status contains only files under `outputs/G753/`; no shared file was edited by this child.

Local Shell `secret_scan` on `outputs/G753/**` returned zero findings.

Froze `RESULT.md` read-only and wrote `RESULT.sha256`.

Final RESULT SHA-256:

```text
793f1303a8b022c1aafec767cc925f2efbe2147b116c5608697eb0938edec5c1
```

Post-freeze verification: `RESULT.md` is read-only and `RESULT.sha256` matches the current file hash.

Durable completion is performed after this TRACE append using the same hash.

No Lean/lake. No push. Goldbach remains OPEN.
