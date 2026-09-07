# G901 RESULT — full-range multi-Buchstab anatomy and a certified improvement below 1.7510558

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N`.
Goldbach status: **OPEN**.

## Executive verdict

G901 finds a genuine source-legal second-Buchstab improvement to the repaired G851/G856 bad-semiprime architecture.

The full Type-II source geometry for finitely many exposed Buchstab primes is an explicit finite union of linear polyhedra obtained by assigning the exposed primes among Lichtman's `Q_1,Q_2,Q_3` factors and imposing his four literal Proposition-5.2 inequalities. For two exposed primes `ell ~ x^s`, `p ~ x^v`, `0<v<s`, the old one-Buchstab total level `vartheta(s)` remains legal for **every** second prime. On a favorable subpolytope the product `ell p` may instead be put into `Q_2`, giving the stronger total level `vartheta(s+v)`.

A sign-safe second Buchstab recurrence then replaces some old upper-sieve second-layer estimates by stronger ones. It does not add an independent negative correction. On the explicit triangle

\[
\mathcal T=\left\{(s,v):\frac19\le s\le\frac{147}{1280},\quad
\frac{1-s}{11}\le v\le\frac{25}{128}-s\right\},
\]

the relevant upper linear-sieve parameters satisfy `4<u_0<u_1<=5`, so only an explicit elementary branch of the standard sieve functions is needed.

A directed interval certificate using only an `8 x 8` rational-rectangle core proves

\[
E_{2,\mathrm{core}}>9.791259210970012\times10^{-6}.
\]

At

\[
a=1.7510548=4377637/2500000,
\]

the exact six-integral G856 coefficient satisfies

\[
K_{856}(a)-1.9728<9.139918767026567\times10^{-6}.
\]

Hence

\[
\boxed{1.9728-K_{901}(1.7510548)>6.51340443943445\times10^{-7}.}
\]

Combining this with the frozen repaired fixed-`N` chain and Runbo Li's published `1.9728` lower theorem gives the new project candidate theorem

\[
\boxed{\text{Proposition }(1+1.7510548).}
\]

This second-Buchstab extension has not yet received an independent hostile duplicate. G901 therefore labels the final restricted theorem **candidate_breakthrough / internally proved from stated inputs**, not hostile-certified. Binary Goldbach remains OPEN.

---

## 1. Evidence and primary-source gate

Frozen project inputs used positively:

- G851 repaired Proposition 4.5^R, SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`.
- G856 repaired full-support coefficient theorem, SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.
- G894 hostile support audit, SHA-256 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`.

Primary/local sources used positively:

- Lichtman source archive, SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.
- Maynard primary text copy, SHA-256 `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.
- Matomaki--Zuniga-Alterman published linear-sieve text, SHA-256 `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.
- Runbo Li published PDF, SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Current-status checks on 2026-09-01 found the Lichtman arXiv record current, Maynard published in *Memoirs AMS* 306 (2025), Matomaki--Zuniga-Alterman published in *Math. Proc. Camb. Phil. Soc.* 179 (2025), and Runbo Li published in *Mathematical Reports* 28(78) (2026). No correction/withdrawal affecting the imported interfaces was surfaced.

The Bado preprint is not imported as established literature. G901 uses the frozen repaired project chain. G894's two repairs are enforced: `sigma(L)<L/3` is carried explicitly, and every source theorem is applied on a fixed compact subrange below `L=29/50`.

No target averaging occurs.

---

## 2. Repaired one-Buchstab baseline

Let

\[
r\asymp x^\rho,\qquad q\asymp x^L,\qquad L=1-\rho,
\]

in the bad-semiprime prime-pair block. The repaired favorable range is

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\sigma(L)<s<\frac{19}{96},
\quad
\sigma(L)=\max\left\{\frac19,2L-1\right\}.
\]

The first exposed Buchstab prime is `ell ~ x^s`. The anatomy level is

\[
\vartheta(t)=\min\left\{
\frac{1+t}{2},
\frac{32-34t}{39},
\frac{57}{64}-\frac{3t}{2}
\right\}.
\tag{2.1}
\]

G856's old global bad-count coefficient is denoted `K_856(a)`.

---

## 3. Exact finite multi-Buchstab source polytope

Expose `k>=1` Buchstab primes in physical order

\[
\ell_1>\ell_2>\cdots>\ell_k,
\qquad \ell_i\asymp x^{s_i},
\qquad S=\sum_i s_i.
\]

Let the desired total source modulus exponent be `Theta`. The remaining modified sieve modulus has exponent

\[
R=\Theta-S\ge0.
\]

Partition the exposed primes among the three Lichtman modulus factors,

\[
\{1,\ldots,k\}=I_1\sqcup I_2\sqcup I_3,
\]

and split the residual well-factorable modulus as `r_1+r_3=R`, `r_i>=0`. Put

\[
A=\sum_{i\in I_1}s_i+r_1,
\quad
B=\sum_{i\in I_2}s_i,
\quad
C=\sum_{i\in I_3}s_i+r_3.
\tag{3.1}
\]

Then `A+B+C=Theta`. For a Heath--Brown medium factor `U=x^nu`, Lichtman Proposition 5.2 with spectral exponent `kappa=7/32` requires, with fixed strict epsilon margins,

\[
A<\nu,
\tag{P1}
\]

\[
2\nu+B+2C<1,
\tag{P2}
\]

\[
\kappa+\nu+A+5B+2C<2,
\tag{P3}
\]

\[
2\kappa(\nu+C-B)+\nu+A+5B+2C<2.
\tag{P4}
\]

Therefore the complete Type-II legal set for fixed `(s_1,...,s_k,Theta)` is exactly the finite union, over all partitions `(I_1,I_2,I_3)`, of the linear polytopes in `(nu,r_1,r_3)` cut out by (3.1), `r_i>=0`, and (P1)--(P4). A dyadic multi-Buchstab box is Type-II covered exactly when every medium `nu` lies in at least one of these polytopes.

Unit atoms `Q_i=1` are lower-dimensional cases already repaired in G851. They do not alter the exponent polytope.

If there is no medium Heath--Brown factor, G851's two-large-variable Proposition-3.2 fallback applies provided the total modulus remains below `2/3` with fixed margin and one-count is preserved. Every new G901 cell has

\[
\Theta\le\frac{153}{256},
\]

so the principal reserve is

\[
\frac23-\frac{153}{256}=\frac{53}{768}>0.
\tag{3.2}
\]

Because the exposed primes are physically ordered and every residual sieve prime is smaller than the final exposed prime, the modulus prefix is uniquely recovered. There is no restoration multiplicity.

Equations (3.1)--(3.2) are the full repaired transfer-polytope map requested by G901.

---

## 4. Old level covers the complete second Buchstab identity

Now take two exposed primes

\[
\ell\asymp x^s,
\qquad p\asymp x^v,
\qquad 0<v<s.
\]

The direct one-Buchstab lower estimate uses total level

\[
\Theta_0=\vartheta(s).
\]

To refine that lower estimate by Buchstab a second time, every second-prime term must first be controllable at this same old level. G901 proves this uniformly.

For a fixed Heath--Brown medium exponent `nu`:

- if `nu` is above `v` by the source margin, put `ell` in `Q_2` and `p` in `Q_1`;
- if `nu` is below `v`, put `p` in `Q_3` instead;
- split the residual modified sieve modulus so that the **total** `Q_1,Q_3` exponents are the same as in the already-certified G851 one-prime construction.

The two assignment regions overlap provided

\[
\vartheta(s)-s>2v.
\tag{4.1}
\]

But G856's useful one-Buchstab range already has

\[
\vartheta(s)>3s.
\]

Since `v<s`, (4.1) follows strictly. Hence every physical second Buchstab prime is upper-transferable at the old total level. The no-medium branch is also covered by (3.2).

This is the crucial global-consistency lemma: the complete second Buchstab identity can be evaluated at the old level before any improved cells are inserted. G901 is not expanding only a favorable subset and discarding the rest.

---

## 5. Stronger two-prime transfer

Set

\[
t=s+v.
\]

Put the ordered semiprime product

\[
Q_2=\ell p\asymp x^t
\]

into Lichtman Proposition 5.2. Its coefficient is 1-bounded: physically `ell>p`, and all residual sieve primes are `<p`, so the prime pair is uniquely recovered from the modulus.

Take total level

\[
\Theta_1=\vartheta(t).
\]

For a medium factor `U=x^nu`, use the G851 pattern

\[
Q_1=x^{\nu-2\varepsilon},
\quad Q_2\asymp x^t,
\quad Q_3=x^{\vartheta(t)-t-\nu+2\varepsilon}.
\]

The four principal source inequalities reduce exactly to the three branches of (2.1), evaluated at `t`. Positivity of the last source factor at the worst medium exponent follows from

\[
\vartheta(t)-t>\frac13.
\]

This holds throughout

\[
t<\frac{107}{480}.
\]

On the certified G901 region, `t<=25/128`, the first branch is active and

\[
\vartheta(t)-t=\frac{1-t}{2}\ge\frac{103}{256}>\frac13.
\tag{5.1}
\]

The anatomy maximum is

\[
\boxed{\vartheta(25/128)=153/256.}
\]

Strict source endpoints are handled by fixed epsilon shrink / half-open dyadic cells. Measure-zero faces do not contribute to coefficient integrals.

---

## 6. Sign-safe nested Buchstab coefficient

Let `A_ell` be a positive first Buchstab layer. For `z<ell`,

\[
S(A_\ell,\ell)=S(A_\ell,z)-\sum_{z\le p<\ell}S(A_{\ell p},p).
\tag{6.1}
\]

This physical identity is formed before any absolute-value discrepancy estimate. To lower-bound the first layer, the first term is lower-sieved and every positive second layer is **upper**-sieved before subtraction. A stronger second-layer upper bound therefore increases the first-layer lower bound. Since the first layer is globally subtracted in the bad-semiprime upper bound, the final coefficient decreases. No sign erased by positivity is resurrected.

Normalize the standard linear-sieve functions by

\[
\phi(u)=\frac{f(u)}{2e^\gamma},
\qquad
\Phi(u)=\frac{F(u)}{2e^\gamma}.
\]

The published differential equations give

\[
(u\phi(u))'=\Phi(u-1).
\tag{6.2}
\]

Fix `s` and put `d_s=vartheta(s)-s`. Then

\[
H(v)=\frac{\phi(d_s/v)}{v}
\]

satisfies

\[
H'(v)=-\frac1{v^2}\Phi\left(\frac{d_s-v}{v}\right).
\tag{6.3}
\]

Equation (6.3) is the continuous Buchstab recurrence behind the direct lower-sieve main coefficient. Because Section 4 supplies the old upper transfer for all second primes, the old second-stage terms exactly reassemble the original one-stage `f` coefficient.

On a cell where the stronger level is legal, define

\[
u_0(s,v)=\frac{\vartheta(s)-s-v}{v},
\qquad
u_1(s,v)=\frac{\vartheta(s+v)-s-v}{v}.
\]

The incremental first-layer lower saving is

\[
\boxed{
J_2(s)=\int_{\mathcal R_s}
\frac{\Phi(u_0(s,v))-\Phi(u_1(s,v))}{s v^2}\,dv.}
\tag{6.4}
\]

If the new transfer level is reset to the old one, `u_1=u_0` and the increment vanishes identically. This is the exact no-double-counting firewall.

---

## 7. Explicit safe triangle

Let

\[
T_0=\frac{25}{128},
\qquad s_*=\frac{147}{1280}.
\]

The identity

\[
\frac{1-s_*}{11}=T_0-s_*
\]

is exact. Define

\[
\boxed{
\mathcal T=\left\{(s,v):
\frac19\le s\le s_*,\quad
\frac{1-s}{11}\le v\le T_0-s
\right\}.}
\tag{7.1}
\]

`polytope_check.py` verifies exact rational margins:

- `s>25/256`, hence `v<T_0-s<s`;
- `s+v<=T_0`, so both anatomy levels use the increasing first branch;
- old-level covering has a large fixed margin;
- the new residual `Q_3` exponent has at least `103/256` before the medium-factor subtraction;
- at the final `a`, `2/a-1>s_*` and `1/a<29/50`.

On (7.1),

\[
\vartheta(s)=\frac{1+s}{2},
\quad
\vartheta(s+v)=\frac{1+s+v}{2},
\]

so

\[
u_0=\frac{1-s-2v}{2v},
\qquad
u_1=\frac{1-s-v}{2v}=u_0+\frac12.
\]

The lower wall gives `u_1<=5`; the upper wall gives `u_0>4`. Hence

\[
\boxed{4<u_0<u_1\le5.}
\tag{7.2}
\]

For `3<u<=5`, (6.2) and the explicit `2<w<=4` lower-sieve branch give

\[
\boxed{
\Phi(u)=\frac{1+\displaystyle\int_2^{u-1}\frac{\log(t-1)}t\,dt}{u}.}
\tag{7.3}
\]

Thus the load-bearing gain uses only elementary functions on a compact interval.

---

## 8. Global saving and interval certificate

For `a=1.7510548`, put `U=1/a`, `b=2U-1`. The exact checker gives `b>s_*`. Therefore throughout (7.1) the outer `L` integral is

\[
\int_{1/2}^{(1+s)/2}\frac{dL}{L(1-L)}
=\log\frac{1+s}{1-s}.
\]

The full safe-triangle saving is

\[
E_{2,\mathcal T}=4\int_{1/9}^{s_*}
\log\frac{1+s}{1-s}
\int_{(1-s)/11}^{25/128-s}
\frac{\Phi(u_0)-\Phi(u_1)}{s v^2}\,dv\,ds.
\tag{8.1}
\]

Every integrand is nonnegative.

`cert_u5_rect.py` gives a directed interval proof using only a rational `8 x 8` rectangle core of (7.1). It:

- evaluates (7.3) by validated composite Simpson with an explicit fourth-derivative remainder;
- interval-certifies `Phi'(u)<0` on `[4,5]` using 64 rational subintervals (worst upper derivative `-0.0011450255724607613`);
- uses half-open conventions on strict source faces.

