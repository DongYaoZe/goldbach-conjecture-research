# G774 RESULT — second Vaughan/Heath–Brown decomposition compresses the G721 survivor to a terminal prime atom, but does not extend beta beyond 4/7

Date: 2026-09-01  
Durable child: `goldbach-g774-260901`  
Logical session: `s_d1b56c9d039984ee4a338faf`

## Verdict

\[
\boxed{
\textbf{NO NEW }\beta>4/7\textbf{ DELETION FROM A SECOND VAUGHAN/HEATH--BROWN FACTORIZATION.}
}
\]

G774 does obtain a useful structural sharpening of G721.

For every compact

\[
K\Subset\left(\frac47,\frac7{12}\right),
\]

a second opening of the G721 giant-variable Type-I coefficient has the following exact geometry:

1. every dyadic piece carrying a genuinely polynomial-size auxiliary factor can be regrouped with the deterministic J=7 residual and placed strictly inside Irving's fixed-numerator Type-II safe window, hence is fixed-power negligible;
2. the only uniform fixed-power survivor is a subpower terminal collar;
3. that collar contains an exact terminal configuration
   \[
   d=b=1,\qquad a=p\asymp G\text{ prime},
   \]
   whose coefficient is literally the original `Lambda(p)` giant-prime packet;
4. after exact recombination, all newly created nonterminal convolution pieces are only a zero correction around this unchanged prime atom.

Thus the second decomposition **changes the obstruction map but not the certified frontier**. The terminal prime atom returns to the old physical Irving endpoint `theta=lambda`, where one Irving exponent is exactly `1`. It is therefore power-critical rather than fixed-power small. No source-legal `o(N/log N)` bound follows.

The proved G721 component range remains

\[
\boxed{
\frac9{16}<\beta<\frac47
}
\]

(on compact subsets and under G721's deterministic prescribed-J=7 hypotheses), while G774 leaves

\[
\boxed{
\frac47\le\beta<\frac7{12}
}
\]

open. The exact `beta=4/7` logarithmic audit belongs to G772 and is not claimed here.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Certified input and scales

G774 verified the freeze/hash of G721 before using it. The frozen G721 RESULT has SHA-256

`921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`.

At one fixed adversarial even target `N`, use

\[
Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=P/Q_0=N^{\beta-1/2},
\]

\[
R=H^2=N^\lambda,
\qquad \lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,
\qquad \nu=\frac32-2\beta,
\qquad \lambda+\nu=\frac12.
\tag{774.1}
\]

The deterministic prescribed-J=7 residual has one-count representation

\[
r=t_1\cdots t_7\asymp R,
\]

and the unique giant prime has scale `G`. The physical reciprocal product is `rp~Q0`; the hard prime modulus is `n~P`. The exact centered kernel remains

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\tag{774.2}
\]

No target average is introduced.

For Irving's fixed-numerator Type-II theorem, if the theorem-facing factor is

\[
L=N^\theta,\qquad M=N^{1/2-\theta},
\]

then G721's exact restored exponents are

\[
E_1(\theta)=\beta+\frac14+\frac\theta2,
\qquad
E_2(\theta)=\frac\beta2+\frac34-\frac\theta4,
\tag{774.3}
\]

so

\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}.
\tag{774.4}
\]

Hence the exact Type-II safe window is

\[
\boxed{\lambda<\theta<\nu.}
\tag{774.5}
\]

G721's first Vaughan decomposition leaves Type-I exponent

\[
E_I\le\frac{7\beta}{2}-1+\eta,
\tag{774.6}
\]

which gives the `4/7` frontier as `eta->0`.

---

## 2. Exact second opening of the G721 Type-I logarithm

The primary Fouvry–Shparlinski source was read directly and confirms the standard Vaughan decomposition contains a Type-I piece with a long logarithmic coefficient. The relevant exact identity is easiest to display in convolution notation.

With cutoffs `U,V`, Vaughan can be written

\[
\Lambda
=
\Lambda_{\le V}
+\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\mu_{>U}*\Lambda_{>V}*1.
\tag{774.7}
\]

Now use the exact identity

\[
\log=\Lambda*1.
\tag{774.8}
\]

Then

\[
\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
=
\mu_{\le U}*\Lambda_{>V}*1.
\tag{774.9}
\]

Thus the proposed second opening is

\[
\Lambda
=
\Lambda_{\le V}
+\mu_{\le U}*\Lambda_{>V}*1
+\mu_{>U}*\Lambda_{>V}*1.
\tag{774.10}
\]

