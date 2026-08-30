# G229 TRACE — hostile independent audit of Route106 two-toggle cubical telescoping

Date: 2026-08-30  
Durable child: `goldbach-g229-260830`  
Logical session: `s_335bb5f0ef83dc2e0a722f85`  
Active run: `r_5a9ac9be0fc98d2ed8d262a7`

## 0. Scope, isolation, and status discipline

Task: independently derive or refute Route106 starting only from

\[
Q_R(y)=\sum_{\substack{c\mid y\\c>R}}\mu(c)\log(y/c),\qquad R\ge1,
\]

with particular hostility toward strict cutoff endpoints, non-squarefree total products, repeated prime powers, `omega=0/1`, hidden multiplicity, and any illegal dependence of the fixed toggles `(p,q)` on the current divisor cell.

Constraints followed:

- Started a NEW Local Shell durable logical session in Goal mode.
- Bound it to `goldbach-g229-260830` with the required LWS command.
- Wrote only under `outputs/G229/`.
- No Lean/lake/lean command was run.
- No git push was run.
- No destructive workspace operation was run.
- Finite checks are diagnostic only; the identities below are derived exactly.
- Goldbach is **OPEN** throughout.

## 1. Sources read independently

Required project sources:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G229.md`, SHA-256 `b53631f95261225bbbd87815e5a87b539933f51ba6894f58c24124430a4481cf`.
- Route101, SHA-256 `8671cda13fe9a4e5699e34244f534b19efe2fe6e93f4725df786e4d5ce332bdc`.
- Route102, current SHA-256 `912c325a9e33186f21c328a507fd771755e53af23ededa3a20fcbb2112002aab`.
- Route104, SHA-256 `b43bf80df85c8cb743950025b71be16fd3d7d4e79f9498ca7f3a747709d00a6c`.
- Route105, SHA-256 `f1ef3885c140232257331d895435f33b77ccc2c08bc5a1ffb1aba6ab3b568d18`.
- Route106, SHA-256 `2594cd4783966b5feb0e7fa5c6e268b01345f2dd91561106e898b80f4a6050b3`.
- G220 RESULT/TRACE, SHA-256 `db47dce52751e4f4fc9c0c29ae4ce77ddd07a40deeb8e88aba8b2dd979a240c3` / `6a2160a2bd1d0fa35e72e091bcb1d988b54bbfbe6135256e1c57011893918220`.
- G221 RESULT/TRACE, SHA-256 `f1aba6d6e6a22cb25542ee8ad0071a7c074ff25b5748ccd926b9e509afb42126` / `1f35c9d9bd4847efbb368cc9427fce34af7a1379797c3f7d05278afba55fae33`.
- G225 RESULT/TRACE, SHA-256 `0b0f09a969cf7436c3bd16f530721ff850c75ed6e02441da66c666537d052900` / `79f71f119c9b007dc4e83f438b7817f8373dc16ed5ce441fbaef7e1a742d47bd`.
- G226 RESULT/TRACE, SHA-256 `e4192b750bb013773331df0e6502f305fde1bb741db23f522835fd3adfa29593` / `df2c258eeb1a5e6228723eb7045c6a4f321c75cf058da0430b267963ef6a866f`.
- Parent checker `audit/route106_two_toggle_check.py`, SHA-256 `92c022f1dd284a3f591d7d17abd1dab4ce50194cbec7ed4e33a187513111db55`.

To classify the G197 issue rather than merely repeat Route106 wording, I also independently read:

- G197 RESULT/TRACE, SHA-256 `66751b5a18465cd92e6294d7a05f05ba31ab111425a7c022b6229299ae604c02` / `8070ee5175230472fc7f010d51abd31e4dc440e89fd01a4f100886f7732a2c51`.
- Route097, SHA-256 `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`.
- James Maynard, `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256 `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.

Maynard Proposition `prpstn:Zhang` was checked directly at source lines 397–414. It requires

\[
Q_1Q_2=x^{1/2+\delta},\qquad
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\]

and the Type-II length window

\[
x^{2\delta+\varepsilon}Q_1<N<x^{1-\varepsilon}/Q_1.
\]

This is enough to independently understand what G197 means by a non-Maynard-factorable internal modulus. I make no new analytic theorem claim from this source.

## 2. Radical reduction and strict endpoints

Put

\[
D=\operatorname{rad}(y).
\]

Only squarefree divisors contribute to `Q_R`, because `mu(c)=0` otherwise. Hence

\[
Q_R(y)=\sum_{\substack{c\mid D\\c>R}}\mu(c)\log(y/c).
\]

This reduction is exact even when `y` has repeated prime powers. It is important not to replace `y` by `D` inside the logarithm: repeated exponents remain in `log(y/c)`.

For arbitrary real `R>=1`, the integer divisors split exactly into `c<=R` and `c>R`. Every crossing identity below therefore uses the strict/non-strict pair

\[
m\le R<pm.
\]

No integrality of `R` is used.

The `omega(y)=0` endpoint is `y=1`, where the only divisor is `1<=R`, so `Q_R(1)=0`.

## 3. One-toggle derivation

Fix **one prime divisor `p|D` once for the entire fixed total product `y`**. Pair squarefree divisors on the `p`-direction of the Boolean cube as

\[
m\longleftrightarrow pm,
\qquad m\mid D/p.
\]

There are three exhaustive cases.

1. If `pm<=R`, neither term is high and the pair contributes zero.
2. If `m<=R<pm`, only `pm` survives, giving
   \[
   \mu(pm)\log\frac{y}{pm}=-\mu(m)\log\frac{y}{pm}.
   \]
3. If `m>R`, then automatically `pm>R`, and the pair gives
   \[
   \mu(m)\log\frac ym+\mu(pm)\log\frac{y}{pm}
   =\mu(m)\log p.
   \]

Therefore

\[
\boxed{
Q_R(y)=
-\sum_{\substack{m\mid D/p\\m\le R<pm}}
\mu(m)\log\frac{y}{pm}
+(\log p)\sum_{\substack{m\mid D/p\\m>R}}\mu(m).
}
\tag{G229.1}
\]

The `log p` tail is real and cannot be dropped. This independently confirms Route106 (106.5). It also explains G220's factor-moving residual: one discrete derivative of a logarithm is a constant, not zero.

## 4. Second toggle and exact formula (106.7)

Assume `omega(y)>=2` and fix a second distinct prime `q|D/p`, again **before** summing the residual cells. On the residual `p`-free face pair

\[
n\longleftrightarrow qn,
\qquad n\mid D/(pq).
\]

For the constant weight `1`, internal high pairs cancel exactly:

\[
\mu(n)+\mu(qn)=0\qquad(n>R).
\]

If `n<=R<qn`, only `qn` is in the high tail and contributes `-mu(n)`. If `qn<=R`, neither is high. Thus

\[
\boxed{
\sum_{\substack{m\mid D/p\\m>R}}\mu(m)
=-\sum_{\substack{n\mid D/(pq)\\n\le R<qn}}\mu(n).
}
\tag{G229.2}
\]

Substituting into (G229.1) gives

\[
\boxed{
\begin{aligned}
Q_R(y)
={}&-\sum_{\substack{m\mid D/p\\m\le R<pm}}
\mu(m)\log\frac{y}{pm}\\
&-(\log p)
\sum_{\substack{n\mid D/(pq)\\n\le R<qn}}
\mu(n).
\end{aligned}}
\tag{G229.3}
\]

This is Route106 (106.7), and the proof works for every real `R>=1`.

## 5. Prime-power and repeated-power audit

If `omega(y)=1`, write `y=p^e`. Only squarefree divisors `1,p` can have nonzero Möbius weight. Hence

\[
\boxed{
Q_R(p^e)=
\begin{cases}
0,&p\le R,\\
-(e-1)\log p,&p>R.
\end{cases}}
\tag{G229.4}
\]

In particular a prime `p>R` has `Q_R(p)=0`, while a proper power `p^e`, `e>=2`, has the displayed nonzero exception. Repeated powers do not create extra divisor-cube multiplicity; they survive only through the complementary logarithm.

## 6. Fixed canonical toggles are legal; dynamic cell-dependent toggles are not the same proof

Equation (G229.3) is valid for **every ordered pair of distinct prime divisors `(p,q)` of `D`**. Therefore it is legal to choose, as functions of the fixed total product `y` only,

- `(p,q)=(P^-(D),` second-smallest distinct prime`)`, or
- `(p,q)=(P^+(D),` second-largest distinct prime`)`.

This does not depend on the summation cell `m`, `n`, or `c`. At the first stage every divisor belongs to exactly one `p`-edge; at the second stage every residual divisor belongs to exactly one `q`-edge. No partition weight is needed and no divisor is counted twice at a stage.

By contrast, a rule such as “for each current high divisor `c`, remove `P^+(c)`” is cell-dependent and is **not** the fixed-face involution proof. Such an all-crossings description requires explicit multiplicity accounting; that is exactly the role of `kappa_R(c)` below.

## 7. Independent derivation of the symmetric all-crossings formula

Let

\[
k=\omega(D)\ge2,
\qquad
\kappa_R(c)=\#\{r\mid c:r\text{ prime},\ c/r\le R\}
\]

for squarefree `c|D`, `c>R`.

Average (G229.3) over all `k(k-1)` ordered choices `(p,q)`.

### First-stage coefficient

A boundary divisor `c=pm` occurs once for each crossing prime `p|c`. The first sum is independent of `q`, so each such `p` is repeated for all `k-1` choices of `q`. Since `-mu(m)=mu(c)`, the averaged first contribution is

\[
\frac1k\mu(c)\kappa_R(c)\log(y/c).
\]

### Second-stage coefficient

Write a second-stage crossing as `c=qn`. For a fixed crossing prime `q|c`, the first toggle `p` must lie outside `c`, because `n|D/(pq)`. Summing `log p` over all such primes gives

\[
\sum_{p\mid D/c}\log p=\log(D/c).
\]

Also `-mu(n)=mu(c)`. After averaging over ordered pairs, the second contribution is

\[
\frac{1}{k(k-1)}\mu(c)\kappa_R(c)\log(D/c).
\]

Therefore

\[
\boxed{
Q_R(y)=\frac1k
\sum_{\substack{c\mid D\\c>R\\\kappa_R(c)>0}}
\mu(c)\kappa_R(c)
\left(
\log\frac yc+\frac1{k-1}\log\frac Dc
\right).
}
\tag{G229.5}
\]

Every coefficient in Route106 (106.10) is therefore correct.

### Non-squarefree warning: the `log(D/c)` term is essential

The squarefree simplification

\[
Q_R(y)=\frac1{k-1}\sum_c\mu(c)\kappa_R(c)\log(y/c)
\]

is valid only when `y=D`.

A concrete hostile example is

\[
y=12=2^2\cdot3,\qquad D=6,\qquad R=1.
\]

Directly,

\[
Q_1(12)=-\log12.
\]

Formula (G229.5) gives this value. But if one illegally applies the squarefree simplification to `y=12`, the boundary `c=2,3` gives

\[
-\log6-\log4=-3\log2-\log3\ne-\log12.
\]

Thus Route106 is correct to retain the `log(D/c)` correction for nonsquarefree totals and to state (106.11) only for squarefree `y`.

## 8. Crossing multiplicity and unique macroscopic prime

Suppose two distinct primes `r_1,r_2|c` both cross the cutoff. Then

\[
c/r_i\le R\quad\Rightarrow\quad r_i\ge c/R.
\]

Because `c` is squarefree and `r_1r_2|c`,

\[
c\ge r_1r_2\ge c^2/R^2,
\]

so

\[
\boxed{\kappa_R(c)\ge2\Longrightarrow c\le R^2.}
\tag{G229.6}
\]

If `c>R^2` lies on the boundary, `kappa_R(c)=1`. Let its unique crossing prime be `r`. If a larger prime `s|c` existed, then

\[
c/s<c/r\le R,
\]

so `s` would also cross, contradiction. Hence

\[
\boxed{c>R^2,\ \kappa_R(c)>0
\Longrightarrow
c=P^+(c)m,\quad m\le R,\quad\kappa_R(c)=1.}
\tag{G229.7}
\]

This is exact, including strict endpoint behavior. Equality `c=R^2` belongs to the multiple-crossing collar and is not claimed unique.

## 9. Least-prime trichotomy

Let `p_1<p_2` be the two least distinct prime factors, assuming `omega(y)>=2`.

### 9.1 `p_1>R`

All nontrivial squarefree divisors are high. Equivalently the only low squarefree divisor is `1`. Since an integer with at least two distinct prime factors has `Lambda(y)=0`, subtracting the low `c=1` term from the full identity `mu*log=Lambda` gives

\[
\boxed{Q_R(y)=-\log y.}
\tag{G229.8}
\]

Repeated prime powers in `y` are included in this logarithm.

### 9.2 `p_1\le R<p_2`

The only low squarefree divisors are `1,p_1`, so their contribution to the full convolution is

\[
\log y-\log(y/p_1)=\log p_1.
\]

Again `Lambda(y)=0`, hence

\[
\boxed{Q_R(y)=-\log p_1.}
\tag{G229.9}
\]

### 9.3 `p_2\le R`

Take `(p,q)=(p_1,p_2)` in (G229.3). Every first crossing is `p_1m` with `m<=R`, so it is at most `R^2`; every second crossing is `p_2n` with `n<=R`, also at most `R^2`. Thus all displayed boundary moduli lie in the subpower collar when the project choice `R=N^{o(1)}` is inserted.

The trichotomy is exact and does **not** imply the corresponding additive convolution is small.

## 10. Giant-prime / low-radical collar

Suppose

\[
y=p^e s,\qquad p>R,\qquad(p,s)=1,\qquad\operatorname{rad}(s)\le R.
\]

Every nonzero high squarefree divisor must contain `p` exactly once, so write it as `pd` with `d|rad(s)`. Then

\[
\begin{aligned}
Q_R(p^e s)
&=-\sum_{d\mid\operatorname{rad}(s)}\mu(d)
\left((e-1)\log p+\log(s/d)\right).
\end{aligned}
\]

If `s>1`, the coefficient of `(e-1)log p` vanishes by the complete Möbius sum, while the other divisor sum is `Lambda(s)`. Therefore

\[
\boxed{
Q_R(p^e s)=
\begin{cases}
-(e-1)\log p,&s=1,\\
-\Lambda(s),&s>1.
\end{cases}}
\tag{G229.10}
\]

This survives repeated powers in both `p^e` and `s`. If `s` contains at least two distinct primes, the second line is exactly zero; if `s` is a small prime power it leaves `-log q`.

## 11. Centered `d=1` atom and residual parity

The Route086 centered coefficient is

\[
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
\]

Treat `mathfrak S(N)` as an independent scalar coefficient. The logarithmic part has the degree-one two-toggle cancellation already proved. The coefficient of `mathfrak S(N)` is simply `mu(y)` and is zero unless `y` is squarefree.

For squarefree `y>R`, order its primes

\[
p_1<p_2<\cdots<p_k
\]

and take the unique minimal `j` for which

\[
c_*=p_1\cdots p_j>R,
\qquad c_*/p_j\le R.
\]

Set `h=y/c_*`. Then all primes of `h` exceed `p_j`, and exactly

\[
\boxed{
\mu(y)=\mu(c_*)\mu(h)=(-1)^j\mu(h).
}
\tag{G229.11}
\]

The stopping boundary is unique, so there is no double counting. But the parity `mu(h)` is not removable by the stopping rule.

A fixed-boundary witness makes this algebraically explicit. At `R=10`:

\[
154=2\cdot7\cdot11,
\qquad
2002=2\cdot7\cdot11\cdot13
\]

have the same first crossing

\[
c_*=2\cdot7=14,\qquad j=2,
\]

but residual cofactors `h=11` and `h=143` have opposite Möbius signs. Consequently the centered atom has opposite signs even though the stopping boundary data `(j,c_*,p_j)` are identical.

Thus residual `mu(h)` is **unavoidable at the one-side exact stopping level**. This does not prove that a later additive/global correlation cannot cancel it; it proves only that Route106's boundary assignment itself does not annihilate parity.

## 12. Independent formal checker

Created from scratch:

`outputs/G229/independent_formal_check.py`

Initial/final checker SHA-256: `482ae01fe17e2740c81fe8c45b52e7853af293ae369ce3cf47ac0d3edb8ca3ad`.

It does not import the parent checker. Its key design choices are:

- exact prime-log exponent vectors instead of floating logarithms;
- exact `fractions.Fraction` coefficients for the symmetric average;
- cutoffs `R=1,1.5,2,2.5,...,40`, so equality and noninteger strict-cutoff cases are both exercised;
- all total products `2<=y<=650`, including nonsquarefree and repeated-prime-power totals;
- **every ordered pair** of distinct prime divisors checked against direct `Q_R`;
- both least/second-least and largest/second-largest canonical choices;
- full symmetric formula (G229.5);
- multiplicity lemma and largest-prime uniqueness;
- least-prime trichotomy;
- giant-prime/low-radical collar;
- centered stopping plus an explicit same-boundary/opposite-parity witness.

Preserved run output:

```text
G229 independent formal checker: PASS
ordered pair checks: 138724
symmetric formula checks: 40211
least-prime trichotomy checks: 40211
giant-prime/low-radical collar checks: 29043
crossing multiplicity incidences: 94352
centered stopping checks: 30220
residual parity witness: R=10, c*=14, h=11 versus h=143
```

The parent checker was also run separately and passed:

```text
route106 exact two-toggle formal-log checks: PASS (38445 pairs)
```

The independent checker is substantially broader and is the evidentiary checker for G229.

## 13. Precise reconciliation with G226 and classification of the G197 obstruction

There is an apparent tension in the project notes:

- G226 says Route102 does **not** algebraically annihilate the G197 giant-prime complement; for `p>R`, `M_R(pu)=M_R(u)`, so the total-product cofactor can still carry a hard coefficient.
- Route106 says the positive-density nonfactorable **internal modulus** family from G197 does not survive as an independent coefficient after full total-product recombination.

Both statements are correct, but they refer to different coordinates and different meanings of “survive.”

### 13.1 What is genuinely removed

G197's bad object is an **isolated original Möbius modulus**

\[
a=pm_0\asymp X^t,
\qquad m_0=X^{s+o(1)},\quad 0<s<2t-1,
\]

with no divisor in Maynard's legal factor window. If one estimates each original `a`-cell before recombination, this family has positive density and cannot be discarded by sparsity.

After fixing the total product `x=ab` and summing **all** divisor representations of that same `x`, the original `a` is no longer a theorem-facing coefficient by itself: its contribution is one term inside `Q_R(x)`. Equation (G229.3) then rewrites the **entire** `Q_R(x)` in terms of cutoff crossings. Therefore the old positive-density family of internal polynomial-cofactor moduli does not remain as an independently summed `a`-family.

This is a genuine algebraic compression, not a false cellwise factor move. It is legal precisely because it occurs after total-product recombination.

### 13.2 What is not removed

The value `Q_R(x)` is generally not zero. G226's identity `M_R(pu)=M_R(u)` correctly shows, in the Route102 convolution coordinate, that a giant prime can be invisible rather than annihilated. Route106 gives another exact representation of the same nonzero coefficient.

For macroscopic boundary `c>R^2`, (G229.7) forces

\[
c=P^+(c)m,\qquad m\le R=N^{o(1)}.
\]

Such a modulus has only subpower divisors or divisors containing the giant prime. In the Route097 first corridor it is still non-Maynard-factorable: it misses every fixed-power divisor window. The fully `R`-rough branch is even more explicit:

\[
Q_R(x)=-\log x
\]

for composite `x` with at least two distinct primes, so boundaryization is emphatically not sparsification.

Thus Route106 **does not remove the analytic factorability obstruction**. It changes its terminal anatomy from “positive-density arbitrary internal `a=pm_0` cells with polynomial cofactor” to “cutoff-crossing boundary cells, macroscopic ones uniquely giant-prime times subpower.” Current Maynard factorization still does not absorb that terminal class.

### 13.3 Final terminology

The precise classification is therefore:

- “Route106 removes the G197 **internal-modulus family as an independent summation coefficient after complete total-product recombination**”: **TRUE**.
- “Route106 annihilates the G197 mass / makes the recombined coefficient small”: **FALSE**.
- “Route106 removes the underlying nonfactorability difficulty”: **FALSE**.
- “Route106 merely renames every old `a=pm_0` cell one-for-one”: **FALSE**; the recombination is many-cell cancellation and the terminal cofactor collapses to `<=R` on macroscopic crossings.
- “Route106 compresses/redistributes the old obstruction to a genuinely different cutoff boundary whose macroscopic part is still analytically nonfactorable”: **the accurate statement**.

This is the reconciliation I recommend the parent use.

## 14. Final hostile status

No counterexample was found to Route106's exact algebra. Every requested identity survives independent derivation and exact formal testing.

The important guardrails are:

1. one toggle does **not** cancel completely;
2. `(p,q)` must be fixed from the total product, not chosen dynamically from each cell unless multiplicities are restored;
3. the `log(D/c)` correction in the symmetric formula is mandatory for nonsquarefree totals;
4. prime powers are a genuine `omega=1` exception;
5. multiple crossings are subpower (`c<=R^2`), but this does not imply small mass;
6. macroscopic crossings are uniquely giant-prime/subpower and remain outside the existing Maynard factor window;
7. the centered `d=1` atom retains rough Möbius parity after canonical stopping;
8. no analytic closure follows from the exact telescoping.

Goldbach remains **OPEN**.
 
## Final artifact hash 
 
RESULT.md SHA-256: 987A4BB430D54492631CD3C1A1968E9BE2F73C3071911B40549C26B2BD72BD3A

## Durable completion / LWS reconciliation

The first official `child-complete` was blocked by the pre-existing spawn `spawn_96d5b09514404a80` in `WINDOW_BOUND`. No prompt was replayed. Official `probe-uia` identified the exact existing G229 conversation on HWND `20055836`, Chrome PID `11060`, URL `https://chatgpt.com/g/g-p-6a91643683808191ae3825afc8f1d7b4-goldbach-conjecture/c/6a932f10-a1f8-83e8-b86a-6ecdda652ab2`, worker `worker_e2966b2f9dfd`; official `child-adopt` then adopted that exact conversation. The public LWS Registry API was used only for its allowed `WINDOW_BOUND -> RECONCILE_REQUIRED` transition, attaching the already-observed conversation/worker evidence; no SQLite edit and no browser send occurred. Official `child-spawn-reconcile` then moved the spawn to `COMPLETED`, and official `child-complete` succeeded.

Durable completion ref: `sha256:987A4BB430D54492631CD3C1A1968E9BE2F73C3071911B40549C26B2BD72BD3A`; durable task status `completed`, generation `1`, protocol revision `4`, legacy task state `COMPLETED`.
