# G782 RESULT — H4 reflection autocorrelation: target-mean-square and entropy transport barriers

Date: 2026-09-01  
Durable child: `goldbach-g782-260901`  
Logical session: `s_1e4eed99a18dbc7108d075e5`

## Executive verdict

\[
\boxed{\textbf{NEW FOURIER / ENTROPY BARRIER CERTIFICATE; NO NEW H4 DELETION.}}
\]

G782 does **not** prove the fixed logarithmic saving required by G729, does not close H4, and does not prove Goldbach.

It does produce three useful advances for the parent search.

1. **Complete determinant-shift averaging has an exact zero-mode obstruction.** If the G729 reflection sequence on one root lattice is
   \[
   B(t)=R_{2c_2}(x_0-2Pt),\qquad R_T(x)=\lambda(x)\lambda(T-x),
   \]
   and one optimistically removes the physical kernel and sums every legal nonzero shift between `H` lattice points, then
   \[
   \boxed{
   \sum_{\substack{t,u\in I\\t\ne u}}B(t)B(u)
   =\left(\sum_{t\in I}B(t)\right)^2-H.
   }
   \tag{782.1}
   \]
   Thus the full `s`-average is not a third independent Liouville convolution. Its coherent channel is exactly the square of a **fixed-target sparse reflection sum**. Any Fourier/dispersion argument that controls only nonzero modes but does not remove this channel is incomplete.

2. **A new August 2026 theorem is a very close comparison, but its averaging resource is absent in H4.** Krishnarjun Krishnamoorthy, *On a conjecture of Corradi and Katai*, arXiv:2608.13266v1 (13 Aug 2026), proves arbitrary-log target mean-square cancellation for the ordinary binary Liouville-Goldbach convolution and arbitrary-log pointwise bounds for the `k>=3` convolutions. In particular, for
   \[
   G_2(N)=\sum_{a+b=N}\lambda(a)\lambda(b),
   \]
   Proposition 1 gives
   \[
   \boxed{
   \sum_{n\le X}\left|\frac{G_2(n)}n\right|^2
   \ll_A \frac{X}{(\log X)^A}.
   }
   \tag{782.2}
   \]
   However the H4 internal targets are not a dense target family. The certified target-gcd descent has
   \[
   c=de\,c_2,
   \qquad
   \mathcal T_{d,e}=2c_2=\frac{2c}{de},
   \tag{782.3}
   \]
   with fixed adversarial row target `c`. Hence the distinct H4 reflection targets form a subset of the divisor descendants of `c`, of cardinality at most `\tau(c)=c^{o(1)}` and potentially only one admissible target in a hard range. Krishnamoorthy's exceptional-target estimate is therefore compatible with **every physically selected H4 target being exceptional**. A dense target mean square cannot be restricted to this prescribed divisor family at fixed-log cost.

3. **Entropy decrement has a second exact obstruction beyond nonmultiplicativity.** The physical root lattice has modulus
   \[
   q=2P=2akgh,
   \qquad x\equiv x_0\pmod q.
   \]
   Multiplication by a prime `p` preserves that lattice iff
   \[
   \boxed{q\mid(p-1)x_0.}
   \tag{782.4}
   \]
   Writing `q_*=q/(q,x_0)`, this is `p≡1 (mod q_*)`. When `q_*` is macroscopic, the small primes used by entropy-decrement arguments do not remain in the physical lattice at all. Even in the exceptional lattice-preserving case, G729's identity
   \[
   \frac{R_T(px)}{R_T(x)}=-\lambda(T-px)\lambda(T-x)
   \tag{782.5}
   \]
   recreates a hard binary Liouville correlation. Thus an entropy method would require a genuinely new **outer-state transport theorem** preserving the one-count and physical kernel; ordinary entropy decrement cannot simply be averaged over the existing outer family.

The conclusion is negative but sharper than G729: determinant-shift averaging and target-mean-square averaging each have an exact reason they do not supply the missing fixed logarithm, and small-prime entropy transport fails already at the root-lattice level.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting packet

Use the frozen G729 packet, whose `RESULT.md` SHA-256 is

`61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`.

On one cleaned primitive H4 state,

\[
P=akgh,
\qquad \mathcal T=2c_2,
\]

and the exact arithmetic sign is

\[
\lambda(M)\lambda(M+c_2s)
=R_{\mathcal T}(x)R_{\mathcal T}(x+2Ps),
\qquad
R_{\mathcal T}(x)=\lambda(x)\lambda(\mathcal T-x).
\tag{1.1}
\]

