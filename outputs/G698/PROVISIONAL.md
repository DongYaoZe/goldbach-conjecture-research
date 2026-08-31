# G698 PROVISIONAL — strict-blind H4 N-to-R synchronization and enlarged Landau–Page window

Date: 2026-08-31
Durable child: `goldbach-g698-260831`

**STRICT-BLIND STATUS:** this provisional was derived and frozen before reading `outputs/G692`, Route346, Route352, or any derivative of those forbidden comparison sources.

## Blind verdict

**POSITIVE for the exceptional-conductor bookkeeping; NEGATIVE for a literal Guo-shift attachment. No whole-H4 closure. Goldbach remains OPEN.**

The previously free Guo super-parameter can be synchronized explicitly to the fixed adversarial Goldbach target without circularity. A convenient fully explicit choice is

\[
\boxed{x:=N,\qquad \eta_G:=\frac12,\qquad R:= (\log N)^{1/5}.}
\tag{P.1}
\]

Using Guo's own optimized parameter family,

\[
\beta=5,\quad \rho=\frac52,\quad \gamma=\frac{15}{4},\quad a=\frac1{2000},
\quad \kappa:=\gamma-200a=\frac{73}{20}.
\tag{P.2}
\]

Thus the inherited KMT/Guo bad-zero strip has width `O(R^{-kappa})` while Guo's original conductor ceiling is

\[
\mathcal Q_R=e^{R^{5/2}}R^2.
\tag{P.3}
\]

The physical H4 mask ancestry gives

\[
\log D_{\max}\ll_A(\log\log N)^4.
\tag{P.4}
\]

Since `log N=R^5`,

\[
\log D_{\max}\ll_A(\log R)^4=o(R^\varepsilon)
\quad\text{for every fixed }\varepsilon>0.
\tag{P.5}
\]

Hence the missing Route337 synchronization is now explicit:

\[
\boxed{R^{-\kappa}\log D_{\max}
\ll_A R^{-73/20}(\log R)^4\to0.}
\tag{P.6}
\]

More strongly, define one deterministic enlarged conductor ceiling

\[
\boxed{\mathcal Q_R^+:=\exp(R^{\rho+a})
=\exp(R^{5001/2000}).}
\tag{P.7}
\]

For every physical auxiliary real mask twist, Route317's exact conductor ledger gives

\[
\operatorname{cond}(\chi\psi_d)=q_0d,
\qquad d\mid D_+\le D_{\max},
\tag{P.8}
\]

and Guo gives `q0<=e^{R^rho}R^2`. Therefore, for sufficiently large `N`,

\[
\log(q_0d)
\le R^\rho+2\log R+O_A((\log R)^4)
<R^{\rho+a},
\tag{P.9}
\]

so

\[
\boxed{q_0d<\mathcal Q_R^+}
\tag{P.10}
\]

uniformly over every auxiliary real twist.

Finally,

\[
\boxed{
R^{-\kappa}\log\mathcal Q_R^+
=R^{\rho+a-\kappa}
=R^{-2299/2000}\to0.
}
\tag{P.11}
\]

Let `c_LP>0` denote the absolute Landau–Page constant in the standard uniqueness window invoked in KMT. If Guo's bad-zero strip is

\[
\theta>1-C R^{-\kappa},
\tag{P.12}
\]

then (P.11) implies, for sufficiently large `N`, the **exact window inclusion inequality**

\[
\boxed{
C R^{-\kappa}\log\mathcal Q_R^+<c_{LP},
\qquad\text{equivalently}\qquad
C R^{-\kappa}<\frac{c_{LP}}{\log\mathcal Q_R^+}.
}
\tag{P.13}
\]

Hence every real zero satisfying (P.12), for every primitive real character with conductor at most `Q_R^+`, lies in one Landau–Page uniqueness window. There is therefore at most one such primitive real exceptional direction globally. If the inherited Guo/KMT exceptional character exists, it occupies that unique direction; every genuinely distinct auxiliary quadratic mask twist is nonexceptional in this strip.

This repairs the exceptional-conductor *bookkeeping* gap without claiming cancellation of the coherent exceptional main.

However, the actual primitive H4 shift cannot be inserted into Guo's super-main theorem. On a maintained strict macroscopic H4 cell,

\[
Y=N^{\delta+o(1)},\qquad \delta>0,
\tag{P.14}
\]

and hostile-certified target-gcd descent permits restriction to

\[
de<Y^\zeta
\tag{P.15}
\]

for any fixed `0<zeta<1`. The descended positive equation is

\[
k_2E_1+a n_2=c_2,
\qquad n_2\asymp Y/(de),
\tag{P.16}
\]

