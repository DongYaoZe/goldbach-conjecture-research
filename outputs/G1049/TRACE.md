# G1049 TRACE

Date: 2026-09-03 (+08:00)  
Durable child task: `goldbach-g1049-260901`  
Durable logical session: `s_30be338fb26ff9fc013b7e73`

## 1. Session recovery and protocol

- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G1049.md`, and `tasks/G1049_PROMPT.txt`.
- A new Local Shell logical session was initially started by the replacement worker, but `lws child-bind-session goldbach-g1049-260901` correctly refused the bind because G1049 was already owned by an older durable session.
- Queried the durable LWS registry and recovered the original bound session `s_30be338fb26ff9fc013b7e73`.
- Resumed/took over that exact logical session and its existing Goal plan instead of replacing the durable child identity.
- G1049 is not STRICT BLIND, so relevant frozen project results could be read. Unfinished sibling finals were treated only with explicit status/provenance.
- No Lean/lake command was run. No push was performed.

## 2. Frozen project inputs actually used positively

Rehashed and checked read-only with matching `RESULT.sha256` sidecars before finalization:

```text
G867  352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0
G868  215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a
G933  4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4
G989  70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9
G990  417ef684151c9eb79cdf1c854a100b9fc5302c8c400addde834297899d297c40
G994  783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46
G995  9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b
G1052 9d0c94d32cbea851e9eb1953a07a34eebf96c237546c723884009b7bb84b0746
```

Protocol hash:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

Task hash:

```text
f91f245eea8bec93ec9123b4aa3701252c0f0c5808c0f1005f46db8f7484a9e6  tasks/G1049.md
```

At the final evidence gate:

- G1050 RESULT existed but was writable and had no sidecar.
- G1056 RESULT existed but was writable and had no sidecar.

They were used only for contemporaneous comparison after the main G1049 derivation and are not positive proof inputs.

## 3. Mathematical path

### 3.1 Starting point

Started from G989's exact nonzero-frame balanced difference spectrum for the G933 sampled moment. The target is the physical-vector energy criterion

`sum_{k!=0} |C(k)-q|^2 << D E_D^2 /(n_2 log^4 P)`.

The physical coefficient is factorable:

`c_{h,p}=a_h b(p)`.

This is the structural feature G1049 was specifically assigned to exploit.

### 3.2 First character-space check

Read frozen G995 and independently checked its exact unit-layer factorization

`B_D(chi)=Gamma_D(chi) chi(C_D) H(chi) P_1^-(chi)`.

This confirmed that factorability is genuine, but the ordinary positive same-character fourth/sixth moment path recovers only the already-known one prime-density logarithm. Therefore G1049 did not pursue a separated positive character-moment closure.

### 3.3 Pair-layer decomposition

Expanded the balanced difference spectrum before taking its positive norm:

`C(k)=sum_{h,h'} a_h conjugate(a_h') C_{h,h'}(k)`.

On the hard unit layer, `D>8RP` and `P>>R` imply the zero-difference collision rigidity

`h/p = h'/p' mod D => h=h', p=p'`.

Thus `C_{h,h'}(0)=B` on the diagonal and `0` off it, while `sum_k C_{h,h'}(k)=|T|^2`. This lets the exact G989 nonzero-frame mean split pairwise.

### 3.4 Fourier transform of one pair layer

Derived exactly

`Fourier(C_{h,h'})(t)=F_D(ht) conjugate(F_D(h't))`,

where

`F_D(t)=sum_p b(p) e_D(t/p)`.

Because `h,h'` are units on the descended layer, scaling `t` by either is a permutation. Cauchy therefore bounds the complete pair energy by the one-prime fourth moment `D^{-1} sum_t |F_D(t)|^4`.

### 3.5 Center before bounding

Applied the exact Pythagorean subtraction of the nonzero-frame mean **before** the final pair-layer bound. This produces

`Phi_4# = D^{-1} sum_{t!=0}|F_D(t)|^4 - |T|^4/(D(D-1))`.

For `h!=h'`, the centered pair energy is at most `Phi_4#` directly.

For `h=h'`, the difference from `Phi_4#` is exactly

`B(2|T|^2-D B)/(D-1)`.

By Cauchy `|T|^2<=M_1 B`, and the hard branch has `2M_1<D`; hence the difference is nonpositive. Therefore every pair layer is bounded by the same `Phi_4#`.

### 3.6 Sum the h-pairs

Triangle inequality in `ell^2(k!=0)` gives

`||C-q||_2 <= Phi_4#^(1/2) (sum_h |a_h|)^2`.

With at most `R` physical h-values,

`(sum_h |a_h|)^2 <= R ||a||_2^2`.

Hence

`sum_{k!=0}|C(k)-q|^2 <= R^2 ||a||_2^4 Phi_4#`.

This is the central new G1049 theorem.

### 3.7 Sufficient exponent

If

`Phi_4# << B^2 D^theta L^C`,

then comparison with G989.BE gives power ratio

`H^2 P D^(theta-1) = D^(5 beta - 3 + theta + o(1))`.

Thus a fixed beta-cell only needs

`theta < 3-5 beta`.

Endpoint margins:

```text
beta=4/7   -> 1/7
beta=7/12  -> 1/12
```

So one uniform theorem with `theta<1/12` suffices over the full strict M2 strip. Natural diagonal scale `theta=0` has fixed-power room.

### 3.8 Nonunit h descendants

Checked the exact gcd descent. If `g=(h,d)`, write `h=g h~`, `d=gD`. Then `(h~,D)=1` and

`e_d(C h p^{-1} x)=e_D(C' h~ p^{-1} x)`.

The descended h-length is `R_g<<H/g`, and the hard inequality becomes `D>8(H/g)P`. The same argument applies. The ratio gains an additional factor `g^{-1-theta}`, so the unit layer is worst. This is consistent with the frozen G868 one-time descendant/restoration ledger.

## 4. External-source diagnostic

No external theorem is used positively in the new proof.

For a no-match diagnostic only, inspected the cached primary Bourgain--Garaev source already present in the project. Its prime reciprocal-energy theorem at `k=2` has total-energy scale

`J_4 << (P^3/D+1) P^2`

(up to explicit constants and harmless interval enlargement). This is uncentered and does not evaluate the nonzero-frame uniform subtraction in `Phi_4#`; it therefore does not prove the G1049 successor with `theta<1/12`.

No claim of an exhaustive current-literature exclusion is made.

## 5. Finite diagnostic

Created `outputs/G1049/CHECKER.py`, using only the Python standard library. It checks on `D=307`:

- hard separation;
- exact zero-difference pair rigidity;
- exact pair-layer Parseval;
- exact nonzero-frame centering;
- pair-layer `<= Phi_4#`;
- full rank-one energy bound;
- endpoint exponent margins.

Recorded output in `CHECKER.txt`:

```text
G1049_RANK_ONE_FOURTH_MOMENT_CHECK_PASS
D 307 R 2 prime_count 3
phi4 190.918300653595
Efull 3019.751633986936 bound 27492.235294117650
theta_margin_beta_4_7 1/7
theta_margin_beta_7_12 1/12
```

One provenance-hash helper run hit a Windows GBK console Unicode/BOM encoding error after successfully checking G867--G994. It made no file mutation and no mathematical inference. A second sanitized run completed G995/G1050/G1052/G1056 status checks.

## 6. Final classification

- New proved theorem: factorable-vector balanced-energy reduction to one centered reciprocal-prime fourth moment.
- New sufficient theorem: `Phi_4# << B^2 D^theta L^C`, with `theta<3-5 beta`; uniformly `theta<1/12`.
- The required centered reciprocal-prime fourth-moment estimate is not proved.
- Route429-R remains open.
- M2 remains open.
- Binary Goldbach remains open.

## 7. Completion actions

After writing RESULT/TRACE/CHECKER artifacts:

1. re-read RESULT/TRACE and rerun checker;
2. write `SOURCE_MANIFEST.txt`;
3. secret-scan task output;
4. verify write scope;
5. set `RESULT.md` read-only;
6. write `RESULT.sha256` from the frozen bytes;
7. invoke LWS `child-complete` with the RESULT hash if registry state permits;
8. finish the durable Goal plan/session.

## 8. Completion record

Final frozen `RESULT.md` SHA-256:

```text
607585ea6283aefe3aff043c27c1306ebfb89f55fcfc8d82b1065c51fe6d1f1e
```

Final gates passed:

- `CHECKER.py` rerun: `G1049_RANK_ONE_FOURTH_MOMENT_CHECK_PASS`;
- output-scope validation: `G1049_SCOPE_VALIDATE_PASS`;
- secret scan under `outputs/G1049`: no findings;
- `RESULT.md` is read-only (`0444`-equivalent mode reported by the local checker);
- `RESULT.sha256` matches the frozen bytes.

LWS completion command succeeded with:

```text
child_task_id: goldbach-g1049-260901
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: 607585ea6283aefe3aff043c27c1306ebfb89f55fcfc8d82b1065c51fe6d1f1e
```

The mathematical status is unchanged by administrative completion: Route429-R, M2, and binary Goldbach remain OPEN.