The retained exact area is

\[
\frac{168259}{31142707200}.
\]

The saving is certified as

\[
E_{2,\mathrm{core}}\in
[9.7912592109700121108\times10^{-6},
 9.7920084829643770788\times10^{-6}].
\tag{8.2}
\]

`cert_final_17510548.py` independently reruns the exact G856 six-integral interval formula at

\[
a=4377637/2500000=1.7510548
\]

and obtains

\[
K_{856}(a)-1.9728\in
[9.1399162995560995804\times10^{-6},
 9.1399187670265662396\times10^{-6}].
\tag{8.3}
\]

Subtracting gives

\[
\boxed{
E_{2,\mathrm{core}}-(K_{856}(a)-1.9728)
>6.5134044394344587\times10^{-7}.}
\tag{8.4}
\]

Hence

\[
\boxed{K_{901}(1.7510548)<1.9728.}
\]

The computation certifies explicit real integrals only; it is not a finite Goldbach search.

---

## 9. Fixed-N implication

The frozen repaired chain gives

\[
B_a(N)\le(K_{856}(a)+o(1))C(N)\frac{N}{(\log N)^2}
\]

for each fixed `a>50/29`, with the G894 compact-endpoint repair. G901 replaces only source-legal second-stage upper bounds; all other physical cells remain at the old G856 coefficient. Therefore at the certified point

