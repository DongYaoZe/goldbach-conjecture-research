# G762 RESULT — parity-sensitive signed perturbation of the Li–Liu weighted sieve

**Status:** proved exact sign-preserving selector/reduction; no unconditional estimate of the new signed functional is obtained. **Goldbach remains OPEN.**

## 1. Primary source and scope

Primary source used directly:

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026), especially Proposition 4.1 (`Goldbachbasic`), Proposition 4.2 (`Goldbachbig`), Proposition 4.3 (`Goldbachweight1`), and the completion of Theorem 1.1.

The preserved v2 TeX inspected in this workspace has SHA-256

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

All statements below are for one fixed adversarial sufficiently large even integer `N`; no target averaging is used.

For the unconditional `(1+1.9)` theorem Li–Liu take

\[
a=1.9,\qquad \tau=\frac9{19}-\varepsilon,
\qquad \alpha=\frac4{53},\quad \beta=\frac4{33},\quad \gamma=\frac3{11},
\]

with their stated very-large-`N` and small-`\varepsilon` hypotheses, and

\[
\mathscr A=\{N-p:p<(1-\varepsilon)N,\ p\text{ prime}\}.
\]

### Source-local typo that matters when reconstructing the weight

In v2, the displayed `w(n)` inside the proof of Proposition 4.1 writes a subtraction with `\Omega(n)=2`, whereas the proposition itself, the immediately following case analysis, and the later formula `Goldbachw1` use the subtraction with `\Omega(n)\ge2`. The case analysis is inconsistent with the literal `=2` display when `\Omega(n)\ge3` and `P^-(n)\ge N^\tau`.

For G762 I therefore use the weight encoded by the **stated Proposition 4.1 inequality and its case analysis**:

\[
\boxed{
 w_c(n)=
 1_{P^-(n)\ge N^c}
 -1_{P^-(n)\ge N^\tau,\,\Omega(n)\ge2}
 +1_{P^-(n)\ge N^\tau,\,\Omega(n)\ge3}
 -1_{P^-(n)\ge N^c,\,\Omega(n)\ge3}.
 }
\tag{1}
\]

For the unconditional regime `\tau>1/3`, the `P^-(n)\ge N^\tau,\Omega(n)\ge3` set is empty for `n<N`, so this local typo does not affect the `(1+1.9)` proof. It should nevertheless not be silently propagated in a parity-sensitive reconstruction.

## 2. Earliest exact prime/semiprime split

Fix `0<c<\tau` in the range where Proposition 4.1 is used and put

\[
W_c(N)=\sum_{n\in\mathscr A}w_c(n).
\]

Li–Liu's Proposition 4.1 case analysis gives, under its stated threshold,

\[
w_c(n)=1
\]

if and only if one of the following occurs:

1. `n=q` is prime;
2. `n=rq`, where `r,q` are primes and
   \[
   N^c\le r<N^\tau,\qquad q>\varepsilon N^{1-\tau}.
   \]

Otherwise `w_c(n)=0`.

The second case lies inside the admissible `r\le q^{a-1}` corridor. Since `a<2`, an admissible semiprime cannot have `r=q`: for a prime `r>1`, `r\le r^{a-1}` is impossible. Hence every accepted semiprime is squarefree.

Define

\[
P(N)=\#\{n\in\mathscr A:n\text{ is prime}\},
\]

and

\[
S_c(N)=\#\{n\in\mathscr A:n=rq\text{ is accepted by }w_c\}.
\]

Then exactly

\[
\boxed{W_c=P+S_c.}\tag{2}
\]

This is the earliest point at which the two branches are already merged into a positive count.

## 3. Physical Möbius/Liouville selector

On the support `w_c(n)=1`, the physical Möbius sign of the actual complement `n=N-p` is

\[
\mu(n)=
\begin{cases}
-1,&n=q\text{ prime},\\
+1,&n=rq\text{ accepted semiprime}.
\end{cases}
\tag{3}
\]

No Cauchy inequality, absolute value, or positive norm has yet been taken. Thus define the signed functional

\[
\boxed{M_c(N)=\sum_{n\in\mathscr A}\mu(n)w_c(n).}\tag{4}
\]

