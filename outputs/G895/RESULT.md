# G895 RESULT — independent end-to-end gate for Proposition `(1+a)`, `a>a_*`

Date: 2026-09-01  
Durable child: `goldbach-g895-260901`  
Logical session: `s_f6d9b9fe793fc8ed6f7949b3`  
Target: one adversarial sufficiently large fixed even integer `N` throughout.

## Verdict

\[
\boxed{\textbf{PASS — LITERATURE-DEPENDENT PROJECT THEOREM}}
\]

Define, for `1/2 <= L < 29/50`,

\[
\sigma(L)=\max\{1/9,2L-1\},
\]

\[
\vartheta(s)=\min\left\{\frac{1+s}{2},\frac{32-34s}{39},\frac{57}{64}-\frac{3s}{2}\right\},
\]

\[
h(u)=\begin{cases}
0,&u\le2,\\
\log(u-1)/u,&2<u\le4,
\end{cases}
\]

and

\[
\Delta(L)=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds.
\tag{895.1}
\]

For `a>50/29`, put

\[
K(a)=\int_{1/2}^{1/a}
\frac{4/L-\Delta(L)}{L(1-L)}\,dL.
\tag{895.2}
\]

There is a unique real number `a_*` in the repaired-support interval satisfying

\[
K(a_*)=\frac{1233}{625}=1.9728.
\tag{895.3}
\]

G895 gives the validated enclosure

\[
\boxed{
1.7510558011<a_*<1.7510558012.
}
\tag{895.4}
\]

Then, in the standard Li--Liu/Bado parametrization `1<=a<=2`, for **every fixed**

\[
\boxed{a>a_*}
\]

and every sufficiently large even integer `N`, there are primes `p,q` and `r` equal to `1` or a prime such that

\[
\boxed{N=p+rq,\qquad r\le q^{a-1}.}
\tag{895.5}
\]

For `a>2` the same statement is weaker still and follows from the `a=2` case, so the phrase “every fixed `a>a_*`” is valid without needing to extend the analytic coefficient formula beyond the standard parameter interval.

The endpoint `a=a_*` is **not** certified: at the exact crossing the two main coefficients agree and an unspecified `o(1)` upper error does not imply the strict inequality needed for the subtraction argument.

This theorem is **literature-dependent**, not an internally self-contained proof from axioms: it uses Runbo Li's published fixed-target `1.9728` lower theorem and the Lichtman/Maynard distribution inputs through the frozen hostile-certified repair modules. G895 independently rechecked the relevant primary/current sources and found no correction, withdrawal, or retraction affecting the interfaces used.

Binary Goldbach remains **OPEN**.

---

## 1. Evidence boundary and dependency gate

G895 was required to use only frozen hostile-certified repair modules plus independently rechecked primary sources.

The load-bearing repaired Bado transfer is taken from the following frozen/read-only modules, whose hashes were recomputed at the G895 gate:

