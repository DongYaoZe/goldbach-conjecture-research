# G737 TRACE — M1 resonant versus Burgess-nonresonant character modes

Date: 2026-09-01
Durable child: `goldbach-g737-260831`
Logical session: `s_f68fe59f7c12487198610544`

## T00 — durable setup and scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G737.md` before substantive work. Started a new Local Shell logical session in Goal mode and bound

`goldbach-g737-260831 session=s_f68fe59f7c12487198610544`.

The task is not STRICT BLIND. Only `outputs/G737` is writable. Fixed adversarial even target `N` is retained throughout. No Lean/lake and no push.

## T01 — frozen G710 starting point

Read frozen `outputs/G710/RESULT.md` and TRACE. G710 introduced the exact pre-determinant two-circle coordinate and the formal Burgess near-miss. Maintained scales are

```text
Q=N^(1/2),
A=Q/K=N^(1/2-kappa),
R=Q K^(-o(1)),
kappa<1/12,
trivial centered M1 envelope = A R K^2 N^o(1).
```

G710's formal fixed-character calculation gives endpoint relative Burgess saving `N^-1/36` for `r=3`, but G710 did not establish that such a fixed-character interval occurs physically.

## T02 — frozen hostile G719 is the controlling repair

Read frozen/hash-valid `outputs/G719/RESULT.md`. This is essential because it hostile-audits G710.

G719 proves:

1. At fixed squarefree `q1,q2`, with `g=(q1,q2)`, `L=[q1,q2]`, the product map from detector character pairs to characters mod `L` is surjective with kernel `phi(g)`.
2. The number of detector pairs with true product conductor exactly squarefree `d|L` is `phi(g) phi^*(d)`.
3. Principal product character has normalized mass `1/phi(L)`.
4. Low product-conductor collar `d<=L K^-rho` has normalized mass `<<K^-rho N^o(1)`.
5. The formal Burgess family count does not cost an additional power because of the detector normalization.
6. Fatal attachment repair: fixed `q1,q2` imply `q2-q1=a0 Delta`, so fixed character/modulus leaves only divisor-many physical `a0`; if `a0` varies on its interval, the moduli and characters vary.

G737 does not revive the superseded physical interpretation of G710.

## T03 — certified M1 ancestry

Read hostile-certified Routes277/289/304/343.

- Route277 deletes high shared primitive-conductor gcd:
  `M_{>=D} << A R K^2 D^-1 N^o + A R K N^o`.
- Route289 deletes short row differences and cross-conductor semiprime overlap; the live core has `|Delta|=K^(1-o(1))`, low gcd and huge lcm, full cross-unit support, no shared semiprime prime.
- Route304 preserves the exact common-one-count selector on the determinant fibre via a normalized residue projector.
- Route343 deletes high determinant-excess valuations and proves post-determinant detector flatness.

Candidate Route364 was read only as candidate/planning evidence. Route367 confirms the maintained M1 wall remains the simultaneous two-delta/four-structure covariance.

## T04 — primary Burgess source

Read D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2, directly from the cached primary text.

The introduction states, for nonprincipal `chi mod q`,

```text
S(N;H) <<_{epsilon,r} H^(1-1/r) q^((r+1)/(4r^2)+epsilon),
```

uniformly in the interval start, when `q` is cube-free or `r<=3`.

The same paper's mean-value theorem keeps one fixed primitive character/modulus while varying separated interval starts. It is not a varying-modulus affine theorem.

Since `L=[q1,q2]` is squarefree, the formal fixed-modulus Burgess estimate is source-legal for every nonprincipal detector product character modulo `L`.

## T05 — exact fresh-detector conductor dimension

For the normalized double multiplicative detector, let

```text
g=(q1,q2), L=[q1,q2].
```

At common primes the first local character can be chosen freely after prescribing the product character, so the product map kernel is exactly `phi(g)`. Therefore:

```text
number of detector pairs with product conductor d
 = phi(g) phi^*(d),
normalized mass at conductor d
 = phi^*(d)/phi(L).
```

The principal product `d=1` is the only actual Burgess resonance. Its exact pair dimension is `phi(g)` and normalized mass is `1/phi(L)`.