so, because `a>=1`,

\[
 c_2\ge n_2\gg Y/(de)\gg Y^{1-\zeta}.
\tag{P.17}
\]

After the exact same-side gcd peeling, the primitive Liouville shift is

\[
h_{\rm H4}=|c_2s|,
\qquad s\ne0.
\tag{P.18}
\]

Therefore

\[
\boxed{h_{\rm H4}\gg N^{\delta(1-\zeta)+o(1)},}
\tag{P.19}
\]

a fixed-power quantity. By contrast Guo's permitted shift cap for (P.1) is

\[
H_R=e^{R^\rho}
=\exp((\log N)^{1/2})
=N^{o(1)}.
\tag{P.20}
\]

Thus, for all sufficiently large `N`,

\[
\boxed{h_{\rm H4}>H_R.}
\tag{P.21}
\]

The same conclusion holds for every fixed Guo `0<eta_G<1`, since `exp((log N)^{eta_G})=N^{o(1)}` and Guo explicitly excludes the endpoint `eta_G=1`.

So the correct logical separation is:

1. **YES:** choose `R=R(N)` explicitly and use it to place all original and auxiliary exceptional conductors in one enlarged Landau–Page window.
2. **NO:** do not call the macroscopic physical primitive H4 target `c_2s` a Guo shift; Guo's correlation theorem does not attach to that hard survivor.
3. **NO:** the conductor synchronization alone does not estimate the coherent exceptional main or the surviving two-Liouville correlation.

---

## 1. Why the N-to-R choice is non-circular

Guo's optimized construction first fixes `eta_G`, then the constants

\[
\beta=5,\quad \rho=5\eta_G,\quad
\gamma=\frac52(1+\eta_G),\quad
 a=\frac{1-\eta_G}{1000},
\tag{P.22}
\]

then chooses the auxiliary Pilatte parameter, and only afterwards lets `R` tend to infinity subject to

\[
\log x=R^\beta.
\tag{P.23}
\]

For the fixed adversarial Goldbach target `N`, set `x=N`. Equation (P.23) then defines

\[
R=(\log N)^{1/5}
\tag{P.24}
\]

*before* any possible exceptional character is selected. The conductor `q0` is subsequently the possible Landau–Page exceptional conductor in the corresponding N-dependent window. Thus `q0` is not used to define `R`; there is no circular dependence.

This use of `x=N` is only an ambient-scale synchronization for the zero-window ledger. It is **not** an assertion that the physical H4 shift lies in Guo's shift family. Section 4 below proves the opposite.

**Classification:** `proved parameter lemma + primary-source parameter import`.

---

## 2. Exact Guo/KMT window ledger

Guo Section 9 proves that its whole KMT outer family has one possible primitive real exceptional conductor with

\[
q_0\le \mathcal Q_R=e^{R^\rho}R^2,
\tag{P.25}
\]

and any KMT real character main that survives must have a real zero in a strip contained in

\[
\theta>1-C R^{-(\gamma-200a)}.
\tag{P.26}
\]

Put

\[
\kappa=\gamma-200a.
\tag{P.27}
\]

Guo's own proof uses

\[
R^{-\kappa}\log\mathcal Q_R\to0
\tag{P.28}
\]

to place all of its conductors in one Landau–Page uniqueness window.

For `eta_G=1/2`, exact arithmetic gives

\[
\rho=5/2,\qquad \gamma=15/4,\qquad a=1/2000,
\tag{P.29}
\]

\[
\kappa=15/4-1/10=73/20,
\tag{P.30}
\]

and

\[
\kappa-\rho=23/20>0.
\tag{P.31}
\]

KMT's primary source independently invokes the Landau–Page theorem in exactly the needed form: apart from at most one real simple zero attached to at most one primitive real nonprincipal character below a common conductor ceiling, the corresponding near-one zero region is zero-free. G698 uses only this uniqueness content.

**Classification:** `literature fact / primary-source audited`.

---

## 3. One enlarged conductor ceiling for every H4 real mask twist

Route317's exact mask expansion says the only new real exceptional directions arise from quadratic local mask choices and their primitive conductors are exactly

\[
q_0d,\qquad d\mid D_+.
\tag{P.32}
\]

The physical conductor audit gives

\[
D_+\le D_{\max},
\qquad
\log D_{\max}\ll_A(\log\log N)^4.
\tag{P.33}
\]

Under `log N=R^5`,

\[
\log\log N=5\log R+O(1),
\tag{P.34}
\]

hence

\[
\log D_{\max}=O_A((\log R)^4).
\tag{P.35}
\]