- G851 — hostile duplicate of repaired Proposition 4.5^R: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G852 — two-Heath--Brown-log removal: `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`;
- G853 — small-`nu` Type-II endpoint repair: `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`;
- G854 — AP-specific prime-power deweighting and terminal-survivor cleanup: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`.

G855 is frozen and useful as a comparison/history document, but its old verdict was `REPAIR` because G851--G854 did not yet exist at its own dependency cutoff. G895 does **not** inherit that obsolete chronology. The count bridge and endgame scalar inequality are reconstructed below directly.

G856 is **not used as positive theorem evidence**. It was treated only as a candidate target during initial navigation. G895 independently derives the support extension, monotonicity, six-integral reduction, and interval certificate.

A machine-readable hash ledger is in `DEPENDENCY_AUDIT.txt`.

---

## 2. Primary/current source audit

### 2.1 Runbo Li — positive published theorem

Primary published PDF checked directly:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78) (2026), nos. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Local official-PDF SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

For every sufficiently large fixed even integer `N`, Li states

\[
\boxed{
D_{1,2}(N)\ge \frac{1233}{625}C(N)\frac{N}{(\log N)^2}.
}
\tag{895.6}
\]

His `P_2` convention is “at most two prime factors counted with multiplicity.” Thus prime squares are included. The theorem is pointwise in the fixed target `N`; no average over Goldbach targets is being inverted here.

Current 2026-09-01 status was rechecked: the formal publication remains live and no correction/retraction/withdrawal affecting Theorem 1.1 was found. G806's numerical caveat remains attached epistemically: the project's hostile audit did not independently interval-certify Li's ancillary quadrature. G895 uses `1.9728` exactly as a **published literature theorem**, not as a new internally proved constant.

### 2.2 Lichtman / Maynard — positive theorem interfaces behind repaired transfer

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1.

Local source archive SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The source was rechecked for the large-residue uniform Proposition 5.2, the two-large-variable Proposition 3.2, interval separation, and modified well-factorable sieve weights. The growing residue `a=N_target` is legal because Proposition 5.2 is uniform for `0<|a|<x^{1+epsilon}` and the local product scale is `x=N^{1+o(1)}`. Proposition 3.2 is uniform in every nonzero residue.

James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, *Memoirs of the AMS* 306 (2025), no. 1543. Local primary text SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

The current AMS publication record was rechecked. No correction or withdrawal affecting the interval/divisor estimate used by G851/G852 was found.

### 2.3 Bado — audit target, not imported theorem

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

The current page still labels it a preprint and explicitly says that its fully optimized numerical threshold `~1.7510558` is **not used in the theorem**. The page's Theorem 1.2 is only `(1+1.768)`. G895 therefore does not cite the preprint's optimized number as a theorem. It uses the source formulas as the object under audit and supplies the missing repaired-support proof plus validated interval arithmetic.

No later arXiv/journal/correction/withdrawal manifestation was found at the G895 cutoff.

---

## 3. Physical count and one-count normalization

For `1<a<2`, define the once-counted bad semiprime population

\[
B_a(N)=\#\{(p,r,q):N=p+rq,\ p,r,q\in\mathbb P,\ r\le q,\ r>q^{a-1}\}.
\tag{895.7}
\]

Define the endpoint-cleaned Chen count

\[
D^*_{1,2}(N)=
\#\{p<N:p\in\mathbb P,\ 2\le N-p,\ \Omega(N-p)\le2\}.
\tag{895.8}
\]

There is at most one removed value `N-p=1`, so

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\tag{895.9}
\]

Every element of `D^*_{1,2}` is one of:

1. `N-p=q` prime. Set `r=1`; then it is automatically good for every `a>1`.
2. `N-p=rq` with distinct primes, written uniquely with `r<q`.
3. `N-p=r^2`. The square is represented uniquely by `r=q`; no factor `1/2` or factor `2` appears.

For `1<a<2`, a square satisfies `r=r^1>r^{a-1}` for `r>1`, so it belongs to `B_a` exactly once. This is the correct subtraction behavior.

Hence

\[
\boxed{B_a(N)<D^*_{1,2}(N)\Longrightarrow \text{Proposition }(1+a).}
\tag{895.10}
\]

There is no ordered/unordered conversion and no hidden factor two.

---

## 4. New support-extension lemma: the full correction is legal up to `L<29/50`

Bado's printed Lemma 5.2 states the local correction only for

\[
L\le125/221,
\]

because that is sufficient for his hand-certified `a=221/125` theorem. The fully optimized root has `1/a_*>125/221`, so merely running Section 8 quadrature does **not** prove the optimized theorem.

The repaired Proposition 4.5^R from G851 is stronger: it is valid on compact subranges of

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,1-2\rho\}<s<\frac{19}{96}.
\tag{895.11}
\]

Writing `L=1-rho`, the transfer support is

\[
\frac12<L<\frac{29}{50},
\qquad
\sigma(L)<s<\frac{19}{96}.
\tag{895.12}
\]

### Lemma G895.1 — extended local-correction geometry

For every

\[
\frac12\le L<\frac{29}{50},
\qquad
\sigma(L)<s<\frac{19}{96},
\]

one has

\[
\vartheta(s)>L,
\qquad
\vartheta(s)>3s,
\tag{895.13}
\]

and

\[
L/s-1\le4,
\qquad
\vartheta(s)/s-1\le4.
\tag{895.14}
\]

#### Proof

If `s<=25/128`, then the minimum anatomy branch is

\[
\vartheta(s)=\frac{1+s}{2}.
\]

Since `s>2L-1`, this is `>L`. If `s>=25/128`, then the third branch is the minimum on the remaining interval and is decreasing, so

\[
\vartheta(s)\ge\vartheta(19/96)=\frac{19}{32}
>\frac{29}{50}>L,
\]

with exact margin

\[
\frac{19}{32}-\frac{29}{50}=\frac{11}{800}.
\]

For `vartheta(s)>3s`, each of the three defining branches is `>3s` on `s<19/96`: the first because `s<1/5`, the second because `s<32/151`, and the third exactly because `s<19/96`. Their minimum is therefore also `>3s`.

For the old lower-sieve parameter, if `sigma(L)=1/9`, then `L<=5/9` and

\[
L/s-1\le9L-1\le4.
\]

If `sigma(L)=2L-1`, its largest boundary value is

\[
\frac{L}{2L-1}-1=\frac{1-L}{2L-1},
\]

which decreases for `L>=5/9` and equals `4` at `L=5/9`.

Finally, since `vartheta(s)` is the minimum of its branches,

\[
\vartheta(s)\le\frac{1+s}{2},
\]

so

\[
\vartheta(s)/s-1\le\frac{1-s}{2s}\le4
\]

for `s>=1/9`.

The favorable interval is nonempty throughout the full support because

\[
2(29/50)-1=4/25<19/96,
\]

with margin `91/2400`. This proves the lemma. `square`

### Consequence

Every ingredient used in Bado's derivation of

\[
4/L-\Delta(L)
\]

continues to hold verbatim on the larger interval (895.12), while the analytic distribution transfer itself is supplied by the repaired hostile-certified G851--G853 modules. Thus the complete correction (895.1), not merely the hand-picked rectangles at `a=1.768`, is source-legal throughout the root neighborhood.

This is the decisive theorem-facing step missing from the preprint's Section 8.

---

## 5. Repaired global bad-count theorem

For fixed `a>50/29`,

\[
\tau(a)=\frac{a-1}{a}>\frac{21}{50},
\]

so the full bad-factor interval lies in the repaired transfer range. Combining Lemma G895.1 with the frozen transfer/cleanup modules gives

\[
\boxed{
B_a(N)\le\bigl(K(a)+o(1)\bigr)
C(N)\frac{N}{(\log N)^2},
}
\tag{895.15}
\]

for every fixed `a` in the root neighborhood, with `K` as in (895.2).

The change of variables `L=1-rho` gives (895.2) from the physical block integral

\[
\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho.
\]

The uncorrected part is exactly

\[
K_0(a)=4\bigl(2-a-\log(a-1)\bigr).
\tag{895.16}
\]

No sign from a Heath--Brown/Mobius coefficient is reused here. The negative correction is physical: a positive lower bound for a Buchstab layer that is already globally subtracted improves the upper bound by `-Delta(L)`. All internal algebraic signs have already been erased only inside discrepancy-error norms.

---

## 6. Strict monotonicity and uniqueness of the threshold

The source's Section 8 numerically solves `K(a)=1.9728`, but numerical root finding alone does not establish uniqueness. G895 supplies an exact monotonicity argument.

On the whole favorable range, `h` is nondecreasing and `0<=h(u)<=1/3`. For `2<u<=4`, its derivative is `[u/(u-1)-log(u-1)]/u^2>0`: with `t=u-1 in(1,3]`, the numerator `1+1/t-log t` decreases to `4/3-log 3>0`. To see the upper bound, for `2<u<=4` put `t=u-1 in(1,3]`. The inequality

\[
\log t\le\frac{t+1}{3}
\]

holds because the difference has derivative `1/3-1/t<=0` on `[1,3]` and at `t=3` it is `4/3-log 3>0`. Hence `h(u)<=1/3`.

Therefore

\[
0\le\Delta(L)
\le\frac43\int_{1/9}^{19/96}\frac{ds}{s^2}
=\boxed{\frac{100}{19}}.
\tag{895.17}
\]

Write

\[
E(a)=\int_{1/2}^{1/a}\frac{\Delta(L)}{L(1-L)}\,dL,
\qquad K=K_0-E.
\]

By the fundamental theorem of calculus,

\[
K'(a)=\frac{\Delta(1/a)-4a}{a-1}.
\tag{895.18}
\]

For every `a>50/29`,

\[
\Delta(1/a)\le\frac{100}{19}
<\frac{200}{29}<4a.
\tag{895.19}
\]

Thus

\[
\boxed{K'(a)<0}
\]

throughout the repaired support. Hence any sign change of `K(a)-1233/625` there is a unique crossing.

---

## 7. Validated interval certificate for `a_*`

`CHECKER.py` does not use ordinary floating quadrature as proof. It algebraically reverses the double integral defining `E(a)` into six smooth one-dimensional integrals and encloses each by interval arithmetic plus Simpson's exact fourth-derivative remainder.

Near the root put

\[
U=1/a,\qquad b=2U-1,\qquad d=2-a,
\]

where exactly

\[
1/9<b<25/128,
\qquad
2/9<d<1/3.
\]

Let

\[
C=-\log(a-1),
\qquad C_3=C+2-a,
\]

\[
A_1(s)=8\frac{\log((1-3s)/(2s))}{s(1-s)},
\]

\[
A_3(s)=256\frac{\log((57-224s)/(64s))}{s(57-160s)},
\]

and

\[
g(x)=\frac{\log((1-2x)/x)}{x(1-x)}.
\]

Then exact Fubini/change-of-variable algebra gives

\[
\begin{aligned}
E_+(a)={}&
\int_{1/9}^{b} A_1(s)\log\frac{1+s}{1-s}\,ds\\
&+C\int_b^{25/128}A_1(s)\,ds
+C\int_{25/128}^{19/96}A_3(s)\,ds,
\end{aligned}
\tag{895.20}
\]

and, after `x=s/L`,

\[
\begin{aligned}
E_-(a)={}&4\int_{1/5}^{2/9}g(x)
\left(\log\frac{9x-1}{1-x}-2+10x\right)dx\\
&+4\int_{2/9}^{d}g(x)\bigl(x-\log(1-x)\bigr)dx\\
&+4C_3\int_d^{1/3}g(x)\,dx.
\end{aligned}
\tag{895.21}
\]

The full correction is

\[
E(a)=E_+(a)-E_-(a).
\tag{895.22}
\]

These formulas are independently derived from (895.1); they are not imported from G856.

Each smooth interval is divided into 256 exact-rational panels. For a panel of width `W`, the checker uses the Simpson enclosure

\[
I=S\pm\frac{W^5}{2880}\sup|f^{(4)}|,
\]

with `f^(4)` evaluated over an outward interval by `mpmath.iv`; SymPy generates the exact derivative expression. Binary64 derivative-panel endpoints are widened by one `nextafter` in both directions before interval evaluation, so they contain the exact rational panel.

The certified signs are:

\[
K(1.7510558011)-1.9728
\in
[3.9572220734,3.9587430532]\times10^{-10}>0,
\tag{895.23}
\]

\[
K(1.7510558012)-1.9728
\in
[-5.1722521954,-5.1707312156]\times10^{-10}<0.
\tag{895.24}
\]

Together with strict monotonicity, this proves (895.4).

At the convenient rational point

\[
a=219/125=1.752,
\]

the checker gives

\[
K(1.752)
\in
[1.9641848641428571,1.9641848641430193],
\tag{895.25}
\]

so

\[
1.9728-K(1.752)>0.0086151358569.
\tag{895.26}
\]

`SCIPY_DIAGNOSTIC.py` independently evaluates the original nested definition and reproduces the same root signs to the displayed precision. This is diagnostic only; (895.23)--(895.25) are the validated certificate.

### Source-table discrepancy

Bado Section 8 prints four ordinary high-precision diagnostic values of `Delta(L)`. Direct recomputation from the source definition gives values differing by about `10^-7` to `3*10^-6` (for example, at `L=0.5`, G895 obtains approximately `1.07396383243` rather than the printed `1.07396661751`). The optimized root printed in the source, `1.75105580114...`, is nevertheless consistent with the validated bracket (895.4).

This small table mismatch is **not load-bearing** and is not evidence against the theorem. It is a reason not to use the preprint's ordinary quadrature table as a certificate. G895 uses only the interval enclosure above.

---

## 8. Complete error ledger

All errors are pointwise for one fixed adversarial target `N`.

### 8.1 Distribution and box restoration

G851--G853 give arbitrary-logarithmic discrepancy savings after the repaired Type-II/two-large decomposition, two-log removal, divisor-tail normalization, coupled-range separation, and fixed-cutoff restoration. The fixed number/polylogarithmic number of Heath--Brown boxes and interval packets is absorbed by requesting a larger source exponent `A`.

Total:

\[
O_A(N(\log N)^{-A}).
\]

### 8.2 Moving Buchstab cutoff

The frozen-cutoff identity has the exact sign

\[
-S(A_\ell,\ell)=-S(A_\ell,Y)+E_{\ell,Y},
\qquad E_{\ell,Y}\ge0.
\]

The positive error is retained, never dropped, and G851 bounds the restored total by arbitrary logarithmic saving. No sign is recycled.

### 8.3 Small products

If `rq<=N/(log N)^K`, then even forgetting primality of `N-rq`, summing prime pairs gives

\[
O_K\left(\frac{N\log\log N}{(\log N)^{K+1}}\right).
\]

Taking fixed `K>2` sufficiently large makes this

\[
o(N/\log^2N).
\]

### 8.4 Lower endpoint shift

For remaining bad products, the physical inequality implies

\[
\rho\ge\tau(a)-O_{a,K}(\log\log N/\log N).
\]

Because the coefficient integrand is continuous at the fixed interior point `tau(a)>21/50`, this shifts `K(a)` by `o(1)`.

### 8.5 Diagonal / `rho=1/2` endpoint

The transfer is applied on compact subintervals ending at `1/2-delta`. The omitted band has coefficient `O(delta)`. The order is

1. fix `a` and the final coefficient gap;
2. choose `delta` small;
3. choose distribution margins/packet parameters;
4. let `N->infinity`;
5. then let `delta->0`.

Thus the strict open endpoint costs no main coefficient.

### 8.6 Proper analytic prime powers

G854's AP-specific deweighting keeps the actual modulus sum. Proper powers introduced by `Lambda/log` have power-sparse support; the exceptional equality `uv=N` is separately controlled using the subcritical modulus level. The total is

\[
o_A(N(\log N)^{-A})
\]

for every fixed `A` on the relevant compact blocks.

This must not be confused with a physical semiprime square `r=q`, which consists of two genuine prime variables and is retained exactly once.

### 8.7 Terminal false survivors

Because sieve primes dividing `N` are omitted, a composite positive survivor `N-rq` could in principle remain. G854 proves that its least prime divisor must then force

\[
r\mid N\quad\text{or}\quad q\mid N.
\]

The resulting exceptional pairs contribute

\[
O\bigl((\log N)N^{29/50+o(1)}+(\log N)N^{1/2}\bigr)
=o_A(N(\log N)^{-A})
\]

for every fixed `A`.

### 8.8 Integer `1` endpoints

The imported count may contain `N-p=1`; removing it costs at most one. The terminal value `N-rq=1` likewise costs `O(1)` under canonical orientation.

### 8.9 Natural main scale

The singular factor

\[
C(N)=
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
\]

is bounded below by the fixed positive base Euler product. Hence every `o(N/log^2N)` term above is also

\[
o\left(C(N)N/\log^2N\right).
\]

All errors are therefore compatible with any fixed positive coefficient gap.

---

## 9. End-to-end strict subtraction

Fix first

\[
a_*<a\le1.752.
\]

By (895.4), monotonicity, and (895.15),

\[
K(a)<\frac{1233}{625}.
\]

Set the fixed positive gap

\[
\delta(a)=\frac{1233}{625}-K(a)>0.
\]

For sufficiently large `N`, after the auxiliary endpoint parameters are chosen in the order of Section 8, all upper-bound errors together are less than

\[
\frac{\delta(a)}{3}C(N)\frac{N}{\log^2N}.
\]

The `O(1)` complement endpoint is also smaller than another third of the same gap for sufficiently large `N`. Thus

\[
B_a(N)
<\frac{1233}{625}C(N)\frac{N}{\log^2N}-1
\le D^*_{1,2}(N).
\tag{895.27}
\]

The one-count implication (895.10) proves Proposition `(1+a)`.

Now let `a>1.752`. Proposition `(1+a)` is monotone in `a`: a representation satisfying

\[
r\le q^{0.752}
\]

also satisfies `r<=q^{a-1}`. Since `a=1.752` has already been certified, every larger fixed exponent follows without extending the numerical branch decomposition or transfer formula further.

This proves the claimed theorem for every fixed `a>a_*`.

---

## 10. Strict endpoint logic

Three endpoint statements must not be conflated.

1. **At `a>a_*`:** there is a fixed positive coefficient gap, so the asymptotic error can be absorbed and the theorem follows.
2. **At `a=a_*`:** the certified main coefficients are equal. From an upper bound `(1.9728+o(1)) main` and lower bound `1.9728 main`, strict positivity does not follow. The endpoint is not certified.
3. **At `a<a_*`:** this particular coefficient comparison fails near the crossing. That does not disprove Proposition `(1+a)`; it only means this repaired Bado/Li subtraction method no longer supplies a positive main-coefficient gap.

Therefore the exact project-safe statement is open at the lower endpoint:

\[
\boxed{\forall\text{ fixed }a>a_*,\ (1+a)\text{ holds};\quad a=a_*\text{ not claimed}.}
\]

---

## 11. Claim classification

| Claim | G895 status |
|---|---|
| fixed adversarial `N` throughout | **PASS** |
| repaired Proposition 4.5 transfer | **PROVED PROJECT INPUT / hostile-certified G851--G853** |
| double-HB log interface | **PROVED PROJECT INPUT / G852** |
| small-`nu` endpoint | **PROVED PROJECT INPUT / G853** |
| prime-power + terminal survivor cleanup | **PROVED PROJECT INPUT / G854** |
| extension of local correction from `L<=125/221` to `L<29/50` | **PROVED HERE** |
| formula for full `K(a)` near optimized root | **PROVED HERE from repaired local theorem** |
| `K'(a)<0` / uniqueness of crossing | **PROVED HERE** |
| root bracket `1.7510558011<a_*<1.7510558012` | **VALIDATED INTERVAL CERTIFICATE** |
| source Section-8 ordinary quadrature table | **DIAGNOSTIC ONLY; does not reproduce exactly** |
| Runbo Li `1.9728` | **PUBLISHED LITERATURE THEOREM / primary-source checked** |
| complement `1` | **O(1), EXPLICITLY REMOVED** |
| semiprime square `r=q` | **COUNTED EXACTLY ONCE** |
| all `o(main)` errors | **AUDITED / ABSORBED WITH FIXED GAP** |
| theorem for every fixed `a>a_*` | **PASS / literature-dependent** |
| endpoint `a=a_*` | **NOT CERTIFIED** |
| binary Goldbach | **OPEN** |