This algebra was independently finite-rechecked in the task checker.

## T06 — fixed-power fresh low-conductor deletion

Define

```text
M_low(D;L) = (1/phi(L)) sum_{d|L,d<=D} phi^*(d).
```

Using `phi^*(d)<=d`, at most `tau(L)` divisors, and `L/phi(L)<=tau(L)`,

```text
M_low(D;L) <= (D/L) tau(L)^2.
```

Thus for fixed `rho>0`, `D=L K^-rho` gives

```text
M_low << K^-rho N^o(1).
```

The normalized low projector has absolute value bounded by its normalized number of terms even before using any physical signs. Therefore complete restoration of all physical families costs no extra character count and gives

```text
M_fresh,low << A R K^(2-rho) N^o(1).
```

This is an absolute character-mass deletion; no Mobius or centered-semiprime sign is reused.

## T07 — new G737 high-projector equivalence lemma

On the exact physical delta support,

```text
x_i = a0 b_i inverse(N0) mod q_i = 1.
```

Hence every detector character factor equals one. Consequently, coefficientwise on every physical state,

```text
P_low|phys  = M_low(D;L),
P_high|phys = 1-M_low(D;L).
```

For `D=L K^-rho`,

```text
P_high|phys = 1 + O(K^-rho N^o(1)).
```

If `M_hard` is the hard signed M1 packet and `M_high` is the same packet with the fully restored high-conductor projector, exact decomposition gives

```text
M_hard - M_high = M_fresh,low,
|M_hard-M_high| << A R K^(2-rho) N^o(1).
```

Therefore a fixed-power theorem for the fully restored high/nonresonant sector already implies a fixed-power theorem for the original hard M1 packet, up to the deleted collar.

This is the main new G737 no-free-lunch statement. The high detector sector is not lower-dimensional after restoration; it is almost the identity projector.

## T08 — formal Burgess gain still has no physical interval

At fixed `(q1,q2)`, `r=3` gives formally

```text
A^-1 |S_psi|
 << N^(-1/18+kappa/3+o(1)) g^-1/9,
```

hence `N^-1/36 g^-1/9` at `kappa=1/12`.

However the physical affine identity

```text
q2-q1=a0 Delta
```

means fixed `q1,q2` leave at most `tau(|q2-q1|)=N^o(1)` physical `a0` values. This is not an `A`-long interval. Letting `a0` vary makes `q1,q2,L` and the product character vary with it, outside the primary theorem interface.

Grouping by a fixed near-full product character also leaves only subpower-many physical `a0` states by frozen G719.

Conclusion: the requested complete-physical high/nonresonant Burgess deletion is not proved. A genuinely varying-modulus/vector-valued character covariance theorem would be new input.

## T09 — inherited primitive-character resonance

The task also has an older, inherited primitive-character conductor partition. These characters have already been scalarized in an earlier positive partition and must not be silently reused as fresh oscillatory signs.

Their resonance geometry can still be classified. If the two near-full squarefree primitive conductors are `d1,d2`, with `h=(d1,d2)`, then exclusive primes must survive in the product conductor; cancellation is possible only at common primes. Hence

```text
cond(psi1 conjugate(psi2)) >= d1 d2 / h^2.
```

Since `d_i=Q K^-o(1)`, a product-conductor deficit

```text
cond <= N K^-rho
```

forces

```text
h >= K^(rho/2-o(1)).
```

Choose fixed `gamma<rho/2`; hostile-certified Route277 then deletes the sector with `h>=K^gamma` by a fixed `K^-gamma` factor.

Thus inherited low-product-conductor resonance also descends to an already-certified lower-dimensional graph.

## T10 — strict-M1 semiprime opening context

Read G563 to ensure no hidden easy prime-opening path is being missed. On compact strict M1 cells it proves

```text
P/K^2  >= N^(1/6+eta_P),
T1/K^2 >= N^(1/12+eta_T).
```

Opening a semiprime prime therefore produces sparse incidence, not a long character interval that repairs T08. G737 makes no new positive semiprime-opening theorem.

## T11 — literature comparison not used positively