\[
B_a(N)\le(K_{901}(a)+o(1))C(N)\frac{N}{(\log N)^2}.
\]

Runbo Li's published fixed-target theorem is

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}.
\]

The coefficient gap (8.4) is fixed and positive. The complement-`1`, prime-power, terminal-survivor, deweighting, singular-series and one-count repairs are the frozen G854/G855/G856 modules and are unchanged by G901.

Thus for every sufficiently large fixed even `N`, one obtains

\[
N=P+rq,
\qquad r\le q^{a-1},
\qquad a=1.7510548,
\]

with `P,q` prime and `r=1` or prime. This is Proposition `(1+1.7510548)` from the stated inputs.

---

## 10. Endpoint, diagonal, and one-count ledger

- **Second-prime diagonal:** physically `p<ell`. Equal dyadic exponents do not create a factor `2`; the actual larger/smaller prime factorization is unique. The certified gain triangle has a fixed power separation from the diagonal. Near-diagonal cells simply retain the old coefficient.
- **Anatomy balance endpoint `s+v=25/128`:** source theorems are applied with fixed negative epsilon; coefficient cells are half-open. The boundary has measure zero.
- **Transfer endpoint `L=29/50`:** not used. `polytope_check.txt` gives an exact positive margin at `a=1.7510548`.
- **Modulus one-count:** in `ell p d`, the largest two prime factors recover `ell,p`, while all factors of `d` are smaller than `p`.
- **Signs:** outer chronology is `initial upper sieve - positive first layers`; each first layer is bounded below by `second-stage lower initial term - upper-bounded positive second layers`. No discrepancy-norm sign is reused.

