# G125 TRACE — reflected rough Möbius quotient vs Runbo/Maynard coefficient hypotheses

Date: 2026-08-29  
Durable child: `goldbach-g125-260829`  
Logical session: `s_b1ad3291b92427fccd62daff`  
Active run: `r_998569e8a366bbd360380ae8`

Status at this entry: mathematical audit complete; `RESULT.md` written. Final hash/completion is appended below after verification.

Hard constraints observed throughout:

- writes restricted to `outputs/G125`;
- no Lean command;
- no `lake` command;
- no git push;
- no modification of parent synthesis/routes;
- growing residue `a=N` is **granted only as a stress-test assumption**, not claimed proved.

---

## 0. Durable-session setup

A new Local Shell logical session was started in Goal mode:

`session_id = s_b1ad3291b92427fccd62daff`

and bound from the LWS repository with the required command

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g125-260829 --session-id s_b1ad3291b92427fccd62daff
```

which returned

```text
goldbach-g125-260829 session=s_b1ad3291b92427fccd62daff
```

The Goal-mode plan had five stages: bind/protocol, required-source audit, independent coefficient stress test, write TRACE/RESULT, hash and complete.

---

## 1. Required inputs read

### Protocol and task

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G125.md`

Task-local question: at `alpha=N^(1/10-epsilon)`, grant the growing-residue extension and determine whether the remaining reflected rough Möbius quotient can be decomposed by Vaughan/Heath–Brown/Buchstab/Dirichlet convolution into a bounded number of coefficient families satisfying the literal Runbo/Maynard hypotheses, without losing the signed cancellation or completing back to Goldbach tautologically.

### Required predecessor audits

Read in full:

- `outputs/G99/RESULT.md`
- `outputs/G100/RESULT.md`
- `outputs/G114/RESULT.md`

Also read the parent Route064 least-prime and full-centered summaries as a consistency check; they were not modified.

### Primary Runbo source

Read the cached current source text

`outputs/G38/runbo_li_2602.20917.txt`

corresponding to Runbo Li, *Primes in Arithmetic Progressions to Large Moduli and Refinements of Harman's Sieve*, arXiv:2602.20917v6 (27 May 2026).

Primary items checked directly:

- Theorem 1.1 and its modulus-size/factor-weight interface;
- Condition A (Siegel–Walfisz);
- Condition B (no small prime factors);
- Lemmas 2.3–2.10, especially 2.5–2.10;
- the author's explicit warning that a convolution involving the `1` function can fail Condition B and therefore make Lemmas 2.5–2.8 inapplicable;
- Theorem 5.5 (trilinear modulus weights);
- Section 6 Condition C(L) (smooth at scale L).

### Primary Maynard source

Read the primary TeX archive

`literature/maynard_2006.08250_source.tar`

in memory, specifically `Uniform.tex`, and cross-checked against

`outputs/G38/maynard_2006.08250.txt`.

Primary items checked directly:

- Definition 1 (Siegel–Walfisz condition);
- Propositions 5.1, 5.2, 5.3;
- Proposition 5.4 (one arbitrary factor + three smooth factors);
- Heath–Brown identity;
- the rough/fundamental-lemma decomposition;
- smooth partition of unity;
- Separation of variables lemma and its proof/use.

No source statement was inferred from a secondary summary when the local primary text was available.

---

## 2. Recorded source hashes

