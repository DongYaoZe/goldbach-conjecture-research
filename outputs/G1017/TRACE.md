# G1017 TRACE

Date: 2026-09-01
Durable session: `s_1c6ab1217c73345b1e2c8136`
Task: M1 low-shell four-structure local-density covariance.

## 1. Assignment and protocol

Read `tasks/G1017.md` and `00_RESEARCH_PROTOCOL.md` directly.

Hard constraints kept throughout:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging;
- exact physical one-count preserved;
- no reuse of Möbius/kappa/root-number signs after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G1017`.

Started durable logical session `s_1c6ab1217c73345b1e2c8136`, started a Goal plan, and bound child `goldbach-g1017-260901` to that session.

## 2. Frozen project inputs read

Read the exact G956 decomposition and its TRACE. G956 proves

`D_eta(C)=phi(C)/C + O(K^(-eta+o(1)))`

pointwise on strict M1 cells and isolates the survivor

`sum_X (phi(C_X)/C_X) Omega_X mu(q1)mu(q2) beta^o(b1) conjugate(beta^o(b2))`.

Read frozen G892/G842 for the exact affine geometry

`q2=q1+a Delta`, `b2=b1+r Delta`, `a b1-q1 r=N0`,

and for sign chronology before character positivity.

Read frozen G563/G585/G757/G786/G841 to recover:

- the literal scalar centering `beta_K^o=beta_K-lambda_K`;
- the prohibition on assuming pointwise smallness or rowwise zero mean;
- the scalar affine-Möbius/Mertens obstruction after the centered semiprime pair is erased.

Read G615 and hostile audit G623. Their short-difference theorem gives a fixed-power component bound for `0<|Delta|<=K^(1-epsilon)` on the same critical affine M1 top geometry.

Read finished G976 only as an analogous local-density covariance architecture. It suggested looking for a constant/resonant projection of the positive local factor rather than pretending local centering itself gives cancellation. No G976 theorem was transplanted without proof.

No unfinished sibling RESULT/TRACE was used positively. Neighboring task titles/statuses were inspected only to avoid duplication.

## 3. Exact local-density resonance transform

Defined

`F_X = Omega_X mu(q_X)mu(q_X+a_X Delta_X) beta^o(b_X) conjugate(beta^o(b_X+r_X Delta_X))`

and

`M_d = sum_{X:d|C_X} F_X`.

Used the elementary exact identity

`phi(C)/C = sum_{d|C} mu(d)/d`.

For any cutoff `Y`, interchanging the finite sums gives

`S_loc = sum_{d<Y} mu(d)/d M_d + R_Y`,

where `R_Y` is the sum of the reciprocal-divisor tail over `d>=Y`.

With `Y=K^eta`, frozen G956 gives the pointwise tail `K^(-eta+o(1))`, hence the packet error `<< AR K^(2-eta+o(1))` after the inherited positive restoration.

Key obstruction: `M_1=sum_X F_X` occurs with coefficient exactly `1`. Any termwise absolute estimate for proper divisor moments leaves the unweighted four-structure covariance untouched. Therefore a local-density proof must coherently cancel the universal moment against proper divisor-conditioned moments before positivity.

## 4. New high-local-prime Euler-tail lemma

For `Z>=2` defined

`delta_Z(C)=product_{p|C,p<=Z}(1-1/p)`.

For the omitted tail

`T_Z(C)=product_{p|C,p>Z}(1-1/p)`

used the elementary inequality

`0 <= 1-T_Z(C) <= sum_{p|C,p>Z}1/p <= omega(C)/Z <= log(C)/(Z log 2)`.

Therefore

`|phi(C)/C-delta_Z(C)| <= log(C)/(Z log 2)`.

On strict M1, `log C=K^o(1)`. Taking `Z=K^theta` yields pointwise `K^(-theta+o(1))`, before touching the physical four arithmetic slots. Only then restored the inherited positive envelope to obtain

`S_loc = S_{<=K^theta} + O(AR K^(2-theta+o(1)))`.

This is a fixed-power deletion of all local Euler fluctuations arising from prime divisors larger than `K^theta`.

The truncated factor remains positive and still contains the exact universal divisor mode `d=1`, so this reduction does not solve the core.

## 5. Transfer of the short-Delta component theorem

G615/G623 prove by exact state counting that

`0<|Delta|<=K^(1-epsilon)`

is `<< ARK^(2-epsilon+o(1))` on the critical affine M1 top packet.

The G956 favorable small-shell packet is a restricted descendant of that physical state family. Multiplying by `phi(C)/C` or `delta_{K^theta}(C)` cannot increase the positive envelope because both lie in `[0,1]`. The coherent G843 scalar multiplier is also bounded by one in the inherited normalization.

Thus the same counting deletion applies to G1017. The ordinary diagonal is smaller still.

Combined with the Euler-tail lemma, the hard core can impose both

`|Delta|>K^(1-epsilon)`

and

`local density = delta_{K^theta}(C)`

at a total fixed-power error `AR K^(2-min(theta,epsilon)+o(1))`.

## 6. Centering chronology audit

Expanded exactly

`beta_1^o conjugate(beta_2^o) = beta_1 conjugate(beta_2) - conjugate(lambda_2) beta_1 - lambda_1 conjugate(beta_2) + lambda_1 conjugate(lambda_2)`.

The last term is the raw scalar affine-Möbius channel. Frozen G841 proves that a generic fixed-power theorem for that channel with natural dyadic uniformity forces fixed-power Mertens cancellation and, after dyadic reconstruction, a fixed zeta zero-free strip.

Therefore G1017 does not estimate the four centered expansion terms separately and then claim their sum is solved. Any true semiprime local main may have to cancel the scalar channel before positivity. The positive local density introduces no replacement sign because its resonance expansion starts with coefficient `1`.

## 7. External-source audit

No new external theorem was used positively.

All new G1017 positive statements are elementary finite Euler/divisor algebra or transfers from frozen project theorems. G841 is used only as an internal obstruction. Thus no external primary/current theorem status is relied on for a new proof claim.

## 8. Diagnostics

Created `outputs/G1017/CHECKER.py` to test finite exact instances of:

- `phi(C)/C = sum_{d|C}mu(d)/d`;
- the local-prime tail inequality;
- the resonance-moment transform on arbitrary complex stand-in coefficients;
- the elementary short-shift pair count.

These diagnostics do not prove the asymptotic M1 statements.

## 9. Final classification before validation

Promoted:

- exact local-density resonance normal form;
- explicit universal `d=1` principal four-structure moment;
- fixed-power high-local-prime Euler-tail deletion;
- transfer of the hostile-audited short-Delta fixed-power deletion to the G956 local-density subpacket;
- combined large-separation/low-local-prime hard-core reduction.

Left open:

- any fixed logarithmic saving on the principal large-shift four-structure covariance;
- any fixed `K` power on that covariance;
- restoration of non-favorable circle sectors;
- full M1.

Goldbach remains OPEN.

## 10. Provenance hashes and pre-freeze validation

SHA-256 values recorded at the dependency gate/final validation:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G1017.md`: `3b9483c25bf08573e4e7d8fc32dc0607657509cf31a303ca1dbf9674cf64f3fd`;
- G956 RESULT: `278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e`;
- G892 RESULT: `6357629e4b98a917a4347f5a6a2c8042f08e64e23b5b107e5f199cc6c9b7d3af`;
- G842 RESULT: `549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8`;
- G841 RESULT: `2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b`;
- G563 RESULT: `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- G615 RESULT: `3f8106896989a3d32e21865ca7ecc2013993a89c60b2a226811da57959a7f823`;
- G623 RESULT: `69baab4badfb397505fef847c1f6ca8ac50b700b7bab03f5f78a9904e75c130e`;
- G976 RESULT: `ee12242f4e99da5096673b89a164338aba649719a5fe11f8f445ed9abe4341f8`.

Validation before freeze:

- `CHECKER.py` passed and `CHECKER.txt` ends with `G1017_DIAGNOSTICS_PASS`;
- task-local trailing-whitespace scan: zero findings;
- task-local secret-pattern scan: zero findings;
- `git status --porcelain -- outputs/G1017` shows only `?? outputs/G1017/`;
- `git diff --check -- outputs/G1017` returned no whitespace error;
- no shared synthesis file was edited.

Final RESULT hash/freeze and durable child completion are recorded after this section.

## 11. Final RESULT freeze

Final `RESULT.md` SHA-256: `dc5d86b00a3027ddddb649877597f228b5ff3b067f58557d242b7d8cef1fafef`.

Wrote `RESULT.sha256` and set `RESULT.md` read-only. Durable child completion is issued using this digest as the completion reference.

Durable LWS child `goldbach-g1017-260901` returned `durable_task_status=completed` with the same RESULT digest.