Then

\[
\boxed{M_c=-P+S_c.}\tag{5}
\]

Combining (2) and (5) gives the exact two-functional inversion

\[
\boxed{
P=\frac{W_c-M_c}{2},\qquad
S_c=\frac{W_c+M_c}{2}.
}\tag{6}
\]

This is a literal parity-sensitive separation inside Li–Liu's pre-merge support.

### Residual-factor formulation

On `w_c(n)=1`, define the canonical residual factor

\[
r_c(n)=
\begin{cases}
1,&n\text{ prime},\\
P^-(n)=r,&n=rq\text{ accepted semiprime}.
\end{cases}
\]

Then the physical Liouville sign satisfies

\[
\lambda(r_c)=
\begin{cases}
+1,&r_c=1,\\
-1,&r_c\text{ prime},
\end{cases}
\qquad\text{and hence}\qquad
\lambda(r_c)=-\mu(n)
\]

on the accepted support. Therefore

\[
1_{\rm prime}(n)=w_c(n)\frac{1+\lambda(r_c(n))}{2}
               =w_c(n)\frac{1-\mu(n)}2,
\tag{7}
\]

\[
1_{\rm semi}(n)=w_c(n)\frac{1-\lambda(r_c(n))}{2}
              =w_c(n)\frac{1+\mu(n)}2.
\tag{8}
\]

So the requested residual-parity perturbation exists **algebraically and pointwise**. The unresolved issue is analytic estimation of its signed part.

## 4. A one-parameter sign-preserving perturbation

For `0\le\theta\le1`, define

\[
\boxed{
w_{c,\theta}(n)
=w_c(n)\left(\frac{1+\theta}{2}+\frac{\theta-1}{2}\mu(n)\right).
}\tag{9}
\]

Equivalently, on accepted support,

\[
w_{c,\theta}(n)
=w_c(n)\left(\frac{1+\theta}{2}+\frac{1-\theta}{2}\lambda(r_c(n))\right).
\]

Its coefficients are exactly

\[
w_{c,\theta}(n)=
\begin{cases}
1,&n\text{ prime},\\
\theta,&n\text{ accepted semiprime},\\
0,&w_c(n)=0.
\end{cases}
\tag{10}
\]

Therefore

\[
\boxed{
W_{c,\theta}:=\sum_{n\in\mathscr A}w_{c,\theta}(n)
=P+\theta S_c
=\frac{1+\theta}{2}W_c+\frac{\theta-1}{2}M_c.
}\tag{11}
\]

This is nonnegative pointwise and is dominated by the corresponding `(1+1.9)` representation weight. At `\theta=1` it is exactly the original Li–Liu accepted count; at `\theta=0` it cancels the semiprime branch exactly and becomes the prime branch.

Thus the obstruction is now sharp: **any strict shrinkage `\theta<1` introduces a negative coefficient in front of `M_c`, so a useful lower bound requires an upper bound for the signed Möbius functional `M_c`.** No such bound is proved here.

## 5. The perturbation survives the full four-weight Li–Liu architecture

The preceding identity is not merely decorative. It can be inserted before the two applications of Proposition 4.2 used to prove Proposition 4.3.

For parameters in Proposition 4.3 define

\[
\mathcal C=\{\alpha,\tfrac13,\beta,\gamma\},
\]

\[
\mathcal W=\sum_{c\in\mathcal C}W_c,
\qquad
\mathcal M=\sum_{c\in\mathcal C}M_c.
\tag{12}
\]

Every prime complement in `\mathscr A` is counted by every one of the four `W_c` for sufficiently large `N`, while each accepted semiprime has the sign described above. Hence

\[
\boxed{\mathcal W-\mathcal M=8P.}\tag{13}
\]

Now replay the proof of Proposition 4.2 with `W_\kappa` and `W_\sigma` retained on the left. The source proof starts from Proposition 4.1 separately at `c=\kappa` and `c=\sigma`; every later operation is a Buchstab identity, an explicit `O(N^{1-\kappa})` boundary estimate, or deletion of a nonnegative term. Therefore the same proof yields a lower bound for

