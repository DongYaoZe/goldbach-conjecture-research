# A040 TRACE

- 开始时间：2026-09-06 10:07 +08:00。
- 已读取 `tasks/A040.md` 与 `tasks/A_CHAT_RULES.md`；按要求不读 A039，不读同批 A025–A048 其他输出。
- 起读并拼接：`SOURCE_TRANSFER.md`、POSTPEAK parent、A019/A020/A023/A024。首轮发现 A020 留有 exposed primes 与固定目标 `N` 的互素性 source-hypothesis 缺口。
- 沿必要祖先追源：A021 的实际 Buchstab 展开明确第二 exposed prime 按 `p∤N` 求和；G851 repaired transfer 明写 `(ell,N)=1,(d,N)=1`；G854 的 actual exposed-prime modulus family 也要求 `ell∤N`。因此 A020 的 coprimality 缺口在真实 caller 上闭合，不需新增主项。
- 读取 A021/A022、G851–G854/G895 的必要部分，核对 full old second-prime strip、medium/no-medium priority partition、main-term `4C(N)`、orientation、moving-cutoff signs、prime-power/terminal cleanup。old layer 全 strip 兜底；improved `t=s+v` 只在 `C>=0` 的认证区域替换 old bound，未发现漏区间或双计数。
- 后峰：A024 的 finite lower sum方向成立；fixed `lambda=2e-9` shrink 已由 positive-part lemma 一次支付 level shrink 与 outer slice。上升区另有独立 shrink loss，但不是 `a=1.750984` 强点的 load-bearing gain，故不与 postpeak margin 叠加。
- 独立算术：`audit_calc.txt` 用标准库 `Fraction` 复算 stronger gap `126034890773/31291000000000000 = 4.027831989166...e-6`，以及 Prop.5.2 reserves `eps,28eps,22eps,247eps/8` 与 no-medium reserve。最小 source reserve 为 fixed `eps=1e-10`，足够吸收最终 `x^{o(1)}` packet/polylog 扰动，但不给有效数值阈值。
- 最终判定：在声明的 Li/Lichtman literature inputs 下，完整链条给 `B_a(N) <= (1.9728-delta_*+o(1)) C(N)N/log^2N`，严格扣除得到 `N=P+rq, r<=q^0.750984`，其中 `r=1` 或 prime。restricted theorem 可升为 project-level PROVED；binary Goldbach 仍 OPEN。
- 结束时间：2026-09-06 10:12:40 +08:00。
