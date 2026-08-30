# G506 TRACE

Date: 2026-08-31
Durable child: `goldbach-g506-260830`
Logical session: `s_00c3044f167143958f7e67d8`

## 0. Task and blindness fence

Task: blind end-to-end duplicate of Route216 full Vaughan-B U1 integration.

Required blind fence was honored. Before freezing `PROVISIONAL.md`, I did **not** read `outputs/G484/*` or any `PARENT_ROUTE_216*` synthesis. The independent derivation used only:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G506.md`, SHA-256 `ef015133c2bae90e873bf758314ae002d9fbb40f9b59509df70c54c2a5ef2eb5`;
- Route135, SHA-256 `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`;
- Route188, SHA-256 `157f905f53a53803d0195ffed85261364d9da81e6f5afa31b90c41d128bfa600`;
- Route200, SHA-256 `1fbd0769ca06719c90bb2ece11df13bf22e79a8cfcd215d562afc766c4ee929c`;
- Route205, SHA-256 `3178364aef9fd62da2f2e5dba5c7b01dcb081b6bba441c4d52023b21c389a5d6`;
- Irving primary source, copied under G506 with PDF SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810` and TeX SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

`PROVISIONAL.md` was frozen read-only before unblinding, SHA-256:
`89e56528523bdec89c738e5b2fce033ebeb7299abff8d25768742d5d48597aa1`.

## 1. Durable-session setup

A fresh Goal-mode logical session was started and bound to `goldbach-g506-260830`. The task file was generated on 2026-08-30 23:53 local time; the `260830` durable id was then accepted by `child-bind-session`.

## 2. Independent algebraic reconstruction

Route200 supplies the asymmetric cutoffs
\[
U=P^{2/5},\qquad V=P^{5/8},
\qquad Q=N^{1/2},\qquad P=N^\beta,
\qquad 9/16<\beta<7/12.
\]

I independently derived the arbitrary-cutoff Vaughan identity from convolution algebra. In final Route216 notation it is
\[
\boxed{
\Lambda=A-B+C+D
}
\]
with
\[
A=\mu_{\le U}*\log,
\quad
B=\Lambda_{\le V}*\mu_{\le U}*1,
\quad
C=1*\mu_{>U}*\Lambda_{>V},
\quad
D=\Lambda_{\le V}.
\]
The proof uses only `log=Lambda*1` and `mu*1=epsilon`:
\[
A-B+C
=\mu_{\le U}*\Lambda_{>V}*1+\mu_{>U}*\Lambda_{>V}*1
=\Lambda_{>V},
\]
then add `D=Lambda_{<=V}`.

A local finite checker verified the identity for several unrelated integer `(U,V)` choices and all `2<=n<300` to floating-log precision `<4e-15`. This was only a sanity check; the convolution argument is the proof.

### Provisional notation difference

The blind provisional wrote the mathematically identical form `Lambda=A+B+C+D` by absorbing the minus sign into `B`, and it called the short-prime term `C` and the high-high term `D`. After unblinding, Route216/G484 use `A-B+C+D`, with high-high=`C` and short-prime=`D`. This is a notation repair only, not a mathematical discrepancy.

## 3. Independent packet analysis before unblinding

### 3.1 A is safe

Dyadically expand
\[
A(n)=\sum_{dk=n\atop d\le U}\mu(d)\log k.
\]
Irving Type I, after partial summation for the logarithm/smooth cutoff, gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|A_q(a)|
\ll N^{o(1)}(P+Q^{3/2}U).
\]
Thus
\[
A\ll N^{\beta+o(1)}+N^{3/4+2\beta/5+o(1)}.
\]
The binding margin is
\[
\delta_A=\frac{5-8\beta}{20}>0,
\]
and at `beta->7/12` the exponent is `59/60`.

This bound is uniform in the material numerator on the primitive layer, and the full material-frequency count cancels the inherited Route125 `H^{-1}` factor exactly as in Route188. Nonprimitive/gcd variants are handled by the already-certified numerator ledger.

### 3.2 C and D are empty

In Route216 notation:

- `C=1*mu_{>U}*Lambda_{>V}`: any term has `n=dmk` with `d>U`, `m>V`, hence `n>UV=P^{41/40}`, impossible on a fixed compact `n~P` box for sufficiently large P;
- `D=Lambda_{<=V}`: zero on `n~P` because `V=P^{5/8}=o(P)`.