Before creating `outputs/G125`, the following SHA-256 values were recorded:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
78BA1F33BE7AAE4F6146860DA0BF044349E07AC76B4E8EAAFAF7A88D39663A1C  tasks/G125.md
D3CE7BC5C90B871090406C3F2C666BE08B9A4C0234306924BD32C526F29A5EAA  outputs/G99/RESULT.md
06DCF76E4356E0DCA8CDD11CA0698BAA2BF183328D8A080571B778EF76ED5015  outputs/G100/RESULT.md
B3DAE17742B6926A5BDB10F522F47B916F25B3C8A2705D84E6A16B684511F228  outputs/G114/RESULT.md
3BE6CD6BD35CE83582C2336C16E03FE88FA930350202ED0FD5F7963EBA61565B  outputs/G38/runbo_li_2602.20917.txt
C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0  literature/maynard_2006.08250_source.tar
```

`outputs/G125` did not exist at the provenance check, so no pre-existing child output was overwritten.

---

## 3. Exact predecessor algebra retained

### 3.1 G99 physical least-prime packet

On squarefree composite complement

\[
m=N-n=pr,
\qquad p=P^-(m)\le\alpha,
\qquad r=uv,
\]

G99 pairs the two p-faces

\[
(d,k)=(pu,v),\qquad(d,k)=(u,pv)
\]

and proves the exact coefficient

\[
\mu(u)B_p(u),
\]

where

\[
B_p(u)=
\begin{cases}
0,&u\le\alpha/p,\\
\log(pu),&\alpha/p<u\le\alpha,\\
\log p,&u>\alpha.
\end{cases}
\]

The exact support retains `P^-(uv)>p`, squarefree support, `puv<N`, and the common Goldbach factor `Lambda(N-puv)`.

After squarefree expansion G99 obtains the exact modulus

\[
q=pugc^2=[pu,t^2].
\]

Thus some quotient arithmetic can be moved into the modulus, but a rough residual quotient remains.

### 3.2 G100 theorem-facing map

G100 identifies Runbo Theorem 1.1 as the strongest direct modulus-side near-hit with the favorable orientation

\[
q_1=u,\qquad q_2=p.
\]

At root total exponent `1/2`, `p=x^pi`, `u=x^(1/2-pi)`, Runbo's second size condition becomes

\[
3.5+5\pi<4,
\]

hence `pi<1/10`. G100's original fatal objection was the printed fixed residue. G125 deliberately grants that objection away and asks what remains.

### 3.3 G114 theorem-facing cutoff

G114 promotes

\[
\alpha=N^{1/10-\varepsilon_0}
\]

as the current theorem-facing cutoff because it matches the favorable Runbo/Maynard factor scale. It still leaves the rough shifted Möbius-prime interface unresolved.

---

## 4. First source-level correction: pure Möbius is SW-legal

I explicitly checked this before trying to refute the transport.

Runbo Condition A is followed by the statement that the condition certainly holds for `lambda_l=1`, for `lambda_l=mu(l)`, and for the displayed fixed-prime-product convolution.

Maynard's Definition 1 is likewise followed by the statement that `1`, `mu(n)`, and the prime indicator satisfy the Siegel–Walfisz condition.

Therefore the tempting objection

> “the quotient has `mu(r)`, so it cannot satisfy Siegel–Walfisz”

is **wrong**.

All later failure statements keep this correction explicit. The audit does not use a false SW obstruction.

---

## 5. Exact reflected variable and theorem-side dictionary

Take a signed centered stress packet

\[
T_p=\sum_r \mu(r)1_{P^-(r)>p}\Xi_p(r)\Lambda(N-pr),
\]

where `Xi_p` carries exact squarefree/coprimality/range conditions.

If a factor `u|r` is assigned to the favorable theorem modulus and `r=uv`, then on squarefree coprime support

\[
\mu(r)=\mu(u)\mu(v),
\]

and with

\[
q_0=pu
\]

the residual is

\[
\sum_v \mu(v)1_{P^-(v)>p}1_{(v,pu)=1}\Lambda(N-q_0v).
\]

Define

\[
\beta_{p,u}(v):=\mu(v)1_{P^-(v)>p}1_{(v,pu)=1}.
\]

Changing variable to the prime candidate

\[
n=N-q_0v
\]

gives

\[
\sum_{n\equiv N\,({\rm mod}\ q_0)}
\Lambda(n)\beta_{p,u}((N-n)/q_0).
\]

This gives the exact side dictionary:

| object | side |
|---|---|
| `p,u` and any promoted squarefree divisors | modulus side |
| `n=N-q0v` and its HB/Vaughan factors | prime side |
| `v=(N-n)/q0` | progression-step / reflected quotient side |
| `mu(v)1_{P^-(v)>p}` | reflected quotient coefficient |

This dictionary is the core of the audit. No notation is allowed to identify a quotient factor with a prime-side HB factor merely because both are called `m`, `n`, `r`, etc. in different papers.

---

## 6. Runbo interface audit

### 6.1 Theorem 1.1

Theorem 1.1 permits divisor-bounded complex weights on `q1,q2`. Granting `a=N`, the theorem can estimate a signed weighted family of ordinary prime progressions in residue `N`.

It does **not** contain a coefficient on the progression-step integer

\[
(N-n)/(q_1q_2).
\]

Thus the top theorem does not accept `beta_{p,u}(v)` where it actually occurs.

### 6.2 Theorem 5.5

The trilinear-modulus theorem similarly weights `q1,q2,q3`. Adding a third modulus factor can absorb one further divisor of `v`, but unless every quotient factor is absorbed, the same residual coefficient survives. The theorem does not create a quotient-coefficient slot.

### 6.3 Condition B

The source threshold is

\[
z_B=\exp(\log x(\log\log x)^{-3}).
\]

For `p<z_B`, the exact support `P^-(v)>p` permits nonzero coefficients at integers with a prime factor in `(p,z_B)`, so Condition B fails literally.

I also checked the author's own warning: Runbo remarks that a Type-I convolution involving the `1` function fails Condition B, and therefore Lemmas 2.5–2.8 cannot be applied. This confirms that Condition B is not intended as an ignorable decoration.

### 6.4 Lemma 2.9

This lemma is an important possible loophole because the author says it requires no non-fixed coefficient to satisfy Condition A. I checked its actual statement. The middle coefficient is not arbitrary: it is an interval indicator or a specific rough indicator. A signed rough Möbius coefficient on the reflected quotient is not among the permitted forms, and the side mismatch remains anyway.

### 6.5 Lemma 2.10

I checked the source statement because it might have absorbed arbitrary rough coefficients. It does not. Long variables are required to carry the specific rough indicator at the paper's threshold. A long `mu * rough` terminal is not one of those long coefficients.

### 6.6 Condition C(L)

The source definition requires `lambda_l=eta(l/L)` for a smooth function `eta`. Arithmetic rough Möbius is not Condition C. Dyadic localization does not change that fact.

---

## 7. Maynard interface audit

### 7.1 Propositions 5.1–5.3

The primary TeX confirms that the arbitrary divisor-bounded coefficients are attached to variables in a product congruence

\[
nm\equiv a\pmod{qr}.
\]

Those variables multiply to the prime-side object being distributed. They are not progression-step factors.

Trying to put `v` into one of these coefficient slots would change the arithmetic problem from primality of `N-qv` to distribution of `v` (or products of factors of `v`) in an AP. The missing `Lambda(N-qv)` would then become a new affine coefficient, i.e. the same problem in another notation.

### 7.2 Proposition 5.4

The primary TeX explicitly requires one arbitrary divisor-bounded factor `alpha_m` and three smooth functions `psi_1,psi_2,psi_3`. The smooth variables again multiply into the prime candidate. Rough Möbius cannot be silently treated as one of the smooth factors.

### 7.3 Separation of variables lemma

I checked the lemma and proof rather than relying on a summary. It handles a bounded number of multiplicative inequalities

\[
n_1^{a_1}\cdots n_r^{a_r}\le B
\]

by short-interval subdivision, assuming the rectangular product-AP estimate is already available. In applications Maynard separately fixes signs so the nonnegative hypothesis is respected.

This can remove dependencies such as “a certain subproduct lies in a Type-II range.” It does not turn

\[
v=(N-n)/q_0
\]

into a factor of `n`, and it does not make `mu(v)` a smooth coefficient.

---

## 8. Dirichlet-convolution transport: exact invariant

Start with

\[
S(q_0)=\sum_v\beta(v)\Lambda(N-q_0v).
\]

Suppose exactly

\[
\beta=a*b.
\]

Then

\[
S(q_0)=\sum_d a(d)\sum_e b(e)\Lambda(N-q_0de).
\]

If `d` stays on the quotient side, the reflected coefficient remains. If `d` is promoted, let `q_1=q_0d`; then

\[
S(q_0)=\sum_d a(d)\sum_e b(e)\Lambda(N-q_1e),
\]

so `b(e)` is the new reflected coefficient.

This proves the finite-promotion invariant used in `RESULT.md`:

1. partial promotion leaves a nontrivial quotient coefficient; or
2. total promotion makes the modulus equal to the whole complement.

No special property of Möbius was used here. It is a side-of-variable statement.

---

## 9. Exact Buchstab stress test

Maynard's primary fundamental-lemma reduction was read directly. Its second term has a terminal rough factor

\[
1_{P^-(m)>p}.
\]

For squarefree Möbius support, peeling a prime and a coprime factor gives

\[
\mu(pdm)=-\mu(d)\mu(m).
\]

Therefore after a Buchstab step the residual signed arithmetic is again

\[
\mu(m)1_{P^-(m)>p'}.
\]

Iterating `J` times merely raises/relabels the rough threshold and extracts `J` ordered factors. For every fixed `J`, the global small-`p` range contains quotients with more than `J` prime factors, so the same terminal remains.

This is the requested minimal surviving illegal coefficient, not a vague “sieve remainder.”

---

## 10. Small-`p` / Condition-B phase

The global least-prime packet includes primitive primes far below `z_B`.

A standard primorial argument suffices: if `N` were divisible by every prime up to `C log N` for large enough fixed `C`, their product would exceed `N`. Hence some odd prime

\[
p\ll\log N
\]

satisfies `(p,N)=1`. Such `p` is `N^{o(1)}` and is below both `alpha=N^(1/10-epsilon_0)` and `z_B`.

For every fixed `J`, sufficiently large `N` permits a product of `J+1` distinct primes greater than such `p` inside the available quotient range. Thus no fixed global bound on `Omega(v)` exists in this phase.

Consequences:

- `P^-(v)>p` does not imply Runbo Condition B;
- peeling all factors below `z_B` cannot terminate in bounded depth uniformly over this phase;
- the small-`p` region cannot be declared solved by the fixed-power prime-count argument.

I deliberately do **not** transfer this Condition-B objection to Maynard Propositions 5.1–5.3, which have different hypotheses.

---

## 11. Fixed-power fairness check

For

\[
p\asymp N^\pi,\qquad \pi>0\text{ fixed},
\]

roughness gives

\[
\Omega(v)=O_\pi(1).
\]

Also `p>z_B` for large `N`, so the literal Condition-B support issue disappears. Fixed-prime-count pieces are compatible with Runbo's stated Condition-A examples after the usual localization/ordering bookkeeping.

This is an important negative check on the refutation: **there is no universal arithmetic-coefficient failure merely because `mu` is present**.

The global obstruction persists because the coefficient is on the reflected quotient, and because full promotion of all of its factors generally exceeds the favorable modulus geometry.

---

## 12. Heath–Brown and Vaughan stress test

Maynard's source Heath–Brown identity decomposes `Lambda(n)`, with `n` the prime candidate. Insert

\[
n=N-q_0v.
\]

After the identity, all HB factors multiply to `n`. The target coefficient is still

\[
\beta((N-n)/q_0),
\]

which depends on the **whole** HB product and `q0`. It cannot be assigned to one HB factor without changing the function.

Vaughan's identity has the same sidedness. It can rearrange the prime-side von Mangoldt weight but does not produce an identity that moves a quotient-side Möbius function through the affine reflection.

Using `mu*1=epsilon` on the quotient side does not help in bounded depth: truncation leaves a long Möbius residual; completing the divisor identity all the way reconstitutes the full divisor/endpoint cancellation that G99 already classifies as the tautological boundary rather than a new distribution theorem.

---

## 13. Squarefree expansion stress test

G99's exact expansion

\[
\mu^2(puv)=\sum_{t^2\mid puv}\mu(t)
\]

with `t=gc` produces modulus

\[
q=pugc^2.
\]

This operation was tracked by variable side:

- `g,c` move some squarefree arithmetic into the modulus;
- the remaining quotient still has a rough least-prime selector;
- in the centered signed packet, the surviving parity coefficient remains Möbius on that quotient;
- `c^2` consumes additional modulus size and couples to the already chosen factors.

Thus squarefree expansion is compatible with the finite-promotion invariant rather than defeating it.

---

## 14. Full-complement promotion loophole — checked and retained

I specifically tried to refute my own “wrong-side” conclusion by promoting the **entire** reflected quotient.

Let `m=N-n` and dyadically localize

\[
M<m\le2M.
\]

Then the target point `n=N-m` lies in

\[
N-2M\le n<N-M.
\]

Conversely, if `m` is in the same shell, `n` is in this interval, and `n≡N (mod m)`, then

\[
N-n=km
\]

with `1/2<k<2`, so the only positive integer possibility is `k=1` (ignoring harmless boundary equality conventions).

Hence the exact identity

\[
\sum_{m\sim M}\lambda_m\Lambda(N-m)
=
\sum_{m\sim M}\lambda_m
\sum_{n\in[N-2M,N-M),\ n\equiv N\,(m)}\Lambda(n)
\]

holds.

This means a uniform-residue AP theorem **can** remove the reflected-step coefficient if the full complement itself is an admissible modulus and `lambda_m` has the required factor structure. The interval can be obtained by differencing two cumulative AP estimates.

This is a genuine partial escape and invalidates any over-broad claim that “reflection is intrinsically incompatible with AP theorems.”

Why it does not close G125:

- the hard theorem-facing organization deliberately uses a proper factor `q0=pu` near the root range;
- the full complement is `m=q0v` and can be much larger than the theorem's admissible modulus;
- promoting all `v` destroys the favorable modulus budget exactly where a long reflected quotient survives;
- the least-prime relation `P^-(r)>p` also couples modulus factors and is not automatically a product of independent `lambda_1(q1)lambda_2(q2)` weights.

The correct no-go is therefore **simultaneous**: short/favorable modulus + nontrivial reflected quotient, not reflection alone.

---

## 15. Quantitative Runbo promotion slack at the root

For reference, if the current modulus has

\[
p=x^\pi,\qquad u=x^\upsilon,
\]

and a further quotient factor `d=x^\delta` is promoted into `q1=ud`, Runbo Theorem 1.1 requires

\[
2(\upsilon+\delta)+\pi<1,
\]

and

\[
7(\upsilon+\delta)+12\pi<4.
\]

At the root relation `upsilon+pi=1/2`, this gives

\[
\delta<\frac{\pi}{2}
\]

and

\[
\delta<\frac1{14}-\frac{5\pi}{7}.
\]

Near `pi=1/10-epsilon_0`, the second slack is only `O(epsilon_0)`. For subpower `p` (`pi=o(1)`) the first slack is only subpower. Therefore the exact quotient can have far more multiplicative length than can be promoted while keeping the favorable root theorem.

This is the geometry counterpart of the finite-promotion invariant.

---

## 16. Moving Route006 endpoint / cancellation audit

The physical G99 p-face cancellation must happen before theorem absolute values.

The two original p-faces sit in different Route006 modulus/endpoint presentations. Pairing them produces the short exact `B_p(u)` coefficient, but applying separate discrepancy bounds first would destroy that cancellation.

Maynard's separation lemma cannot repair this after the fact: it assumes an estimate for rectangular multiplicative-factor families and only removes bounded multiplicative inequalities.

The full-centered Route064 formula supplies a consistency check from the other direction. Once the entire mean kernel is restored, the apparent derivative term simplifies and the surviving centered coefficient becomes the rough shifted Möbius parity itself. That representation no longer hides the endpoint inside a restricted mean, but it displays the illegal reflected quotient directly.

So no representation examined simultaneously makes

1. the face cancellation,
2. the moving endpoint,
3. the rough/squarefree selector,
4. the Möbius parity,
5. and the theorem coefficient side

all legal under the listed inputs.

---

## 17. Minimal surviving illegal coefficient and first exact failure

The stable terminal is

\[
\beta_z(w)=\mu(w)1_{P^-(w)>z}
\]

(up to coprimality and size cutoffs) in

\[
\sum_w\beta_z(w)\Lambda(N-Qw).
\]

**First exact interface failure:** with `Q` held at the favorable theorem-sized proper modulus, `beta_z(w)` is a coefficient of the progression step, whereas neither Runbo's top theorem nor Maynard's Type-II/Triple theorem has such a coefficient slot.

Secondary literal failures:

- Runbo Condition B for small `z` / small `p`;
- Runbo Condition C and Maynard smooth slots;
- bounded Buchstab termination on the small-`p` phase;
- modulus-budget loss if all quotient factors are promoted;
- pre-absolute-value Route006 face cancellation and moving endpoint.

This ordering matters: Condition A is **not** the first failure and pure Möbius itself is SW-legal.

---

## 18. Tautology boundary

Two exact completions were explicitly rejected as proof steps:

1. completing quotient Möbius inversion through all divisors until only the unit quotient remains, if the resulting identity merely reconstructs the original shifted prime point rather than producing a theorem-sized discrepancy;
2. replacing the G99 high-divisor packet by the full complementary divisor identity that returns the already-known low/high exact relation.

These are legitimate algebra but do not create new distribution information. G125 therefore does not classify them as a legal Runbo/Maynard transport.

---

## 19. Final audit conclusion

After granting the growing residue, the coefficient problem remains unresolved by the listed literature.

The strongest accurate statement is:

> **A theorem-sized full-complement shell can be transported to an ordinary AP interval, but the hard root-factor packet cannot keep its favorable proper modulus and simultaneously eliminate the nontrivial reflected rough Möbius quotient with any checked bounded-depth decomposition.**

The minimal surviving illegal object is

\[
\mu(w)1_{P^-(w)>z}
\]

on the progression step in `Lambda(N-Qw)`.

A new theorem must accept this reflected coefficient (or prove a genuinely bounded legal decomposition that leaves the modulus within range). Current Runbo/Maynard statements do not.

Goldbach remains open.

---

## 20. Output/write audit

Files intentionally created by G125:

- `outputs/G125/RESULT.md`
- `outputs/G125/TRACE.md`

No other task output is required. No Lean/lake command was issued. No git push was issued.

`RESULT.md` is hashed after this write; the hash and durable child-completion command/result are appended below.

---

## 21. Final RESULT hash and durable completion

Final SHA-256 of `outputs/G125/RESULT.md`:

```text
9A08ABB2027D9EFDDA51DCA574959F31105A37EC4264E5D708AE5069B2C6C1BE
```

The durable child was then marked complete from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g125-260829 --completion-ref 'sha256:9A08ABB2027D9EFDDA51DCA574959F31105A37EC4264E5D708AE5069B2C6C1BE' --json
```

LWS returned:

```json
{
  "child_task_id": "goldbach-g125-260829",
  "durable_task_status": "completed",
  "completion_ref": "sha256:9A08ABB2027D9EFDDA51DCA574959F31105A37EC4264E5D708AE5069B2C6C1BE",
  "generation": 1,
  "protocol_revision": 4,
  "legacy_task_state": "COMPLETED"
}
```

The `RESULT.md` file was not modified after its hash was fixed. G125 is complete.
