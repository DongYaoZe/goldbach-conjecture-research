# A030 TRACE

- 开始时间：2026-09-06 10:10:31 +08:00。
- 已读 A030、A_CHAT_RULES，以及指定历史输入 A007、A011、A006、PARENT_2026-09-05_U1TAPER；为父验收修正另读 A005、A012，并读取 A017 仅作有限模型方向对照。
- 首个实质结论：Graham/A007 的全前缀二次矩只直接关闭 ratio-energy 展开中的 `g1=g2` 对角项；真正的新项是 `g1!=g2` 时的 two-dilate 相关和 `sum_b c(bg1)c(bg2)`。普通 `sum c(n)^2` 不能替代它；常数系数 toy model 会重新产生 `HU log H`。
- 得到 exact full-range ray identity：若 `b^(g)=b/(b,g^infty)`，并以 cutoffs `Z0/s,Z1/s` 定义 shifted taper `c_s`，则 `c(gb)=sum_{s|rad(g)} mu(s)c_s(b^(g))`。小参数有限核对无反例；证明来自 squarefree divisor 唯一分解。
- 参数检查：所有 `s<=g<=H` 都有 `Z0/s >= N^(7/12-beta+eta)`，在 compact beta strip 内仍是统一固定正幂。缺口不是 cutoff 过短，而是 mixed all-prefix / two-dilate covariance theorem 的形状缺失。
- 用 A011/Murty 的同变量 mixed moment推得 shifted high-branch triangular covariance 主系数 `(D-|log(s/t)|)_+/D^2`，并明确现有 `Z1^2/(st)` counting error 与 two-dilate/semigroup projector 均不能由 A007 普通 square moment替代。
- 证明上半段硬下界：`U>=Z1` 时 `c(p)=-1`，good-modulus equality lift 下 prime `(h,p)` 是 singleton ray；删去 `p|q` 只损 O(1) 个 prime，故纯算术/unit ratio energy `>= c HU/log U`. 因而 `HU log^{-1-delta}` 的 coefficient-energy 目标在该段被否定。
- 完成扩大边界区：对 `Z0<U<=Z0 (log N)^(1/16)`，因 `2U<Z1`，有 exact complementary-divisor formula `c(n)=D^{-1} sum_{m|n,m<n/Z0} mu(n/m) log(n/(mZ0))`，且 `m<=2(log N)^(1/16)`。有限整数检查与原定义一致。
- 短 `g<=exp((log N)^(3/4))` 用点值与 ray 计数得 `HU log^{-9/8+o(1)}`；长 g 对每个 m 令 `d=(m,b), b=db0, g=(m/d)g0`，化为 `mu(g0)1_(g0,b0q)=1` 的 projected Davenport 和。显式求 `(m,d)`、Cauchy 与 dyadic blocks 后，取 `A_p>=B+1/8` 可把长端压到 `HU log^{-19/16+o(1)}`，因此总 energy 为 `HU log^{-9/8+o(1)}`。
- 与长 prime Fourier norm 及精确 `1/H` 恢复后，规范化算术/BV atom 给 `sum_{q~Q}|T_q| << N log^{-1/16+o(1)}`。真实完整物理 packet 仍受 A005 literal ray-factorization 与未量化 restoration log cost 限制，未越权宣称闭合。
- 结束时间：2026-09-06 10:19:29 +08:00。RESULT.md 已标 FINAL；全范围 mathematical status 仍 PARTIAL/OPEN，且 `U>=Z1` 的更强 energy-saving 目标已被 prime singleton floor refute。