These are exact support vanishings, not estimates.

### 3.3 Whole B can be grouped at fixed n

The naked arithmetic coefficient is
\[
B(n)=\sum_{dmk=n\atop d\le U,\,m\le V}\mu(d)\Lambda(m).
\]
Before any inherited smooth/gcd weights,
\[
|B(n)|
\le\sum_{m|n}\Lambda(m)\tau(n/m)
\le\tau(n)\log n=N^{o(1)}.
\]
After restoring the bounded smooth/divisor factors in one fixed Route125 cell, the robust version is
\[
\boxed{|\eta_n|\ll\tau_3(n)(\log N)^{O(1)}=N^{o(1)}.}
\]
This is the only integration repair needed relative to the cleaner naked-coefficient provisional bound.

Crucially the reciprocal phase is `e_q(K \bar n)` and sees only the product `n=dmk`. Therefore the complete B packet can be regrouped **before** any internal Type-II/III dyadic splitting. No polynomial representation-family count is restored after Route205.

### 3.4 Route205 applies to whole B

For a deterministic one-count physical factorization
\[
q=ab,
\qquad a\asymp N^\theta,
\qquad b\asymp N^{1/2-\theta},
\]
Route205's already-restored exponents are
\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4.
\]
Hence
\[
E_1,E_2<1
\iff
\boxed{2\beta-1<\theta<\frac32-2\beta}.
\]
The grouped coefficient `eta_n=N^{o(1)}` is absorbed in every fixed-margin saving.

Thus Route205 upgrades from a balanced-Type-III component theorem to a **whole off-zero residual-free U1 theorem on each fixed-margin factorable modulus family** once the complete Vaughan identity is integrated.

## 4. Independent structural complement proof

Set
\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\]
In the strict target strip
\[
2\lambda<\nu,
\qquad
2\nu>1/2.
\]

For squarefree `q~N^{1/2}` with no divisor exponent in `(lambda,nu)`:

1. If every prime factor were `<=N^lambda`, multiply prime factors until a prefix first exceeds `N^lambda`; the first crossing is `<=N^{2lambda}<N^nu`, a forbidden divisor.
2. Hence there is a prime `pi>N^lambda`; absence of middle divisors forces `pi>=N^{nu-o(1)}`.
3. It is unique since two such primes have product exponent `>1/2`.
4. Writing `q=pi s`, if `s>N^lambda`, then absence of a middle divisor forces `s>=N^nu`, again contradicting the total exponent.

Therefore
\[
\boxed{q=\pi s,\qquad \pi\ge N^{\nu-o(1)}\text{ unique prime},\qquad s\le N^{\lambda+o(1)}.}
\]
The converse is immediate up to the usual dyadic endpoint `o(1)` widths.

For a fixed theorem margin `eta`, however, Route205 deletes only divisors with exponents in `[lambda+eta,nu-eta]`. Therefore the actual undeleted family is the structural giant-prime/tiny-core family **plus transition/equality collars** in which all middle divisors lie within `eta` of an endpoint. No `eta(N)->0` passage is certified.

## 5. Restoration audit before unblinding

### Zero mode

Route135 removes the complete Route125 zero mode globally:
\[
Z^{(0)}\ll_J N(\log N)^{-J}.
\]
The physical-q factorization is introduced only on `h!=0`; no sectorwise zero-mode claim is needed.

### Nonprimitive numerator/gcd layers

The Vaughan identity is applied at coefficient level in the original n-variable. Grouping B at fixed n commutes with all numerator/gcd bookkeeping because the reciprocal phase and coprimality condition see only n and q, not an internal representation `dmk=n`. Route205/Irving also allows arbitrary fixed numerator after its own gcd decomposition. Thus no polynomial gcd family is introduced.

### Material frequencies

A is uniform via Type-I max; B uses Route205's already-restored physical-frequency exponents. The number `H~QP/N` of material frequencies cancels `H^{-1}`. The reciprocity conductor factor stays O(1) because `|K|<=QP=abP`.

### Prime powers

The prime-indicator-to-Lambda replacement creates only proper prime powers in the original n-variable. Crude physical scale:
\[
Q P^{1/2}=N^{1/2+\beta/2}<N^{19/24+o(1)}.
\]
Internal `Lambda(m)` prime powers in B are not errors; they are part of the exact identity and are included in the grouped coefficient bound.

