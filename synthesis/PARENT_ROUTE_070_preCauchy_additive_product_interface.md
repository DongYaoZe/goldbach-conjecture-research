# Parent Route 070 — pre-Cauchy additive-product reformulation and the narrow missing theorem

Date: 2026-08-29

Status: **promoted exact reformulation after G126 hostile audit. The identities, Vaughan reduction, and current-tool no-go are child-certified; the special signed dispersion estimate below is a new theorem target. No Goldbach closure.**

## 1. Starting reflected parity packet

The centered unique-small-prime/least-prime core contains sums of the form
\[
T=\sum_{p\le\alpha}\omega_p
\sum_r \mu(r)\Xi_{p,N}(r)\Lambda(N-pr),
\]
where `Xi` keeps the exact roughness, squarefree, gcd, dyadic and moving-endpoint selectors. The unit-weight case is the full-centered Mobius core; `omega_p=log p` is a harder derivative-weight stress test.

The theorem-facing fixed-power regime `alpha=N^{1/10-epsilon}` is especially relevant to G114, but the algebra below is exact independently of this choice.

## 2. Exact quotient-prime peel is norm-preserving

For every `r>1`,
\[
\mu(r)\log r=-(\mu*\Lambda)(r),
\]
hence
\[
\boxed{
\mu(r)=-\frac1{\log r}\sum_{cd=r}\mu(c)\Lambda(d).
}
\]
On squarefree support, `Lambda(d)` forces `d` to be a prime divisor of `r`. For every such `d`,
\[
-\mu(c)\frac{\log d}{\log r}
=\mu(r)\frac{\log d}{\log r},
\]
and
\[
\sum_{d\mid r,\ d\ {
m prime}}
\frac{\log d}{\log r}=1.
\]
Thus the peel transfers the parity sign into `mu(c)` but does not create cancellation or a norm gain. It is a partition of the original sign.

After substitution,
\[
T=-\sum_{p,c,d}
\omega_p\frac{\mu(c)\Lambda(d)}{\log(cd)}
\Xi_{p,N}(cd)\Lambda(N-pcd).
\]

The factor `1/log(cd)` can be separated exactly by
\[
\frac1{\log(cd)}=\int_0^\infty c^{-t}d^{-t}\,dt,
\]
so it is not the structural obstruction.

## 3. Vaughan creates the exact additive-product equation

Apply Vaughan's identity to the reflected prime `Lambda(N-pcd)`. After the negligible short boundary piece, every term is a convolution `gamma=alpha_j*beta_j`, and the exact hard equation is
\[
\boxed{ab+pcd=N.}
\]
No congruence approximation or quotient deletion has occurred.

At `alpha=N^{1/10-epsilon_0}` and in macroscopic complement cells, `PCD~N`, so
\[
CD\gg N^{9/10+\varepsilon_0};
\]
at least one of the quotient factors `c,d` is very long. The quotient peel therefore does not turn the reflected coefficient into two short harmless variables.

## 4. Regroup q=pc before Cauchy

For fixed Laplace parameter `t`, define the exact special coefficient
\[
\lambda_t(q)
=\sum_{pc=q\atop p\le\alpha,\ p<P^-(c)}
\omega_p\mu(c)c^{-t},
\]
with the exact canonical/clean roughness and gcd selectors understood.

Each Vaughan block can then be written schematically as
\[
-\int_0^\infty
\sum_q\lambda_t(q)
\sum_d\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d)\,dt.
\]
Expanded, `gamma(N-qd)` is precisely the additive-product relation `ab+qd=N`.

This identifies the natural place where the Mobius sign must be used: **before a large Cauchy in q**. Cauchy in `q=pc` would replace `mu(c)` by positive square weights on the diagonal; G118 shows concretely that such physical diagonals can have order N.

## 5. Why current black boxes miss