---

## 12. Reproducibility artifacts

- `CHECKER.py` — validated interval certificate using rational panels, SymPy fourth derivatives, `mpmath.iv`, and exact Simpson remainder;
- `checker.txt` — saved certificate output;
- `CROSSCHECK.py` / `crosscheck.txt` — direct evaluation of source sample `Delta(L)` values, diagnostic only;
- `SCIPY_DIAGNOSTIC.py` / `scipy_diagnostic.txt` — independent nested-quadrature root-sign check, diagnostic only;
- `DEPENDENCY_AUDIT.txt` — hashes/read-only states of load-bearing project inputs and cached primary sources;
- `SOURCE_AUDIT.md` — source/status notes;
- `TRACE.md` — execution and reasoning chronology.

No Lean/lake command was used. No push was performed.

## Final parent-facing statement

> **G895 PASS.** After importing only the frozen hostile-certified repairs G851--G854 and rechecking the primary theorem sources, the complete Bado correction can be extended from the paper's hand-proof range `L<=125/221` to the full repaired transfer support `L<29/50`. The resulting bad-count coefficient `K(a)` is strictly decreasing for `a>50/29`. Validated interval quadrature proves the unique crossing with Runbo Li's published `1233/625` coefficient satisfies `1.7510558011<a_*<1.7510558012`. Therefore for every fixed `a>a_*`, every sufficiently large even `N` has `N=p+rq` with `r<=q^(a-1)`, `p,q` prime and `r=1` or prime. The exact endpoint `a=a_*` is not certified. This is a literature-dependent restricted-almost-prime Goldbach theorem, not binary Goldbach.

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]

