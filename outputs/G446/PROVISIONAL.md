# G446 PROVISIONAL - blind hostile duplicate of the M2 joint Gauss-character compression

**FROZEN BLIND PROVISIONAL.** This file was written and hashed before reading `outputs/G418/*` or `synthesis/PARENT_ROUTE_190*`. It uses only the G446 task statement, certified Route125/162 anatomy, the residual-free M2 definition, direct derivation, and primary/standard character/large-sieve sources. A broad filename/metadata search accidentally surfaced one-line later-route/task descriptions, but no forbidden G418 output or Route190 file was opened; none of those snippets is used below.

Status: **provisional PASS of the critical-scaling claim, with explicit scope repairs required for conductor lifts/numerator descent. Goldbach remains open.**

## 1. Exact M2 block and scales

The residual-free M2 atom has
\[
u=p_1p_2,\qquad p_1,p_2\asymp P,\qquad P^2=N^\beta,
\]
with `u` primitive squarefree, so `p_1\ne p_2`. The Route125 material reciprocal block to audit is
\[
\mathcal B
=\frac1H\sum_{q\asymp Q}\mu(q)
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W(q,h,p_1,p_2)e_q\!\left(Nh\overline{p_1p_2}\right),
\]
where
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P^2=QH=N^\beta,
\qquad 4/7<\beta<7/12.
\]
The inverse is understood only on the unit support inherited from the reciprocal reduction.

The crucial point is that the full material frequency family is present: fixing one `h` before the character argument would create a false saving. The `H^{-1}` prefactor and the `H`-term character second moment must be kept together.

## 2. Exact multiplicative-character completion

Let `s>=1`, `(a,s)=1`, and `x` a unit mod `s`. With
\[
\tau_s(\chi)=\sum_{y\bmod s}\chi(y)e_s(y),
\]
unit-group Fourier inversion gives the exact identity
\[
\boxed{
 e_s(a\bar x)
 =\frac1{\varphi(s)}\sum_{\chi\bmod s}
 \tau_s(\chi)\overline{\chi}(a)\chi(x).
}
\tag{2.1}
\]
Indeed the Fourier coefficient is
\[
\sum_{x\in(\mathbb Z/s\mathbb Z)^*}e_s(a\bar x)\overline{\chi(x)}
=\overline{\chi}(a)\tau_s(\chi).
\]
`outputs/G446/character_check.py` verifies this convention numerically for prime moduli.

If `g=(A,q)` with `A=Nh`, write
\[
q=gs,\qquad A=ga,\qquad (a,s)=1.
\]
For every `(x,q)=1`, reduction of the inverse gives
\[
\boxed{e_q(A\bar x)=e_s(a\bar x).}
\tag{2.2}
\]
Thus nonprimitive numerator sectors must first descend to modulus `s=q/(q,Nh)` and only then use (2.1). They are not licensed to use the primitive Gauss formula at the original `q`.

## 3. Squarefree q, imprimitive characters, and the physical mu(q)

Because the outer coefficient is `mu(q)`, only squarefree `q` occur. Let a character `chi mod q` be induced by primitive `chi^* mod r`, and write
\[
q=rm.
\]
For squarefree `q`, `(r,m)=1`, and the exact conductor formula is
\[
\boxed{\tau_q(\chi)=\mu(m)\chi^*(m)\tau_r(\chi^*),\qquad |\tau_r(\chi^*)|=r^{1/2}.}
\tag{3.1}
\]
Hence
\[
\boxed{
\mu(q)\tau_q(\chi)=\mu(r)\chi^*(m)\tau_r(\chi^*).
}
\tag{3.2}
\]
This is an important hostile correction: the physical `mu(q)` does **not** supply a free Mobius cancellation on imprimitive lifts. Its `mu(m)` factor is exactly cancelled by the imprimitive Gauss sum. For the principal character (`r=1`) the product is simply `1`; for primitive characters (`r=q`) the original `mu(q)` remains.