A cached current primary source on products of primes in residue classes (Kaisa Matomäki and Joni Teräväinen, *Products of Primes in Arithmetic Progressions*, arXiv:2301.07679v3; cached text SHA-256 `c954a2a6243e3f25e20c601c09cd17e73ed481edfdb54b0e6acc52d769f6676f`) was inspected as a no-match comparison. Its representation/dense-model theorems allow flexible products of primes and do not provide the fixed dyadic centered-semiprime, two-delta, varying-modulus covariance required here. No result from that paper is used positively.

## T12 — exact diagnostic checker

Created `outputs/G737/check_g737.py`. It independently checks finite character-group models and exponent arithmetic.

Final output:

```text
fresh q1=15 q2=21 g=3 L=105 kernel=2 principal_mass=0.0208333333333 PASS
fresh q1=35 q2=55 g=5 L=385 kernel=4 principal_mass=0.00416666666667 PASS
fresh q1=33 q2=65 g=1 L=2145 kernel=1 principal_mass=0.00104166666667 PASS
fresh q1=77 q2=91 g=7 L=1001 kernel=6 principal_mass=0.00138888888889 PASS
inherited d1=15 d2=21 h=3 floor=35 PASS
inherited d1=35 d2=55 h=5 floor=77 PASS
inherited d1=35 d2=65 h=5 floor=91 PASS
inherited d1=55 d2=77 h=11 floor=35 PASS
inherited d1=77 d2=91 h=7 floor=143 PASS
inherited_product_conductor_states=4605
burgess_formal_endpoint_r2=-1/48 r3=-1/36 PASS
ALL_G737_DIAGNOSTICS_PASSED
```

Finite checks are diagnostic only.

## T13 — final mathematical classification

The research verdict before repository finalization is fixed as follows:

- fresh principal resonance: exact, tiny normalized mass;
- any fixed-power fresh low product-conductor collar: fixed-power deleted;
- inherited primitive low-product-conductor resonance: forces high conductor overlap and is Route277-deletable;
- fully restored high fresh product-conductor projector: almost identity, not lower-dimensional;
- formal fixed-modulus Burgess exponent: source-correct;
- physical fixed-character `A`-interval: absent;
- complete high/nonresonant physical deletion: open;
- whole M1: open;
- Goldbach: open.

## T14 — provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
d04647f6751dc7e3c1d5506db63dcb8d333c3d4e925f870e14e76c5f5839fa5f  tasks/G737.md
9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b  outputs/G710/RESULT.md
e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d  outputs/G719/RESULT.md
414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44  Route277
683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0  Route289
259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8  Route304
ca9e5738d378b4a60dce2b242b983be0ed6d679cd74bf85a631e722d0381a4a6  Route343
d600da7dc1186122b1cf07bd56e724a4e79a3f5251860b044384c5ec5c8830da  candidate Route364
584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36  outputs/G563/RESULT.md
fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d  Heath-Brown Burgess primary text
f45b13c59f9816d828a16682270d9188f630c0226baf9a87b1c30cffd81e7804  outputs/G737/check_g737.py
```

Final freeze/hash/scope/secret/durable-completion evidence is appended below after those operations. The frozen RESULT will not be modified after freeze.

## T15 — frozen RESULT and pre-completion validation

Final repository validation before durable completion:

- `python outputs/G737/check_g737.py`: PASS;
- UTF-8 text scan: no control characters or trailing whitespace in RESULT/TRACE/checker;
- `RESULT.md` frozen read-only;
- final RESULT SHA-256: `9a7fa05cca7ea971cafcff53fc16ec3649e30641cc56d4b29b031c582694777c`;
- `RESULT.sha256` contains the same digest;
- scoped `git status --short -- outputs/G737` reports only the new G737 output tree;
- `git diff --check -- outputs/G737`: clean;
- scope: all task writes are under `outputs/G737` only;
- secret scan on `outputs/G737`: no findings;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T16 — durable completion

`lws child-complete` succeeded for `goldbach-g737-260831`:

- durable task status: `completed`;
- completion ref: `sha256:9a7fa05cca7ea971cafcff53fc16ec3649e30641cc56d4b29b031c582694777c`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT hash remained unchanged through completion.
