# G606 RESULT — blind hostile duplicate of G599 high-shared-conductor graph deletion

Date: 2026-08-31  
Durable child: `goldbach-g606-260831`

## Executive verdict

\[
\boxed{\textbf{HOSTILE PASS, WITH A SHARPER EXPLICIT }(G,e,S)\textbf{ ENVELOPE}}
\]

G606 independently reconstructs the G599 high-shared-conductor deletion under the required strict blindness fence and finds the core argument correct.

On the hostile-certified principal determinant-top M1 packet, after exact determinant-gcd descent,

\[
q_j=q_0+a_0j,
\qquad J_e\asymp Ke,
\qquad (a_0,q_j)=1,
\]
with exact positive primitive-conductor weights
\[
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2},
\qquad w_q(d)\ge0,
\qquad \sum_{d|q}w_q(d)=1.
\]
Fix a dyadic inducing-cofactor cell `S=q/d` and a threshold `G>=1`. Let the expanded affine mean square retain only conductor-state pairs satisfying
\[
(d_1,d_2)\ge G.
\]
Then the complete selected component, including the ordinary `j_1=j_2` diagonal, obeys
\[
\boxed{
\mathcal M_{\ge G;R,S,e}
\ll
ARK^2S^{-4}
\left(\frac1G+\frac1{Ke}\right)N^{o(1)}.
}
\tag{606.1}
\]

The key graph estimate is exact and elementary:
\[
\boxed{
(q_{j_1},q_{j_2})
=(q_{j_1},j_2-j_1)
}
\tag{606.2}
\]
for distinct affine indices, so for fixed `j_1` the number of neighbors with a common conductor factor at least `G` is
\[
\boxed{
\deg_G(j_1)\ll \frac{Ke}{G}N^{o(1)}.
}
\tag{606.3}
\]

Consequently, on the true critical collar `e=K^{o(1)}` and for any fixed
\[
0<\gamma<1,
\qquad G=K^\gamma,
\]
(606.1) gives exactly
\[
\boxed{
\mathcal M_{(d_1,d_2)\ge K^\gamma}
\ll ARK^{2-\gamma}S^{-4}N^{o(1)}.
}
\tag{606.4}
\]
Thus the G599 `K^{-gamma}` high-shared-conductor **mean-square deletion is correct**.

The same argument works for the **true uncentered semiprime coefficient**
\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t),
\]
not only for a centered version: the proof uses no cancellation in `beta_K`, only its exact divisor-bounded pointwise multiplicity after the high-gcd component has been isolated inside the positive square.

Under the hostile-certified Route248 outer-Cauchy normalization, (606.1) also implies the physical determinant-top bound
\[
\boxed{
\mathfrak D^{top}_{\ge G;R,S,e}
\ll
\frac{HQR}{eS^2}
\left(\frac1G+\frac1{Ke}\right)^{1/2}N^{o(1)}.
}
\tag{606.5}
\]
In particular, for `G=K^gamma`, `0<gamma<1`, and critical `e=K^o(1)`,
\[
\boxed{
\mathfrak D^{top}_{\ge K^\gamma;R,S,e}
\ll
\frac{HQR}{eS^2}K^{-\gamma/2+o(1)}.
}
\tag{606.6}
\]
So the selected physical top-face component is power-small.

The complementary low-gcd conductor pairs remain open. If `S_i=K^{o(1)}` and
\[
(d_1,d_2)<K^\gamma,
\]
then
\[
\boxed{
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)},
}
\tag{606.7}
\]
which reproduces G599's low-gcd/high-CRT-modulus successor geometry but does not itself supply cancellation.

No whole M1 closure follows. Goldbach remains **OPEN**.

---

## 1. Blindness certificate

The G606 task required strict blindness before freezing a provisional: do not read `outputs/G599`, Route267, or Route274.