The induced character also carries `1_{(n,m)=1}`. On the prime sums this deletes only prime divisors of `m`; on the h-sum it may be expanded by divisors of `m`. Since `q` is squarefree, these operations introduce only `tau(m)=N^{o(1)}` coefficient families.

## 4. Prime-product multiplicity and smooth tensor separation

If the two prime boxes are labeled/distinct, `p_1p_2` has one representation in the corresponding tensor. If the boxes coincide, a squarefree semiprime has the two ordered representations `(p_1,p_2)` and `(p_2,p_1)`; an unordered physical normalization therefore contributes only a factor `1/2` (or an equivalent ordering restriction). This is constant-size bookkeeping.

The forbidden diagonal `p_1=p_2` is absent because the M2 atom is squarefree. If one temporarily factorizes a tensor as a product of two prime character sums, this diagonal must be subtracted. Its standard character-large-sieve contribution is power-smaller: with one prime sum of length `P`, the resulting block has exponent at most `1-beta/4<6/7`, so it cannot create the critical wall.

A fixed smooth dyadic weight `W` can be Mellin/Fourier tensor-separated into bounded one-variable coefficient sums after truncation. All derivative/truncation and dyadic cell counts are `N^{o(1)}` (often polylogarithmic). They do not change a fixed N-power exponent, but they **do** mean that a bare `N/log N` estimate before restoration is not enough to certify `o(N/log N)`.

## 5. Primitive/full-conductor joint moment

On the primitive numerator, primitive-character part, write (for one separated tensor)
\[
H_q(\chi)=\sum_{h\asymp H}a_h\overline{\chi}(h),
\qquad
P_{j,q}(\chi)=\sum_{p\asymp P}b_{j,p}\chi(p),
\]
where the `b_{j,p}` are prime-supported and bounded/smooth. For primitive `chi mod q`, put
\[
\varepsilon_\chi=\tau_q(\chi)/\sqrt q,\qquad |\varepsilon_\chi|=1.
\]
Ignoring only `q/phi(q)=N^{o(1)}` and dyadic-constant variation of `sqrt q`, the critical joint moment is
\[
\boxed{
\mathcal K
=\sum_{q\asymp Q}^{\rm sf}
\mu(q)\frac q{\varphi(q)}
\sum_{\chi\bmod q}^{*}
\varepsilon_\chi\overline{\chi}(N)
H_q(\chi)P_{1,q}(\chi)P_{2,q}(\chi).
}
\tag{5.1}
\]
The corresponding physical block is
\[
\boxed{
\mathcal B_{\rm crit}
=H^{-1}Q^{-1/2}\mathcal K+N^{o(1)}\times(\hbox{tensor/coprimality variants}).
}
\tag{5.2}
\]
Thus any successful argument must preserve the Gauss phase, fixed numerator phase, `mu(q)` on primitive moduli, the complete h-family, and both prime sums jointly until after the decisive estimate.

## 6. Standard separate moments land exactly at the root wall

The multiplicative large sieve in primitive-character form is
\[
\sum_{r\le R}\sum_{\chi\bmod r}^{*}
\left|\sum_{n\le X}c_n\chi(n)\right|^2
\ll (R^2+X)\sum_{n\le X}|c_n|^2.
\tag{6.1}
\]
At `R=Q`, since `H,P^2<Q^2=N`,
\[
\sum_{q\asymp Q}\sum_{\chi}^{*}|H_q(\chi)|^2
\ll N^{o(1)}Q^2H.
\tag{6.2}
\]
Combining the two prime variables first, the product coefficient has length `P^2` and squared norm
\[
\ll N^{o(1)}\frac{P^2}{(\log P)^2}
\]
for unweighted prime indicators. Hence
\[
\sum_{q\asymp Q}\sum_{\chi}^{*}|P_{1,q}(\chi)P_{2,q}(\chi)|^2
\ll N^{o(1)}Q^2\frac{P^2}{(\log P)^2}.
\tag{6.3}
\]
Cauchy in the common `(q,chi)` family gives
\[
|\mathcal K|
\ll N^{o(1)}Q^2P H^{1/2},
\tag{6.4}
\]
and therefore
\[
|\mathcal B_{\rm crit}|
\ll N^{o(1)}H^{-1}Q^{-1/2}Q^2PH^{1/2}
=N^{o(1)}Q^2
=\boxed{N^{1+o(1)}}.
\tag{6.5}
\]
Using the literal prime L2 masses before restoration improves (6.5) only by about one logarithm, to the `N/log N` scale. That is not an `o(N/log N)` theorem once the known `N^{o(1)}`/polylogarithmic family losses and possible logarithmic physical weights are restored.