On the exact root lattice,

\[
x_t=x_0-2Pt,
\qquad
B(t):=R_{\mathcal T}(x_t),
\tag{1.2}
\]

and the four-endpoint sign becomes exactly `B(t)B(t+s)`.

The actual physical coefficient `\mathcal K_\omega(t,s)` contains the inherited punctured Fourier-overlap, smooth/localizer, kappa/root-number and one-count data. It is not translation invariant in general and is never replaced below by a free auxiliary sign.

The natural unsaved scale on a hard `(d,e)` state is

\[
\mathfrak S_{d,e}\asymp \frac{Y^2}{d^2eK}=\frac Ke H^2,
\qquad
H\asymp\frac{Y}{dK}.
\tag{1.3}
\]

The desired G729 theorem is a fixed-log saving for the full signed physical aggregate before any additional positive norm.

---

## 2. Exact zero-mode identity for complete determinant-shift averaging

Let `I` be any finite interval of `H` root-lattice indices and let `b_t` be any `±1` sequence. Then

\[
\sum_{\substack{s\ne0\\t,t+s\in I}}b_tb_{t+s}
=
\sum_{\substack{t,u\in I\\t\ne u}}b_tb_u
=
\left(\sum_{t\in I}b_t\right)^2-\sum_{t\in I}b_t^2.
\]

For `b_t=B(t)` this gives (782.1):

\[
\boxed{
\sum_{\substack{s\ne0\\t,t+s\in I}}B(t)B(t+s)
=\left(\sum_{t\in I}B(t)\right)^2-H.
}
\tag{2.1}
\]

This says that even the **maximally complete** determinant-shift average does not manufacture an independent averaging variable. In the constant-kernel model, its coherent part is the square of the first moment of the sparse fixed-target reflection sequence.

Equivalently, a Toeplitz Fourier transform of the autocorrelation has a zero-frequency component governed by `|sum B|^2`. Controlling only oscillatory/nonzero Fourier modes cannot close the packet unless the physical coefficient has an independently proved centering identity that removes this mode.

The real `\mathcal K_\omega(t,s)` is more complicated, so (2.1) is **not** asserted as the exact physical H4 sum. It is an optimistic architecture benchmark: if even the complete unweighted shift family collapses to a fixed-target first moment, then `s`-density alone is not the missing entropy. Any successful use of the true kernel must exploit a signed non-Toeplitz feature or an exact centering before positivity.

**Classification:** `proved_lemma / new architecture certificate`.

---

## 3. New primary-source near-match: Krishnamoorthy 2026

Primary source cached at

`outputs/G782/sources/krishnamoorthy_2608.13266.pdf`

with SHA-256

`44a4e41bfde51dfdf89c0e1976f5b6c4143266e9ed30da201d5813669d51ce69`.

Krishnamoorthy defines

\[
G_k(N)=\sum_{a_1+\cdots+a_k=N}\lambda(a_1)\cdots\lambda(a_k).
\]

Theorem 1 proves, for every fixed `k>=3` and every fixed `A>0`,

\[
\boxed{
|G_k(N)|\ll_{A,k}\frac{N^{k-1}}{(\log N)^A}.
}
\tag{3.1}
\]

For `k=2`, the pointwise Corradi--Katai problem remains open. Proposition 1 proves the normalized target mean square (782.2), and Theorem 2 proves that for every fixed `\delta>0`, the set

\[
\{n\le X:|G_2(n)|>\delta n\}
\]

has cardinality

\[
\ll_A \delta^{-2}\frac{X}{(\log X)^A}.
\tag{3.2}
\]

The proof uses the normalized Liouville exponential sum

\[
S(X,\alpha)=X^{-1/2}\sum_{n\le X}\lambda(n)e(n\alpha),
\]

Davenport's uniform exponential-sum bound, and Parseval. Its decisive gain for the binary problem comes from **summing the Fourier coefficients over the target variable**.

This source was not present in the frozen G731 literature raid. It is therefore genuinely new comparison evidence for the current wave.

No theorem from this paper is used positively to claim an H4 deletion.

**Classification:** `literature / new near-match`.

---

## 4. Why the new target mean square cannot attach to H4

The hostile-certified target-gcd descent, integrated in frozen G672, has

\[
E=dE_1,
\qquad k=ek_2,
\qquad n=de\,n_2,
\qquad c=de\,c_2,
\tag{4.1}
\]

