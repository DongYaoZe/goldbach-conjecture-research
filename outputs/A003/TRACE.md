# TRACE — A003

- 已读取 `tasks/A003.md` 与 `tasks/A_WAVE01_INPUTS/BUFFER.md` §10；未读取本批其他 A 结果。
- 从 exact semigroup identity `μ(n)1_(n,q)=1 = Σ_{d|n,d∈S(q)} μ(n/d)` 重新核验投影展开；逐 Euler 因子成立。
- `d≤√X`：普通 Davenport 在长度 `Y=X/d≥√X` 上给 `Y(log Y)^(-B)`；因 `log Y≥(1/2)(log N)^ρ`，换成 `log N` 后损失指数因子 `ρ`，再乘 `Σ_{d∈S(q)}1/d≪_C log N`。任选足够大的 `B` 即支付。
- `d>√X`：保留任务要求的粗损失 `∏_{p|q}(1-p^(-1/2))^(-1)≤exp(O_C(√log N))`，尾项为 `X^(3/4)exp(O_C(√log N))`。当固定 `ρ>1/2` 且 `X≥exp((log N)^ρ)` 时，相对 `X` 的损失为 `exp(-1/4(log N)^ρ+O_C(√log N))`，压过任意 `log N` 次幂。
- 已核对普通 Davenport 的标准表述：任意固定对数指数、对加性频率一致；Tao 2021 research note 回顾 Davenport 1937 这一形式。未重证该外部输入。
- 区间 `(G,2G]`、模数 `bq≤N^C` 由前缀差得到；BV 权的明确乘数为 `||w||∞+Var(w)`。
- 最终结论：固定 `1/2<ρ<1` 时延伸成立；端点 `ρ=1/2` 在保留该粗 Euler-product 损失的证明中不闭合，且本题按要求不追端点。RESULT 已改为 FINAL。
