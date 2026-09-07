# G904 RESULT — hostile endpoint and exceptional-set audit of the repaired sieve chain

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N` throughout.
Verdict: **PASS WITH ENDPOINT/QUANTIFIER REPAIRS — none of the audited exceptional sets changes the limiting threshold coefficient; the exact coefficient root is not certified as a theorem endpoint.**
Goldbach status: **OPEN**.

## 1. Executive verdict

This task stress-tests the repaired `(1+a)` bad-semiprime chain at precisely the places where a hidden exceptional population could fake or move the coefficient crossing:

- target divisors (`r|N` or `q|N`),
- proper analytic prime powers introduced by `Lambda`-weights,
- complement `1`,
- physical square semiprimes `r=q`,
- the analytic diagonal `uv=N`,
- noncoprime arithmetic-progression residues/moduli,
- and every open endpoint used by the repaired transfer and Buchstab coefficient.

The conclusion is sharp.

Let

\[
K(a)=\int_{(a-1)/a}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho
\tag{1.1}
\]

be the repaired bad-semiprime coefficient from the frozen G856 chain, with

\[
\Delta(L)
=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds,
\quad
\sigma(L)=\max\{1/9,2L-1\},
\tag{1.2}
\]

and

\[
\vartheta(s)=\min\left\{
\frac{1+s}{2},\frac{32-34s}{39},\frac{57}{64}-\frac{3s}{2}
\right\}.
\tag{1.3}
\]

The frozen interval certificate gives the unique crossing

\[
\boxed{1.7510558011<a_*<1.7510558012}
\tag{1.4}
\]

of `K(a)=1.9728`.

G904 proves the following exception firewall.

> **G904 exceptional-set theorem.** For every fixed `a>a_*`, after the repaired transfer is invoked only on compact subranges of its strict source support, every target-divisor, proper-prime-power, complement-1, physical-square, analytic-diagonal and terminal false-survivor contribution is
> \[
> o\!\left(C(N)\frac{N}{(\log N)^2}\right),
> \tag{1.5}
> \]
> and the noncoprime-modulus branch is absent from the source theorem because coprimality is imposed by the physical sieve support **before** the discrepancy is formed. Open endpoint strips can be made arbitrarily small in the coefficient by fixed compact trimming, with no coefficient atom at the boundary. Consequently none of these pieces changes `K(a)` or moves the limiting root `a_*`.

There are, however, two proof-writing repairs that must remain explicit.

1. Frozen G894 found an inherited condition omitted from G856's written support checklist:
   \[
   \sigma(L)<L/3.
   \tag{1.6}
   \]
   It survives on the whole repaired wall `L<29/50`, with formal wall margin
   \[
   \frac{29}{150}-\frac4{25}=\frac1{30}>0.
   \tag{1.7}
   \]
   Thus this is **REPAIR, not FAIL**.

2. Repaired Proposition 4.5^R is uniform on compact subsets of the strict source range, not at its open wall. For each fixed `a`, the endpoint/source margins must be reselected below the available geometric reserve. The coefficient formula is unchanged, but the proof is not literally “verbatim at the endpoint.”

Finally, the exact coefficient endpoint

\[
a=a_*
\tag{1.8}
\]

is **not** certified. At that value the limiting main coefficients meet, so an `o(1)` remainder of unknown sign gives no strict positivity. The exceptional sets audited here are too small to alter the limiting coefficient, but their smallness cannot manufacture a favorable strict gap when the main gap is zero.

Thus the correct theorem-facing statement remains:

\[
\boxed{\text{Proposition }(1+a)\text{ for every fixed }a>a_*}
\tag{1.9}
\]

inside the current repaired project chain, with `a=1.752` a safe explicit point; **not** the exact endpoint `a=a_*`.

Binary Goldbach remains OPEN.

---

## 2. Evidence and dependency gate

The load-bearing repaired results were re-hashed before use. All of the following `RESULT.md` files were read-only, had sidecars, and matched their SHA-256 values:

- G847: `102c4a8576438b8c22cb8392cab66d80d3d07ff91fa6b2ff19939b0acb7a0099`;
- G851: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G852: `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`;
- G853: `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`;
- G854: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`;
- G855: `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`;
- G856: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.