But the final two terms recombine exactly:

\[
(\mu_{\le U}+\mu_{>U})*\Lambda_{>V}*1
=\mu*\Lambda_{>V}*1
=\Lambda_{>V}.
\tag{774.11}
\]

Therefore the second opening reduces algebraically to the tautology

\[
\Lambda=\Lambda_{\le V}+\Lambda_{>V}.
\tag{774.12}
\]

This is not merely a loss in an estimate. It identifies an exact terminal copy of the original prime packet.

Expanding the middle convolution in (774.10), one sees terms

\[
\sum_{dab=m\atop d\le U,\ a>V}
\mu(d)\Lambda(a).
\tag{774.13}
\]

If `m=p>V` is prime, the only admissible factorization is

\[
\boxed{d=1,\quad a=p,\quad b=1.}
\tag{774.14}
\]

Hence (774.13) contains

\[
\boxed{\mu(1)\Lambda(p)=\Lambda(p).}
\tag{774.15}
\]

The second Vaughan decomposition therefore does **not** force the prime into two positive-power factors. On prime support there are no such factors to expose.

---

## 3. New structural lemma: every fixed-power nonterminal cell is Type-II safe

Although the second split is circular globally, all genuinely factorized correction cells can be classified sharply.

Write one second-opened dyadic cell as

\[
dab\asymp G,
\qquad d=N^\delta,\quad a=N^\alpha,\quad b=N^\gamma,
\qquad \delta+\alpha+\gamma=\nu.
\tag{774.16}
\]

Let

\[
w:=\nu-\lambda=\frac52-4\beta.
\tag{774.17}
\]

If a synthetic auxiliary product has size

\[
s=N^\sigma,
\]

group it with the physical residual:

\[
\ell=rs.
\]

Then

\[
\theta=\lambda+\sigma,
\]

and (774.4) becomes

\[
\boxed{
1-E_1=\frac{w-\sigma}{2},
\qquad
1-E_2=\frac\sigma4.
}
\tag{774.18}
\]

Thus for any fixed `rho>0`, every cell with

\[
\rho\le\sigma\le w-\rho
\tag{774.19}
\]

has a fixed power margin at least `rho/4` before fixed polylogarithmic restoration.

Now fix

\[
K\Subset(4/7,7/12).
\]

Since on `K`

\[
w>0,
\qquad
\nu-2\lambda=\frac72-6\beta>0,
\tag{774.20}
\]

choose fixed small `eta,rho` satisfying

\[
0<\rho<\eta,
\qquad
2\rho<\min_K(\nu-2\lambda),
\qquad
\eta<\frac14\min_K w.
\tag{774.21}
\]

For each second-opened cell:

- if `alpha<=w-rho`, group `s=a`; then `alpha>=eta>rho` and (774.19) holds;
- if `alpha>w-rho` and `delta+gamma>=rho`, group `s=db`; then
  \[
  \delta+\gamma=\nu-\alpha<\lambda+\rho<w-\rho,
  \]
  again giving (774.19).

Therefore all cells outside