\[
W_\kappa+W_\sigma,
\]

not merely for `2D_{1,a}(N)`.

Applying this first with `(\kappa,\sigma)=(\alpha,1/3)` and then with `(\beta,\gamma)`, and replaying the subsequent Proposition 4.3 Buchstab manipulations, gives

\[
\boxed{
\mathcal W\ge F_G(N)-O(N^{1-\alpha}),
}\tag{14}
\]

where the exact Li–Liu twelve-term functional is

\[
F_G=3G_1+G_2-4G_3-G_4-G_5+G_6+G_7
     -2G_8-G_9-G_{10}-G_{11}-G_{12}.
\tag{15}
\]

The sign of the `O` term in (14) is understood rigorously as: there is a constant `K` depending only on the fixed sieve parameters such that

\[
\mathcal W\ge F_G-KN^{1-\alpha}.
\]

Li–Liu's term-by-term estimates for their unconditional parameters are precisely estimates of the `G_j` entering `F_G`; their final numerical calculation is

\[
F_G-O(N^{49/53})\ge 0.00172\,C(N)\frac{N}{\log^2N}
\]

for sufficiently large `N` after the stated asymptotic errors are absorbed. In particular, the positive numerical margin belongs to the same pre-merge four-weight functional `\mathcal W`.

## 6. Exact four-functional signed certificate

For `0\le\theta\le1`, put

\[
\mathcal W_\theta=\sum_{c\in\mathcal C}W_{c,\theta}.
\]

By (11),

\[
\boxed{
\mathcal W_\theta
=\frac{1+\theta}{2}\mathcal W
 +\frac{\theta-1}{2}\mathcal M.
}\tag{16}
\]

Hence if `U(N)` is any rigorous upper bound for `\mathcal M`, then because `\theta-1\le0`, (14) gives

\[
\boxed{
\mathcal W_\theta
\ge
\frac{1+\theta}{2}\bigl(F_G-KN^{1-\alpha}\bigr)
-\frac{1-\theta}{2}U(N).
}\tag{17}
\]

This is the requested sign-preserving perturbation embedded in the actual Li–Liu architecture.

At the endpoint `\theta=0`, each of the four perturbed weights is the same prime indicator, so

\[
\mathcal W_0=4P.
\]

Using (13), equivalently

\[
\boxed{
8P=\mathcal W-\mathcal M
\ge F_G-\mathcal M-KN^{1-\alpha}.
}\tag{18}
\]

Consequently, a sufficient new fixed-target theorem is

\[
\boxed{
\mathcal M
\le (0.00172-\eta)C(N)\frac{N}{\log^2N}
}
\tag{19}
\]

for some fixed `\eta>0` and every sufficiently large even `N` (with the source error absorbed). Such a theorem would force `P>0`, i.e. a genuine Goldbach representation in the macroscopic branch `p<(1-\varepsilon)N`.

A stronger but cleaner sufficient target is

\[
\mathcal M=o\!\left(C(N)\frac{N}{\log^2N}\right).
\tag{20}
\]

**G762 does not prove (19) or (20).** They are a precise parity-breaking theorem interface, not an available estimate.

## 7. Why a small-divisor Selberg correction cannot do this by itself

There is an exact support-level no-go for corrections that only inspect the same small-prime divisibility data already used by the lower-bound sieve.

Let `z=N^c`. On every `n` with `w_c(n)=1`,

\[
P^-(n)\ge z.
\]

Therefore for every squarefree `d>1` composed only of primes `<z`,

\[
1_{d\mid n}=0.
\]

The full feature vector

\[
\bigl(1_{d\mid n}:d\mid \prod_{p<z}p\bigr)
\]

is identical on the prime and accepted-semiprime branches: only its `d=1` coordinate survives.

It follows that any correction depending solely on these small-divisor indicators — in particular any linear Rosser/Selberg divisor weight on `P(z)`, or any polynomial/quadratic form built only from those indicators — is constant across the two branches and cannot keep the prime coefficient positive while shrinking only the semiprime coefficient.

