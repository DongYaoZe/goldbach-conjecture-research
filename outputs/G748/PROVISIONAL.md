# G748 PROVISIONAL — strict-blind duplicate of the I30 normalization closure

Date: 2026-09-01
Durable logical session: `s_40b434d296b1ccda9a59f13a`

**STRICT-BLIND FREEZE:** this document was written before reading `outputs/G743` or Route377.

## Independent verdict

\[
\boxed{\textbf{The exact coherent paired spectral interface has raw energy }P^{6+o(1)}.}
\]

There is **no intrinsic additional fixed power** from the repaired character packets, generalized cusp labels, cusp widths, `sqrt(w_chi)` Kuznetsov normalization, Fourier dilations, or the common DFI residue **provided all of them are kept coherently and the shared physical base variables are not enlarged into independent positive families**.

The apparent possible `P^{7+o(1)}` envelope in the frozen G717 warning is real only for a different object: a positive majorant obtained by Cauchy-separating `(chi,u)` on the two sides before exploiting the common base `k`, the common DFI residue `r`, and the physical `d mod q` Parseval density. That majorant is not the exact repaired spectral image of the physical I30 energy.

This normalization closure does **not** prove the missing covariance saving from `P^6` to `P^(11/2-2delta)`. It only identifies the correct raw coordinate of the exact repaired pair packet. I30 remains OPEN. Goldbach remains OPEN.

---