That fence was obeyed. Before the freeze G606 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G606.md`;
- hostile-certified Route248;
- hostile-certified Route254;
- exact positive conductor algebra from G564/G570 and its independent restatements in G579/G585;
- the true semiprime coefficient/factor-size cleanup in G563/G576/G593.

The independent derivation was frozen read-only as

`outputs/G606/PROVISIONAL.md`

with SHA-256

`E4F89BDA3B5864CCC74F3E5D1A58AB9F3B7EE70C418F30FDA21F30C2A6660F8B`.

Only after that freeze were G599, Route267, and Route274 opened.

The post-freeze comparison found no core error in G599. G606's independently derived formula (606.1) makes the `e` diagonal and the dyadic `S` weights explicit; on G599's near-full critical collar it reduces exactly to G599's displayed bound.

---

## 2. Hostile-certified starting geometry

Route248 gives the principal determinant-top coordinate. Let
\[
Q=N^{1/2},\qquad A=Q/K.
\]
On an exact determinant-gcd layer
\[
e=(a,r),
\qquad a=ea_0,
\qquad r=er_0,
\qquad N=eN_0,
\]
the affine moduli are
\[
\boxed{q_j=q_0+a_0j}
\tag{606.8}
\]
with inner length
\[
\boxed{J_e\asymp Ke.}
\tag{606.9}
\]
The complete outer-state count, including the relevant `k` family, is
\[
\boxed{\#\mathcal O_e\ll AR/e^2\,N^{o(1)}.}
\tag{606.10}
\]

On the determinant top face, G585/Route248 gives the exact unit relation
\[
\boxed{(a_0,q_j)=1.}
\tag{606.11}
\]
This is the indispensable input for the sparse graph bound.

The true semiprime coefficient remains
\[
\boxed{
\beta_K(b)=
\sum_{pt=b}\omega_P(p)\omega_{T_1}(t),
}
\tag{606.12}
\]
with the physical two-prime factorization retained. Route254/G593 separately removes target-forced nonunit overlap; G606 works on the genuine unit packet and does not reopen that deleted component.

---

## 3. Exact positive pair-conductor partition

On the determinant top face the primitive conductor `d|q` has exact nonnegative weight
\[
\boxed{
 w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2},
}
\tag{606.13}
\]
with
\[
\boxed{
 w_q(d)\ge0,
\qquad
\sum_{d|q}w_q(d)=1.
}
\tag{606.14}

For a fixed dyadic cofactor range `S=q/d`, define
\[
W_S(q):=
\sum_{\substack{d|q\\q/d\asymp S}}w_q(d).
\tag{606.15}
\]
The hostile-certified top-face envelope is
\[
\boxed{
0\le W_S(q)\ll S^{-2}N^{o(1)}.
}
\tag{606.16}
\]

After expanding a square, define the selected pair weight
\[
\boxed{
\Theta_G(q_1,q_2;S)
:=
\sum_{\substack{d_1|q_1,\ q_1/d_1\asymp S}}
\sum_{\substack{d_2|q_2,\ q_2/d_2\asymp S}}
 w_{q_1}(d_1)w_{q_2}(d_2)
 1_{(d_1,d_2)\ge G}.
}
\tag{606.17}
\]
Then exactly
\[
0\le \Theta_G(q_1,q_2;S)
\le W_S(q_1)W_S(q_2)
\ll S^{-4}N^{o(1)}.
\tag{606.18}
\]

This is the one-count legality point. The conductor states do **not** create new physical tuples. For each physical pair `(q_1,q_2)`, the full products of conductor weights sum to one; restricting to a subset of conductor pairs only decreases the total positive pair weight.

Moreover
\[
(d_1,d_2)\mid(q_1,q_2),
\tag{606.19}
\]
so
\[
\boxed{
\Theta_G(q_1,q_2;S)\ne0
\Longrightarrow
(q_1,q_2)\ge G.
}
\tag{606.20}
\]
This proves the requested implication “large shared conductor factor implies large shared physical-modulus factor” without assigning the same physical pair coefficient one more than once.

For two different dyadic cofactor cells `S_1,S_2`, the same proof gives the product envelope `(S_1S_2)^{-2}N^{o(1)}`. Restoring all dyadic near-full cofactor cells costs only `N^{o(1)}`.

---

## 4. Exact affine gcd identity

Take distinct indices and put
\[
\Delta=j_2-j_1\ne0.
\]
From (606.8),
\[
q_{j_2}-q_{j_1}=a_0\Delta.
\]
Using (606.11),
\[
\begin{aligned}
(q_{j_1},q_{j_2})
&=(q_{j_1},a_0\Delta)\\
&=(q_{j_1},\Delta).
\end{aligned}
\]
Thus
\[
\boxed{
(q_{j_1},q_{j_2})=(q_{j_1},j_2-j_1).
}
\tag{606.21}
\]

This identity is exact; there is no probabilistic input and no target average.

A useful immediate consequence is that every off-diagonal shared modulus/conductor divisor is at most the affine difference length `O(Ke)`.

---

## 5. Divisor-graph degree

Fix `j_1` and write `q=q_{j_1}`. If an off-diagonal neighbor has
\[
(q,q_{j_2})\ge G,
\]
then
\[
t:=(q,j_2-j_1)
\]
is a divisor of `q`, satisfies `t>=G`, and divides the nonzero difference.

Therefore
\[
\begin{aligned}
\deg_G(j_1)
&\le
\sum_{\substack{t|q\\t\ge G}}
\#\{0<|\Delta|\ll J_e:t|\Delta\}\\
&\ll
\sum_{\substack{t|q\\G\le t\ll J_e}}
\frac{J_e}{t}\\
&\ll
\frac{J_e}{G}\tau(q).
\end{aligned}
\tag{606.22}
\]
Since `q~Q=N^{1/2}`, the standard elementary divisor bound is
\[
\tau(q)=N^{o(1)}.
\]
Hence
\[
\boxed{
\deg_G(j_1)\ll \frac{Ke}{G}N^{o(1)}.
}
\tag{606.23}
\]

There is no hidden additive `tau(q)` term. If a divisor `t>J_e`, it cannot divide any nonzero physical difference of magnitude at most `J_e`.

Because of (606.20), (606.23) applies a fortiori to the conductor-pair graph selected by `(d_1,d_2)>=G`.

---

## 6. Restore the true semiprime coefficient

G606 does not scalarize the physical semiprime coefficient before locating the graph.

From (606.12), the number of ordered representations contributing at a fixed integer `b` is divisor-bounded. With the inherited bounded/logarithmic dyadic weights,
\[
\boxed{|eta_K(b)|\le N^{o(1)}.}
\tag{606.24}
\]
The same is true for the commonly used centered coefficient `beta_K^circ`, but no centering is needed for the positive high-gcd deletion.

This use is sign-safe: the physical `mu(q_1)mu(q_2)` factors remain in the exact expanded square through the conductor-pair selection. Only after the high-gcd component has been isolated do we take absolute values and use (606.24). We do not subsequently reuse a Möbius sign as a source of cancellation.

The two prime variables are not restored outside `beta_K`; hence no hidden `P`, `T_1`, or semiprime family multiplicity is created.

---

## 7. Complete mean-square restoration

The inherited conductor-selected affine mean square on a fixed `S,e,R` cell has trivial scale
\[
\boxed{
\mathcal M^{triv}_{R,S,e}
\ll ARK^2S^{-4}N^{o(1)}.
}
\tag{606.25}

### Off-diagonal

Using the outer-state count (606.10), the inner length (606.9), pair weight (606.18), graph degree (606.23), and semiprime envelope (606.24),
\[
\begin{aligned}
\mathcal M^{off}_{\ge G}
&\ll
\frac{AR}{e^2}
\cdot (Ke)
\cdot \frac{Ke}{G}
\cdot S^{-4}N^{o(1)}\\
&=
\boxed{
ARK^2S^{-4}G^{-1}N^{o(1)}.
}
\end{aligned}
\tag{606.26}
\]
The `e` factors cancel exactly. This is why the graph deletion is stable under the determinant-gcd layer restoration.

### Diagonal

For `j_1=j_2`, no divisor-graph saving is possible. The complete conductor-pair weight is at most `S^{-4}N^{o(1)}` and the true semiprime square is divisor-bounded. Thus
\[
\boxed{
\mathcal M^{diag}_{\ge G}
\ll
\frac{AR}{e^2}(Ke)S^{-4}N^{o(1)}
=
\frac{ARK}{e}S^{-4}N^{o(1)}.
}
\tag{606.27}
\]

Combining (606.26) and (606.27) yields (606.1).

If `G=K^gamma` and `e=K^eta`, the exact gain exponent relative to (606.25) is
\[
\boxed{
\delta=\min(\gamma,1+\eta).
}
\tag{606.28}
\]
For the critical `e=K^{o(1)}` collar and `0<gamma<1`, the graph term dominates the diagonal and gives (606.4).

This also clarifies a harmless endpoint issue not needed by G599: algebraically `gamma=1` still gives a `K^{-1+o(1)}` bound; for `gamma>1` the off-diagonal gains `K^{-gamma}`, but on small-e cells the ordinary diagonal caps the **whole** component at roughly `K^{-1}` unless `e` is correspondingly large.

---

## 8. Physical determinant-top consequence

Route248 identifies
\[
\mathcal M_{R,S,e}\ll ARK^{2-\delta}S^{-4}N^{o(1)}
\]
as a sufficient mean-square gain. Under its inherited outer-Cauchy normalization, the physical top-face mass receives the square-root gain:
\[
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{eS^2}K^{-\delta/2}N^{o(1)}.
\]
Applying the exact ratio in (606.1) gives (606.5).

Hence every fixed `0<gamma<1` high-shared-conductor component is genuinely power-small on a fixed-power strict M1 cell.

This is a **component deletion**, not a theorem for the complete near-full covariance.

---

## 9. Low-gcd complement

For the complementary near-full conductor states,
\[
(d_1,d_2)<K^\gamma.
\]
Since
\[
d_i=q_i/S_i\asymp QK^{-o(1)},
\]
we have
\[
[d_1,d_2]
=\frac{d_1d_2}{(d_1,d_2)}
\gg Q^2K^{-\gamma-o(1)}.
\]
This proves (606.7).

G606 agrees with G599's scope guardrail: `[d_1,d_2]` is the natural simultaneous CRT modulus for the two residue systems; it should not be automatically called the primitive conductor of one product character, because the two physical characters are evaluated on different affine forms.

The low-gcd/high-lcm family remains the analytic hard core. No current G606 argument supplies a fixed `K` power there.

---

## 10. Post-unblind comparison with G599 / Route267 / Route274

After freezing the blind provisional, G606 opened the blinded materials.

### Exact agreement

G599 independently has:

- the same unit affine gcd identity (606.21);
- the same graph degree (606.23);
- the same outer count `AR/e^2` and inner length `Ke`;
- the same off-diagonal `ARK^2/G` count;
- the same diagonal `ARK/e` count;
- the same positive pair-conductor partition legality;
- the same `K^{-gamma}` conclusion for fixed `0<gamma<1`;
- the same low-gcd lcm lower bound.

Thus the core G599 result receives a **hostile PASS**.

### G606 sharpening / bookkeeping clarification

G599 states the result on the critical near-full collar, where `S=e=K^{o(1)}`, and suppresses these factors inside `N^{o(1)}`. G606 retains them explicitly before specializing:
\[
\boxed{
\mathcal M_{\ge G;R,S,e}
\ll
ARK^2S^{-4}\left(G^{-1}+(Ke)^{-1}\right)N^{o(1)}.
}
\]
This is not a stronger cancellation theorem; it is a sharper one-count restoration formula showing exactly where the ordinary diagonal limits the gain.

G606 also verifies that the high-gcd estimate applies to the true uncentered semiprime coefficient, so the component deletion does not depend on a prior semiprime centering theorem.

### Route267 status consequence

Route267 was marked a one-child candidate pending blind/source duplication. G606 supplies the requested blind hostile duplicate of the **arithmetic component theorem**. Since no external theorem is used positively in the graph proof, no external source gate remains for that step.

Parent integration may therefore promote the high-shared-conductor graph deletion itself from candidate to hostile-certified component status, while leaving the low-gcd covariance and whole M1 open.

---

## 11. Exact finite diagnostics

`outputs/G606/check_g606.py` reports:

```text
G606 CHECK PASS
partition moduli 203
affine graph cases 184408
pair conductor cases 25600
mean-square ratio = 1/(K e) + 1/G
for G=K^gamma: delta=min(gamma,1+eta_e) if e=K^eta_e
on critical e=K^o and 0<gamma<=1: K^{-gamma+o(1)}
```

The checker verifies:

1. exact positive conductor partition on 203 odd squarefree moduli;
2. affine gcd identity whenever `(a0,q_j)=1`;
3. divisor-graph degree in 184,408 finite cases;
4. pair-conductor support and no-overcount in 25,600 cases;
5. the `e`/diagonal exponent ledger.

These are diagnostic finite checks only. The infinite-size statements above follow by direct algebra and divisor counting.

---

## 12. Claim classification

| Claim | G606 verdict |
|---|---|
| exact positive conductor pair refinement | **proved_lemma / PASS** |
| no physical pair double counting | **proved_lemma / PASS** |
| high shared conductor factor implies high shared modulus factor | **proved_lemma / PASS** |
| affine gcd identity `(q_j1,q_j2)=(q_j1,j2-j1)` | **proved_lemma / PASS** |
| divisor-graph maximum degree `<<Ke/G N^o` | **proved_lemma / PASS** |
| true semiprime coefficient pointwise restoration | **proved_lemma / PASS** |
| off-diagonal `G^-1` mean-square gain | **proved component bound / PASS** |
| diagonal `1/(Ke)` term | **proved / required guardrail** |
| exact envelope (606.1) | **proved_lemma** |
| G599 `K^-gamma` mean-square deletion for `0<gamma<1` | **HOSTILE PASS** |
| physical `K^-gamma/2` top-face consequence | **proved from certified Route248 normalization** |
| low-gcd lcm lower bound | **proved_lemma / PASS** |
| low-gcd/high-lcm covariance | **OPEN** |
| complete near-full M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The G599 high-shared-conductor graph deletion is real. The exact one-count statement is
\[
\boxed{
\mathcal M_{\ge G;R,S,e}
\ll
ARK^2S^{-4}
\left(G^{-1}+(Ke)^{-1}\right)N^{o(1)}.
}
\]
On the critical collar and for `G=K^gamma`, `0<gamma<1`, this becomes the advertised
\[
\boxed{
\mathcal M_{share\ge K^\gamma}
\ll ARK^{2-\gamma+o(1)}.
}
\]
The pair-conductor partition is positive and exact, the `e` powers cancel correctly off diagonal, the ordinary diagonal is restored correctly, and the true semiprime coefficient introduces no hidden polynomial family count.

The surviving M1 theorem is now legitimately restricted to low shared-conductor gcd / huge CRT-modulus pairs. That remaining cross-modulus centered semiprime covariance is still open.

\[
\boxed{\textbf{M1 OPEN. Goldbach OPEN.}}
\]