---

## 11. What remains open

The certified point `1.7510548` is not claimed to be the limiting two-Buchstab exponent. G901 intentionally uses only a tiny elementary triangle and only an `8 x 8` core of it.

The sharp successor target is to evaluate the full nonnegative functional (6.4) over every source-legal two-prime polytope cell, interval-certify the full delay-differential upper-sieve function `F`, and only then add third/higher Buchstab layers through the same nested sign-safe replacement chronology.

Merely maximizing `vartheta(sum s_i)` and adding nominal corrections would be invalid because it would ignore the alternating physical Buchstab signs.

---

## 12. Claim-status ledger

- **proved_lemma:** exact finite multi-Buchstab Type-II polytope (3.1), (P1)--(P4).
- **proved_lemma:** no-medium fallback for all used cells, reserve `53/768`.
- **proved_lemma:** old level `vartheta(s)` covers all physical second primes `v<s`.
- **proved_lemma:** stronger two-prime level `vartheta(s+v)` on the certified region.
- **proved_lemma:** exact nested coefficient increment (6.4).
- **finite_verified:** `Phi` monotonicity on `[4,5]`, rational rectangle saving (8.2), old coefficient (8.3), positive margin (8.4).
- **literature:** Lichtman/Maynard distribution interfaces, Matomaki--Zuniga-Alterman linear sieve, Runbo Li fixed-N lower theorem.
- **candidate_breakthrough / internally proved from stated inputs:** Proposition `(1+1.7510548)`.
- **required next gate:** independent hostile duplicate before parent promotion.
- **open:** fully optimized multi-Buchstab coefficient and binary Goldbach.

## Parent-facing conclusion

G901 establishes that the repaired one-Buchstab threshold is not a fixed barrier of the current distribution theorem. The full old second-stage family can be retained at the old level, while a source-legal subfamily admits a stronger two-prime transfer. The resulting nested Buchstab correction is sign-safe and interval-certified.

A small rigorous core already moves the restricted theorem point strictly below `1.7510558011`, to

\[
\boxed{1.7510548}.
\]

The improvement is numerically small but structurally decisive. It must now be hostilely duplicated before parent-level promotion.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
