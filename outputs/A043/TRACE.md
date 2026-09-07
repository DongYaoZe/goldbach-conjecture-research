# A043 TRACE

- 开始时间：2026-09-06 10:07 +08:00（约）。已读 A043 与 A_CHAT_RULES；只读起始材料 SOURCE_TRANSFER、G851–G854，不读同批 A025–A048 输出。
- 首个实质结论：完整两 exposed-prime 模数写成 `m=ell*p*d`，冻结包满足 `Y0<=p<Y1<=L0<=ell<L1`，残余 `d` 的素因子 `<Y0`。因而 `ell,p` 是 `m` 的两个最大素因子，可唯一恢复；新增 exposed prime 不产生额外模数表示重数。
- Source assignment 核验：旧 level 的 slot 2 指数 `t=s`，第二 prime 放入容量较大的 slot 1/3；improved level 的 slot 2 指数 `t=s+v`，`gamma_2=sum_{ell p=n}a(ell)b(p)` 由有序 packet 唯一而 1-bounded。SourceTransfer 已给四个 Prop.5.2 正余量 `epsilon,28epsilon,22epsilon,247epsilon/8`，完整 second-prime strip 的外 slot 容量也严格为正。
- 边界核验：`1/9+1e-6<=s<=7/50`, `1/20<=v<s`，故 improved `t=s+v<7/25`。三个 `vartheta(t)-t` 分支都递减，最坏 top boundary 给 `61/320`，所以 residual exponent `Theta-t>61/320-20epsilon>0`；总 level 始终 `<x^(153/256)`。`Y1=L0` 时仍因 `p<Y1<=L0<=ell` 有严格 `p<ell`；`d=1` 只是 unit atom。
- 无-medium / 两-large 分支直接并入 SourceTransfer/G851：`M<=x^(40epsilon)`，总 modulus `<=x^(153/256-20epsilon)`，对 Lichtman Prop.3.2 的 exponent 余量 `53/768-(29/3)epsilon+120epsilon^2>0`。
- SW/log 核验：exposed primes 仅进入 modulus arrays，不进入 rough SW 算术短系数；divisor-tail 截断后用 Lichtman Lemma 4.3 保 SW。双 HB logs 在分组前用 G852 exact layer-cake 去除，新代价恰 `(log x)^2`，其余恢复仅 fixed polylog。
- 本题新增的 load-bearing 清理：对 aggregate `c_m=sum_{ell p d=m}a(ell)b(p)lambda_d`，two-prefix uniqueness 给 `|c_m|<=tau(m)^B`。若 `h=uv-N!=0`，congruence modulus mass `<=sum_{m|h}tau(m)^B<=tau(h)^(B+1)=N^o(1)`；expected mass `sum |c_m|/phi(m)` 为 fixed polylog。`uv=N` 时不用 divisor support，而用总 level `<N^(153/256+o(1))` 单独压掉。
- 因此 G854 的 AP proper-prime-power deletion 从 `ell*d` 无损扩到 `ell*p*d`；终端 false composite survivor 仍只可能 `r|N` 或 `q|N`，并保持 power-negligible。另核了 sign chronology：先 sieve inequality 后 aggregate remainder；absolute norm 后不恢复符号；prefix fusion 不制造 physical double count。
- RESULT 给出统一命题：对任意 fixed `A`，完整两 exposed-prime family 的本题全部 analytic cleanup 合计 `E_2exp(N)<<_A N(log N)^(-A)`，故为 `o(C(N)N/log^2 N)`。这不升级候选 `a=1.750984` 为完整受限定理，也不证明 binary Goldbach。
- 结束时间：2026-09-06 10:11:53 +08:00。RESULT 已为 `交付状态：FINAL`。