with one deterministic state `(d,e)` for each original tuple. The row target `c` is fixed adversarially. Therefore

\[
\boxed{c_2=\frac{c}{de}.}
\tag{4.2}
\]

Consequently the possible reflection targets lie in

\[
\boxed{
\left\{\frac{2c}{q}:q\mid c,\ q=de\text{ legal}\right\}.
}
\tag{4.3}
\]

There are at most `\tau(c)=c^{o(1)}` distinct values, and the target-gcd architecture itself does not guarantee even two admissible values in the hard range. If the fixed row target has no nontrivial divisor below the target-gcd cutoff, only `q=1` occurs there.

This is fundamentally too sparse for (782.2)--(3.2). To quantify the loss, suppose one dyadic target block contains a prescribed physical set `S⊂[X,2X]` of size `m`. From (782.2) and Cauchy,

\[
\begin{aligned}
\sum_{n\in S}|G_2(n)|
&\le 2X\sqrt m
\left(\sum_{n\in S}\left|\frac{G_2(n)}n\right|^2\right)^{1/2}\\
&\ll_A
X^{3/2}m^{1/2}(\log X)^{-A/2}.
\end{aligned}
\tag{4.4}
\]

The trivial total scale is `mX`. Thus the relative factor supplied by this restriction is

\[
\boxed{
\sqrt{\frac Xm}\,(\log X)^{-A/2}.
}
\tag{4.5}
\]

For a prescribed divisor family `m=X^{o(1)}`, (4.5) is polynomially **larger** than one for every fixed `A`; no fixed logarithm can pay it. The exceptional-set formulation (3.2) says the same thing: its permitted exceptional set has size `X/log^A X`, enormously larger than any `X^{o(1)}` divisor-descendant family, so the theorem gives no reason a prescribed H4 target must be nonexceptional.

Moreover H4 does not even use the complete `G_2(\mathcal T)` reflection: it restricts `x` to a macroscopic root lattice and attaches the physical kernel. Hence (4.4) was already an optimistic relaxation.

**Classification:** `proved target-density no-go for direct use of the new mean-square theorem`.

---

## 5. Why the `k>=3` pointwise theorem does not secretly close the autocorrelation

Krishnamoorthy's `k>=3` result is pointwise because a single additive constraint leaves enough Liouville factors for Davenport's `L^∞` saving to combine with `L^2` energy.

The G729 reflection autocorrelation has a different constraint rank. In the complete unweighted model its four factors satisfy

\[
x+(\mathcal T-x)=\mathcal T,
\qquad
y+(\mathcal T-y)=\mathcal T,
\tag{5.1}
\]

so the four-variable sum factorizes as

\[
\left(\sum_{x<\mathcal T}\lambda(x)\lambda(\mathcal T-x)\right)^2
=G_2(\mathcal T)^2.
\tag{5.2}
\]

It is **not** the one-constraint fourfold convolution `G_4(2\mathcal T)`. The latter sums all quadruples with total `2\mathcal T`; H4 lies on the slice imposing the extra equation in (5.1). A bound for the whole signed `G_4` sum does not bound this selected signed slice, and inserting the second constraint restores a second Fourier frequency and hence the binary obstruction.

Thus determinant-shift averaging does not create the extra independent Liouville summand needed by Theorem 1.

**Classification:** `exact constraint-rank / theorem-interface no-go`.

---

## 6. Exact Fourier identity on one root progression

The root lattice is a prescribed congruence class modulo `q=2P`. To isolate the core Fourier issue, discard every physical complication and consider

\[
C_{\mathcal T;q,a}
:=
\sum_{\substack{x+y=\mathcal T\\x\equiv a\pmod q}}
\lambda(x)\lambda(y).
\tag{6.1}
\]

Let

\[
L_{\mathcal T}(\alpha)
:=\sum_{1\le n<\mathcal T}\lambda(n)e(n\alpha).
\tag{6.2}
\]

Additive character detection gives the exact identity

\[
\boxed{
C_{\mathcal T;q,a}
=
\frac1q\sum_{h\bmod q}e(-ah/q)
\int_0^1
L_{\mathcal T}(\alpha+h/q)
L_{\mathcal T}(\alpha)
e(-\mathcal T\alpha)\,d\alpha.
}
\tag{6.3}
\]

For each `h`, Cauchy and Parseval give

\[
\left|\int_0^1
L(\alpha+h/q)L(\alpha)e(-\mathcal T\alpha)d\alpha
\right|
\le
\|L\|_2^2
\asymp \mathcal T.
\tag{6.4}
\]