Now choose

\[
\mathcal Q_R^+=\exp(R^{\rho+a}).
\tag{P.36}
\]

Since `a>0`,

\[
R^\rho+2\log R+O_A((\log R)^4)<R^{\rho+a}
\tag{P.37}
\]

for sufficiently large `R`. Therefore every `q0d` belongs to the single deterministic conductor interval `[1,Q_R^+]`.

The enlarged cutoff still fits inside the same zero-window uniqueness regime because Guo's parameter identity gives

\[
\gamma-200a-\rho=\frac{23}{10}(1-\eta_G),
\tag{P.38}
\]

while we enlarged by only `a=(1-eta_G)/1000`. Thus generally

\[
\kappa-(\rho+a)
=\left(\frac{23}{10}-\frac1{1000}\right)(1-\eta_G)
=\frac{2299}{1000}(1-\eta_G)>0.
\tag{P.39}
\]

At `eta_G=1/2` this is `2299/2000` and gives (P.11).

This is stronger than merely proving `R^{-kappa}log Dmax->0`: it supplies an explicit common ceiling not involving the row-by-row value of `D_+`.

**Classification:** `proved lemma from certified physical conductor bound + Guo parameter range`.

---

## 4. Literal Guo-shift audit: FAIL

The hard H4 primitive determinant is not a Guo super-main shift.

From hostile-certified target-gcd descent,

\[
E=dE_1,\quad k=ek_2,\quad n=de\,n_2,\quad c=de\,c_2,
\tag{P.40}
\]

with

\[
k_2E_1+a n_2=c_2.
\tag{P.41}
\]

On the strict macroscopic H4 cell,

\[
Y=N^{\delta+o(1)},\quad \delta>0,
\tag{P.42}
\]

and the large-target-gcd sector may be deleted absolutely, leaving `de<Y^zeta` for any fixed `zeta>0`. Since `n_2` has scale `Y/(de)`, positivity gives

\[
c_2\ge a n_2\ge n_2\gg Y^{1-\zeta}.
\tag{P.43}
\]

Route345's primitive Liouville reduction then gives exact shift `c_2s` with `s` a nonzero integer on the off-diagonal. Hence

\[
|c_2s|\ge c_2\gg N^{\delta(1-\zeta)+o(1)}.
\tag{P.44}
\]

Guo's optimized theorem has, for every fixed `eta_G<1`,

\[
h\le \exp((\log x)^{\eta_G}).
\tag{P.45}
\]

At `x=N`, the right side is `N^{o(1)}`, strictly smaller than (P.44). The endpoint `eta_G=1` is explicitly unavailable in Guo because it destroys `rho<gamma<beta`.

Therefore the physical hard H4 target cannot literally be fed to Guo as its shift variable under the synchronized scale.

This negative result is important: the successful Landau–Page synchronization does **not** import Guo's Chowla cancellation into H4.

**Classification:** `proved theorem-interface no-go`.

---

## 5. Exact Landau–Page uniqueness implication

Let `c_LP>0` be the absolute constant in a standard Landau–Page theorem in the form used by KMT: among primitive real characters of conductor at most `Q`, at most one may possess a real zero in

\[
\beta>1-\frac{c_{LP}}{\log Q}.
\tag{P.46}
\]

For the H4 enlarged family choose `Q=Q_R^+`. A Guo/KMT surviving real main has zero

\[
\beta>1-C R^{-\kappa}.
\tag{P.47}
\]

The inclusion `(P.47) subset (P.46)` is equivalent to

\[
C R^{-\kappa}<c_{LP}/\log Q_R^+,
\tag{P.48}
\]

i.e.

\[
C R^{-\kappa}\log Q_R^+<c_{LP}.
\tag{P.49}
\]

But exactly

\[
C R^{-\kappa}\log Q_R^+
=C R^{-(\kappa-\rho-a)}
=C R^{-2299/2000}\to0
\tag{P.50}
\]

for the explicit choice `eta_G=1/2`. Therefore (P.49) holds for every sufficiently large fixed adversarial `N`.

This proves at most one real primitive exceptional direction across the original Guo/KMT family **and all Route317 auxiliary quadratic mask twists**.

It does not say that the exceptional direction is absent. If it exists, all coherent H4 exceptional-main signs/root-number factors must still be retained exactly.

**Classification:** `literature-dependent proved bookkeeping lemma`.

---

## 6. Sign and one-count audit

No cancellation claim in this provisional uses a positive norm.