### Bettin-Chandee / Deshouillers-Iwaniec / MQW
These are downstream Kloosterman/exponential-sum engines. The equality `ab+pcd=N` has no inverse/Kloosterman phase until one performs completion/dispersion. At that stage the prime quotient or rough selector remains; deleting it is exactly the illegal step.

### Wright
Taking modulus `q=pc` gives
\[
\sum_{ab\equiv N\pmod q}
\alpha_a\beta_b\,
\Lambda\!\left(\frac{N-ab}{q}\right)\times(\text{selectors}).
\]
Wright controls the product-AP convolution only after the displayed reflected quotient factor is removed. Keeping it lies outside the separated q-independent coefficient interface.

### ABL
ABL is strong on large residues and downstream spectral/Kloosterman forms, so residue size is not the main issue here. But its prime-AP/Titchmarsh interfaces do not simultaneously require the quotient `(N-ab)/q` itself to be prime with the least-prime rough selector.

Hence no audited theorem supplies the required pre-Cauchy signed family estimate.

## 6. Narrow missing theorem

A sufficient new theorem need not be a universal arbitrary-coefficient large sieve. It is enough to handle the **special least-prime coefficient** generated above.

For each nonboundary Vaughan block `gamma`, dyadic `q~Q`, `d~D`, fixed even `N`, and separated Laplace parameter `t`, define
\[
E_q(N;D,t)=
\sum_{d\sim D,(d,q)=1}
\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d)
-M_q(N;D,t),
\]
where `M_q` is an explicit local main term that must be retained and recombined with the whole Route006 centering.

The desired input is
\[
\boxed{
\left|\sum_{q\sim Q}\lambda_t(q)E_q(N;D,t)\right|
\ll_A \frac{N}{\log^A N}
}
\]
with enough spare fixed logs uniformly over the Vaughan/dyadic/Laplace ranges. The logically minimal aggregate demand is only `o(N/log N)` after all blocks and mains are recombined.

Equivalently, one may seek a direct asymptotic for the exact signed additive-product form
\[
\sum_{ab+pcd=N}
\omega_p\alpha_a\beta_b\mu(c)\Lambda(d)
\frac{\Xi}{\log(cd)}
=	ext{explicit main}+o(N/\log N),
\]
jointly in `p,c,d` and without taking absolute values in `p` or `c` first.

## 7. Special structure of the q coefficient

For the canonical least-prime selector and `t=0`, the factorization `q=pc` has unique `p=P^-(q)`. Hence
\[
\lambda_0(q)=\omega_{P^-(q)}\mu(q/P^-(q))
\]
on squarefree support, with the relevant cutoff/roughness restriction. In the unit-weight case this is simply `-mu(q)` on the selected least-prime sector. Thus theorem (47) does **not** require arbitrary outer coefficients: it requires a sharply structured Buchstab/Mobius coefficient whose least prime is exposed. Whether this special structure supplies enough Siegel--Walfisz, Type-II, or minor-arc cancellation in the simultaneous prime-quotient correlation is now a concrete next question.

## 8. Relation to Route069

Route069 shows that an unsigned semiprime/Chen treatment is too coarse even at eta=1/3. Route070 gives a complementary theorem design: rather than trying to classify every Buchstab cell one-sidedly, preserve the Mobius sign through the quotient peel and exploit it in the `q=pc` family before dispersion Cauchy.

These are two formulations of the same parity requirement:
- Route069: signed cancellation across nonrough Buchstab/Omega cells;
- Route070: signed cancellation across the special least-prime `q=pc` family before Cauchy.

A successful proof may combine them.

G126 independently verifies the exact identities and all black-box interface failures recorded above. Goldbach remains open.



## 9. G131 coefficient audit: lambda is SW/Type-I-II friendly, but not well-factorable

G131 independently analyzed the special outer coefficient rather than treating it as arbitrary. On canonical squarefree least-prime support,
\[
\boxed{
\lambda_t(q)
=-\omega_{P^-(q)}\mu(q)
\left(\frac{q}{P^-(q)}\right)^{-t}
\mathbf 1_{P^-(q)\le\alpha}.
}
\]
In particular, for the unit centered weight,
\[
\boxed{\lambda_0(q)=-\mu(q)\mathbf 1_{P^-(q)\le\alpha}.}
\]
The canonical selector exposes the least prime uniquely but does **not** mean that this is the only prime factor below `alpha`.

