# G512 TRACE — hostile source audit of the G496 M1 conductor repair

Date: 2026-08-31
Durable child: `goldbach-g512-260830`
Logical session: `s_8e0e56a490529e1a7f0dfb8e`

## 0. Scope and protocol

Task: independently audit the G496 conductor repair of Route207, including the squarefree conductor decomposition, the weighted q-multiple factor, the primitive multiplicative large-sieve block, the threshold `D>=K`, the low-conductor remainder, and the possibility that the physical `p t_1` coefficient has orthogonality unavailable to an arbitrary-sequence stress test.

Fixed adversarial even `N` is retained. No local Lean/lake command is used. No push is performed. Writes are confined to `outputs/G512/`.

Project files read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G512.md`;
- `outputs/G496/RESULT.md`, `outputs/G496/TRACE.md`;
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`;
- `synthesis/PARENT_ROUTE_197_hostile_certified_M1_short_frequency_resonance_reduction.md`;
- `synthesis/PARENT_ROUTE_162_certified_selector_compressed_H5_survivor_anatomy.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `outputs/G461/RESULT.md`.

The adjacent G511 RESULT was not present when checked, so no G511 conclusion was used.

Task-owned primary-source copies were created under `outputs/G512/sources/`.

## 1. Exact M1 scales

On the hostile primitive-squarefree M1 three-prime fiber,

\[
u=p t_1t_2,
\qquad \kappa(u)=-8,
\]

put

\[
Q=N^{1/2},\qquad M=PT_1T_2,\qquad H=M/Q,
\]

and

\[
X:=PT_1,\qquad K:=X/Q=H/T_2,\qquad Y:=HT_2.
\]

Hence

\[
X=QK,\qquad H=KT_2.
\]

The M1 exponent geometry is

\[
\frac47<\beta<\frac7{12},
\quad
m_-:=2-3\beta\le \tau:=\log_NP\le m_+:=4\beta-2,
\]

with tiny-prime exponents `sigma_1>=sigma_2`,

\[
\sigma_1+\sigma_2=\beta-\tau,
\qquad
\sigma_i\le a:=3\beta-\frac32.
\]

The occupancy exponent is

\[
\kappa_K:=\log_NK=\tau+\sigma_1-\frac12.
\]

Using `sigma_1<=a`,

\[
\kappa_K\le \tau-m_-\le m_+-m_-=7\beta-4<\frac1{12}.
\]

Two additional scale inequalities are useful for the physical low-conductor audit. On the whole strict M1 strip,

\[
P>K^4,
\qquad
T_1>K^3.
\tag{1.1}
\]

Indeed,

\[
\tau-4\kappa_K
=2-3\tau-4\sigma_1
\ge 2-3m_+-4a
=14-24\beta>0,
\]

and

\[
\sigma_1-3\kappa_K
=\frac32-3\tau-2\sigma_1
\ge \frac32-3m_+-2a
=\frac{21}{2}-18\beta>0.
\]

Thus every low conductor `d<K` is much shorter than both prime scales:

\[
d<P^{1/4},\qquad d<T_1^{1/3}
\]

with fixed power margin on compact strict cells.

This is extra physical structure, but it is not an algebraic character projection.

## 2. Exact centered character formula

For one tensor-separated packet define

\[
A_q(a)=\sum_{pt_1\equiv a\,(q)} a_{p,t_1}
\]

on reduced residues and center by the reduced-residue mean. Character Parseval gives

\[
V_A
=
\sum_{q\sim Q}\frac{\mu^2(q)}{\phi(q)}
\sum_{\substack{\chi\bmod q\\\chi\ne\chi_0}}
\left|
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)
\right|^2.
\tag{2.1}
\]

The principal character modulo `q` is exactly removed. Nothing in this centering removes a nonprincipal character modulo `q` induced from a primitive character of smaller conductor.

That point is structural, not a matter of estimates.

## 3. Squarefree conductor decomposition

Let `q` be squarefree. Every character modulo `q` has a unique primitive conductor `d|q`; write

\[
q=dr,
\qquad (d,r)=1.
\]

For each primitive `chi^* mod d`, the induced character modulo `q` is

\[
\chi(n)=\chi^*(n)1_{(n,r)=1}.
\]

The principal character corresponds only to `d=1`. Hence after principal centering, every primitive conductor

\[
2\le d\mid q
\]

still contributes.

This directly confirms G496's main correction to the original Route207/G461 claim.

## 4. Weighted q-multiple sum

For a fixed squarefree conductor `d`, the q-average supplies the weight

\[
W_d
:=
\sum_{\substack{q\sim Q\\d\mid q}}
\frac{\mu^2(q)}{\phi(q)}.
\]

Writing `q=dr`,

\[
W_d
=
\frac1{\phi(d)}
\sum_{\substack{r\asymp Q/d\\(r,d)=1}}
\frac{\mu^2(r)}{\phi(r)}.
\tag{4.1}
\]

Uniformly for `d<=Q`,

\[
\frac1{\phi(n)}=\frac{N^{o(1)}}n
\]

at the project power scale. The dyadic harmonic sum over squarefree `r` coprime to `d` is `N^{o(1)}` and is bounded above and below by subpower factors. Consequently

\[
\boxed{
W_d=\frac{N^{o(1)}}d.
}
\tag{4.2}
\]

For the repair proof only the upper bound `W_d\ll N^{o(1)}/d` is required.

Thus the induced repetitions cost approximately `1/d`, not `1/Q`.

## 5. Primary large-sieve source check

Task-owned source:

H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134.

`outputs/G512/sources/montgomery_vaughan_large_sieve.pdf`

SHA-256:

`720058876B871E8D1FEF22ACB285550A227AE9E3B1BEDAA042F6D62F3299E8B9`.

Theorem 1 is the sharp additive large sieve. The primitive multiplicative-character large sieve is the standard Gauss-sum corollary used in this project:

\[
\sum_{d\le D}\frac d{\phi(d)}
\sum_{\chi\bmod d}^{*}
\left|\sum_n c_n\chi(n)\right|^2
\ll (D^2+X)\sum_n|c_n|^2.
\tag{5.1}
\]

The paper's Section 8 explicitly says that characters induced by the same primitive character are grouped together; induced repetitions are not erased automatically.

For the M1 compressed product coefficients,

\[
\sum_n|c_n|^2\ll XN^{o(1)}.
\tag{5.2}
\]

On a dyadic primitive-conductor block `d~D`, multiplying (5.1) by the conductor weight `1/D` from (4.2) gives

\[
\boxed{
V_A(D)
\ll
(D+X/D)X N^{o(1)}.
}
\tag{5.3}
\]

This reproduces G496 exactly.

## 6. Threshold D >= K

Recall

\[
K=X/Q.
\]

For all conductor blocks in the squarefree q-family, `D<=Q`. Hence the first term in (5.3) is always

\[
DX\le QX.
\]

The second term satisfies

\[
\frac XD X\le QX
\]

if and only if

\[
D\ge X/Q=K.
\]

Therefore

\[
\boxed{
V_A^{d\ge K}\ll QX N^{o(1)}.
}
\tag{6.1}
\]

Dyadic summation costs only `N^{o(1)}`.

So the threshold `D>=K` is correct and sharp for this positive primitive-large-sieve ledger.

## 7. Exact low-conductor object and the q/d coprimality precision

There is one precision point worth making explicit.

The exact induced-character sum for `q=dr` is not literally independent of `r`. Because the induced character vanishes on integers sharing a prime factor with `r`, the physical sum is

\[
S_{d,r}(\chi^*)
=
\sum_{p,t_1}
 a_{p,t_1}\chi^*(pt_1)
 1_{(pt_1,r)=1}.
\tag{7.1}
\]

For the tensor-separated M1 coefficient

\[
a_{p,t_1}=\alpha_p\beta_{t_1},
\]

this factors exactly as

\[
\boxed{
S_{d,r}(\chi^*)
=P_{\chi^*}^{(r)}T_{1,\chi^*}^{(r)},
}
\tag{7.2}
\]

where

\[
P_{\chi}^{(r)}=
\sum_{p\asymp P\atop p\nmid r}\alpha_p\chi(p),
\qquad
T_{1,\chi}^{(r)}=
\sum_{t_1\asymp T_1\atop t_1\nmid r}\beta_{t_1}\chi(t_1).
\]

Thus the exact low-conductor remainder is

\[
\mathcal E_{<K}^{\rm exact}
=
\sum_{2\le d<K}
\sum_{\chi\bmod d}^{*}
\sum_{\substack{r:\,dr\sim Q\\(r,d)=1}}
\frac{\mu^2(dr)}{\phi(dr)}
|P_{\chi}^{(r)}T_{1,\chi}^{(r)}|^2.
\tag{7.3}
\]

G496 displays instead the cleaner envelope

\[
\mathcal E_{<K}
=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)
\right|^2.
\tag{7.4}
\]

This simplification is valid at the stated power scale.

Indeed, removing the finitely many prime divisors of `r` changes each unary prime sum by at most `N^{o(1)}`. Hence

\[
|P_{\chi}^{(r)}T_{1,\chi}^{(r)}|^2
\ll
|P_\chi T_{1,\chi}|^2
+N^{o(1)}(|P_\chi|^2+|T_{1,\chi}|^2+1).
\tag{7.5}
\]

After conductor averaging, the auxiliary terms are bounded by standard large sieve by

\[
P^2N^{o(1)}+T_1^2N^{o(1)}+N^{o(1)}K.
\]

Throughout M1 these are fixed-power smaller than

\[
QX=QPT_1.
\]

Therefore (7.4) is a valid theorem-facing upper envelope, even though (7.3) is the exact identity.

This is a precision note, not a defect in the repaired Route207 statement.

## 8. Does the physical p*t1 coefficient automatically kill low conductors?

No.

There is useful structure, but no automatic orthogonality.

For each primitive nonprincipal character,

\[
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)
=
\left(\sum_p\alpha_p\chi(p)\right)
\left(\sum_{t_1}\beta_{t_1}\chi(t_1)\right).
\tag{8.1}
\]

So the physical coefficient is substantially more structured than G496's arbitrary bounded-sequence stress test.

However:

1. neither unary prime sum is algebraically zero for a nonprincipal character;
2. the M1 fiber has `kappa(u)=-8`, so there is no hidden sign oscillation in the three-prime coefficient that projects away a character;
3. the low-conductor energy consists of positive squares, so the outer Möbius sign has already disappeared at this stage;
4. principal centering removes only `d=1`;
5. a nonprincipal primitive character induced to all `q` multiples of its conductor survives exactly as in (7.3).

Thus the actual prime-product structure can only help through an additional analytic theorem on prime-character sums or their aggregate variance. It is not an automatic consequence of centering.

## 9. Primary-source evidence on correlated nonprincipal characters

A second task-owned source is:

Oleksiy Klurman, Alexander P. Mangerel, Joni Teräväinen,
*Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280; Proc. London Math. Soc. 127 (2023).

Task-owned TeX fragments:

- `outputs/G512/sources/kmt_intro.tex`;
- `outputs/G512/sources/kmt_multiplicative.tex`;
- `outputs/G512/sources/kmt_linnik.tex`.

Their variance formulation explicitly subtracts a character `chi_1` chosen to be the character most correlated with the multiplicative function, not automatically the principal character. This theorem does not directly apply to the present semiprime packet, but it confirms the exact interface issue: principal centering alone is not a general low-spectrum projection.

The same primary source discusses Landau–Page zero-free regions and the possibility of one exceptional real primitive character in a polynomial conductor family. Their arguments repeatedly isolate such an exceptional character rather than treating it as killed by ordinary centering.

Montgomery–Vaughan's Theorem 3 discussion is even more direct: if a primitive Dirichlet L-function has a Siegel zero, the corresponding von Mangoldt character sum can be of order its full length. This is precisely why an exceptional low conductor cannot be declared harmless solely from the fact that the physical sequence is supported on primes.

## 10. What the long prime scales do and do not give

The strict M1 relations (1.1) show that every `d<K` satisfies

\[
P>d^4,
\qquad
T_1>d^3.
\]

This is favorable input for any future low-conductor prime theorem.

But it does not by itself imply the required bound

\[
\mathcal E_{<K}\ll QX N^{o(1)}.
\]

The target is stronger than a mere logarithmic improvement whenever

\[
K=N^{\kappa_K}
\]

has a fixed positive exponent: relative to the trivial `X^2` scale one needs a factor about

\[
K^{-1}=N^{-\kappa_K}.
\]

Classical Siegel–Walfisz cancellation is valuable in very small conductor ranges, but arbitrary powers of `log N` do not automatically dominate a fixed power `K`. Potential exceptional real characters make the uniform polynomial-conductor statement still more delicate.

Therefore G496 was correct to leave `E_<K` as a separate theorem target rather than claiming that prime support settles it for free.

## 11. Hostile verdict on repaired Route207

\[
\boxed{\textbf{PASS}}
\]

The repaired Route207 statement is source-faithful at the stated `N^{o(1)}` scale:

\[
\boxed{
V_A\ll QX N^{o(1)}+\mathcal E_{<K},
}
\]

with high conductors `d>=K` covered by the primitive large sieve and low primitive conductors left as an explicit obstruction.

The only precision refinement is that the exact low-conductor identity is (7.3), with `q/d`-dependent local coprimality. G496's displayed (7.4) is a valid `N^{o(1)}` upper envelope because those deleted-prime corrections are power-negligible in M1.

The physical `p t_1` coefficient does possess exact tensor factorization into two prime-character sums, but this does **not** constitute automatic orthogonality. It identifies the next theorem interface more sharply:

> control the positive aggregate of low-conductor products `|P_chi T1_chi|^2`, with explicit treatment of real/exceptional characters and induced q-multiplicity.

That is exactly compatible with the repaired Route207 program.

Goldbach remains **OPEN**.

## 12. Provenance hashes

- G496 RESULT SHA-256: `E7833AF41BC74EB4E419738C1CA8CE2CB423037C9DED5B50D8F1EF6297BD6887`.
- Current repaired Route207 SHA-256: `DBF34C4CA0DE5B2AE0DB1BCA1B498EE7F3103ACEFDC402568DC0D7871CCD429D`.
- Montgomery–Vaughan PDF SHA-256: `720058876B871E8D1FEF22ACB285550A227AE9E3B1BEDAA042F6D62F3299E8B9`.
- KMT intro fragment SHA-256: `B6372366F0822DF876F3E749F6EE9990763873F2901977187B6B5945A0DDB5CE`.
- KMT multiplicative fragment SHA-256: `E40AABFFE29A72DE54EE4C898B803C13FD4CDE0F2BEE7CC973D0022FE3BD19F0`.
- KMT linnik fragment SHA-256: `39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A`.