At G904's initial Wave36 gate, G893--G903 had no usable frozen outputs. During the continuation, G894 became frozen/hash-valid with

`17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`.

G894 was therefore used as **explicit frozen sibling evidence**, and its newly identified condition (1.6) was independently rechecked below. G902 had a read-only `RESULT.md` but no sidecar at the later gate; it is not used positively.

The G904 task packet SHA-256 is

`9c7e10a828313ad500d053a4ece2cf8d1786282f1329ef098f0f55b3775a819e`,

and `00_RESEARCH_PROTOCOL.md` SHA-256 is

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

No target averaging is used in the theorem. No Lean/lake is used. No push is performed.

---

## 3. External theorem/source gate

External theorem interfaces used positively by the repaired chain were read directly rather than promoted from sibling prose.

### 3.1 Lichtman

Primary local source:

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`, inside the preserved source archive whose SHA-256 is

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Direct source checks relevant to G904 include:

- the well-factorable definition uses 1-bounded factors;
- the Goldbach-facing convolution/discrepancy estimates contain growing-residue uniformity up to `0<|a|<x^{1+epsilon}`;
- Proposition 5.2 / the later main convolution proposition uses the exact AP discrepancy with the expected `1/phi(q)` term;
- modified Iwaniec linear-sieve weights have the same sieve upper/lower bounds and are well-factorable;
- the source's factorization/anatomy machinery has no artificial `L<=125/221` wall.

The current arXiv record for Jared Duker Lichtman's *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522, remains live at the 2026-09-01 status check; no correction/withdrawal replacing the theorem interface used here was found.

### 3.2 Maynard

Primary preserved text:

`outputs/G38/maynard_2006.07088.txt`, SHA-256

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Direct source reading verifies that Proposition 5.2 gives the divisor-function progression estimate and explicitly says the same result holds with a `log n_1` factor. Its proof separates the two large variables into arbitrary subintervals and smooth factors, which is the source basis for the repaired two-variable Abel/smooth-factor log removal.

The current AMS record identifies James Maynard's *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates* as *Memoirs of the AMS* volume 306 (2025), no. 1543. No correction/withdrawal affecting this interface was found in the targeted status check.

### 3.3 Runbo Li

Primary published PDF:

`outputs/G806/sources/li_2026_published.pdf`, SHA-256

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Its extracted text was also read directly. Theorem 1.1 states, for sufficiently large even fixed `N`,

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}.
\tag{3.1}
\]

The 2026 publication metadata remains live under DOI `10.59277/mrar.2026.28.78.1.2.39`; no correction/retraction affecting the `1.9728` theorem surfaced in the current targeted check.

### 3.4 Bado status boundary

Idriss Olivier Bado's *Restricted almost-prime representations in the binary Goldbach problem* remains visible as an August-2026 author-uploaded preprint in the current targeted status check. It is an **audit target**, not a theorem imported as established literature. The positive theorem used by G904 is the repaired, independently reconstructed project chain (especially frozen G851/G854/G894), not the printed preprint verbatim.

---

## 4. Exact one-count and sign chronology

Before auditing exceptional sets, the physical count and signs must be fixed.

A genuine semiprime complement is written canonically

\[
N=p+rq,
\qquad r\le q,
\tag{4.1}
\]

with `p,r,q` prime. Thus each physical semiprime is counted once, including `r=q`.

The repaired Buchstab chronology is:

1. form the exact physical upper-sieve identity;
2. expose a first eligible Buchstab prime, so each exposed physical layer is nonnegative and once-counted;
3. the terminal upper expression is the initial positive term **minus** those positive layers;
4. moving-cutoff freezing produces a **positive error** and that sign is retained;
5. a lower-sieve estimate improves a positive exposed layer, hence improves the final upper bound because that layer is globally subtracted;
6. Heath--Brown/Mobius signs remain algebraic until a discrepancy box is placed inside an absolute-value/norm theorem;
7. after absolute value/positivity, those internal signs are dead and are never reused for a favorable physical main term.

Factorizations such as `d=d_1d_3`, dyadic packets, and source coefficient decompositions are not new physical representations and do not multiply the one-count.

Every exceptional set below is either removed before the physical identification or paid as a **positive error budget**. G904 introduces no new favorable sign.

---

## 5. Target divisors

There are two target-divisor questions and they must not be conflated.

### 5.1 Target divisor inside a genuine prime-plus-semiprime representation

Suppose

\[
N=p+rq,
\qquad p,r,q\text{ prime}.
\]

If `r|N`, then modulo `r`,

\[
p\equiv N-rq\equiv0\pmod r.
\]

Since `p` is prime, necessarily

\[
p=r.
\tag{5.1}
\]

Then `q=N/r-1`, so for each prime divisor `r|N` there is at most one physical representation.

Likewise, if `q|N`, then `p=q` and `r=N/q-1`, again at most one representation per prime divisor of `N`.

Hence the genuine target-divisor branch contributes at most

\[
O(\omega(N))=N^{o(1)},
\tag{5.2}
\]

far below `N/(log N)^2`.

### 5.2 Target divisors among terminal false survivors

Before the terminal sifted complement is known prime, put

\[
m=N-rq>1.
\]

The terminal sieve omits primes dividing `N`. If a composite `m` survives to `N^{1/2}`, its least prime divisor `t` satisfies `t<sqrt N`; survival forces `t|N`, and `t|m=N-rq` then gives `t|rq`. Since `r,q` are prime,

\[
t=r\quad\text{or}\quad t=q.
\tag{5.3}
\]

Thus all false composite survivors lie in

\[
\{r|N\}\cup\{q|N\}.
\tag{5.4}
\]

On the repaired transferred range, frozen G854 gives

\[
E_{\rm surv}(N)
\ll (\log N)N^{29/50+o(1)}+(\log N)N^{1/2}
=o_A\!\left(\frac{N}{(\log N)^A}\right)
\tag{5.5}
\]

for every fixed `A`.

Therefore target divisors cannot contribute to the threshold coefficient.

---

## 6. Proper analytic prime powers

The prime-power cleanup occurs after the two-variable Abel/partial-summation step. Define

\[
\vartheta_1(n)=\frac{\Lambda(n)}{\log n}.
\]

It equals `1` on primes and at most `1/2` on proper prime powers. Replacing it by the genuine prime indicator creates only pairs where at least one analytic coordinate is a proper prime power.

On a transferred box

\[
u\asymp R,
\qquad v\asymp Q,
\qquad R,Q\ge N^{c_0},
\qquad RQ\ll N,
\tag{6.1}
\]

for some fixed `c_0>0` on each compact support, the number of pairs with a proper-prime-power coordinate is

\[
O(R^{1/2}Q+RQ^{1/2})
\ll N^{1-c_0/2}.
\tag{6.2}
\]

For `uv!=N`, the actual AP discrepancy gives, for each fixed pair, a modulus sum bounded by

\[
N^{\eta}+(\log N)^{O(1)},
\tag{6.3}
\]

because the congruence part is supported on divisors of `uv-N` and the expected part is a reciprocal-`phi` sum. Choosing `eta<c_0/4` gives

\[
E_{\rm pp,offdiag}(N)
\ll N^{1-c_0/4}(\log N)^{O(1)}
=o_A\!\left(\frac{N}{(\log N)^A}\right)
\tag{6.4}
\]

for every fixed `A`.

A safe concrete compact choice may take `c_0<21/50` (for example `c_0=2/5` for sufficiently large `N`); no exact endpoint value is needed.

This is an AP-specific repair. The generic statement “proper prime powers are negligible against any bounded discrepancy kernel” is false because it can lose the outer modulus multiplicity.

---

## 7. The analytic diagonal `uv=N`

The diagonal

\[
uv=N
\tag{7.1}
\]

is exceptional for a different reason: every admissible modulus divides `uv-N=0`, so the divisor-support estimate used in (6.3) degenerates.

This branch must be isolated before applying the off-diagonal argument.

There are only

\[
\tau(N)=N^{o(1)}
\tag{7.2}
\]

factor pairs `uv=N`. In the repaired transfer the total modulus is bounded by a fixed subcritical power

\[
m\le N^{\gamma},
\qquad \gamma<1;
\tag{7.3}
\]

one may use the common envelope `gamma=3/5` after fixing the standard compact margins. Consequently

\[
E_{uv=N}(N)
\ll N^{\gamma+o(1)}(\log N)^{O(1)}
=o_A\!\left(\frac{N}{(\log N)^A}\right)
\tag{7.4}
\]

for every fixed `A`.

Thus the analytic diagonal is not hidden in a false divisor argument and has no main-order coefficient.

---

## 8. Complement `1`

With the standard convention `Omega(1)=0`, the imported count `D_{1,2}(N)` can include

\[
N-p=1,
\qquad p=N-1.
\tag{8.1}
\]

There is at most one such prime, so if `D^*_{1,2}` denotes the same count restricted to complements at least `2`,

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\tag{8.2}
\]

The terminal value

\[
N-rq=1
\tag{8.3}
\]

also contributes at most one canonically oriented prime-prime factorization of `N-1`.

Hence the total complement-1 correction is `O(1)` and cannot modify a coefficient on the scale `C(N)N/(log N)^2`.

---

## 9. Physical square semiprimes and the `rho=1/2` endpoint

A physical square semiprime has

\[
r=q.
\tag{9.1}
\]

It is **not** an analytic proper-prime-power error: both analytic coordinates are genuine primes. It must remain in the physical semiprime count.

The canonical orientation `r<=q` counts it exactly once; there is no half-weight and no doubled diagonal.

For every `a<2` and prime `q>1`,

\[
q>q^{a-1},
\tag{9.2}
\]

so a square semiprime belongs to the `a`-bad population exactly as required by the subtraction argument.

Even if one were to peel off the entire square locus crudely, there are at most

\[
O(N^{1/2})
\tag{9.3}
\]

possible `r`, hence it is power-smaller than the main scale.

This also disposes of a subtle open endpoint. The exponent parameter `rho=1/2` corresponds to the perfectly balanced boundary. The continuous coefficient integral does not acquire an atom there, while the exact discrete square locus is already `O(N^{1/2})`. Thus the strict source condition `rho<1/2` cannot hide a main-order square-semiprime mass.

---

## 10. Noncoprime residue/modulus branch

The actual discrepancy is of the form

\[
\mathbf 1_{uv\equiv N\pmod m}
-
\frac{\mathbf 1_{(uv,m)=1}}{\varphi(m)}.
\tag{10.1}
\]

It is invalid to form (10.1), discover `(m,N)>1`, and then say “the congruence has no solutions, so delete the modulus.” Even when the congruence indicator vanishes, the expected `1/phi(m)` term can remain. Such a deletion can therefore alter a signed discrepancy.

The repaired chain avoids this entirely.

Before the discrepancy is formed, the physical sieve support uses

\[
d\mid P_N(Y),
\qquad
P_N(Y)=\prod_{p<Y,\ p\nmid N}p,
\tag{10.2}
\]

and the exposed Buchstab prime satisfies

\[
\ell\nmid N.
\tag{10.3}
\]

Hence

\[
(\ell d,N)=1
\tag{10.4}
\]

physically, and every source factor inherits coprimality with the fixed residue `N`.

Therefore there is **no omitted noncoprime main family** to estimate. The repair is structural: exclude it before forming the discrepancy, rather than trying to recover a sign afterward.

Related coefficient atoms `d_i=1` are also harmless but distinct: frozen G851 splits them before dyadic notation and suppresses the trivial factor in the source factorization, which only relaxes the exponent inequalities and creates no physical representation.

---

## 11. Open support wall and the omitted `sigma(L)<L/3` condition

Write

\[
L=1-\rho.
\]

The repaired transfer is source-legal on compact subsets of

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\frac12<L<\frac{29}{50},
\tag{11.1}
\]

with

\[
\sigma(L)<s<\frac{19}{96}.
\tag{11.2}
\]

Frozen G894 found that the inherited local lower-sieve setup also needs

\[
\sigma(L)<L/3.
\tag{11.3}
\]

G904 rechecks this directly. Since `L>=1/2`,

\[
1/9<L/3.
\]

For the moving branch,

\[
2L-1<L/3
\iff L<3/5.
\tag{11.4}
\]

The repaired transfer wall is lower:

\[
29/50<3/5.
\]

At the formal wall the reserve is exactly

\[
\frac{29}{150}-\frac4{25}=\frac1{30}.
\tag{11.5}
\]

The other wall reserves are likewise fixed:

\[
\frac{19}{96}-\frac4{25}=\frac{91}{2400}>0,
\tag{11.6}
\]

for the favorable `s` corridor, and

\[
\frac{19}{32}-\frac{29}{50}=\frac{11}{800}>0
\tag{11.7}
\]

for the `vartheta(s)>L` branch comparison. The lower-sieve parameter at the formal moving wall is only

\[
\frac{1-L}{2L-1}\Big|_{L=29/50}=\frac{21}{8}<4.
\tag{11.8}
\]

Thus the newly exposed condition is a proof-completeness repair, not a coefficient obstruction.

---

## 12. Why open endpoints create no coefficient atom

There are three kinds of openness.

### 12.1 The transfer wall `L=29/50`

For the actual coefficient root, the wall is not even approached. From (1.4),

\[
\frac1{a_*}
<\frac1{1.7510558011}
=0.5710840279172186\ldots,
\]

so

\[
\boxed{
\frac{29}{50}-\frac1{a_*}
>0.00891597208278138\ldots
}
\tag{12.1}
\]

rigorously from the certified root bracket.

Equivalently, the smallest `rho` used at the root is more than `0.008915972...` above the source wall `21/50`.

Thus every fixed `a>=a_*` relevant to the theorem lies inside a compact `L`-interval strictly separated from `29/50`.

### 12.2 The local `s` endpoints

The correction density in (1.2) is nonnegative and integrable on the legal compact `L` range. Because

\[
0\le h(u)\le \frac{\log3}{4}
\quad (0\le u\le4),
\tag{12.2}
\]

the integrand is dominated by a constant multiple of `1/s^2`, and `s>=1/9`.

For any fixed `eta>0`, trim the source invocation to

\[
\sigma(L)+\eta\le s\le 19/96-\eta
\tag{12.3}
\]

(after the usual short-packet version when the lower endpoint moves). The lost coefficient tends to zero as `eta->0`, uniformly on the fixed compact `L` range, by elementary absolute continuity/dominated convergence. Exact boundary primes can equivalently be assigned to a half-open neighboring packet; a literal single boundary prime is power-smaller.

Therefore the strict `s` theorem interface has no hidden boundary atom.

### 12.3 `rho=1/2`

The continuous integral has no point mass at `rho=1/2`, and the only exact physical perfectly balanced locus `r=q` is `O(N^{1/2})` by Section 9. Hence this endpoint also contributes no coefficient.

The correct proof order is: fix `a` with a strict coefficient gap, choose compact endpoint trims so the lost coefficient is much smaller than that gap, then choose source epsilon/Heath--Brown/separation parameters below the fixed geometric margins. One may not set all margins to zero inside the source theorem.

---

## 13. The threshold root versus a safe explicit theorem point

At

\[
a=1.752,
\]

frozen G856 certifies

\[
1.9728-K(1.752)
>0.0086151358569807952.
\tag{13.1}
\]

G904 independently computes

\[
\frac1{1.752}=0.5707762557077625\ldots
\]

and therefore the support reserve

\[
\frac{29}{50}-\frac1{1.752}
=0.00922374429223744\ldots.
\tag{13.2}
\]

Both the coefficient and geometric margins are fixed positive constants. Thus all compact endpoint trims and every exceptional error in Sections 5--10 can be absorbed without changing the theorem.

At the exact root `a=a_*`, however,

\[
K(a_*)=1.9728
\tag{13.3}
\]

at the limiting coefficient level. The upper theorem has a remainder `o(1)` whose sign is not controlled favorably against the lower theorem. Hence equality of the main constants does not imply a strict positive representation count after subtracting the bad population.

The fact that each audited exceptional set is `o(C(N)N/log^2N)` proves that it cannot **move the limiting root**, but it does not prove that the endpoint itself is included.

Therefore:

- every fixed `a>a_*`: **supported by the repaired chain**;
- `a=1.752`: **safe explicit point**;
- exact `a=a_*`: **OPEN / not certified by this asymptotic comparison**;
- support endpoint `a=50/29`: **not imported; current transfer is strict**.

---

## 14. Aggregate exceptional-set bound

Let `E_exc(N)` be the sum of all **actual cardinality/error** pieces isolated above, excluding the noncoprime branch which is structurally absent from the physical source support and excluding endpoint trimming which is handled at the coefficient level before taking `N->infinity`.

Using Sections 5--9, for suitable fixed `c,delta>0`,

\[
E_{\rm exc}(N)
\ll
N^{1-c}
+N^{3/5+o(1)}
+N^{29/50+o(1)}\log N
+N^{1/2}\log N
+N^{1/2}
+N^{o(1)}.
\tag{14.1}
\]

Every exponent is strictly below `1`. Since

\[
C(N)=
\prod_{\substack{p|N\\p>2}}\frac{p-1}{p-2}
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\tag{14.2}
\]

is bounded below by the positive absolute second product, (14.1) implies

\[
\boxed{
E_{\rm exc}(N)
=o\!\left(C(N)\frac{N}{(\log N)^2}\right).
}
\tag{14.3}
\]

This statement is pointwise in the fixed adversarial target `N`; it is not derived from averaging over targets.

---

## 15. PASS / REPAIR / FAIL ledger

| branch / interface | verdict | reason |
|---|---|---|
| genuine `r|N` target divisor | **PASS** | `p=r`; at most one representation per prime divisor of `N` |
| genuine `q|N` target divisor | **PASS** | `p=q`; at most one representation per prime divisor of `N` |
| terminal composite survivors caused by omitted target primes | **PASS** | contained in `r|N or q|N`; fixed power saving |
| proper analytic prime powers, `uv!=N` | **PASS after AP-specific repair** | sparse support times divisor/polylog modulus bound gives fixed power saving |
| generic bounded-kernel prime-power deletion | **FAIL as a general lemma** | can lose outer modulus multiplicity; not used in repaired chain |
| analytic diagonal `uv=N` | **PASS when isolated** | `tau(N)` factor pairs times subcritical modulus level |
| `N-p=1` | **PASS** | at most one |
| `N-rq=1` | **PASS** | at most one canonically oriented semiprime factorization |
| physical square semiprime `r=q` | **PASS** | genuine prime-prime term, counted once; at most `O(sqrt N)` if isolated |
| half/double weight on `r=q` | **FAIL / unnecessary** | canonical orientation already one-counts it |
| noncoprime modulus deleted after discrepancy | **FAIL** | expected `1/phi(m)` term can survive |
| physical coprimality before discrepancy | **PASS** | `d|P_N(Y)`, `ell not|N` gives `(ell d,N)=1` |
| unit coefficient atoms `d_i=1` | **PASS after explicit split** | source-factor atom, not a physical exceptional representation |
| omitted `sigma(L)<L/3` condition | **REPAIR** | passes to wall with margin `1/30` |
| strict `s` endpoints | **PASS by compact trim/absolute continuity** | no coefficient atom |
| `rho=1/2` endpoint | **PASS** | integral point has zero measure; exact square locus power-small |
| `L=29/50` endpoint itself | **NOT IMPORTED** | repaired transfer is strict/open |
| root support safely inside wall | **PASS** | wall distance `>0.00891597208278` in `L` |
| exact coefficient root `a=a_*` as theorem endpoint | **FAIL to certify** | limiting main gap is zero; `o(1)` sign unresolved |
| every fixed `a>a_*` | **PASS in current repaired project chain** | positive coefficient margin absorbs trims/errors |
| binary Goldbach | **OPEN** | not addressed by this restricted theorem |

---

## 16. Claim-status ledger

- **proved_lemma:** genuine target-divisor representations are `O(omega(N))` by the exact congruence forcing `p=r` or `p=q`.
- **proved/inherited exact:** every terminal false composite survivor lies in `r|N or q|N`.
- **proved_lemma / frozen project input:** prime-power off-diagonal cleanup has a fixed power saving in the actual AP discrepancy.
- **proved_lemma / frozen project input:** `uv=N` diagonal has a fixed power saving after separate subcritical-level treatment.
- **proved_lemma:** complement-1 pieces are `O(1)`.
- **proved_lemma:** physical square semiprimes are one-counted and cannot create a main coefficient; their total candidate locus is `O(sqrt N)`.
- **proved exact interface:** noncoprime moduli are excluded by physical support before discrepancy; deleting them afterward would be invalid.
- **proved_lemma:** G894's omitted `sigma(L)<L/3` condition survives throughout `L<29/50` with fixed wall reserve `1/30`.
- **proved_lemma:** strict local endpoints can be compactly trimmed with coefficient loss tending to zero; no endpoint atom occurs.
- **finite_verified:** root/support separation and wall rational margins, independently recomputed in `exceptional_audit_check.py`.
- **literature:** Runbo Li's published `1.9728` fixed-target lower theorem; Lichtman/Maynard external distribution inputs as directly source-audited above.
- **project_verified:** repaired `K(a)` upper theorem and root bracket from frozen G851--G856/G894 chain.
- **not proved:** the exact endpoint `a=a_*`.
- **open:** binary Goldbach.

---

## 17. Parent-facing conclusion

The hostile exceptional-set audit does **not** uncover a missing main-order population. The repaired chain's threshold coefficient survives.

The most important correction is conceptual rather than numerical: the theorem is a **strict-interior theorem**. One must retain the source endpoint margins, include the inherited condition `sigma(L)<L/3`, isolate `uv=N` instead of applying a false divisor-support slogan, and derive modulus coprimality from the physical sieve before forming the discrepancy. Once this chronology is respected, all actual exceptional populations are power-small or `O(1)`, and open endpoint strips have no coefficient atom.

Accordingly the limiting crossing remains

\[
\boxed{1.7510558011<a_*<1.7510558012},
\]

and the repaired project theorem remains valid for every fixed

\[
\boxed{a>a_*}.
\]

The exact equality `a=a_*` is not obtained, and the result remains a restricted almost-prime Goldbach theorem rather than binary Goldbach.

\[
\boxed{\textbf{G904: PASS WITH REPAIRS. Goldbach remains OPEN.}}
\]
