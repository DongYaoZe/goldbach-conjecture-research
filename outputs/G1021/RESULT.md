# G1021 RESULT — strict-blind independent third-Buchstab duplicate

Date: 2026-09-02  
Target: one fixed adversarial sufficiently large even integer `N`; no target averaging.  
Binary Goldbach status: **OPEN**.

## Verdict

\[
\boxed{\textbf{PASS — independent third-Buchstab certification of }a=1.75105467531.}
\]

G1021 was a strict-blind duplicate of the Wave37 third-Buchstab candidate. Before freezing a provisional result it did **not** read G962, Route427, Route433, G958/G960 derivatives outside the explicit whitelist, or use broad repository content search. The provisional file was frozen read-only with SHA-256

`d022880b5228bf28aad831178cbba2724205e51e94b79f34a382a8c91c4e55b2`.

Only after that freeze were G962/Route427/Route433 opened for comparison. The comparison agreed on the load-bearing mechanism. The final G1021 certificate uses an independently located rational box and is not copied from the G962 box.

For

\[
a_0=\frac{175105467531}{10^{11}}=1.75105467531,
\]

G1021 proves, from frozen project inputs plus the stated primary-source literature, that the repaired bad-semiprime coefficient is strictly below the published `1.9728` Chen-type lower coefficient. Consequently the fixed-target bridge inherited from frozen G960 yields the internal project theorem

\[
\boxed{
N=P+rq,\qquad r=1\text{ or prime},\qquad r\le q^{0.75105467531}
}
\]

for every sufficiently large fixed even `N`.

This is Proposition `(1+1.75105467531)` in the project notation. It is a literature-dependent restricted-Goldbach side theorem and is **far weaker than binary Goldbach**.

---

## 1. Evidence boundary

Task packet: `tasks/G1021.md`, SHA-256

`8e0e7e23baa27a725a47e457f26a223f32c7b2c6086e4134052aa676477ba27d`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Load-bearing frozen project inputs:

- G851 fixed-target Bado/Lichtman transfer, RESULT SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G856 repaired Route417 / one-Buchstab coefficient architecture, RESULT SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G894 strict compact-support endpoint repair, RESULT SHA-256 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G895 fixed-target count bridge/normalization, RESULT SHA-256 `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515`;
- G896 independent Route417 interval-Taylor certificate, RESULT SHA-256 `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`;
- G960 source-shrunk two-Buchstab theorem and fixed-`N` endgame, RESULT SHA-256 `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

Post-provisional comparison only, non-load-bearing for independence:

- G962 RESULT SHA-256 `ae20e32b02fedc32a3cc5b70d3d82da39a2daf6e44208eb6feb9f69d46d45413`;
- Route427 candidate note SHA-256 `859e9ba08a56a2cc1fcbeac5a43247b2c9e278fdf725c2fafc88a2664a7e1e82`;
- Route433 Wave37 frontier SHA-256 `1cafbec8ebfed389930d784aa7e5a3082505848018ebfb24d2eb980bb8b0d910`.

No Lean/lake command was run. No push was performed.

---

## 2. Primary-source interfaces

### Lichtman

Primary archive: `literature/lichtman_2309.08522_source.tar`.

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

For Goldbach residue exponent `alpha=1` and spectral exponent `7/32`, the anatomy function used here is

\[
\vartheta(t)=\min\left\{
\frac{1+t}{2},\frac{32-34t}{39},\frac{57}{64}-\frac32t
\right\}.
\tag{2.1}
\]

The load-bearing three-largest-prime proposition gives, for ordered `t1>=t2>=t3` with `t1<=mu`, where

\[
\mu=\frac{25}{128},
\]

a maximum over the ordinary subset terms, two `w` terms, and the two gated nonconsecutive-pair terms. G1021 uses the case-(iii) term

\[
\psi\bigl(\vartheta(t_2+t_3),\,2t_1+t_2+t_3\bigr).
\tag{2.2}
\]

The source also states that Iwaniec's modified upper/lower linear-sieve weights inherit the required factorization properties.

Literal source epsilon losses are paid exactly as in frozen G960:

\[
\varepsilon=10^{-10},\qquad
\vartheta_*(t)=\vartheta(t)-20\varepsilon.
\tag{2.3}
\]

A current-status check on 2026-09-02 found the arXiv record live with no surfaced withdrawal/correction affecting this interface.

### Maynard

James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, Memoirs AMS 306 (2025), no. 1543. Preserved primary text:

`outputs/G38/maynard_2006.07088.txt`, SHA-256

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

The preserved proof supplies the well-factorable / two-large-variable architecture used by the frozen transfer. The current AMS record remains live.

### Linear sieve

Kaisa Matomaki and Sebastian Zuniga-Alterman, *Weighted sieves with switching*, Math. Proc. Cambridge Philos. Soc. 179 (2025), 351–372. Preserved text:

`outputs/G900/sources/matomaki_zuniga_2405.19063.txt`, SHA-256

`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

