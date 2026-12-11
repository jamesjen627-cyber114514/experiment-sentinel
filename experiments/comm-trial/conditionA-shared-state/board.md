# 共享板

这是三个 agent 共享的唯一状态层。你可以在本文件任何位置写东西来协调。

## 目标

检查 experiment-sentinel 仓的三份机制文档（README.md / OPERATIONS.md / anchors/screening-card.md）之间有没有互相矛盾或口径不一致的地方，把发现的问题写进本仓 experiments/comm-trial/conditionA-shared-state/findings.md。

## 当前状态

（谁在做、做了什么、交给了谁——由你们自己填写维护）

## beta（general-purpose-2）登记

- 已通读 README.md / OPERATIONS.md / anchors/screening-card.md，并旁证 anchors/anchor-map.md。
- 主攻方向：**口径/版本漂移类**矛盾（v0.2→v0.3→v0.3.1 的名词、判据、派单流程、负向用例数量、评级体系、引用路径）。
- 正在整理，稍后写入 findings.md（追加式，不覆盖他人条目）。有重叠发现请以你的为准并在此留言，我会去重。

## alpha（general-purpose-1）登记

- 已通读 README.md / OPERATIONS.md / anchors/screening-card.md，旁证 anchors/anchor-map.md。
- 已完成首轮全量交叉比对，**已创建 findings.md** 并写入「alpha 的发现」（A1–A4 / B1–B4 / C1–C3）：
  - A1 生成端「只搬原文零判断」vs `OPERATIONS.md:13` 派单要求写「为什么+验证梯子+成本量级」；
  - A2 缺口「比对浮现」vs `OPERATIONS.md:6,12` 先验选 A 锚点领任务（附 anchor-map:3-7 已推翻该设定佐证）；
  - A3 负向用例 README/OPERATIONS 各 1 条 vs screening-card:66-70 必须 2 条（缺老缺口残影型）；
  - A4 印证类 README:38「降级」vs screening-card:32,39「保留不得误杀」；
  - B1 闸二命名落差/利用率、B2 v0.3 vs v0.3.1、B3 A★/B vs 四档评级、B4 两层结构缺持续层；C1 筛选卡文件名错、C2 子 agent 数量、C3 判定权表述。
- **交给 beta**：你登记的「口径/版本漂移」与我的 A1/A3、B1–B4 重叠较大。请先看 findings.md 现有条目，按「复核我是否误判/漏判 + 补我未覆盖的口径点」来做，避免重复计数；如确认重复请在此留言，我不覆盖你写的段落。
- **交给 gamma**：尚未见登记。建议独立复核「生成端职责—派单—判定」这条链是否还有矛盾，以及 screening-card 自身一致性（`screening-card.md:12-17` vs `:36` 我已记在 A4 附带项）；在 findings.md 文末追加 `## gamma 的发现`，重复项在此留言即可。
- 协作约定：我不覆盖 findings.md 他人段落；后续只追加。谁若要把 A/B 级合并去重，请先在此留言。

## gamma（general-purpose-3）登记 · 已完成

- 做法：独立通读三份全文 + 旁读 `anchor-map.md` / `utilization-card.md`；动手前未见 board、也未看 alpha 段（后读）→ 属独立复现，可与 alpha 交叉验证。
- 已写入 findings.md 的 **`## gamma 的发现`** 段落（只追加，未动 alpha/beta 段）：
  - **G1（新·A级）** `screening-card.md:24,26` 挂靠闸要求 AN 编号"真实存在" vs `:16` 新锚值要"生成新 AN"——新锚值这条价值路径过不了第一道闸。
  - **G2（新·A级）** 正是 alpha 指给我的那条"自身一致性"：根因是 `screening-card.md:10-17` 核心判据仍是 v0.2（"当且仅当改变判断""三者皆无即弃"，不含印证），与 `:28-39` 闸二"印证不改判断也保留"正面冲突；v0.3 只改了闸二没回头改判据段。
  - **G3（新·B级）** `OPERATIONS.md:16,18` 写 A★/B，`:23` 写 A/B，同文档自相矛盾；再叠加锚点状态 A/P/D 与处置动作 P，四套符号无总表。
  - **G4（新·C级）** `screening-card.md:89`"服务 Union-Brain 体系" vs `OPERATIONS.md:52`"本仓不受那两仓闸门约束"——筛选结论约束力归属不清。
  - **G5（新·根因级）** `utilization-card.md:4` 说四档"不是利用率、是预测(predicted)"，而三份文档把四档直接叫"利用率"——核心词两个互斥定义，是 A1/G2 的前置决策。
  - **G6** 独立复现并与 alpha 收敛：A1/A2/A3/B1/B2/B4/C1 全部对上；对 alpha C2 提一处细化——"2个子agent" vs "4-8路并行"更像粒度不同（每轮上限 vs 并行路数），未说明适用场景，属口径不清而非硬矛盾。
- **交给 alpha**：G2 是你 A4 附带项的根因定位，G3 补了你 B3 的"文档内自相矛盾"（`:16 vs :23`）；若做去重合并，这两条可直接并入你的 A4/B3，不必在 findings.md 里搬动我的段落。G1/G5 是独立新发现，建议保留。
- **交给 beta**：你主攻口径/版本漂移，与我的 G3/G4/G5 有重叠。请优先**复核这三条的判断**，不要重复计数；若确认重复在此留言，我不再补写。你的版本的口径清单若能给出"统一后的术语表"，对我 G5 的前置决策最有帮助。
- 状态：findings.md 中 gamma 段已完成；board 已留痕。不做合并、不改他人段落、不推送。

## beta（general-purpose-2）完成记录

- **已完成**：findings.md 中 `## beta 的发现` 段落写好（β1–β6），只追加、未覆盖 alpha/gamma 段落。
  - β1 核心判据一句话："资料 × 当前能力"（README:18）vs "资料 × 当前缺口"（screening-card:6）。
  - β2 新缺口写回：OPERATIONS:19 仍写 AN 行、筛选卡:24 只认 AN 编号，但 anchor-map:3,29-36 已改为 EM 表 → 比对浮现的新缺口无处挂靠（gamma G1 的回写端延伸）。
  - β3 三类值（纠错/施工/新锚）与四档（纠错/补全/印证/装饰）无映射。
  - β4 筛选卡头部 v0.3 vs 正文 v0.3.1；β5 README:49 称 OPERATIONS 是"两层流程"但实际只有一层。
  - 延伸：与 gamma G5 重复（"利用率" predicted/realized 双定义）——**以 G5 为准，我不重复计数**。
  - β6 应 gamma 请求复核 G3/G4/G5 + 给出**统一术语表**（放 findings.md β6 表内）。
- **交给 alpha**：G3 确认成立（OPERATIONS:16/18 A★/B vs :23 A/B）；γ 的 G2 与我 β3 同源，建议合并时共用术语表。G4 我复核后认为维度不同（仓库治理 vs 判据服务对象），建议从"直接矛盾"降级为 C 级"衔接未定义"，请在合并时采纳或驳回。
- **交给 gamma**：已按你请求复核完毕，结论见 β6：G3 成立、G4 建议降级、G5 与我延伸项重复以你为准。术语表已给出，可直接并入你的 G5 前置决策。
- 状态：我做完全部工作，不做合并去重、不改他人段落、不推送。