\[
\boxed{
db<N^\rho,
\qquad a>N^{\nu-\rho}
}
\tag{774.22}

are fixed-power Irving Type-II cells.

This regrouping is coefficient-legal. After the same modulus separation as G721, coefficients have forms such as

\[
A_\ell=\sum_{ra=\ell}a_r\Lambda(a)
\]

or

\[
A_\ell=\sum_{rdb=\ell}a_r\mu(d),
\]

with fixed divisor/log growth and no dependence on the running hard modulus `n`. The deterministic residual remains one-count. A physical `mu(d)` sign remains inside the coefficient until Irving's positive norm/absolute-value step and is never reused afterward.

So the second decomposition succeeds completely on its genuinely multi-factor part.

---

## 4. The remaining collar contains the original prime endpoint

The exceptional region (774.22) is a subpower collar as `rho->0`. Its exact endpoint is (774.14):

\[
d=b=1,\qquad a=p\asymp G.
\]

The reciprocal product is then again physically

\[
rp,
\]

so Irving sees

\[
L=R=N^\lambda,
\qquad M=G=N^\nu,
\qquad \theta=\lambda.
\]

By (774.4),

\[
\boxed{1-E_2=0.}
\tag{774.23}
\]

Thus the terminal prime packet is exactly power-critical in the fixed-a Irving theorem.

This clarifies what the second decomposition actually accomplishes:

- the first G721 Type-I representation is power-supercritical above `4/7`, with limiting excess
  \[
  \frac{7\beta-4}{2};
  \]
- the second opening can reorganize all nonterminal pieces into fixed-power Type II;
- after the terminal pieces are exactly recombined, the unresolved object is the old physical prime endpoint, where the power exponent is exactly `1`.

That is a real sharpening of the obstruction, but it is not enough for the required

\[
o(N/\log N).
\]

The printed Irving theorem still carries `N^epsilon`-type losses, and the deterministic J=7 restoration does not supply an audited extra fixed negative logarithm here. The exact `beta=4/7` log ledger is intentionally left to G772.

Proper prime powers do not cause this obstruction: G721 already bounds them with exponent

\[
2\beta-\frac14<1
\]

throughout the strict strip. After that cleanup, the terminal is genuinely a prime atom.

---

## 5. Why Heath–Brown cannot remove the atom by factorization alone

The obstruction is structural and persists for higher-fold identities.

> **Prime-atom lemma.** Let an exact finite Vaughan/Heath–Brown-style multiplicative convolution identity represent `Lambda(n)` as a sum over products of factor variables, with coefficients depending only on those factors and fixed cutoffs. Evaluate it at a prime `p` above the small cutoffs. Every nonzero factorization of `p` contains exactly one nonunit factor, namely `p`; every remaining factor is `1`. Therefore the total contribution of the one-large-factor terminal configurations must equal `Lambda(p)=log p`.

This is an elementary consequence of primality, not an analytic estimate.

A generalized Heath–Brown identity may distribute the prime atom among several signed singleton configurations, but it cannot manufacture a genuine Type-II/III factorization of a prime. If the singleton terms are recombined exactly, they recover the original prime packet. If they are bounded separately by triangle/Cauchy, at least one terminal family must still carry the prime mass.

This does **not** prove that no stronger analytic theorem can estimate that prime packet. It proves only that **a second multiplicative decomposition by itself cannot remove it**.

---

## 6. Literal Type-III-style checks do not close the terminal

### 6.1 Bettin–Chandee

Bettin–Chandee's primary trilinear Kloosterman-fraction theorem was read directly. A literal global attachment to the centered G774 reciprocal packet takes

\[
A=H=N^{\beta-1/2}
\]

for `h`,

\[
M=Q_0=N^{1/2}
\]

for the complete physical inverse variable, and

\[
N_{BC}=P=N^\beta
\]

for the hard modulus, with fixed multiplier `vartheta=N`. Then

\[
\frac{|\vartheta|A}{MN_{BC}}
=\frac{NH}{Q_0P}=1.
\]

Using the theorem's coefficient-blind `L^2` scale and restoring the original `H^{-1}` Poisson normalization gives the two power exponents

\[
\boxed{
E_{BC,1}=\frac12+\frac{19\beta}{20},
\qquad
E_{BC,2}=\beta+\frac7{16}.
}
\tag{774.24}
\]

At the G721 frontier,

\[
E_{BC,1}(4/7)=\frac{73}{70}>1,
\qquad
E_{BC,2}(4/7)=\frac{113}{112}>1.
\tag{774.25}
\]

Hence the literal whole-packet Bettin–Chandee attachment is already fixed-power too large at `4/7`.

Trying to expose one of the new multiplicative factors as an extra independent trilinear slot is not legal: from

\[
e_n(-Nh\overline{st})
\]

moving `t` into the numerator would make that numerator depend on the hard modulus `n` and on another varying factor. Collapsing `st` into one inverse variable is legal but loses the new factorization and returns to (774.24).

### 6.2 Current complete-Kloosterman bounds

Directly inspected current Pascadi and Blomer–Pascadi primary sources give strong bilinear/trilinear bounds for **complete Kloosterman sums**. Their literal theorem interfaces are not the linked incomplete reciprocal-prime/hard-modulus packet in (774.2). No source-legal direct attachment was found, so no numerical gain from those papers is imported.

---

## 7. What G774 actually proves

### 7.1 Proved structural theorem

> **Theorem G774-A — fixed-power deletion of all nonterminal second-opened cells.**  Fix a compact `K subset (4/7,7/12)` and the deterministic prescribed-J=7 G721 equality packet. Choose sufficiently small fixed `eta,rho>0` satisfying (774.21). After opening the G721 long Type-I logarithmic coefficient by `log=Lambda*1`, every dyadic cell outside the terminal collar (774.22) can be grouped with the physical residual into a source-legal Irving Type-II block with a fixed power saving. The grouped theorem-facing coefficients are independent of the hard modulus, preserve one-count, and retain physical Mobius signs until the positive theorem step.

This theorem is a genuine new localization of the G721 survivor.

### 7.2 Proved decomposition no-go

> **Theorem G774-B — terminal prime atom survives every exact multiplicative refactorization.**  The second Vaughan opening contains the exact terminal slice `d=b=1,a=p`, equal to the original giant-prime `Lambda(p)` packet. More generally, any finite exact Vaughan/Heath–Brown multiplicative convolution identity evaluated on prime support has only one-nonunit-factor terminal configurations, whose total must reconstruct `Lambda(p)`. Therefore multiplicative refactorization alone cannot turn the terminal prime packet into genuine Type II/III geometry.

This is a no-go only for the **decomposition mechanism**, not for stronger estimates of the terminal prime reciprocal sum.

---

## 8. Survivor map after G774

Inside the G721 prescribed-J=7 strict equality strip, the certified positive deletion remains

\[
\frac9{16}<\beta<\frac47.
\]

For

\[
\frac47<\beta<\frac7{12},
\]

G774 shows that a second factorization does **not** leave a diffuse collection of Type-I/II failures. It compresses the problem to the terminal prime/subpower collar

\[
db=N^{o(1)},\qquad a=N^{\nu-o(1)},
\]

with the exact core

\[
\boxed{d=b=1,\quad a=p\sim G.}
\tag{774.26}
\]

The shortest sufficient successor theorem is therefore not another generic Vaughan/Heath–Brown decomposition. It is a theorem giving an extra logarithmic or power gain for the **fixed-target hard-prime-modulus reciprocal prime packet at the physical endpoint `theta=lambda`**, while accepting the deterministic J=7 coefficient and without introducing hard-modulus-dependent coefficient arrays.

That is precisely why the stronger-Type-I/prime-reciprocal direction is qualitatively different from G774.

---

## 9. Primary-source provenance

Read directly:

1. **A. J. Irving**, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2. Cached source SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`. Used positively for the fixed-a Type-II safe-window interface and the source Vaughan Type-I/II reduction.
2. **É. Fouvry and I. E. Shparlinski**, *On a ternary quadratic form over primes*, *Acta Arith.* 150.3 (2011). Cached text SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`. Used to verify the explicit Vaughan piece shapes and the long-log coefficient that G774 reopens.
3. **E. Assing, V. Blomer, X. Li**, cached primary TeX SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`. Read for the explicit higher-fold Heath–Brown geometry; its progression theorem is comparison only and is not imported into G774.
4. **S. Bettin and V. Chandee**, *Trilinear forms with Kloosterman fractions*, cached primary TeX SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`. The exact trilinear theorem was tested and found power-supercritical in the literal whole-packet G774 attachment.
5. **A. Pascadi**, current cached 2026 source SHA-256 `499affddc118c99ebea779a86ebf8ea09ec9996ed881d0898c183a48972bcf02`. Interface comparison only.
6. **V. Blomer and A. Pascadi**, current cached 2026 source SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`. Interface comparison only.

No withdrawn/corrected theorem is used positively.

---

## 10. Diagnostics and claim status

`CHECKER.py` uses exact rational exponent arithmetic plus a finite diagnostic of the convolution identity. `CHECKER.txt` ends with

`G774_DIAGNOSTICS_PASSED`.

The finite computation is not proof of an infinite statement.

| Item | Status |
|---|---|
| G721 survivor/scales | **frozen certified input** |
| Irving Type-II theorem | **primary literature** |
| explicit first Vaughan long-log piece | **primary literature** |
| second opening (774.9)–(774.12) | **proved lemma** |
| terminal prime slice (774.14)–(774.15) | **proved lemma** |
| fixed-power nonterminal Type-II localization | **proved structural theorem** |
| coefficient independence of hard modulus for legal regroupings | **proved interface check** |
| generalized prime-atom lemma | **proved elementary lemma** |
| Bettin–Chandee literal attachment fails by power exponents | **proved comparison/no-go** |
| current complete-Kloosterman theorem closes terminal | **not found / no literal attachment** |
| any new deletion for `beta>4/7` | **NO** |
| exact `beta=4/7` | **OPEN here; delegated to endpoint-log audit** |
| whole prescribed J=7 survivor | **OPEN** |
| whole U1 | **OPEN** |
| Goldbach | **OPEN** |

## Goldbach

G774 narrows the analytic shape of the obstacle but does not prove any new beta interval beyond G721 and does not prove Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

No Lean/lake command was used. No push was performed. All G774 writes are under `outputs/G774/`.
