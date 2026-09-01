# G774 TRACE — second Vaughan/Heath–Brown decomposition of the G721 Type-I survivor

Date: 2026-09-01  
Durable child label: `goldbach-g774-260901`  
Logical session: `s_d1b56c9d039984ee4a338faf`

## T00 — protocol, scope, and evidence status

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G774.md`, SHA-256 `74e30b2d3d696382fc88ae571ae2f4f0db94e0e1308c4843f27ba2c76c911fdb`.

Write fence: only `outputs/G774/`. No Lean/lake. No push. Fixed adversarial even target `N` throughout. No target average is introduced.

G774 is not STRICT BLIND. The only sibling mathematical result used as certified input is G721, and its freeze was checked before use:

- `outputs/G721/RESULT.md`, actual SHA-256 `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- `outputs/G721/RESULT.sha256` records the same digest;
- the RESULT file is read-only.

Task packets G769–G773 were inspected only to separate scopes. No G772/G773 mathematical output was used.

## T01 — certified G721 survivor reconstructed

Use G721 notation

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q_0=N^{\beta-1/2},
\]

\[
R=H^2=N^\lambda,\qquad \lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,\qquad \nu=\frac32-2\beta,
\qquad \lambda+\nu=\frac12.
\]

The deterministic prescribed-J=7 residual is

\[
r=t_1\cdots t_7\asymp R,
\]

with one-count fixed prescribed prime windows, and the giant prime is `p~G`. The physical reciprocal product is `rp~Q0`, while the hard prime modulus is `n~P`. The principal-centered reciprocal kernel is

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\]

G721 applies Vaughan to the giant-prime variable, keeps `n~P` as Irving modulus, and groups `r` with a synthetic factor. Its fixed-a Irving Type-II exponents, for theorem-facing factor length `L=N^theta`, are

\[
E_1(\theta)=\beta+\frac14+\frac\theta2,
\qquad
E_2(\theta)=\frac\beta2+\frac34-\frac\theta4,
\]

hence

\[
1-E_1=\frac{\nu-\theta}{2},\qquad
1-E_2=\frac{\theta-\lambda}{4}.
\]

The safe factor window is therefore exactly

\[
\lambda<\theta<\nu.
\]

The G721 Type-I survivor, after grouping a small first-Vaughan factor `d<=N^eta` with `r`, has dangerous exponent

\[
E_I\le \frac{3\beta}{2}+\lambda+\eta
      =\frac{7\beta}{2}-1+\eta.
\]

As `eta->0`, this is power-safe exactly for `beta<4/7`, critical at `4/7`, and power-supercritical above `4/7`. G774 studies whether a second decomposition removes this branch.

## T02 — primary-source interfaces read directly

### Irving

Primary source:

`outputs/G483/sources/irving-src/kloost_paper2.tex`  
SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Directly checked:

1. fixed-numerator Type II (`typeiinomax`):
   \[
   \sum_{q\sim Q}|W_{a,q}|
   \ll_\epsilon
   \left(1+\frac{a}{LMQ}\right)^{1/2}
   \left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon;
   \]
2. Type I (`typei`) when the long coefficient is constant (smooth/log weights may be removed by partial summation):
   \[
   \sum_{q\sim Q}|W_{a,q}|
   \ll_\epsilon (LM+Q^{3/2}L)(aQ)^\epsilon;
   \]
3. Irving's source Vaughan reduction: with `U=V<=x^(1/3)`, Type I initially has `L<=U^2` and Type II has `U<=L<=x/U`; the overlap allows one to reduce to Type I `L<=U` and Type II `U<=L<=x/U`.

### Fouvry–Shparlinski

Primary cached text:

`outputs/G687/fs2011.txt`  
SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

The exact displayed Vaughan decomposition in their Section 3.2 was read. With `U=V`, their four pieces include:

- a short `Lambda` term;
- a short coefficient carrying `log n` times a long constant variable;
- a short constant variable times a long `log m` variable;
- a genuine bilinear term with `Lambda(n)` and an arithmetic coefficient `beta_m`, `|beta_m|<=tau(m)`.

This confirms an important source-level fact for G774: the G721 Type-I family includes a **long logarithmic coefficient**. Fouvry–Shparlinski also explicitly invoke the convolution identity

\[
\log=\Lambda*1.
\]

### Heath–Brown comparison via Assing–Blomer–Li

Primary source:

`literature/assing_blomer_li_2005.13915.tex`  
SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.

Their proof of the prime-progression theorem explicitly states the result of applying Heath–Brown's identity in a form with `j in {1,...,5}`, products of short Mobius variables `m_i`, several `n_i` variables, and one logarithmic factor. Their subsequent geometry is the familiar dichotomy: if one factor has a medium fixed-power size, use a Type-II estimate; otherwise combine tiny factors and face a residual few-large-factor configuration. Their actual theorem is an arithmetic-progression/`u_R` theorem and is **not** imported as a theorem for the G774 reciprocal packet. It is used only to check the structural behavior of a generalized Vaughan identity.