The equality of powers is exact because
\[
P^2=QH.
\]
There is neither an excess power nor a hidden fixed-power margin in (6.5).

## 7. Imprimitive conductor lifts do not push the exponent above 1

Let the primitive conductor be `R=N^rho`, with lifts `q=rm~Q`. Using (3.2), treating the lift family absolutely, and applying the same second/fourth moments at conductor `R`, the power bound is
\[
F(R)
\ll N^{o(1)}\frac{P}{\sqrt{RH}}
\sqrt{(R^2+H)(R^2+P^2)}.
\tag{7.1}
\]
Equivalently its N-exponent is
\[
\boxed{
f_\beta(\rho)=
\frac14-\frac\rho2
+\frac12\max(2\rho,\beta-\tfrac12)
+\frac12\max(2\rho,\beta).
}
\tag{7.2}
\]
For `0<=rho<=1/2`,
\[
f_\beta(1/2)=1,
\]
while
\[
f_\beta(\rho)=
\begin{cases}
\frac14+\frac32\rho,&\rho\ge\beta/2,\\
\frac14+\frac12\rho+\frac12\beta,&(\beta-1/2)/2\le\rho\le\beta/2,\\
\beta-\frac12\rho,&0\le\rho\le(\beta-1/2)/2.
\end{cases}
\tag{7.3}
\]
Thus every conductor restricted by `R<=Q N^{-eta}` has a fixed power saving (in the top branch the saving is at least `N^{-3eta/2}`). The only power-critical conductor lifts are `R=Q N^{-o(1)}`, i.e. near-full conductors; their lift `m=q/r` is subpower and cannot itself supply a fixed N-power gain.

This also shows why (3.2) matters: the imprimitive `mu(q)` sign cannot be invoked to gain over the near-full-conductor lifts.

## 8. Primitive numerator descent has the same ceiling

For `g=(Nh,q)` and reduced modulus `S=q/g`, (2.2) gives exactly the same moment expression with conductor/modulus scale `S`. The bound is again (7.1) with `R` replaced by `S`, up to the divisor incidence of `g|Nh`. For each material `h`, the number of possible gcd divisors is `tau(Nh)=N^{o(1)}`, so the full descent creates only subpower multiplicity.

Hence primitive-numerator sectors never exceed `N^{1+o(1)}`. Reduced moduli `S<=QN^{-eta}` are power-saving; only `S=QN^{-o(1)}` remain part of the critical joint theorem. In particular, small fixed gcds do **not** produce a power saving: they merely change `Q` by a constant factor and remain critical.

## 9. Why ordinary separate refinements do not create a fixed power

1. **The H second moment is Q^2-diagonal dominated.** For prime moduli `q~Q` (a valid squarefree subfamily) one has `H<q`; character orthogonality makes the all-character second moment exactly `(q-1)sum|a_h|^2`, and removing the principal character costs only `O(H^2)<<qH`. Thus the primitive nonprincipal second moment already has size `qH` for each such q. The `Q^2 H` conductor term cannot be replaced by `Q^{2-delta}H` in a separate theorem.