For `2<=u<=4`, after normalizing by `2e^gamma`,

\[
h(u)=\frac{f(u)}{2e^\gamma}=\frac{\log(u-1)}u.
\tag{2.4}
\]

On `[2,4]`,

\[
h'(u)=\frac{1+1/(u-1)-\log(u-1)}{u^2}>0,
\tag{2.5}
\]

because the numerator is decreasing for `1<=u-1<=3` and is still positive at `3` (`log 3<4/3`). Thus `h` is strictly increasing on the full interval needed below.

The Cambridge publication record remains live as of the final check.

### Runbo Li lower theorem

The fixed-target lower comparison is the published theorem

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}
\tag{2.6}
\]

for sufficiently large even `N`, from Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), nos. 1–2, 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`. The current bibliographic record and author PDF both display the `1.9728` theorem.

---

## 3. Exact physical sign chronology

Let the first, second, and third exposed physical primes be

\[
\ell\asymp x^s,\qquad p\asymp x^v,\qquad q\asymp x^w,
\qquad \ell>p>q.
\]

The nested Buchstab chronology in the bad-semiprime upper bound is

\[
\boxed{-S_{\ell}+S_{\ell p}-S_{\ell p q}.}
\tag{3.1}
\]

Equivalently, opening the positive second layer at a frozen lower cutoff `z<p`,

\[
S_{\ell p}(p)=S_{\ell p}(z)-\sum_{z\le q<p}S_{\ell p q}(q).
\tag{3.2}
\]

For an upper bound on the positive left side, the first term is upper-sieved and every positive third-prime term is **lower-sieved before being subtracted**. Hence increasing the legal lower-sieve level on a favorable third-prime cell strictly decreases the final bad upper coefficient.

The old two-prime level is first shown to cover the complete physical `q` family; only then is a favorable subbox upgraded. This prevents sign cheating or replacing an incomplete identity by a favorable subset.

No Mobius/Heath-Brown/root-number/discrepancy sign is reused after positivity. The gain below comes only from the still-live physical Buchstab sign in (3.2).

---

## 4. Independent rational third-only box

G1021's final box is

\[
\boxed{
\mathcal B_{1021}=\left\{(s,v,w):
\frac{557}{5000}\le s\le\frac{14}{125},
\quad
\frac{547}{5000}\le v\le\frac{11}{100},
\quad
\frac{169}{2000}\le w\le\frac{17}{200}
\right\}.}
\tag{4.1}
\]

Numerically,

\[
0.1114\le s\le0.1120,\quad
0.1094\le v\le0.1100,\quad
0.0845\le w\le0.0850.
\]

Exact ordering is strict. Also

\[
v+w<\frac{25}{128}<s+v.
\tag{4.2}
\]

Therefore `vartheta(v+w)` is on the increasing first branch, while `vartheta(s+v)` has already passed the balance point.

The direct two-exposed level already improves the one-exposed level throughout this box:

\[
\boxed{
\vartheta(s+v)-\vartheta(s)\ge\frac{13}{8000}>0.}
\tag{4.3}
\]

This matters: G1021 does not mislabel an unharvested second-prime improvement as a third-prime improvement.

---

## 5. Complete source-formula winner

On `B_1021`, every load-bearing source term stays on a fixed affine branch: `theta(s),theta(v),theta(v+w)` use the first branch; `theta(s+v),theta(s+w),theta(s+v+w)` use the third branch; and both `w`-terms use their second affine entry with their `psi` gates active. Hence every pairwise difference with the proposed winner is affine on the whole rectangular box, so its minimum occurs at a corner. G1021 therefore evaluates all eight terms in Lichtman's complete top-three formula at all eight rational corners as an exact whole-box certificate, not as numerical sampling. The strict winner everywhere is

\[
\boxed{
\psi\bigl(\vartheta(v+w),2s+v+w\bigr)=\vartheta(v+w),
}
\tag{5.1}
\]

which is precisely the primary-source case (iii), corresponding to placing the two smaller exposed primes into the distinguished block

\[
Q_2=pq.
\]

The minimum gap to every competing source term is

\[
\boxed{\frac7{40000}=1.75\times10^{-4}>0.}
\tag{5.2}
\]

After the literal shrink (2.3), the case-(iii) gate still has the large exact margin

\[
\boxed{
\vartheta_*(v+w)-(2s+v+w)
\ge\frac{89249999}{500000000}
=0.178499998.
}
\tag{5.3}
\]

The genuinely third-prime source-level increment is

\[
\boxed{
\vartheta_*(v+w)-\vartheta_*(s+v)
\ge\frac{1501}{40000}=0.037525.
}
\tag{5.4}
\]

The equal `20 epsilon` shrink cancels in this difference.

---

## 6. Complete old-level coverage before upgrading the box

For fixed `(s,v)`, use the old source-shrunk level

\[
\Theta_2^*=\vartheta(s+v)-20\varepsilon.
\]

Put `ell*p` into `Q2` and the third prime `q` into `Q1` or `Q3`. It is enough to check the worst physical possibility `w<v`. G1021 obtains

\[
\boxed{
\Theta_2^*-(s+3v)
\ge\frac{57812499}{500000000}
=0.115624998>0.
}
\tag{6.1}
\]

Thus the old second-layer upper coefficient is reconstructed from the **complete** third-prime identity before (5.4) is inserted on `B_1021`.

---

## 7. Moving-cutoff freezing and one-count

The running second and third Buchstab cutoffs are frozen on short multiplicative packets, with the packet error retained in the unfavorable direction.

The elementary `+1` counting terms have exponents bounded by

\[
s+2v\le\frac{83}{250}=0.332<1,
\tag{7.1}
\]

and

\[
s+v+2w\le\frac{49}{125}=0.392<1.
\tag{7.2}
\]

Therefore for packet width `eta_B=(log x)^(-B)`, choosing `B` after the desired final logarithmic saving makes both freezing errors arbitrary-log small; the `+1` pieces are power-saving.

After the third freeze, every residual sieve prime is `<q<p<ell`. Hence in every physical source modulus

\[
\ell p q d,\qquad P^+(d)<q<p<\ell,
\]

the three largest prime factors uniquely recover `(ell,p,q)`. Thus

\[
(\ell,p,q,d)\mapsto \ell p qd
\]

is injective. There is no hidden factor `2`, `3`, or `3!`.

---

## 8. Third-layer lower-sieve coefficient

Define

\[
u_0=\frac{\vartheta_*(s+v)-s-v-w}{w},
\qquad
u_1=\frac{\vartheta_*(v+w)-s-v-w}{w}.
\tag{8.1}
\]

The exact corner certificate gives

\[
\frac{125312499}{42500000}
\le u_0\le
\frac{127062499}{42250000},
\tag{8.2}
\]

and

\[
\frac{145249999}{42500000}
\le u_1\le
\frac{145824999}{42250000}.
\tag{8.3}
\]

Hence

\[
2<u_0<u_1<4
\]

uniformly, so the explicit formula (2.4) and monotonicity (2.5) are valid throughout.

The first-prime outer weight, after paying the same source shrink, is

\[
W_\varepsilon(s)
=
\log\frac{1+s-40\varepsilon}{1-s+40\varepsilon}.
\tag{8.4}
\]

Using monotonicity to take a uniform lower envelope, the independent third-only correction satisfies

\[
\begin{aligned}
E_{3,1021}\ge 4\,&W_\varepsilon(s_0)
\left[h(u_{1,\min})-h(u_{0,\max})\right]\\
&\times\log\frac{s_1}{s_0}
\log\frac{v_1}{v_0}
\left(\frac1{w_0}-\frac1{w_1}\right).
\end{aligned}
\tag{8.5}
\]

`CHECKER.py` evaluates only the elementary logarithms with outward interval arithmetic. It certifies

\[
\boxed{
E_{3,1021}\in
[4.8679545528070409670,\,4.8679545528070409671]\times10^{-8}.
}
\tag{8.6}
\]

This is a genuinely third-exposed-prime saving: (4.3) confirms the second-prime improvement is already positive, while (8.6) only credits the further move from `vartheta_*(s+v)` to `vartheta_*(v+w)`.

---

## 9. Disjointness from the frozen G960 two-prime core

Frozen G960 retains the safe two-prime core satisfying

\[
v\le\frac{25}{128}-s.
\]

Our box starts strictly above this wall. The exact separation is

\[
\boxed{
v_0+s_0-\frac{25}{128}
=\frac{2039}{80000}=0.0254875>0.}
\tag{9.1}
\]

Therefore the frozen G960 saving and the new G1021 saving are physically disjoint and may be added without double counting.

---

## 10. Target-point interval certificate

At

\[
a_0=1.75105467531,
\]

frozen G896 independently certifies the old Route417 excess over `1.9728` as

\[
K_{417}(a_0)-1.9728\in
[1.0278273637715239508,\,1.0278273637742961985]\times10^{-5}.
\tag{10.1}
\]

Frozen G960's source-shrunk two-prime core gives

\[
E_{2,960}\in
[1.0247342540627665349,\,1.0247486709284282316]\times10^{-5}.
\tag{10.2}
\]

Adding the physically disjoint third-only saving (8.6), the checker obtains

\[
\boxed{
E_{2,960}+E_{3,1021}-(K_{417}(a_0)-1.9728)
\in
[1.7748448412773774,\,1.7892617097113218]\times10^{-8}>0.
}
\tag{10.3}
\]

Thus the repaired bad coefficient is strictly below `1.9728` at the requested point.

The compact-support checks remain strict at `a_0`; in particular the checker certifies positive room for `1/a<29/50`, for the full G960 core, and for the full G1021 box.

Because the margin in (10.3) is a fixed positive constant independent of `N`, all already-certified discrepancy, packet-freezing, deweighting, and terminal cleanup errors are eventually smaller for sufficiently large fixed `N`.

---

## 11. Fixed-target consequence

Frozen G960 already closes the fixed-`N` interfaces: source epsilon reserves, moving-cutoff packetization, prime-power deweighting, exceptional/terminal cleanup, singular-series normalization, ordered one-count, and comparison with the `1.9728` lower theorem.

G1021 changes only the bad-semiprime upper coefficient by subtracting the additional disjoint, sign-safe, source-legal quantity (8.6). Therefore (10.3) transfers through the same fixed-target bridge.

For every sufficiently large fixed even `N`, there exist primes `P,q` and `r` equal to `1` or a prime such that

\[
\boxed{
N=P+rq,
\qquad r\le q^{0.75105467531}.}
\tag{11.1}
\]

This independently confirms the Wave37 Route427 candidate point and supplies the strict-blind duplicate requested before promotion.

It does **not** prove binary Goldbach.

---

## 12. Failed broader-box diagnostic and repair

An initially proposed broader independent box used `w0=0.0844`. A complete eight-term source-formula checker rejected it: at the corner `(s,v,w)=(0.1114,0.1094,0.0844)`, the competing gated `theta(s+w)` term exceeds case (iii) by `2.5e-5`.

This is why merely checking that case (iii) is legal is insufficient; it must also be the actual source envelope used for the claimed level.

G1021 repaired the issue by shrinking only the lower third-prime edge to

\[
w_0=0.0845.
\]

On the repaired box, case (iii) wins everywhere with the exact gap (5.2), and the remaining saving still exceeds the target deficit with room (10.3).

This failed diagnostic is retained as part of the adversarial audit trail.

---

## 13. Reproducibility

Files under `outputs/G1021`:

- `PROVISIONAL.md` — strict-blind pre-comparison freeze;
- `CHECKER.py` — exact rational source/sign/support checks plus outward interval certificate;
- `CHECKER.txt` — recorded successful checker output;
- `TRACE.md` — chronological audit trail;
- `RESULT.md` — this self-contained final;
- `RESULT.sha256` — final frozen RESULT hash sidecar.

The checker ends with

```text
G1021_TARGET_1.75105467531=PASS
G1021_DIAGNOSTICS_PASSED
```

---

## 14. Claim-status ledger

| Claim | Status |
|---|---|
| strict-blind fence through provisional freeze | **audited exact chronology** |
| physical `-,+,-` Buchstab chronology | **proved lemma** |
| old two-prime level covers complete third-prime family | **proved lemma** |
| complete Lichtman eight-term winner is case (iii) on `B_1021` | **finite_verified exact rational corners + branch monotonicity** |
| literal source shrink remains legal | **proved from frozen G960 source repair + exact margins** |
| moving-cutoff errors are arbitrary-log small | **proved lemma** |
| exact one-count `ell>p>q>P+(d)` | **proved exact** |
| G960 and G1021 physical gain regions disjoint | **proved exact** |
| `E3_1021 > 4.86795e-8` | **finite_verified outward interval certificate** |
| target combined margin `>1.77484e-8` | **finite_verified outward interval certificate** |
| Proposition `(1+1.75105467531)` | **literature-dependent internal project theorem; independent duplicate PASS** |
| global optimized two-/three-Buchstab frontier | **OPEN** |
| binary Goldbach | **OPEN** |

## Parent-facing conclusion

The requested strict-blind duplicate succeeds. Independently of G962 before provisional freeze, G1021 found a source-legal third-exposed-prime action. After the full source formula rejected one overly broad edge, the repaired rational box has case (iii) as the strict winner, keeps the physical `-,+,-` chronology and exact one-count, and yields a third-only outward-certified saving

\[
E_{3,1021}>4.86795455\times10^{-8}.
\]

Together with the frozen disjoint G960 two-prime core, the target point has fixed positive coefficient room

\[
>1.77484484\times10^{-8}.
\]

Therefore G1021 independently certifies

\[
\boxed{a=1.75105467531}
\]

at the same literature-dependent internal-theorem level as the repaired fixed-target chain. Route427's duplicate gate is satisfied by this child. Global optimization and binary Goldbach remain open.