### Signs / one-count / family restoration

The outer `mu(q)` is retained in Route205's deterministic bounded pair mask; no favorable cancellation is assumed. The inherited U1 signed/kappa multiplier is preserved as part of the bounded coefficient. A has logarithmically many d-dyads; B is grouped before internal d/m/k dyadic decomposition; selected divisor scales and smooth/tensor pieces cost only `N^{o(1)}`. Every selected physical q occurs exactly once.

## 6. Blind provisional freeze

`outputs/G506/PROVISIONAL.md` was set read-only before unblinding.

SHA-256:
`89e56528523bdec89c738e5b2fce033ebeb7299abff8d25768742d5d48597aa1`.

Its provisional verdict was PASS: A safe, C/D empty, whole B groupable, structural giant-prime/tiny-core plus factorization collars survivor.

## 7. Post-unblind comparison

Only after the freeze, I read:

- Route216, SHA-256 `d1c1d41cd3aa5a4b2acc9bc5d600fa11893e6708425b0b6819dd6032409fdff9`;
- G484 RESULT, SHA-256 `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`.

### Agreement

The independent G506 derivation matches both on all substantive claims:

- exact asymmetric cutoffs `U=P^{2/5}`, `V=P^{5/8}`;
- A Type-I bound and hostile-top `59/60`;
- both non-B pieces empty by support;
- whole B grouped at fixed product n with pointwise `N^{o(1)}` coefficient;
- Route205 exponents and exact divisor window `(lambda,nu)`;
- global zero-mode order of operations;
- full h/gcd/prime-power/smooth/family restoration;
- exact structural giant-prime × tiny-cofactor complement;
- actual fixed-margin survivor enlarged by factorization transition/equality collars;
- adjacency, not endpoint gluing, with Route188 at `beta=9/16`;
- no Goldbach closure.

### Repairs to the blind provisional

1. **Notation only:** final parent convention is `Lambda=A-B+C+D`; high-high is C and short-prime is D. The provisional absorbed the B sign and swapped C/D labels.
2. **Full-cell coefficient wording:** the naked B coefficient satisfies the sharper `tau(n) log n` bound derived independently, but after inherited cell weights the safe reusable statement is `eta_n<<tau_3(n)(log N)^{O(1)}`.
3. **Nonprimitive wording:** Route216/G484 notes that additive reciprocity itself does not require `(K,q)=1`, and Irving Lemma 3.2 directly handles arbitrary numerator via gcd decomposition. This is cleaner than phrasing every layer as a primitive-descent variant.

None changes the theorem region or survivor anatomy.

## 8. Final G506 classification

**PASS WITH NOTATION/RESTORATION REPAIR ONLY.**

G506 supplies the requested independent end-to-end duplicate of Route216. Given that Route205 is already hostile-certified, this discharges Route216's stated `END-TO-END DUPLICATE PENDING` integration gate at the mathematical level.

The resulting theorem remains scoped to the residual-free primitive-squarefree U1 root:

- `11/20<beta<9/16`: Route188 deletes the whole residual-free U1 atom;
- `9/16<beta<7/12`: every fixed-margin factorable physical-q family is deleted after complete Vaughan integration;
- giant-prime × tiny-cofactor structural core, factorization transition/equality collars, and beta endpoint packets remain live.

Goldbach remains open.

No Lean/lake command was run. No push was performed. All G506-created files are under `outputs/G506/`.

## 9. Durable completion receipt

Frozen `RESULT.md` SHA-256:
`c9aea4ef7f07d3e8c07307de78c21a8e83e3fe1454b932cfdd0061e05e8b7da8`.

LWS `child-complete goldbach-g506-260830` returned:
- `durable_task_status`: `completed`
- `completion_ref`: `sha256:c9aea4ef7f07d3e8c07307de78c21a8e83e3fe1454b932cfdd0061e05e8b7da8`
- generation `0`
- protocol revision `1`
- legacy state `COMPLETED`.

The blind `PROVISIONAL.md` remains read-only at SHA-256
`89e56528523bdec89c738e5b2fce033ebeb7299abff8d25768742d5d48597aa1`.

No Lean/lake command was run. No push was performed.