2. **The prime fourth moment is also Q^2-scale.** For prime `q`, the prime-sum second moment over nonprincipal characters is `~q #P` because `P<q`. Cauchy over the `~q` nonprincipal characters then forces
\[
\sum_{\chi\ne\chi_0}|P_q(\chi)|^4\gg q\,(#\{p\asymp P\})^2,
\]
so summing prime moduli already saturates the standard fourth-moment N-power up to logarithms. Prime support can improve logs, not the conductor power.

3. **Polya-Vinogradov is worse than trivial on H.** It gives `sqrt(q) log q`, while
\[
H=Q^{2\beta-1},\qquad 1/7<2\beta-1<1/6,
\]
so `H<<Q^{1/4}`.

4. **Burgess is also nontrivial only beyond the q^{1/4+o(1)} threshold.** The material interval `H=Q^{1/7..1/6}` is too short. Smaller conductors, where Burgess may start helping, are already power-safe by (7.2).

5. Replacing the product fourth moment by separate fourth moments of `P_1` and `P_2`, or using the equivalent `L^2-L^4-L^4` Holder allocation, reproduces exactly (6.4). Higher separate moments do not remove the diagonal conductor mass without a correlation input connecting `H_chi`, the two prime sums, and the Gauss/modulus phases.

Therefore **no ordinary separate second/fourth-moment refinement audited here supplies a fixed-power saving at the M2 wall.** Any such saving must be genuinely joint (or use a structurally different, non-moment mechanism).

## 10. Weakest robust joint theorem sufficient for M2 deletion

A clean sufficient theorem is the following.

> **Joint Gauss-character M2 moment theorem.** Uniformly for fixed-margin `4/7<beta<7/12`, `Q=N^{1/2}`, `H=N^{beta-1/2}`, `P^2=QH`, every fixed smooth tensor and bounded prime-supported coefficient sequences as above, and all near-full conductor/numerator-descent variants produced by squarefree conductor lifting, there exists a fixed `delta>0` such that
> \[
> \boxed{
> |\mathcal K|\ll Q^2PH^{1/2}N^{-\delta}.
> }
> \tag{10.1}
> \]
> The estimate must remain uniform after multiplication by the exact phases `mu(q)`, `epsilon_chi`, `bar chi(N)`, the lift phase `chi(m)`, and the subpower coprimality/tensor families.

Then (5.2) gives
\[
\mathcal B\ll N^{1-\delta+o(1)}=o(N/\log N),
\]
so the residual-free M2 atom is deleted.

If every restoration loss is quantified to be only `log^C N`, then a joint saving `log^{-A}N` with `A>C+1` would be literally sufficient. The fixed-power formulation (10.1) is the weakest robust target that automatically absorbs all currently recorded `N^{o(1)}` family counts.

## 11. Blind provisional classification

- Exact reciprocal character completion: **proved_lemma**.
- Primitive numerator descent: **proved_lemma**.
- Squarefree induced Gauss formula and `mu(q)` cancellation on lifts: **proved_lemma / standard character theory**.
- Multiplicative large sieve `(R^2+X)||c||_2^2`: **literature**.
- Standard separate moments give power exactly `N^1`: **proved_lemma**.
- Near-full imprimitive/numerator-descended families remain critical but do not exceed power 1: **proved_lemma**.
- Any fixed-power improvement of the exact joint moment deletes residual-free M2: **proved_lemma (conditional on the stated new moment theorem)**.
- Existing ordinary separate second/fourth moments already give fixed-power M2 deletion: **refuted for the audited norm placements**.
- Existence of the required joint theorem in current literature: **not claimed / open in this blind stage**.
- Goldbach: **open**.

**Blind provisional verdict:** the claimed character compression to a critical `N^{1+o(1)}` wall is mathematically credible and survives the hostile bookkeeping above. The important repair is that the exact theorem target cannot be stated only for primitive characters at literal modulus `q`; it must either include, or separately dispatch, near-full imprimitive conductor lifts and primitive-numerator descent. Those variants are no worse in N-power, but `mu(q)` does not magically cancel them.