This no-go has a sharp caveat: a divisor correction reaching an actual factor `r\ge z` can distinguish the branches, but then it has explicitly opened the residual factor and is analytically equivalent to controlling a semiprime/residual-factor contribution. It is no longer a free perturbation of the original small-divisor sieve.

## 8. Residual subtraction is exactly semiprime control

On the accepted support define

\[
R_c(n)=\sum_{\substack{r\text{ prime}\\N^c\le r<N^\tau\\r\mid n}}1.
\]

Then, because the accepted semiprime has a unique small factor in that interval while the prime branch has none,

\[
R_c(n)=0\quad\text{on the prime branch},\qquad
R_c(n)=1\quad\text{on the semiprime branch}.
\]

Thus exactly

\[
w_c(n)(1-R_c(n))=1_{\rm prime}(n),
\qquad
w_c(n)R_c(n)=1_{\rm semi}(n).
\tag{21}
\]

So an explicit residual-factor subtraction is legal and sign-preserving, but estimating the subtracted term is literally an upper bound for the actual accepted semiprime mass. Full cancellation does not bypass the parity problem; it restates it in residual-factor coordinates.

Similarly, on the accepted support `\Lambda(n)/\log n` is an exact prime selector, but estimating

\[
\sum_{n\in\mathscr A}w_c(n)\frac{\Lambda(n)}{\log n}
\]

is already the binary prime-prime problem in this support. This identity supplies no independent lower-bound theorem.

## 9. What was achieved and what remains open

### Proved here

1. **Exact physical-sign split:** before positivity erases branch information, `\mu(N-p)` is `-1` on the Li–Liu prime branch and `+1` on its accepted unbalanced-semiprime branch.
2. **Exact two-functional inversion:** equations (6)–(8).
3. **Nonnegative one-parameter perturbation:** equations (9)–(11), with prime coefficient `1` and semiprime coefficient `\theta` for every `0\le\theta\le1`.
4. **Embedding into the full unconditional four-weight certificate:** equations (14)–(18). The source's `0.00172` numerical functional can be paired with one single signed quantity `\mathcal M`.
5. **Shortest sufficient parity theorem:** equation (19), or the stronger asymptotic target (20).
6. **Small-divisor Selberg no-go:** a correction confined to the original `N^c`-roughness divisor sigma-algebra cannot distinguish the two accepted branches.
7. **Residual-factor equivalence:** opening `r` does distinguish them, but the needed estimate is exactly a signed/parity or positive semiprime-control theorem.

### Not proved

- No unconditional upper bound of the strength (19) is established for `\mathcal M`.
- No existing positive-norm sieve estimate may be re-used to estimate `\mathcal M`; doing so would erase the very physical Möbius sign introduced here.
- No Goldbach proof is claimed.

## 10. Diagnostic evidence

`finite_signed_selector_check.py` verifies on a finite sample satisfying Proposition 4.1's stated threshold and the relevant parameter inequalities:

- the branch classification;
- `W_c=P+S_c` and `M_c=-P+S_c`;
- the exact `\theta=0,1/2,1` perturbation coefficients;
- `\sum_cW_c-\sum_cM_c=8P` for the four source scales;
- equality of the small-divisor feature vectors on sampled accepted prime and semiprime branches.

The first diagnostic run intentionally exposed that below Proposition 4.1's stated large-`N` threshold square semiprimes can occur and `\mu=0`; the final run was moved into a parameter regime satisfying that threshold. This finite computation is diagnostic only and is not used to prove any infinite statement.

## Verdict

**G762 succeeds as an exact reduction, not as a parity breakthrough.** The Li–Liu sieve admits a clean signed perturbation before branch merger, and the perturbation can be propagated through their full four-weight unconditional certificate without changing the positive `G_1,\ldots,G_{12}` architecture. The entire missing input compresses to a fixed-target upper bound for the single physical Möbius functional

\[
\mathcal M=M_\alpha+M_{1/3}+M_\beta+M_\gamma.
\]

This is a sharper interface than “separate primes from semiprimes”, but it is still a genuine parity-sensitive prime–Möbius correlation problem. **Goldbach remains OPEN.**