G131 proves the following useful coefficient facts.

1. After the harmless dyadic normalization needed for an extra `log p` stress weight, the sequence is divisor-bounded.
2. It satisfies a classical logarithmic-modulus Siegel--Walfisz condition, uniformly over the relevant Mellin parameter range, by reducing to rough Mobius SW plus prime SW.
3. It admits exact Buchstab short-long / Type-I/II decompositions preserving the least-prime signs.
4. It is **not** a classical well-factorable coefficient of its full level, nor a bounded sum of such coefficients, and the same balanced-support argument rules out triply well-factorable representations. For a balanced split `D_1=D_2=sqrt(D)`, a point `q=2r<=D` with prime `r>sqrt(D)` has nonzero `lambda(q)` but cannot be written with both convolution factors in the required support.

A hostile warning is essential: SW does not mean that the dyadic mean of `lambda_0` is small. If `alpha<Q` and `2Q<alpha^2`, then exactly
\[
\lambda_0(q)=-\mu(q)-1_{q\ {
m prime}}
\quad(Q<q\le2Q),
\]
so classical Mertens/PNT gives
\[
\sum_{Q<q\le2Q}\lambda_0(q)
=-(1+o(1))\frac{Q}{\log Q}.
\]
Thus one-variable regularity of the outer coefficient cannot be multiplied by an imagined independent prime saving.

The exact recombination identity
\[
\sum_{cd=r}\mu(c)c^{-t}\Lambda(d)d^{-t}
=-r^{-t}\mu(r)\log r
\]
confirms that the `lambda(q)` structure and the `d`-prime are only a partition of the original parity coefficient. The first genuinely new input is still joint cancellation in
\[
ab+pcd=N
\]
before the outer `q=pc` Cauchy, with the explicit main/diagonal retained and recombined with the whole Route006 centering.

**G145 correction to the first local circle survivor.** G132's sign-frozen box with `p~N^(1/10)`, `c~N^(3/20)`, `d~N^(3/4)` is not itself a hard negative block. There `P^-(c)>p` and `c<p^2` force `c` prime, hence `mu(c)=-1`; the outer minus in the peeled packet makes the recombined block nonnegative. After recombining the reflected Vaughan pieces to `Lambda(N-pcd)`, fixing `p,c` leaves the two prime linear forms `d` and `N-pcd`. A classical dimension-two Selberg upper sieve gives, for every fixed such exponent box,
\[
\mathcal T_{\mathcal B}^{(1)}
\ll \mathfrak S(N)N/\log^3N+N^{7/20}\log^{O(1)}N
=o(N/\log N),
\]
and even an additional `log p` stress weight remains `o(N/log N)`. Thus G132's `L^2 x L^2` endpoint remains a valid **method no-go**, but not a local arithmetic survivor.

For a one-sided lower-bound architecture, prime-only `c` boxes are favorable and need not be paid as errors. The adverse peeled layers are precisely the even-parity `c` states: the endpoint `c=1` is already negative and is exactly the quotient-prime / semiprime survivor audited by G137/G138; the next adverse layer is squarefree semiprime `c` (which can first appear once the `c` scale exceeds the rough `p^2` threshold), followed by higher even `Omega(c)`. Thus the open target should be narrowed to the `c=1` endpoint plus adverse even-parity composite-`c` packet and its cross-band recombination, not the entire `ab+pcd=N` family indiscriminately. G146 audits exactly this refinement.

Accordingly the new theorem target can now be stated **only for this explicit SW/Buchstab coefficient and the remaining adverse composite-`c` layers**; it need not solve an arbitrary-coefficient large-sieve problem, and it should not assume well-factorability, which is false.