## 1. Frozen inputs used before this freeze

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G748.md`;
- repaired `synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md`;
- frozen G717 normalization warning/result;
- frozen Route305/G649 physical I30 energy ledger;
- frozen Route319/G665 common-`q,r,d,k` moving-spectrum interface;
- frozen G684 source repair;
- Drappeau primary TeX `outputs/G56/drappeau_src/divtm-siegel.tex` directly.

Forbidden strict-blind sources `outputs/G743` and Route377 were not opened before this freeze.

Primary Drappeau source facts checked directly:

1. for a singular cusp `a=u/w` of `Gamma_0(q)`, the displayed scaling matrix uses `sqrt([q,w^2])`, and singularity is equivalent to the multiplier conductor dividing `q/(w,q/w)`;
2. the general-cusp Kuznetsov geometric side is literally
   \[
   \sum_c \frac{S_{ab}(m,n;c)}{c}\,\phi(4\pi\sqrt{mn}/c),
   \]
   while the holomorphic, Maaß and Eisenstein sides carry `sqrt(mn) rho_a(m) rho_b(n)`;
3. Proposition `prop:grand-crible` bounds each regular spectral piece by
   \[
   \big(T^2+q_0^{1/2}\mu(a)N^{1+\varepsilon}\big)\|a_N\|_2^2,
   \qquad
   \mu(a)=\frac{(w,q/w)}q.
   \]

No theorem beyond these directly checked source facts is used positively in the normalization closure below.

---

## 2. Physical object and what “raw energy” means

The hostile-certified physical correlation is

\[
\mathcal C_{d,k}
=
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\]

with energy

\[
\mathcal E_{\rm phys}=\sum_{d,k}|\mathcal C_{d,k}|^2.
\]

The inherited coefficient-blind physical scale is

\[
\boxed{\mathcal E_{\rm phys}\ll P^{6+o(1)}},
\]

the sufficient target is

\[
\boxed{P^{11/2-2\delta+o(1)}},
\]

and the same-`b` diagonal is `P^(5+o(1))`. Thus the still-missing analytic gain is `P^(1/2+2delta)`.

After coefficient-preserving DFI separation, both balanced Kloosterman blocks retain the same

\[
\boxed{q,r,d,k},\qquad q\ll P^{1/2+o(1)},\quad (r,q)=1.
\]

The present task is not to re-prove an analytic large sieve. It is to decide whether the **exact source-repaired spectral reparametrization itself** changes the raw scale before any new positive majorization is introduced.

---

## 3. Exact repaired one-side cell

On one side, freeze a p-adic valuation cell and write, as in the repaired Route344/G684 interface,

\[
v=\frac q{(q,sc)},\qquad c=h c_0,\qquad S=sh,\qquad (c_0,v)=1.
\]

Because `(r,q)=1`, the residual DFI phase is

\[
e_v(\alpha_r c_0),\qquad \alpha_r=\varepsilon r\alpha_0\pmod v,
\]

where `epsilon=+1` or `-1` is the DFI side sign and `alpha_0` is fixed and invertible on the cell.

Multiplicative Fourier inversion on the unit group gives

\[
e_v(\alpha_r c_0)
=
\sum_{\chi\bmod v}A_v(\chi;\alpha_r)\overline\chi(c_0),
\]

\[
A_v(\chi;\alpha_r)
=
\frac{\overline\chi(\alpha_r)\tau_v(\chi)}{\varphi(v)},
\qquad
\sum_\chi |A_v(\chi;\alpha_r)|^2=1.
\]

For the primitive parent conductor `d_chi`, define

\[
g_\chi=(S,d_\chi),\qquad
w_\chi=\frac{d_\chi}{g_\chi},\qquad
L_\chi=S d_\chi.
\]

The exact bare Kloosterman packet is

\[
\overline\chi(c_0)S(m,k;Sc_0)
=
\sum_{u\bmod g_\chi}^{*}
S^{(L_\chi,\chi^*)}_{\infty,u/S}
\left(m,w_\chi k;S\sqrt{w_\chi}c_0\right).
\]

Crucially, for fixed `chi`, the `u`-sum is a **disjoint one-count partition of the ordinary Kloosterman terms**: the CRT compatibility condition determines exactly one cusp numerator class and one lift in the generalized modulus. Therefore `phi(g_chi)` is not a physical term multiplicity.

For the literal source-normalized Kuznetsov kernel,

\[
\frac{e_v(\alpha_r c_0)S(m,k;Sc_0)}{Sc_0}
\Phi\left(\frac{4\pi\sqrt{mk}}{Sc_0}\right)
\]

becomes exactly

\[
\sum_{\chi\bmod v} A_v(\chi;\alpha_r)\sqrt{w_\chi}
\sum_{u\bmod g_\chi}^{*}
\frac{S^{(L_\chi,\chi^*)}_{\infty,u/S}(m,w_\chi k;S\sqrt{w_\chi}c_0)}
{S\sqrt{w_\chi}c_0}
\Phi\left(\frac{4\pi\sqrt{m w_\chi k}}{S\sqrt{w_\chi}c_0}\right).
\tag{3.1}
\]

The Bessel argument is unchanged exactly. Drappeau's Kuznetsov formula then maps each `(chi,u)` term linearly to its holomorphic + Maaß + Eisenstein spectral pieces, with Fourier index `w_chi k` and the printed `sqrt(m w_chi k)` Fourier normalization.

Equation (3.1) is an identity, not an inequality.

---

## 4. Where the G717 positive-family masses enter — and why they are not exact raw energy

G717 proved the width-weighted character mass

\[
\mathfrak M(v,S)
=
\sum_\chi |A_v(\chi)|^2w_\chi
\asymp \frac v{(S,v)},
\]

and, after additionally Cauchy-separating cusp labels,

\[
\mathfrak J(v,S)
=
\sum_\chi |A_v(\chi)|^2w_\chi\varphi(g_\chi)
=v^{1+o(1)}.
\]

Those are correct **positive-separation masses**. They answer the question

> what norm is paid if one replaces the coherent sum in (3.1) by independent positive norms over `chi` and then over `u`?

They do not answer the different question

> how many physical terms, or how much physical energy, does the exact repaired identity contain?

Two mechanisms are lost by that positive separation:

1. `u` is a one-count partition label, not an independent physical copy;
2. the character packet is a Fourier expansion whose `r`-dependence remains tied to the common DFI residue and whose recombination reconstructs a modulus-one additive phase.

Thus `J(v,S)` is a guardrail against an illegal proof step, not an intrinsic new density in the exact packet.

---

## 5. Fourier dilation must retain the common base `k`

The two repaired sides do **not** acquire independent Fourier variables. They acquire

\[
n_+=w_{\chi_+}k,
\qquad
n_-=w_{\chi_-}k,
\]

from the **same physical base frequency `k`**.

Hence the exact pair support is the thin matched set

\[
\boxed{
\{(n_+,n_-): n_+/w_{\chi_+}=n_-/w_{\chi_-}=k\}.
}
\]

Replacing this by two independent intervals of lengths `w_+K` and `w_-K`, or applying independent one-spectrum large sieves before enforcing the common base `k`, creates an artificial family-density loss. The dilation changes source coordinates, not the number of physical `k` values.

This is the Fourier-side analogue of the cusp one-count statement.

Drappeau's printed fixed-cusp large sieve shows one partial normalization cancellation explicitly. At level

\[
L_\chi=S d_\chi,
\]

with cusp denominator `S`,

\[
\mu(\mathfrak a)=\frac{(S,d_\chi)}{S d_\chi}
=\frac1{S w_\chi}.
\]

The dilated source index interval has `N\asymp w_\chi K`. Therefore the `N`-dependent part satisfies

\[
d_\chi^{1/2}\mu(\mathfrak a)N
=
\frac{K\sqrt{d_\chi}}S,
\]

with no remaining explicit width power. This does not by itself close the full family norm—the `T^2` part and moving cusp/character family are still present—but it confirms that multiplying a naked `sqrt(w)` into the old ledger is not source-consistent.

---

## 6. Common DFI residue and physical `d mod q` density

The coefficient-preserving DFI packet carries a factor of the form

\[
\frac1q\sum_{r\bmod q}^{*} e_q(-rd)\,H_r,
\tag{6.1}
\]

where, for the exact repaired pair,

\[
H_r=\mathcal T_{+,r}(k)\mathcal T_{-,r}(k)
\]

and each `T_{±,r}` is the full coherent `(chi,u)` spectral sum equal pointwise to its original geometric Kloosterman block.

The physical `d`-range has length `P`, while `q\le P^{1/2+o(1)}`. Thus each residue class modulo `q` occurs `P/q+O(1)` times after smooth localization. Ignoring only harmless smooth boundary errors, additive Parseval gives

\[
\sum_{d\asymp P}
\left|
\frac1q\sum_{r\bmod q}^{*}e_q(-rd)H_r
\right|^2
\asymp
\frac Pq\cdot\frac1q\sum_{a\bmod q}
\left|\sum_{r\bmod q}^{*}e_q(-ar)H_r\right|^2
\]

\[
=
\boxed{
\frac Pq\sum_{r\bmod q}^{*}|H_r|^2
}
\quad\text{up to the inherited smooth/localizer losses.}
\tag{6.2}
\]

The `q^{-2}` from the squared DFI coefficient, the additive-Parseval factor `q`, the `P/q` physical residue density, and the `~q` possible primitive residues are already the normalization built into the physical raw ledger. There is no spare additional factor `q` that a spectral reparametrization is entitled to charge again.

Most importantly, (6.2) is performed **after keeping the same `r` in both sides**. Splitting the plus and minus character families or the two spectra before this step discards exactly the covariance that the physical `d/q` density supplies.

---

## 7. Character packets and the same common `r`

On a fixed cell, the Gauss coefficient has `r`-dependence

\[
A_v(\chi;\alpha_r)=C_\chi\,\overline\chi(r),
\]

with `C_chi` independent of `r` (up to the fixed side sign/unit).

Since `v|q`, reduction maps `(Z/qZ)^*` onto `(Z/vZ)^*` with uniform fiber size `phi(q)/phi(v)`. Therefore multiplicative character orthogonality over the **same physical `r`** is exact:

\[
\frac1{\varphi(q)}
\sum_{r\bmod q}^{*}
\overline\chi(r)\psi(r)
=\mathbf 1_{\chi=\psi}
\]

when both characters are viewed on the same residual quotient; for the two-side packet one obtains the corresponding orthogonality on product characters after lifting both residual characters to `U(q)`.

Equivalently, before source-dependent width/cusp coordinates are introduced, each additive residual phase is a modulus-one function of `r`, and the normalized multiplicative Fourier transform on `U(q)` is an isometry. The product of the two physical residual phases is again modulus one. Hence the exact two-side character convolution has unit `L^2(U(q))` scale; a factor like `v_+v_-` appears only if the character labels are made positive and independent before the common-`r` Parseval step.

The source kernels depend on `(chi,u)` as well, so this orthogonality alone is not a standalone spectral large sieve. Its role here is narrower and exact: it proves that the character labels do not represent additional physical `r` density.

---

## 8. Valuation-cell density

Freezing p-adic valuations is a disjoint partition of the original `(q,s,c)` support. For fixed `q`, every residual conductor and every overlap pattern is determined by divisor data of `q`. The number of possible divisor/valuation patterns is at most `tau(q)^{O(1)}=P^{o(1)}` on both sides.

Thus the exact cell decomposition can cost at most a subpower bookkeeping factor when one sums the already-disjoint cells. A large residual conductor `v=P^{Omega(1)}` does not create `v` new physical cells; it labels one sparse arithmetic cell of the original sum.

This is another reason the worst per-cell positive family factor `J(v,S)~v` cannot simply be multiplied into the global physical raw energy.

---

## 9. Exact paired source interface

For fixed physical `(q,r,d,k)` and fixed valuation cells on both sides, write

\[
\mathcal T_{\pm,r}(k)
=
\sum_{\chi_\pm}A_{v_\pm}(\chi_\pm;\alpha_{\pm,r})
\sqrt{w_{\chi_\pm}}
\sum_{u_\pm\bmod g_{\chi_\pm}}^{*}
\Big(\mathcal H_{\pm}+\mathcal M_{\pm}+\mathcal E_{\pm}\Big)
\]

with the Fourier index in every spectral term equal to `w_{chi_±}k` and with the exact source Fourier coefficient normalization retained.

By the repaired generalized-cusp identity followed by Drappeau Kuznetsov **linearly**, one has pointwise

\[
\boxed{
\mathcal T_{\pm,r}(k)=\mathcal G_{\pm,r}(k),
}
\tag{9.1}
\]

where `G` is the original source-normalized geometric one-side block.

Therefore the paired object obeys the pointwise identity

\[
\boxed{
\mathcal T_{+,r}(k)\mathcal T_{-,r}(k)
=
\mathcal G_{+,r}(k)\mathcal G_{-,r}(k).
}
\tag{9.2}
\]

Substituting (9.2) into the same DFI `r`-sum, and then into the same physical `d,k` energy, gives **the same scalar energy**. Nothing in this exact sequence of equalities can create a fixed power of `P`.

Hence the inherited coefficient-blind estimate transfers to the exact coherent spectral representation as a representation of the same physical scalar:

\[
\boxed{
\mathcal E_{\rm exact\ spectral}
=
\mathcal E_{\rm phys}
\ll P^{6+o(1)}.
}
\tag{9.3}
\]

This statement must not be misread as a claim that existing **positive spectral large-sieve norms** bound the repaired family by `P^6`. They do not currently do so without further covariance.

---

## 10. What would create an additional fixed power

An additional fixed power appears only after replacing the exact coherent object by a larger one. Examples:

1. Cauchy over `chi` with source `sqrt(w_chi)` weight;
2. Cauchy again over cusp numerators `u`;
3. replacing the matched pair `(w_+k,w_-k)` by independent dilated Fourier intervals;
4. applying separate one-spectrum large sieves before using common `r,d,k`;
5. taking the worst `v_+,v_-` family size on every physical cell and then summing cells as if they all had that density.

The G717 guardrail shows that steps 1–2 can cost

\[
\mathfrak J(v_+,S_+)\mathfrak J(v_-,S_-)
=(v_+v_-)^{1+o(1)}
\le q^{2+o(1)}
\le P^{1+o(1)}.
\]

Thus a **separated positive majorant** can indeed have a crude envelope as bad as `P^(7+o(1))`. But this is a theorem-interface tax caused by loss of coherence, not the raw energy of the exact source-repaired pair.

---

## 11. Final independent classification before comparison

| Item | G748 strict-blind provisional status |
|---|---|
| repaired character packet | exact coherent Fourier expansion; no intrinsic family power |
| cusp labels `u` | exact one-count partition; no physical `phi(g)` multiplicity |
| `sqrt(w_chi)` | mandatory source normalization |
| Fourier dilation `k -> w_chi k` | mandatory; base `k` remains common |
| fixed-cusp large-sieve `N` term | width cancels against `mu(a)` after `N~wK` |
| separate positive `(chi,u)` norm | can cost `J(v,S)=v^(1+o(1))`; artificial for exact packet |
| common DFI residue `r` | must be retained on both sides |
| physical `d mod q` density | additive Parseval neutralizes the DFI residue count at raw scale |
| valuation cells | disjoint divisor-pattern partition; only `P^o(1)` bookkeeping count |
| exact coherent paired spectral raw energy | **`P^(6+o(1))`** |
| crude separated spectral majorant | can be as bad as **`P^(7+o(1))`** |
| new covariance gain to target | **OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

No target averaging is used. No physical Möbius/kappa/root-number sign is resurrected after a positive norm. Holomorphic, Maaß and Eisenstein pieces are all retained. No Lean/lake. No push.