After the `1/q` average this is exactly the trivial binary scale. Davenport gives

\[
\|L\|_\infty\ll_A \mathcal T(\log\mathcal T)^{-A},
\]

but combining this with `\|L\|_1\le\|L\|_2\asymp\mathcal T^{1/2}` yields only

\[
\mathcal T^{3/2}(\log\mathcal T)^{-A},
\tag{6.5}
\]

which is worse than `\mathcal T` for every fixed `A` as `\mathcal T→∞`. The useful `L^4` estimate in Krishnamoorthy becomes a saving only after Parseval sums over the **target coefficient** `\mathcal T`.

Therefore the cleanest additive-Fourier attack already reproduces the same binary fixed-target barrier before the actual H4 sparse interval, moving `q`, and physical kernel are restored.

**Classification:** `proved Fourier reformulation / critical bound`.

---

## 7. New entropy transport obstruction on the physical lattice

G729 already proves that `R_T` is not multiplicative. G782 adds a separate geometric obstruction.

The physical points obey

\[
x\equiv x_0\pmod q,
\qquad q=2P.
\tag{7.1}
\]

For a prime `p`, the dilated point `px` belongs to the **same** root lattice iff

\[
px\equiv x_0\pmod q.
\]

Since `x≡x_0 (mod q)`, this is equivalent to

\[
\boxed{q\mid(p-1)x_0.}
\tag{7.2}
\]

Let

\[
q_*:=\frac q{(q,x_0)}.
\]

Then

\[
\boxed{p\equiv1\pmod{q_*}.}
\tag{7.3}
\]

When `q_*` is macroscopic, the small primes used in entropy decrement do not preserve the physical sampling set. One could try to send `px` to a different outer state with a different root residue, but the H4 outer family is not known to be closed under that map, and the one-count/Fourier/localizer coefficient is not invariant by declaration. Such a transport would require a new theorem, not an algebraic relabeling.

Even when (7.3) holds, complete multiplicativity gives the G729 identity

\[
\frac{R_T(px)}{R_T(x)}
=-\lambda(T-px)\lambda(T-x),
\tag{7.4}
\]

so the entropy rescaling produces another hard fixed-target binary correlation instead of a local prime phase.

Thus there are **two independent failures** of naive entropy decrement: the compressed reflection sequence is nonmultiplicative, and the physical root lattice is not stable under the needed small-prime dilation.

A successful entropy method would have to work on the original Liouville factors and prove a state-transport/averaging statement uniform in the moving affine coefficients while preserving the physical kernel.

**Classification:** `proved_lemma / new strengthening of G729's entropy no-go`.

---

## 8. Pretentious and short-interval routes after aggregation

The same conclusions explain why merely averaging existing pretentious or short-interval estimates over the outer determinant states does not attach.

- Pretentious distance applies to the original multiplicative Liouville factors, not to `B`. Returning to those factors restores the growing linked affine forms and the fixed adversarial target.
- Short-interval theorems for one multiplicative function do not control the product `\lambda(X_t)\lambda(Y_t)` with the second factor depending on the same `t`; treating it as an arbitrary coefficient consumes the multiplicative structure required for a pointwise binary gain.
- Character/Fourier detection of the root class introduces a macroscopic conductor. Frozen G691 already shows that the optimistic generic large-sieve ledger is critical even in its favorable reduced-modulus coordinate.
- The new target-mean-square theorem cannot compensate for that conductor because its saving is obtained in a dense target average, whereas the H4 target family is the sparse deterministic set (4.3).

No current source-legal pretentious/entropy/short-interval theorem was found whose hypotheses simultaneously preserve the fixed target, moving root lattice, and exact physical outer coefficient.

**Classification:** `method/interface no-go`, not an impossibility theorem for a new aggregate argument.

---

## 9. What a genuinely new aggregate theorem would have to add

G782 suggests three concrete escape routes, none presently proved.

### 9.1 Exact centering before the positive norm

If one can prove from the **actual physical coefficient** that its coherent/zero-frequency reflection channel cancels exactly before positivity, then the obstruction (2.1) can be removed and one may attack only the centered spectral remainder. G782 does not assume such a centering identity and does not read an unfinished same-wave result as evidence.

### 9.2 Divisor-target sparse Corradi--Katai theorem

A theorem genuinely adapted to the target-gcd family would need cancellation on the prescribed set

