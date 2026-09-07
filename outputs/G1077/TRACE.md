# G1077 TRACE — I30 wildcard after Route431

Date: 2026-09-02
Target: one fixed adversarial sufficiently large even integer `N`
Durable child: `goldbach-g1077-260901`
Logical session: `s_20e8d93d8894d7ca085bbbc8`
Write boundary: only `outputs/G1077/`

No target averaging. No Lean/lake. No push. Physical one-count and Mobius/kappa/root-number/Buchstab chronology are preserved. No sign erased by inherited positivity is reused.

## T00 — protocol, task, binding

Directly read:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
f12852458e282c68bec8cf3787e4b2d37ab26eb8ae9bad6a39209182a08bdd8c  tasks/G1077.md
aeee971aca7b3a825ad323b600ce20cc09d35cb4e1e02938b8396820ed9a3e2d  tasks/G1077_PROMPT.txt
```

`tasks/G1077_PROMPT.txt` gives durable id `goldbach-g1077-260901`. The new logical session was bound successfully with the LWS child-bind command.

G1077 is not STRICT BLIND.

## T01 — maintained starting frontier

Directly read maintained synthesis:

```text
8a37fec8ee8bfca3bb4e0f25a1bca1e42b39ce65018c8218aed5ac0dfbaf936f  synthesis/PARENT_ROUTE_431_I30_wave37_joint_calibration_frontier.md
1cafbec8ebfed389930d784aa7e5a3082505848018ebfb24d2eb980bb8b0d910  synthesis/PARENT_ROUTE_433_wave37_maintained_frontier.md
```

Binding Route431 facts:

1. hostile physical top energy is `P^(6+o(1))`;
2. sufficient target is `P^(11/2-2delta+o(1))`, so the missing relative power is `P^(-1/2-2delta)`;
3. top q scale is `Q=P^(1/2+o(1))`;
4. q coherence removes a blind q-Cauchy tax but earns no automatic physical `Q^-1`;
5. the physical h-weight is hostile-certified as a common `P^epsilon`-rank smooth family at packet level;
6. the surviving theorem should be a genuinely joint physical restriction-relative trace before final positivity.

I30 is OPEN.

## T02 — frozen load-bearing ancestry and provenance fences

Directly inspected, frozen/hash-valid where used positively:

```text
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
0828c3b9b9dad5574d57668527c16849e94507e9b2aedc7266e203f2953524d9  outputs/G1007/RESULT.md
f271ae18cd0928ec260b183caea1485100677542ba6c7ea9cb8ff39501a66875  outputs/G1008/RESULT.md
7d7935313b63b4f320203200680f535e29caa48f6f313d6905e05f580657402f  outputs/G1011/RESULT.md
```

Important provenance repairs during G1077:

- `outputs/G1012/RESULT.md` exists and is read-only, but there is no `RESULT.sha256` sidecar. Its detailed final was used only as comparison/provisional evidence; every load-bearing complete-discriminant statement used by G1077 is rederived below.
- `outputs/G1013/RESULT.md` is read-only but its current sidecar does not match its current RESULT hash. Therefore G1077 does not cite that artifact as a frozen premise. The packet-level low-rank h-coherence used here is taken from maintained Route431/task input; G1077 needs only a generic `R=P^epsilon` rank parameter.
- G953 contains an older sentence crediting a full physical `Q^-1`; that part is superseded by frozen G1007/G1008. G1077 uses only G953's fixed-conductor sampled-discriminant algebra as a comparison, and independently rederives the required theorem.

No unfinished sibling result is promoted.

## T03 — exact q-frame neutrality

Frozen G1008 proves, for every Dirichlet character `psi` modulo `q`,

\[
R_q(d;\psi)=\frac1q\sum_{r\bmod q}^{*}\overline{\psi(r)}e_q(-rd),
\]

and exact finite Fourier Parseval gives

\[
\boxed{\sum_{d\bmod q}|R_q(d;\psi)|^2=\frac{\varphi(q)}q.}
\tag{T03.1}
\]

Therefore

\[
\boxed{\frac1q\sum_{d\bmod q}|R_q(d;\psi)|^2=\frac{\varphi(q)}{q^2}=q^{-1+o(1)}.}
\tag{T03.2}
\]

But on a dyadic family `q~Q`,

\[
\boxed{\sum_{q\asymp Q}\frac{\varphi(q)}{q^2}\asymp1.}
\tag{T03.3}
\]

Thus the complete q-frame is positive-energy neutral after all `Q` channels are counted. This is exactly the G1007/G1008 calibration repair.

## T04 — independent rederivation of the complete-discriminant Bessel theorem

Let `M` be odd squarefree and define the quadratic character

\[
\chi_M(n)=\prod_{p\mid M}\left(\frac np\right).
\]

For an interval `I` of `H<=M` integers and coefficients `b_h`, set

\[
S_M(\Delta;b)=\sum_{h\in I}b_h\chi_M(h^2-\Delta).
\tag{T04.1}
\]

For an odd prime `p`, the exact local correlation is

\[
\sum_{\Delta\bmod p}
\left(\frac{h_1^2-\Delta}{p}\right)
\left(\frac{h_2^2-\Delta}{p}\right)
=
\begin{cases}
p-1,&h_1^2\equiv h_2^2\pmod p,\\-1,&\text{otherwise.}\end{cases}
\tag{T04.2}
\]

Equivalently the local kernel is

\[
p\,1_{h_1^2\equiv h_2^2\,(p)}-1.
\]

CRT gives

\[
K_M(h_1,h_2)
:=\sum_{\Delta\bmod M}
\chi_M(h_1^2-\Delta)\chi_M(h_2^2-\Delta)
=
\sum_{e\mid M}(-1)^{\omega(M/e)}e\,
1_{h_1^2\equiv h_2^2\,(e)}.
\tag{T04.3}
\]

For squarefree `e`, the congruence `h_2^2=h_1^2 mod e` occupies at most `2^omega(e)` residue classes. On an interval of length `H`, the symmetric relation matrix has row degree at most

\[
2^{\omega(e)}(H/e+1).
\]

Schur's test gives

\[
\left|
\sum_{h_1^2\equiv h_2^2\,(e)}b_{h_1}\overline{b_{h_2}}
\right|
\le2^{\omega(e)}(H/e+1)\|b\|_2^2.
\tag{T04.4}
\]

Expanding the square and summing divisors therefore yields

\[
\boxed{
\frac1M\sum_{\Delta\bmod M}|S_M(\Delta;b)|^2
\le B_M(H)\|b\|_2^2,
}
\tag{T04.5}
\]

where

\[
\boxed{
B_M(H):=3^{\omega(M)}\frac HM+
\prod_{p\mid M}\left(2+\frac1p\right).
}
\tag{T04.6}
\]

On the bounded-factor-count I30 clean top cells, `B_M(H)=P^o(1)`; for a two-prime `C` or four-prime product `L` it is absolute at power scale.

Classification: new rederived `proved_lemma`; no external theorem.

## T05 — exact fused ambient frame: tensoring q and discriminant frames is still neutral

Define the product-frame coefficient

\[
\mathcal F_{q,M}(d,\Delta;b)
:=R_q(d;\psi)S_M(\Delta;b).
\tag{T05.1}
\]

Because the ambient variables `d mod q` and `Delta mod M` are independent complete coordinates, T03 and T04 multiply exactly:

\[
\begin{aligned}
\frac1{qM}
\sum_{d\bmod q}\sum_{\Delta\bmod M}
|\mathcal F_{q,M}(d,\Delta;b)|^2
&=
\left(\frac1q\sum_d|R_q(d;\psi)|^2\right)
\left(\frac1M\sum_\Delta|S_M(\Delta;b)|^2\right)\\
&\le
\boxed{
\frac{\varphi(q)}{q^2}B_M(H)\|b\|_2^2.
}
\end{aligned}
\tag{T05.2}
\]

Summing one dyadic q-family gives

\[
\boxed{
\sum_{q\asymp Q}
\frac1{qM}\sum_{d,\Delta}
|\mathcal F_{q,M}|^2
\ll P^{o(1)}B_M(H)\|b\|_2^2.
}
\tag{T05.3}
\]

There is **no negative power of Q** on the right. Therefore merely placing the q frame and quadratic-discriminant frame inside one larger tensor-product Hilbert energy does not calibrate the physical q baseline. The q^-1 average of one q is exactly compensated by the Q moduli.

This is stronger than saying two separate black boxes are critical: their literal complete tensor product is also critical.

Classification: new `proved_lemma` / exact method-class no-go.

## T06 — sampled low-rank discriminant theorem, rederived

Let states `z` carry nonnegative weights `u_z`, discriminants `Delta_z mod M`, and vectors `b_z` in one common `R`-dimensional subspace `V` of `ell^2(I)`, with `||b_z||_2<=B`. Put

\[
W=\sum_z u_z,
\qquad
\Omega=\max_{\delta\bmod M}
\sum_{z:\Delta_z=\delta}u_z,
\qquad
D_{\rm eff}=W/\Omega.
\tag{T06.1}
\]

Choose an orthonormal basis `e_1,...,e_R` for V. Cauchy in the basis coordinates gives

\[
|\langle b_z,v_{\Delta_z}\rangle|^2
\le B^2\sum_{j=1}^R|\langle e_j,v_{\Delta_z}\rangle|^2,
\]

where `v_Delta(h)=chi_M(h^2-Delta)`. Grouping by `Delta`, using the fiber bound `Omega`, then T04.5 gives

\[
\boxed{
\sum_z u_z|S_M(\Delta_z;b_z)|^2
\le
\Omega\,M\,R\,B_M(H)\,B^2.
}
\tag{T06.2}
\]

The coefficient-blind pointwise Cauchy bound is

\[
\sum_z u_z|S_M(\Delta_z;b_z)|^2
\le H W B^2.
\tag{T06.3}
\]

Thus the relative factor certified by sampled complete-discriminant Bessel is

\[
\boxed{
G_{M,\Delta}
\ll
P^{o(1)}\frac{MR}{H D_{\rm eff}}.
}
\tag{T06.4}
\]

This is independently rederived; no reliance on the unfrozen G1012 artifact is needed.

## T07 — vertical-multiplicity lemma: q labels do not create discriminant support

Frozen G886 proves that once a repaired orbital cell `(A,B,C)` is fixed, the DFI residue/character data occur only in scalar Gauss/product-character coefficients; the clean orbital discriminant

\[
\Delta=4AB\pmod C
\]
is independent of the DFI residue labels. Route431/G1007/G1008 likewise treat q as the DFI frame coordinate, not a new orbital discriminant coordinate.

Therefore, in any fixed-conductor sampled-discriminant application in which q labels are added to the state set but do not alter the physical/orbital discriminant, the q labels are **vertical multiplicities over the same Delta fibers**.

This has an exact weighted consequence requiring no flatness assumption. For any weights, because

\[
D_{\rm eff}=W/\Omega
\]
and `Omega` is at least the average weight per occupied discriminant fiber,

\[
\boxed{D_{\rm eff}\le \#\{\Delta_z\text{ occupied}\}.}
\tag{T07.1}
\]

Duplicating every physical state by Q q-labels can increase both `W` and the corresponding fiber weights, but cannot increase the number of occupied Delta values. Hence q-cardinality cannot be counted as transverse entropy.

On the literal fixed-C repaired far family, only the common physical `d` is universally certified to move the discriminant. Its cardinality is

\[
\#d=P^{1+o(1)}.
\tag{T07.2}
\]

Thus, absent a separately proved additional orbital label that genuinely moves Delta,

\[
\boxed{D_{\rm eff}\le P^{1+o(1)}.}
\tag{T07.3}
\]

Classification: exact weighted support lemma + frozen G886 dependence input.

## T08 — fixed-C q x discriminant fusion cannot earn physical Q^-1

At the clean top fixed-conductor scale,

\[
Q=P^{1/2+o(1)},
\qquad
C=P^{2+o(1)},
\qquad
H=P^{1+o(1)},
\qquad
R=P^{\epsilon+o(1)}
\tag{T08.1}
\]

with arbitrarily small fixed `epsilon>0` from the maintained h-weight coherence.

Suppose one tries to obtain the entire missing physical factor `Q^-1 P^-rho` from one sampled fixed-C discriminant Bessel after exact q weights have been inserted. T06.4 requires

\[
\frac{CR}{H D_{\rm eff}}
\le Q^{-1}P^{-\rho+o(1)},
\]
so necessarily

\[
\boxed{
D_{\rm eff}
\ge
Q P^{\rho}\frac{CR}{H}
=P^{3/2+\rho+\epsilon+o(1)}.
}
\tag{T08.2}
\]

Even for `rho=0`, earning only the missing physical `Q^-1` requires

\[
D_{\rm eff}\ge P^{3/2+\epsilon-o(1)}.
\tag{T08.3}
\]

But q-independent discriminant support gives T07.3:

\[
D_{\rm eff}\le P^{1+o(1)}.
\]

Therefore:

\[
\boxed{
\text{a fixed-C complete-discriminant Bessel architecture cannot calibrate the missing physical }Q^{-1}\text{ by counting q labels as extra transverse states.}
}
\tag{T08.4}
\]

This is a theorem-interface no-go for that architecture, not an impossibility theorem for the actual arithmetic packet.

The exponent gap is already `P^(1/2)` before the requested transverse `P^-rho` is included.

## T09 — fixed product modulus L is even farther from a fused closure

Independently of the provisional G1012 artifact, apply T04-T06 with an odd squarefree product modulus

\[
L=C_1C_2=P^{4+o(1)}
\]

and the same physical h length

\[
H=P^{1+o(1)}.
\]

On coprime cross-conductor states CRT combines the two local quadratic characters into a single character modulo `L`; this is elementary multiplicativity. The low-rank pair-weight space has `R=P^epsilon` after taking pair products of a `P^(epsilon/2)` one-row approximation.

The sampled fixed-L Bessel factor is therefore

\[
G_{L,\Delta}
\ll
P^{o(1)}\frac{LR}{H D_{\rm pair,eff}}
=
\frac{P^{3+\epsilon+o(1)}}{D_{\rm pair,eff}}.
\tag{T09.1}
\]

To make this one fixed-L positive mechanism simultaneously earn `Q^-1 P^-rho`, one would require

\[
\boxed{
D_{\rm pair,eff}
\ge
Q P^{\rho}\frac{LR}{H}
=P^{7/2+\rho+\epsilon+o(1)}.
}
\tag{T09.2}
\]

By physical one-count, the common d-family has only `P^(1+o(1))` states. Fixed product-modulus conductor factorizations contribute at most divisor-sized `P^o(1)` multiplicity on the bounded-factor-count corridor. Even the deliberately illegal/over-generous relaxation to two independent d copies gives only `P^(2+o(1))`, still far below T09.2.

Therefore freezing `L` and then asking complete-discriminant Bessel to calibrate q as well as transverse power is quantitatively impossible within this method class.

This rederives the fixed-L criticality from exact complete-discriminant algebra and adds the repaired q-calibration cost; no G1012 final is used positively.

## T10 — what remains genuinely open

T05, T08 and T09 rule out three tempting but non-joint fusions:

1. tensor the complete q and Delta frames and hope their normalizations multiply to a physical saving;
2. treat q labels as extra fixed-C discriminant entropy;
3. freeze product modulus L and use q labels to raise fixed-L pair-discriminant support.

All three fail because q is a frame coordinate whose complete dyadic energy is neutral and, after the G886 repair, q does not itself move the orbital discriminant.

What is **not** ruled out is precisely the Route431 target: variation of the product modulus / orbital data while q, physical defect and the moving conductor remain in one operator before any positive split by C or L.

A clean successor theorem is a graph-restriction relative trace for the actual physical state map

\[
z\mapsto(q_z,d_z,C_z,\Delta_z)
\]

that proves directly

\[
\boxed{
\mathcal E_{\rm top}^{\rm I30}
\ll P^{11/2-2\delta+o(1)}
}
\tag{T10.1}
\]

from the hostile `P^(6+o(1))` physical baseline while all coordinates remain coherent.

An equivalent normalized theorem may state that the physical graph restriction inside the fused `(q,d,C,Delta,h)` frame has squared operator norm

\[
\boxed{\ll P^{-1/2-2\delta+o(1)}}
\tag{T10.2}
\]

relative to the same hostile physical input normalization.

The word `graph` is load-bearing: it must exploit a relation among the moving physical coordinates, not merely the marginal Parseval/Bessel norms of q and Delta.

A factorized proof is allowed only if its first factor is an independently proved **physical** q/defect restriction `P^6 -> P^6/Q` and its second factor is proved on the same structured image. Otherwise the old double-credit problem returns.

## T11 — strongest G1077 classification

New proved content:

1. complete-discriminant Bessel T04 for arbitrary odd squarefree modulus, independently rederived;
2. exact fused ambient q x Delta frame neutrality T05;
3. low-rank weighted sampled-discriminant theorem T06, independently rederived;
4. exact vertical-multiplicity lemma T07: q duplication does not increase discriminant effective support when q does not move Delta;
5. fixed-C fused q/discriminant calibration no-go T08;
6. independently rederived fixed-product-L threshold with repaired q calibration T09.

No new external theorem is used positively.

The result is a **strict theorem-interface compression**, not a Goldbach proof and not a proof that every possible joint trace fails.

I30 remains OPEN. Binary Goldbach remains OPEN.
