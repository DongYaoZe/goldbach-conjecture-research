# A018 TRACE

- 读取任务包 `tasks/A018.md`；按限定只使用 `TAPER.md` §3、§5–6 的相关内容。
- §3 核算：对允许族 `alpha(d)=mu(d)w(d)`, `w(1)=1`, `w(d)=0` for `d>=Z1`, `c=(mu-alpha)*1`。素数 `p>Z1` 时只有约数 `1,p`，故 `c(p)=0+mu(p)=-1`。该结论完全不依赖 taper 在中间区间的形状，甚至不需要除 `w(1)=1` 与 support 外的额外正则性。
- PNT：`pi(2V)-pi(V) ~ V/log V`。由本坐标 `V>>Z1=N^(1/12+2eta)` 且 §6 的 `UV~HQ=P`，有 `log V ~ log N`，所以裸二次矩至少 `>>V/log N`。
- unit 删除：区间中若有 `r` 个素数因 `p|q` 被删，则 `V^r<=q<=N^C`，故 `r<=C log N/log V=O_{C,eta}(1)`；删除后仍 `>>V/log N`，不需要 growing-modulus PNT。
- 作用：排除同一 exact identity/support/normalization 家族内通过 taper-only 把 long-`c` 裸 L2-squared 改进到 `V/(log N)^2`。因此仅依赖 §6 两个正 L2 norm 的 Cauchy/Parseval/operator-norm 路线不能靠 taper 多拿一个 log。
- 边界：未排除物理权重后的更小 weighted norm，也未排除 signed covariance / reciprocal completion 的相位抵消；full reciprocal covariance 状态不变。
- 最终文件：`RESULT.md` 已改为 `交付状态：FINAL`，数学状态 `PROVED`（仅 A018 障碍引理）。
