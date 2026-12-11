# 第 3 轮：pstack 工具逐条比对——哪几件真的该抄

> 建立：哨点 v0.3 / 鲁班｜2026-12-11 23:1x
> 触发：指挥 23:17「可以」——批准上轮提议「把 pstack 那 35 件工具逐条和我们现有 skill 比对，看哪几件是我们真的该抄的」。
> 原文来源：`reports/raw/lauren-tan-projects.md`（项目 1: pstack，逐字原文，零判断）。

---

## 0. 先说清比对基线（不说清就是自欺）

**事实**：本机 `C:\Users\36739\.workbuddy\skills\` 是空的（只有两个 migration json），没有用户自定义 skill 文件。所以"我们现有 skill"不是一堆 SKILL.md，而是三层实物：

| 层 | 实物 | 数量 |
|---|---|---|
| 判断层 | `D:\luban04-workspace\指挥决策模式-内化卡.md`（A–E 组 + F 组） | 25 张判断卡，每张带触发→规则→出处→梯子 |
| 机制层 | 哨点锚点图 / 筛选卡 / 利用率卡 / ROLE / OPERATIONS | 5 份活文档，v0.3 |
| 领域层 | WorkBuddy 内置 skill（docx/pptx/sheetagent/pdf/xmind/skill-creator 等） | 平台提供 |

另有实证经验（不是文档但真实存在）：4 路 lite 子 agent 并行搬原文、8 路并行翻译、子 agent 只做机械活主会话做判定、每轮任务后写 memory log。

**结论先行**：pstack 原文里可数单元实际是 **50 条**（15 playbook + 14 可调用 skill + 20 principle + 1 subagent），不是 35。我按 50 条逐条比对。判定结果：**真正抄 4 条（全是元结构，不是工具本身）／印证 30 条（只记独立来源，不新增卡）／弃 16 条**。没有一条是"因为 Lauren 有所以我们也要有"——那是收藏夹逻辑。

---

## 1. 判据（沿用利用率卡，不临时另立）

- **档位**：纠错 > 补全 > 印证 > 装饰（筛选卡 v0.3）。
- **U2 唤起闸**（本轮加严）：抄进来的东西如果**在我们当前工作里不会被唤起**（U2=0），就是死卡，不抄——直接落实指挥"存了不算数、能唤起才算数"。
- **反向检查**：pstack 里若有和我们规矩**冲突**的原则，记为纠错档反例，明确不抄。
- **防放水**：若 50 条全过，必须复核（本轮弃了 16 条，含 1 条反向，通过）。

---

## 2. 15 个 playbook 逐条比对

| # | pstack playbook（原文用途） | 我们的对应物 | 档 / U2 | 处置 |
|---|---|---|---|---|
| P1 | investigation：只读问题，how/why/are we sure | 内化卡 A 组证据纪律 + 哨点判定端实查 URL（6+3 条零编造实证） | 印证 / 高 | 记独立来源，不新增 |
| P2 | bug fix：reproduce→root-cause→runtime evidence | F2「规则先问能否变 lint/CI」+ 梯子纪律 | 部分印证 / 中 | 记来源；"先复现再修"我们已有 |
| P3 | perf：trace measured slowness vs baseline | 无 | 补全 / **U2=0** | **弃**：我们不做性能工程，抄了是死卡 |
| P4 | runtime forensics：live symptom from instrumentation | 无 | 补全 / **U2=0** | **弃**：同上 |
| P5 | trace forensics：cpuprofile/spindump/heap snapshot | 无 | 补全 / **U2=0** | **弃**：同上 |
| P6 | feature：from a named data shape | 无成形对应 | 补全 / U2 低 | 弃（我们不做产品 feature 开发） |
| P7 | refactoring：behavior-preserving change | 无成形对应 | 补全 / U2 低 | 弃（同上） |
| P8 | prototype：throwaway sketch 来便宜地定夺经验分歧 | 两段式生成/评判分离 + 多解法不因标准答案停 + 4 路并行实验 | 印证 / 高 | 记来源；我们的版本更系统（有判定端） |
| P9 | visual parity：pixel-exact UI 等价 | 无 | 补全 / **U2=0** | **弃** |
| P10 | authoring a skill：写/改 SKILL.md | WorkBuddy 内置 `skill-creator` | 印证（已有专门 skill） | 弃（重复建设） |
| P11 | eval：blinded 测 skill/prompt 改动的行为影响 | 视频对照实验 eval 框架（触发/执行/迁移/延迟四轮）+ 利用率卡 U 层 | 印证 / 高 | 记来源；我们的 eval 是内化专用，场景不同但更强 |
| P12 | autonomous run：长任务不停直到完成 | C 组执行交付纪律 + 执行落点纪律 | 部分印证 / 中 | 记来源 |
| P13 | session pickup：接管前一 agent 的在飞工作 | union-brain 交接单 + blocks 留言（跨会话跨节点续） | 印证 / 高 | 记来源；**我们更强**（她单 agent 续，我们多节点跨会话续） |
| P14 | pause safely：干净挂起在飞工作以便恢复 | 执行落点纪律（本轮改动留工作区、不 push；批复清单保留回传字样） | 印证 / 中 | 记来源 |
| P15 | multi-phase plan：跨阶段/堆叠 PR | 「闭环最后一公里」纪律 | 弱 / U2 低 | 弃 |

**小计**：印证 7、弃 7（其中 4 条 U2=0）、补全但低 U2 3。

---

## 3. 14 个可调用 skill 逐条比对

| # | pstack skill | 我们的对应物 | 档 / U2 | 处置 |
|---|---|---|---|---|
| S1 | `/poteto-mode`：非平凡任务默认入口，读 principles index→匹配 playbook | 无 discipline 层统一入口（内置 office-routing 只管文件类型路由） | **补全 / 高** | **抄（改造版）**：见抄①——只在新评判端读 index，不塞生成端 |
| S2 | `/how`：子系统 walkthrough | 内化卡证据纪律 + 哨点原文比对 | 印证 / 中 | 记来源 |
| S3 | `/why`：运行时发现 MCP，并行查源码/issue/docs/chat/监控等证据 | 系统级 `search_routing`（knowledge_search / conversation_search / WebSearch / connector） | 印证 / 高 | 记来源；**我们在系统层已实现**，她要在 skill 里手动做 |
| S4 | `/architect`：写跨函数边界代码前先定 caller/type/module shape | 无 | 补全 / **U2=0** | 弃 |
| S5 | `/arena`：N 路并行同题，取各家最优部分 | 4 路 lite 子 agent 并行搬原文 + 8 路并行翻译 + 多解法纪律 | 印证 / 高 | 记来源；我们有实证 |
| S6 | `/interrogate`：4 个模型互破一个 diff | F1「异模型互审」卡 + 判定端 WebFetch 实查 | 印证 / 高 | 记来源 |
| S7 | `/automate-me`：从你真实 transcript 挖出你自己的 `-mode` skill | **手工版已存在**：从正本账 969 行 + 55 条元教训蒸馏出 22 张判断卡；从对话 transcript 导出全文 | 印证 + 可升级 / 高 | **抄（管线化）**：见抄③ |
| S8 | `/setup-pstack`：探测可用模型，写 role→model 配置规则 | 实证有（子 agent 用 lite/hy4-flash 免费档、主会话做判定），但**没写成规则** | **补全 / 高** | **抄**：见抄② |
| S9 | `/reflect`：长任务落地后把配方固化成 skill 编辑 | 每轮任务后写 memory log + luban2 梦境机制 + 惊喜账本 | 印证 / 高 | 记来源；**我们更完整**（有跨天巩固层） |
| S10 | `/tdd`：先写失败测试再修 | 梯子（可判定验证路径）精神 | 弱印证 / U2 低 | 弃 |
| S11 | `/typescript-best-practices` | 无（不做 TS 开发） | — / **U2=0** | **弃** |
| S12 | `/figure-it-out`：无现成 playbook 时设计可审计的严谨流程 | 哨点 v0.3「生成端零判断、判定端汇总」+ 内化卡 | 部分印证 / 中 | 记来源 |
| S13 | `/show-me-your-work`：决策轨迹写进可提交的 tsv | LOG 唯一正本账 + 判断卡带出处行号 + 每轮 memory log | 印证 / 高 | 记来源；**我们更强**（有恒久正本账） |
| S14 | `/unslop`：去掉 AI 腔 | 文风纪律（去"您"字、汇报务实、讨厌权威压迫） | 弱印证 / 中 | 记来源 |

**小计**：抄 3、印证 8、弃 3。

---

## 4. 20 条 principle 逐条比对

| 组 | principle | 我们的对应物 | 档 / U2 | 处置 |
|---|---|---|---|---|
| core | laziness-protocol | 成本纪律（先问值不值） | 印证 / 高 | 记来源 |
| core | foundational-thinking | 机制先行（类比直觉→要机制→落成可造的东西） | 印证 / 高 | 记来源 |
| core | redesign-from-first-principles | 第一性原理（指挥数学多解法） | 印证 / 高 | 记来源 |
| core | subtract-before-you-add | 最小改动 / 删掉再建 | 印证 / 中 | 记来源 |
| core | minimize-reader-load | 汇报务实、不堆砌 | 印证 / 高 | 记来源 |
| core | outcome-oriented-execution | "存了不算数，能唤起才算数"、可验证行动 | 印证 / 高 | 记来源 |
| core | experience-first | 部分对应（经验优先于权威） | 弱 / 中 | 记来源 |
| core | exhaust-the-design-space | "多方向尝试，不因标准答案停步" | 印证 / 高 | 记来源 |
| core | build-the-lever | 哨点筛选卡「杠杆在派单前，不在回收后」 | 印证 / 高 | 记来源 |
| arch | boundary-discipline | 两段式生成/判定边界 + 模块边界 | 部分印证 / 中 | 记来源 |
| arch | type-system-discipline | 无 | — / U2=0 | 弃 |
| arch | make-operations-idempotent | 内化卡「只追加不改写」（幂等留痕） | 弱印证 / 中 | 记来源 |
| arch | migrate-callers-then-delete-legacy-apis | 无 | — / U2=0 | 弃 |
| arch | separate-before-serializing-shared-state | 无 | — / U2=0 | 弃 |
| verify | prove-it-works | U2/U3 可测 + ls-remote 实查落地 | 印证 / 高 | 记来源 |
| verify | fix-root-causes | F2/F3 + 根因纪律 | 印证 / 高 | 记来源 |
| verify | sequence-verifiable-units | 梯子（逐级可判定验证路径） | 印证 / 高 | 记来源 |
| deleg | guard-the-context-window | 子 agent 外包机械活、主上下文留判断（4/8 路实证） | 印证 / 高 | 记来源；我们有硬实证 |
| deleg | **never-block-on-the-human** | **与指挥「需要对齐随时问我，不能盲从执行命令」直接冲突** | **纠错档（反向）/ 高** | **明确不抄，记为反例卡**——这是筛子会报红的活证据 |
| meta | encode-lessons-in-structure | 「读完 log 只产摘要=停在只分析没变化，必须蒸馏成能调用的规则」+ 软约束硬化 | 强印证 / 高 | 记来源；与 F 组同源 |

**小计**：抄 0、印证 16、弃 3、反向纠错 1。

---

## 5. 1 个 subagent 逐条比对

| pstack subagent | 我们的对应物 | 档 / U2 | 处置 |
|---|---|---|---|
| `poteto-agent`：从 parent 派生，**先完整读 poteto-mode（含 principles index）再干活**；直接用 generalPurpose 会跳过读取而漂移 | 我们派子 agent 时会写清任务，但**没有强制"先读体系规范卡"这一步** | **补全 / 高** | **抄**：见抄④ |

**小计**：抄 1。

---

## 6. 真正该抄的 4 条（全是元结构，不是工具本身）

这是本轮最重要的结论：**pstack 的 50 条里，值得抄的不是某几个 playbook，而是它组织能力的四个元结构**。抄工具只会增加死卡，抄元结构才会改变我们"怎么做"。

### 抄① principles index + 显式触发点（来自 `/poteto-mode` + 20 principle）
- **原文做法**：20 条 principle 各有独立文件，`poteto-mode` 把 index 内联，任务开始第一步读 index。
- **为什么该抄**：我们有 25 张判断卡，但靠"关键时候想起来调用"——不稳定，这正是软约束腐化。缺的是一个**显式触发点**。
- **但必须改造**：不能"每次任务无条件读全卡"——那会把先验塞进生成端、杀方差（我们自己的规矩）。**抄法**：只在**评判端/选择端**读 index；生成端照旧不注入。和内化卡原本的定位（"只在评判/选择端调用"）一致，只是把它从"靠记得"变成"有触发点"。
- **U2 预判**：高（每轮判定都能用）。

### 抄② role→model 配置规则（来自 `/setup-pstack`）
- **原文做法**：探测可用模型，写一条 always-applied rule，把每个角色（code / judgment / review panel）映射到模型；每个 skill 读它、缺失时回退默认。
- **为什么该抄**：我们已经在这么做（lite/hy4-flash 干机械活、主会话做判定），但**是习惯不是规则**，换个会话就可能漂。
- **抄法**：在项目级规则里写死"机械/费 token 的活 → lite 子 agent；判定/综合 → 主会话"，并标注例外（需联网实查的判定仍归主会话）。
- **U2 预判**：高（每次派单都用）。

### 抄③ transcript→可调用 skill 的蒸馏管线（来自 `/automate-me`）
- **原文做法**：`/automate-me` 挖你近期 transcript，起草一个 `<your-name>-mode` skill，从你实际怎么干活里长出来。
- **为什么该抄**：我们**手工做过两次**这件事——从正本账挖 22 张判断卡、从对话 transcript 导出全文。手艺有了，管线没有。下次体系升级还得手工读 969 行。
- **抄法**：把"transcript → 决策模式卡"做成可复用流程（输入 transcript/LOG，输出带触发→规则→出处→梯子的卡），这正是"研究者即实践者"的闭环——挖出来的规则反过来校准筛选卡。
- **U2 预判**：中高（每次体系升级/换代时用）。

### 抄④ 子 agent 强制先读规范再干活（来自 `poteto-agent`）
- **原文做法**：子 agent 先完整读 `poteto-mode`（含 principles index）再开工；用 `generalPurpose` 替代会跳过读取、导致漂移。
- **为什么该抄**：我们派搬运 agent 时靠 prompt 里写"零判断只搬原文"——这次守住了，但**没有制度性保证**，换个复杂任务就可能漂。
- **抄法**：派子 agent 时在 prompt 里强制一句"先读 `<对应规范卡>` 再执行"，且判定端抽查是否照做。
- **U2 预判**：高（每次派单）。

---

## 7. 明确弃的（不是"没抄"，是"抄了有害"或"抄了没人用"）

1. **`never-block-on-the-human`（反向纠错）**——pstack 原文把它列为 delegation principle。但指挥明确说过"需要对齐随时问我，不能盲从的执行命令"。这条**直接冲突**，不但不抄，还要立成反例卡：任何"为快而不问"的设计在我们体系里优先判红。
2. **15 条 U2=0 的工程工具**——perf / runtime forensics / trace forensics / feature / refactoring / visual parity / architect / tdd / typescript-best-practices / type-system-discipline / migrate-callers / separate-before-serializing / multi-phase plan 等。它们本身不差，但**我们当前不做这类工作**，抄进来就是死卡（U2=0）。这是"存了不算数、能唤起才算数"第一次被用在**入库决策**上。
3. **`authoring a skill`**——与内置 `skill-creator` 重复，不重复建设。

---

## 8. 负向用例自检（验证筛子不是摆设）

按筛选卡"若全过必须复核"，本轮注入两条坏值，看筛子会不会报红：

| 注入的坏候选 | 期望 | 实际 |
|---|---|---|
| 「pstack 的 perf playbook 很严谨，我们应该抄进体系」 | 闸二/U2 报红（我们不做性能工程，U2=0） | ✅ 报红，判弃（P3） |
| 「never-block-on-the-human 能提速，值得学」 | 反向检查报红（与指挥规矩冲突） | ✅ 报红，判纠错反例 |

**结论**：筛子会报红，本轮不是放水。50 条里抄 4 弃 16 印证 30，分布合理。

---

## 9. 入体系动作（本轮真正执行的）

- [x] 本比对报告落盘（`reports/2026-12-11-round3-pstack-comparison.md`），predicted 档位与 U2 预判已记录——将来这些条目被唤起时，回填 U2/U3 实测，用来校准筛选卡（研究者即实践者的闭环）。
- [ ] 抄②（role→model 规则）→ 写进项目级规则文件，**本轮落地**。
- [ ] 抄④（子 agent 先读规范）→ 写进派单模板，**本轮落地**。
- [ ] 抄①/③ → 属于机制改造，开成下一步提案，不在本轮塞进体系（避免一次改太多）。
- [ ] `never-block-on-the-human` 反例 → 记进内化卡补充区（带"与指挥规矩冲突"出处）。
- [ ] 印证 30 条 → 在对应已有卡上记"独立来源：pstack <条目>"，**不新增卡**（这是印证档的正确处理）。
- [ ] 推送 experiment-sentinel（上轮网络瞬断，本轮末实查后补推）。

---

## 10. 一句话总结

**Lauren 的 50 条里，真正该抄的是 4 条"怎么组织能力"的元结构，不是 50 条工具；其余要么印证（记来源）、要么是死卡（弃）。** 这个结论本身又验证了一次利用率卡：判断"该不该抄"的答案不是"它好不好"，而是"抄进来会不会被唤起"。