- The bound on `D_max` is deterministic.
- The construction of `Q_R^+` is deterministic.
- Landau–Page is only a uniqueness statement; it does not spend any Möbius, kappa, or root-number sign.
- The inherited exceptional character, when it exists, is retained rather than centered away.
- Route303's bare third `1/L` direction and its nonzero local coefficient are not altered.
- Route332's finite short-v exceptional mains remain separate.
- No averaging over the fixed Goldbach target `N` is introduced.

Thus the synchronization repairs only a source/bookkeeping gate.

---

## 7. Claim table

| Claim | Blind G698 status |
|---|---|
| `R` can be chosen explicitly from fixed Goldbach `N` | **YES: `R=(log N)^(1/5)`** |
| choice is circular through `q0` | **NO** |
| Guo optimized parameters legal at `eta_G=1/2` | **YES / primary source** |
| `log Dmax << (log log N)^4` | **YES / certified H4 ancestry** |
| `R^-kappa log Dmax ->0` after synchronization | **YES / proved** |
| every auxiliary real twist conductor is `q0 d` | **YES / exact Route317 ledger** |
| one explicit enlarged ceiling exists | **YES: `Q_R^+=exp(R^(rho+a))`** |
| exact LP inclusion | **YES: `C R^-kappa log Q_R^+ = C R^-2299/2000 ->0`** |
| more than one exceptional primitive real direction in this family | **NO for sufficiently large N / Landau–Page** |
| physical primitive H4 shift `c2 s` is a legal Guo shift | **NO / fixed-power vs subpower no-go** |
| Guo correlation theorem now closes H4 | **NO** |
| coherent exceptional main is cancelled | **NO / remains open** |
| whole H4 | **OPEN** |
| Goldbach | **OPEN** |

---

## 8. Strict-blind source ledger

No forbidden comparison source was read before this provisional.

Safe project inputs:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G698.md` — `C6D3E77520AFA0E2B68166D06A209C720A68C73B5E2EE360ED41104DBA061D99`.
- Route303 — `10796C83044E52DFA91F70E966692242E80F1BD3A3306E3F4C3C44257BED0EC5`.
- Route317 — `402E7A1D85D78B09A54335A0984621649BF519318AC39885DE81608B7B419C81`.
- Route337 — `343EDDB2BB3AE17D45630DE703C380BB3EE6CBB9D1BDE48DECB6CD435D414881`.
- Route345 — `49C2F29C4A63A59A6E6C536C019226A400730E0078C98F7E3A7EAC686CDA04EF`.
- G619 RESULT — `3D4AC2FFF7A1A21E1FDBAC6501EE77A0703079526CA140E4E468207510D5AC67`.
- G668 RESULT — `B38C3D166C3A15A32529C789DDA56621F4BB6DBCD64EAD4BB66D91DB984E2318`.
- G676 RESULT — `98775C672BF80C04A8BDE8805C387C5357D3788CDE61B69DA88B71CC5B7FBB3B`.
- G685 RESULT — `B8E386CA3AD1C1644E97AA4CE9C7D4A1EF0B451792CBEE59B96F83B38B271963`.

Primary source inputs:

- Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, current v3 source, especially `09_exceptional_modulus.tex` SHA `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2` and `10_superpolylog_transfer.tex` SHA `F3D38A68CD7C558AF5A8A55F5EE4FDC615243643B3D0274C0B9C81D9D9EB0D0D`.
- Klurman–Mangerel–Teräväinen, *Multiplicative functions in short arithmetic progressions*, primary `multiplicative.tex` SHA `E40AABFFE29A72DE54EE4C898B803C13FD4CDE0F2BEE7CC973D0022FE3BD19F0`, plus the surrounding KMT source tree for parameter hypotheses.

Diagnostic only:

- `outputs/G698/checker.py` verifies the exact rational exponent identities, including `kappa=73/20` and `kappa-(rho+a)=2299/2000`. It is not proof of the asymptotic statements.

---

## Blind bottom line

The scale gap isolated by G676 is repairable without any new zero-free theorem:

\[
\boxed{
N\mapsto R=(\log N)^{1/5}
\quad\Longrightarrow\quad
R^{-\kappa}\log D_{\max}\to0,
}
\]

and even yields the explicit common conductor cutoff

\[
\boxed{\mathcal Q_R^+=\exp(R^{\rho+a})}
\]

with

\[
\boxed{C R^{-\kappa}\log\mathcal Q_R^+=C R^{-2299/2000}\to0.}
\]

Thus every auxiliary real mask twist lies in one Landau–Page uniqueness window. But the actual macroscopic H4 primitive shift is fixed-power size and lies outside every Guo subpower shift window. Exceptional-conductor bookkeeping is repaired; the H4 correlation problem is not.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
