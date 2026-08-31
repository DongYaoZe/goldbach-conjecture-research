# G634 TRACE — blind hostile duplicate of the U1 equality restoration ledger

Date: 2026-08-31
Durable child: `goldbach-g634-260831`
Logical session: `s_427f5d69b26c75fe60c6dbae`

## T00 — protocol / bind / blindness gate

Read first:
- `tasks/G634.md`, SHA-256 `4B463374ED8C4C5FA53494B5C9D228793D3B4F85FD5307FF0499BA66415FC1C7`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

Bound the durable child successfully:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g634-260831 --session-id s_427f5d69b26c75fe60c6dbae
```

Strict blind rule before provisional freeze: no `outputs/G627`, Route292, Route298, or syntheses derived from them.

## T01 — blind project inputs

Read only the allowed base:
- Route125 SHA `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`;
- Route253 SHA `43E2A30FB44228AFF8979AFF6E4CC87E8F4A06928D5AA394546B524BB478C089`;
- Route262 SHA `2D568A8BD77426111B0BED8F6080C09D0D3F02FDF7BED5784B129677F67F723E`;
- Route275 SHA `61937D23F8EE1D476E26631E9219CE508C4D4244A2AE9BD0D2B0EE0F6CAFF0CE`;
- Route276 SHA `70686A3759E04BAD942BB5B79D6FDF4CD44BDE7D6D28FBF5E53316F622CD76B7`;
- Route291 SHA `D6EBA859159655B9AEF5DF38C9C175A18A751F3367AA1FC9422DC906F17A18E2`;
- G603 RESULT SHA `BE2F902E0FB0F679A983375B9B856CDF2F73C3E13C788FF52B1B60439AB43044`;
- G605 RESULT SHA `840F54149A65FBDF4064B6088CFE3ED57F58AEE4168FA3312C88BEC74440B1A7`.

## T02 — direct primary-source checks before freeze

Read directly:
- de la Bretèche–Dress–Tenenbaum primary TeX, SHA `F64C5C1FC21EC9281DC7CDD38AB41E5B3CD40FB2BC33E2A119B311C77F0D4E3A`; verified displayed uniform `S(x,z)<<x` statement;
- Irving primary TeX, SHA `23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`;
- Fouvry–Shparlinski primary text, SHA `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`; directly checked Lemma 2.1 is stated for arbitrary `Y<Z`;
- Vaughan Selberg primary text, SHA `B418ECB3C0908E2CD0F69E096177B7DAB2AF75403FCF0A03FE9CD72BDFAE87CD`; directly checked Theorem 1 (Selberg).

No withdrawn/corrected result was used positively.

## T03 — blind restoration reconstruction

At equality:
\[
R=H^2,\quad RG=Q_0,\quad HRG=P,
\]
and
\[
|\mathcal U|\ll \frac{Q_0}{\sqrt H}\mathcal E^{1/2}(\text{linear restoration}),
\qquad
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N.
\]

Raw nonzero support from Route291 for prescribed `J` prime windows:
\[
\mathcal E_{raw,J}^{ne0}\ll Q_0P L^{-2-2J+o(1)}.
\]
The `-2` is the two-prime sieve; `-2J` is the two-copy residual density. These are not restoration costs.

Positive restoration, independently reconstructed:
- Route125 lift: `+1` linear = `+2` energy;
- two global arithmetic scale families `(A,M)`: `+2` linear = `+4` energy;
- hard-prime `n` exact `Lambda` reassembly: `0` fixed log;
- smooth/Abel: `0`;
- material/frequency: `0`;
- binding gcd: `0`;
- compact bounded shifts: `0`;
- normalized nonprincipal Gauss/root-number: `0`;
- local singular factor: at most `L^{o(1)}`.

Therefore
\[
B_{lin,eq}=3,
\qquad
\boxed{B_{eq}=6}.
\]

## T04 — blind J thresholds

Full proportional centering:
\[
E_J\ll Q_0P L^{4-2J+o(1)},
\quad
|U_J|\ll N L^{2-J+o(1)}.
\]
Hence `J=3` is the `N/L` boundary and
\[
\boxed{J_{min}=4}.
\]

Literal diagonal only: if the smallest surviving changed-window face has size `d_*`, Route291 gives raw zero-shift support `L^{-1-J-d_*}`. After restoration,
\[
|U_{0,J}|\ll N L^{(5-J-d_*)/2+o(1)},
\]
so the strict condition is
\[
J+d_*>7.
\]
If a one-window face survives (`d_*=1`), `J=6` is the boundary and
\[
\boxed{J_{min}=7}.
\]

## T05 — blind provisional freeze

Wrote and froze `PROVISIONAL.md` before any G627/Route292/Route298 access.

Frozen provisional SHA-256:

`2E9A040296D269406E0846D69199BEF74D1610DE2A63ED348F216E56FB8C1A07`.

Read-only was confirmed before comparison.

## T06 — post-freeze comparison

Only after T05 read:
- G627 RESULT SHA `278742A69084F84E9F34B7DE24B989984E7A37DCF126BB11A13E4B1643060471`;
- G617 RESULT SHA `A061116E23E39B0C2F503A5C8EAC560945C699330886778CFB87BA484731D2D8`;
- Route292 SHA `EFC43790891CC55EE24E9D1CD6DFE8B5069BB073D5DE152E6FEB74E1B16398DE`;
- Route298 SHA `00BFAEE41534993391A987DE2E337F9EDDCEAB4A7F924D3075CD263D8AE3B2F0`.

The blind ledger matches G627 term-for-term.

G617 additionally proves that for generic prescribed `J>=3`, if the positive window exponents sum to `2 log_N H`, at least one window is strictly below `H`; hence a one-window proportional face is actually present and `d_0=1`. Thus the literal-diagonal threshold `7` is not merely a worst-case possibility in that generic regime.

Final comparison verdict: **PASS**.

## T07 — diagnostic checker

`CHECKER.py` prints:

```text
CHECK=PASS
B_linear_full=3
B_eq_energy=6
J_min_full_proportional_centering=4
J_min_literal_diagonal_only_generic=7
boundary_full_J3_linear_exp=-1
boundary_literal_J6_d1_linear_exp=-1
```

The checker is diagnostic only.

## T08 — final classification

- `B_eq=6`: PASS / independently reconstructed;
- full proportional centering threshold `J=4`: PASS as a numerical ledger conditional on an exact legal proportional projector with no extra fixed-log norm;
- literal-diagonal-only generic threshold `J=7`: PASS, conditional on legal literal-diagonal compensation;
- complete proportional projector itself: OPEN interface;
- unrestricted `Omega(r)=J`: not covered;
- whole U1 equality: OPEN;
- Goldbach: OPEN.

No Lean/lake. No push.

## T09 — frozen result and durable completion

Final `RESULT.md` SHA-256:

`93C4FE24055739DB75B254408AD1FE5E211BCCE4E622B7E1463D3649C718E2BA`.

`RESULT.sha256` matches exactly and `RESULT.md` is read-only. Final diagnostic checker passed; task-scoped secret scan had zero findings; scoped `git status --short -- outputs/G634` showed only `?? outputs/G634/`; `git diff --check -- outputs/G634` was clean.

`child-spawn-status goldbach-g634-260831 --json` returned `[]`.

LWS durable completion succeeded:

- child task: `goldbach-g634-260831`;
- durable status: `completed`;
- generation: `0`;
- protocol revision: `1`;
- legacy state: `COMPLETED`;
- completion ref: `file:outputs/G634/RESULT.md#sha256=93C4FE24055739DB75B254408AD1FE5E211BCCE4E622B7E1463D3649C718E2BA`.

`RESULT.md` was not modified after freeze. No Lean/lake. No push.