### Current complete-Kloosterman sources

Directly inspected:

- Pascadi 2026, `outputs/G550/sources/pascadi2026.txt`, SHA-256 `499affddc118c99ebea779a86ebf8ea09ec9996ed881d0898c183a48972bcf02`;
- Blomer–Pascadi 2026, `outputs/G550/sources/blomer_pascadi_2026_main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The checked statements are bilinear/trilinear bounds for **complete Kloosterman sums** (with particular modulus/factorization interfaces). They are not literal black boxes for the fixed-target incomplete reciprocal phase `e_n(-Nh overline{x})` with all G774 coefficient families retained. No positive G774 theorem is imported from them.

### Bettin–Chandee

Primary source:

`outputs/G55/bettin_chandee_primary.tex`  
SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Theorem `thm:boundTri` was read directly. It bounds

\[
\mathcal B(M,N,A)
=\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\overline m}{n}\right)
\]

by

\[
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\epsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\epsilon}(AN+AM)^{1/8}\right).
\]

It is tested below as a literal Type-III-style comparison.

## T03 — exact second opening of the long logarithm

The standard Vaughan identity can be written in convolution notation as

\[
\Lambda
=
\Lambda_{\le V}
+\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\mu_{>U}*\Lambda_{>V}*1.
\tag{T03.1}
\]

This is an exact identity: start from `Lambda=mu*log=mu*Lambda*1`, split both `mu` and `Lambda` at `U,V`, and use associativity plus `mu*1=epsilon`.

Now perform exactly the second opening requested in G774. Since

\[
\log=\Lambda*1,
\]

the two middle terms of (T03.1) become

\[
\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
=
\mu_{\le U}*\Lambda_{>V}*1.
\tag{T03.2}
\]

Thus

\[
\boxed{
\Lambda
=
\Lambda_{\le V}
+\mu_{\le U}*\Lambda_{>V}*1
+\mu_{>U}*\Lambda_{>V}*1.
}
\tag{T03.3}
\]

But the last two terms recombine to

\[
\mu*\Lambda_{>V}*1=\Lambda_{>V}.
\]

Therefore (T03.3) is just

\[
\Lambda=\Lambda_{\le V}+\Lambda_{>V}.
\tag{T03.4}
\]

This is the first decisive G774 observation: **opening the Type-I logarithm a second time is algebraically circular after exact recombination.**

In expanded variables the opened term is

\[
\sum_{dab=m\atop d\le U,\ a>V}
\mu(d)\Lambda(a).
\tag{T03.5}
\]

For a prime `m=p>V`, there is only one factorization in (T03.5):

\[
\boxed{d=1,\quad a=p,\quad b=1.}
\tag{T03.6}
\]

Consequently the second-opened block contains the literal terminal atom

\[
\mu(1)\Lambda(p)=\Lambda(p).
\tag{T03.7}
\]

All nonterminal terms created by the second opening, together with the complementary Vaughan piece, form an exact zero correction around this unchanged prime atom. Bounding those corrections separately cannot by itself bound (T03.7).

`CHECKER.py` verifies (T03.1)–(T03.3) numerically for `n<180` and verifies the terminal prime slice. This finite check is diagnostic only; the proof is the convolution algebra above.

## T04 — nevertheless, every fixed-power nonterminal factor is Type-II safe

Although the second opening cannot remove the terminal atom, it does reveal that all genuinely factorized pieces are harmless. This sharply localizes the survivor.

Let a second-opened dyadic cell satisfy

\[
dab\asymp G,
\qquad d\le U=N^\eta,
\qquad a>V=N^\eta,
\]

and write

\[
d=N^\delta,\qquad a=N^\alpha,\qquad b=N^\gamma,
\qquad \delta+\alpha+\gamma=\nu.
\]

Put

\[
w:=\nu-\lambda=\frac52-4\beta.
\]

For any auxiliary product `s=N^sigma`, grouping

\[
\ell=rs
\]

gives Irving exponent parameter

\[
\theta=\lambda+\sigma.
\]

Hence the exact Type-II deficits are

\[
\boxed{
1-E_1=\frac{w-\sigma}{2},
\qquad
1-E_2=\frac{\sigma}{4}.
}
\tag{T04.1}
\]

Thus any fixed-power

\[
\rho\le \sigma\le w-\rho
\tag{T04.2}
\]

has a fixed saving at least `min(rho/2,rho/4)=rho/4` before fixed polylogarithmic restoration.

Now fix a compact

\[
K\Subset(4/7,7/12).
\]

On `K`, both

\[
w=\nu-\lambda>0
\]

and

\[
\nu-2\lambda=\frac72-6\beta>0
\]

have fixed positive minima. Choose fixed small `eta,rho>0` with

\[
0<\rho<\eta,
\qquad
2\rho<\min_{\beta\in K}(\nu-2\lambda),
\qquad
\eta<\frac14\min_{\beta\in K}w.
\tag{T04.3}
\]

For a second-opened cell:

1. if
   \[
   \alpha\le w-\rho,
   \]
   group `s=a`; because `alpha>=eta>rho`, (T04.2) holds;
2. if
   \[
   \alpha>w-\rho
   \]
   and
   \[
   \delta+\gamma\ge\rho,
   \]
   group `s=db`. Since
   \[
   \delta+\gamma=\nu-\alpha<\lambda+\rho,
   \]
   and (T04.3) gives `lambda+rho<w-rho`, this also lies in (T04.2).

Therefore every cell outside

\[
\boxed{
db<N^\rho,
\qquad a>N^{\nu-\rho}
}
\tag{T04.4}

can be moved strictly inside Irving's Type-II safe window with a fixed power margin.

This is a genuine structural lemma. It remains source-legal: after the same G721 modulus separation, the grouped coefficients are fixed convolutions such as

\[
A_\ell=\sum_{ra=\ell} a_r\Lambda(a)
\]

or

\[
A_\ell=\sum_{rdb=\ell}a_r\mu(d),
\]

and the complementary coefficient is another divisor/log convolution. They depend on physical/synthetic factor variables but **not** on the running hard modulus `n`. Irving Type II accepts arbitrary divisor-bounded coefficient arrays. The physical `mu(d)` sign is retained in the coefficient until the theorem's positive norm/absolute-value step; it is never reused afterward. The deterministic residual representation remains one-count.

## T05 — the exceptional collar contains an unavoidable prime atom

The exceptional collar (T04.4) has `db=N^{o(1)}` as `rho->0`. Its exact endpoint is

\[
d=b=1,
\qquad a=p\asymp G\text{ prime}.
\tag{T05.1}
\]

Then the theorem-facing physical factors revert to

\[
L=R=N^\lambda,
\qquad M=G=N^\nu,
\qquad LM=Q_0.
\]

This is precisely the old physical equality endpoint `theta=lambda`. Irving gives

\[
1-E_2=\frac{\theta-\lambda}{4}=0.
\]

So the terminal prime atom is only **power-critical**, not fixed-power small. No fixed logarithmic saving follows from the printed `N^epsilon` source bound plus the fixed restoration ledger.

If instead the terminal is forced back through the G721 Type-I interface, its limiting exponent is

\[
E_I(\eta=0)=\frac{7\beta}{2}-1,
\]

with excess

\[
E_I-1=\frac{7\beta-4}{2}>0
\]

for every fixed `beta>4/7`. The second decomposition therefore improves the *description* of the obstruction—from a supercritical synthetic Type-I branch to the original critical physical prime endpoint—but does not prove `o(N/log N)`.

Proper giant-prime powers can still be removed by the certified G721 estimate, whose exponent is `2beta-1/4<1` throughout the strict strip. Thus the terminal obstruction after this standard cleanup is genuinely the prime atom, not a prime-power artifact.

## T06 — generalized Heath–Brown / prime-factor splits cannot remove a prime atom by factorization alone

The preceding conclusion is not special to one Vaughan formula.

**Prime-atom lemma.** Consider any exact finite multiplicative-convolution identity for `Lambda(n)` obtained by introducing factors whose product is `n`, with coefficients depending only on those factors and fixed cutoffs. Evaluate it at a prime `p` above all fixed small cutoffs. Every contributing factorization of `p` has exactly one nonunit factor `p`; every other factor equals `1`. Therefore the total of all terminal one-large-factor configurations must equal

\[
\Lambda(p)=\log p.
\]

No exact multiplicative factor split can manufacture two independent positive-power factors out of a prime.

Heath–Brown's generalized Vaughan identity can distribute the prime weight among several signed convolution terms, but on prime support all genuinely multi-nonunit configurations vanish. The surviving singleton configurations must recombine to `log p`. Thus a higher-fold identity may reorganize the collar but cannot, **by decomposition alone**, eliminate the terminal prime atom.

This is not an impossibility theorem for every analytic method. A theorem that estimates the prime atom itself, or exploits cancellation jointly across terminal configurations before triangle/Cauchy destroys it, could still improve the frontier. G773 is explicitly aimed at that stronger-Theorem direction.

## T07 — Type-III-style theorem checks

### Bettin–Chandee whole-packet attachment

The most literal way to use Bettin–Chandee on the centered reciprocal phase is to take

\[
A=H=N^{\beta-1/2}
\]

for the Fourier frequency `h`,

\[
M=Q_0=N^{1/2}
\]

for the complete physical reciprocal product, and

\[
N_{BC}=P=N^\beta
\]

for the hard modulus. The fixed multiplier is `vartheta=N`, so

\[
\frac{|\vartheta|A}{MN_{BC}}
=\frac{NH}{Q_0P}=1.
\]

Using coefficient-blind `L^2` norms, their product contributes at power scale

\[
(AMN_{BC})^{1/2}=N^\beta.
\]

The two Bettin–Chandee terms then have raw power exponents

\[
\frac{39\beta}{20}
\]

and

\[
2\beta-\frac1{16}.
\]

The original Poisson normalization contributes `H^{-1}=N^{-(beta-1/2)}`, so the restored exponents are

\[
\boxed{E_{BC,1}=\frac12+\frac{19\beta}{20}}
\tag{T07.1}
\]

and

\[
\boxed{E_{BC,2}=\beta+\frac7{16}.}
\tag{T07.2}
\]

At `beta=4/7`, exactly

\[
E_{BC,1}=\frac{73}{70}>1,
\qquad
E_{BC,2}=\frac{113}{112}>1.
\]

Thus this literal Type-III-style global attachment is already fixed-power supercritical at the G721 frontier. Prime-density factors affect logarithms only and cannot repair these power excesses.

Trying to expose a second multiplicative factor as an additional Bettin–Chandee slot is not literal. The phase is

\[
e_n(-Nh\overline{st}),
\]

and replacing one inverse factor by an independent numerator would make that numerator depend on `n` (and the other varying factor). That violates the theorem's independent coefficient/index structure. Collapsing `st` back into the single inverse variable is legal but loses the factorization and returns to (T07.1)–(T07.2).

### Pascadi / Blomer–Pascadi

The inspected 2026 theorems concern complete Kloosterman sums and their bilinear/trilinear averages. The G774 terminal is an incomplete reciprocal phase with a prime-restricted inverse variable and a separately varying hard modulus. No direct source statement was found that accepts this linked packet while retaining the deterministic J=7 coefficient and fixed target. No exponent from those papers is promoted here.

## T08 — signs, one-count, centering, and hard-modulus legality

Chronology is unchanged from certified G721 until the second identity is inserted into the giant-variable coefficient.

- Fixed adversarial `N` is never averaged.
- The hard prime `n~P` remains the running reciprocal modulus.
- The deterministic J=7 residual factorization remains one-count.
- Physical Mobius signs introduced by the second split remain in theorem-facing coefficient arrays until an Irving/BC positive norm erases them; no erased sign is later reused.
- The root-number/principal-centering chronology is not reopened. The `1/(n-1)` centered correction remains fixed-power negligible by G721 and is not used to manufacture cancellation.
- No coefficient fed to Irving is permitted to depend on the running hard modulus. The legal regroupings in T04 satisfy this. The tempting illegal Bettin–Chandee reindexing in T07 is explicitly rejected.

## T09 — diagnostics

`outputs/G774/CHECKER.py` and `CHECKER.txt` verify:

- `lambda+nu=1/2`;
- positivity of `w=nu-lambda` and `nu-2lambda` on strict compact beta cells below `7/12`;
- the G721 Type-I frontier at `beta=4/7`;
- exact Irving interior deficits after grouping `r*s`;
- exact Bettin–Chandee restored exponents at `beta=4/7`, namely `73/70` and `113/112`;
- a finite numerical instance of the Vaughan convolution identity and its second opening;
- the exact terminal `d=b=1,a=p` prime slice.

Current output ends with

`G774_DIAGNOSTICS_PASSED`.

These computations are diagnostic only.

## T10 — final classification

**Promoted proved structural lemmas:**

1. The second opening of the G721 long logarithmic Type-I coefficient is exactly circular after recombination: it contains a terminal copy of the original giant-prime `Lambda` packet.
2. On every compact `K subset (4/7,7/12)`, every second-opened dyadic cell possessing a fixed-power auxiliary factor away from the two Irving endpoints can be regrouped into a legal fixed-power Irving Type-II block.
3. The only uniform fixed-power survivor of this decomposition is compressed to a subpower terminal collar, containing the exact prime atom `d=b=1,a=p`.
4. Any finite exact Vaughan/Heath–Brown multiplicative factorization has an unavoidable one-large-factor terminal configuration on prime support.

**Not promoted:**

- no deletion of the terminal prime atom;
- no new `beta>4/7` component theorem;
- no endpoint `beta=4/7` logarithmic theorem;
- no claim that current complete-Kloosterman theorems estimate the linked G774 packet;
- no whole-U1 theorem;
- no Goldbach proof.

G774 therefore produces a sharper obstruction map but **does not extend G721's certified beta frontier**.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