\[
\mathcal T=2c/q,
\qquad q\mid c,
\]

possibly jointly over the physical root moduli/residues, **without** paying the ambient target interval length. Krishnamoorthy's dense-target mean square is not such a theorem.

### 9.3 Entropy transport across outer states

One could seek an entropy/pretentious theorem proving that small-prime dilation of a positive mass of physical root states can be transported to other physical states with controlled multiplicity and a controlled transformed kernel. The congruence condition (7.2) shows why this transport is a substantive new arithmetic statement.

Absent one of these inputs, the narrowest current theorem remains G729's aggregate reflection-autocorrelation estimate

\[
\sum_{\omega\in\Omega_{\rm H4}(d,e)}
\sum_{t,s\ne0}
B_\omega(t)B_\omega(t+s)\mathcal K_\omega(t,s)
\ll
\mathfrak S_{d,e}(\log N)^{-\delta},
\tag{9.1}
\]

with every physical selector retained.

---

## 10. Exact diagnostics

`outputs/G782/CHECKER.py` is stdlib-only and reports

```text
PASS complete off-diagonal autocorrelation = square(first moment)-diagonal
PASS lattice transport criterion cases= 13464
PASS restricted reflection Fourier identity cases= 340
PASS target-gcd descendants are divisor descendants
```

These checks are diagnostic only. Equations (2.1), (4.2)--(4.5), (6.3), and (7.2)--(7.3) have direct proofs above.

---

## 11. Claim ledger

| Claim | G782 status |
|---|---|
| G729 reflection-autocorrelation coordinate | frozen/hash-validated input |
| target-gcd identity `c=de c2` | frozen/hash-validated G672 input |
| complete nonzero-shift autocorrelation equals `(sum B)^2-H` | **proved_lemma / new benchmark** |
| Krishnamoorthy 2026 binary target mean square | **literature / primary directly checked** |
| Krishnamoorthy `k>=3` pointwise arbitrary-log theorem | **literature / primary directly checked** |
| H4 target family is dense enough to invoke that mean square | **NO; divisor-descendant sparsity** |
| direct Cauchy restriction of target mean square gives fixed-log H4 gain | **NO; polynomial density loss (4.5)** |
| determinant-shift averaging supplies a third independent Liouville convolution | **NO; exact zero-mode identity** |
| additive Fourier detection of one root progression gives fixed-log gain from Davenport | **NO; critical binary `L2×L2` bound** |
| small-prime entropy dilation preserves a root lattice automatically | **NO; iff `q | (p-1)x0`** |
| lattice-preserving entropy dilation closes inside `R_T` | **NO; recreates binary correlation (7.4)** |
| current pretentious/short-interval theorem closes aggregate H4 | **NO literal attachment identified** |
| G729 aggregate theorem (9.1) | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
9b3339921cd52ffd6fcad35070e71fd656d28d6606333826d72ac08111150176  tasks/G782.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
1819d293b4e2eb86446c01cceb36429a42fc124daee7a5e60b3ac717c7d8d006  outputs/G731/RESULT.md
44a4e41bfde51dfdf89c0e1976f5b6c4143266e9ed30da201d5813669d51ce69  outputs/G782/sources/krishnamoorthy_2608.13266.pdf
```

No unfinished sibling RESULT was used as evidence. `tasks/G780.md` and `tasks/G781.md` were read only as same-wave planning context after the G782 conclusions above had already been identified; their outputs were absent and no claim from them is imported.

No withdrawn/corrected theorem is used positively. No Lean/lake was used. No push was performed. All G782 writes are confined to `outputs/G782`.

---

## Bottom line

The closest new external theorem now gives extremely strong **average-over-target** cancellation for the ordinary binary Liouville reflection, but the H4 target-gcd machinery supplies only a sparse deterministic divisor-descendant target set. That average cannot be spent at fixed logarithmic cost.

At the same time, averaging the H4 determinant shift itself does not create a new independent Chowla variable: in the complete Toeplitz model it exposes the fixed-target zero mode `(sum B)^2`. Entropy decrement also cannot move freely along the physical root lattice: prime dilation preserves the lattice only under `q | (p-1)x0`, after which nonmultiplicativity still recreates the binary problem.

So G782 narrows the plausible breakthrough mechanism. A successful next step must either **center away the coherent reflection channel before positivity**, prove a **sparse divisor-target Corradi--Katai theorem with macroscopic lattice control**, or establish a genuinely new **entropy transport theorem across physical outer states**.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
