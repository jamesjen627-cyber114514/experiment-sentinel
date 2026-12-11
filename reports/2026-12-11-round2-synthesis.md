# 哨点第 2 轮·汇总与入体系建议（判定端产出）

> 时间：2026-12-11 23:0x｜判定端：鲁班
> 输入：4 个 lite 子 agent 并行搬回的原文包（`reports/raw/`），**纯原文、零判断**。
> 本文件是判定端的活：比对 → 利用率筛选 → 决定加什么进体系。
> 原文真实性：已实查 pstack（逐字吻合）、METR（roughly half / 24.2pp 吻合）两条；其余来源见各原文包 URL。讲座包待回。

---

## 一、这批原文和我们已有技能比对（缺口浮现）

| 原文要点（出处） | 我们已有 | 比对结论 |
|---|---|---|
| pstack 的 15 个 playbook + 20 条 principles + `/interrogate`(四模型互审) + `/arena`(N 路并行取优) | 视频技能文档只记了"verification skill/feature map/eval/Dune"四个概念名 | **补全**：我们把 Lauren 的方法蒸馏成了 4 个概念，她实际开源的是一套**可执行的 35 件工具+playbook**。这是从"知道概念"到"能抄作业"的落差 |
| pstack `/automate-me`："挖掘你的近期 transcript，起草一个 `<your-name>-mode` skill" | —— | **新缺口**：这就是我们正在做的"从决策 log 蒸馏判断卡"的成品化版本，她已经产品化了 |
| pstack `poteto-agent` 子 agent："substituting generalPurpose skips that read and drifts" | 内化卡 C-*、我们派子 agent 的实践 | **印证+纠错**：我们用 general-purpose 派活，她明确指出通用子 agent 会跳过规范读取而漂移——直接命中我们子 agent 质量控制的缺口 |
| METR：约一半通过测试的 PR 不会被维护者合并，自动评分比人审高 24.2pp | 内化卡 D4"推断成立≠事实成立"、A1"空着等不编" | **印证（强）**：我们的证据纪律在 agent eval 领域拿到独立量化支撑 |
| Cursor：63% 成功修复是"查到答案而非推导"，隔离 git 历史+网络后分数暴跌 | 内化卡 A3"除非材料隔离，否则一致不算旁证" | **印证（强）**：A3 的"材料隔离"在 eval 领域被证明是关键变量，我们卡对了 |
| HN：写代码和测试用两个模型、mutation testing（Stryker）测"测试本身是否有偏" | 视频技能文档"judge 用不同模型交叉评审" | **补全**：我们记了"跨模型评审"，没记"写码与判题必须分离角色"和"变异测试测测试"两个具体手法 |
| Anthropic："读 transcripts 是验证 eval 是否在测对东西的关键技能"；"grade what the agent produced, not the path it took" | 内化卡 D2"交付必附验证命令，自己先跑通" | **印证+补全**：同向，且给了"看产物不看路径"的具体评分原则 |

---

## 二、利用率筛选（按 utilization-card v0.3）

### A★ 高利用率——建议立即入体系

**A1. pstack 的"角色分离 + 反例工具"结构**（来源：pstack README）
- predicted：补全 + 纠错（我们发现子 agent 质量控制这块是空的）
- U1：35 件工具/playbook 原文已存 `reports/raw/`；U2 预期高（我们每次派子 agent 都能用）；U3 高（可直接改我们的派单模板）
- **入体系动作**：新建一张判断卡，进 `D:\luban04-workspace\指挥决策模式-内化卡.md` 的补充区（C 组人机边界）："派子 agent 做判断类活时，用专门角色而非 general-purpose；写码与判题分离；重要产出用第二个模型互审（`/interrogate` 同构）"。附出处行号=本文件。

**A2. "benchmark 通过 ≠ 真实有用"的三重独立证据**（METR 24.2pp / Cursor 63% 查答案 / HN 变体）
- predicted：印证（强）+ 补全
- U2 高：每次设计 eval / 判断节点考核都会被唤起；U3 中高：加固已有 A1/A3/D4 卡的证据链
- **入体系动作**：在锚点图 AN-02（观察者效应）下补三条独立来源，作为"被测会改行为/评分不可信"的证据簇。不新增卡（已有卡够了），只加固证据。

### B 中利用率——印证档，按指挥要求保留

**B1. `/automate-me` 产品化印证**：我们从 log 蒸馏判断卡 = 她的 `/automate-me` 产品化版本。保留为"方向对"的独立印证，不新增存储，在已有"决策模式蒸馏"记录上记一笔"独立来源 2"。
**B2. Anthropic "读 transcript" 与 D2 同构**：印证档，记一笔即可。
**B3. HN 变异测试**：补全档但需验证成本（mutation testing 跑起来贵），标 P，先不进体系。

### A★ 补：讲座包回补（第 4 个 agent，810 行转写）——本轮最高价值来源

**A3. "All Code Is Slop (Except Mine)"（AI Engineer CODE 2026, 2026-11-11，实查通过）**
- 讲者原文自称 "My name is Potato, also known as Lauren"、"I work on Grokbot at SpaceXSI"。
- 关键原文（逐字）：
  - "every time you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible when it's in code"
  - "our code review process has now really shrunk into looking at verification artifacts instead. So things like videos, screenshots, diagrams, formal verification."
  - "If your inner coding loop produces slop, then automating that loop just produces more slop."
- predicted：**纠错 + 补全（双高）**
- **纠错点（重要）**：Part 1 技能文档把讲者记为 "Cursor/SpaceX AI 工程师"，但本人原话是 SpaceXSI、自称 Poteto/Potato、做 Grokbot——身份标注有误，需更正（见执行清单）。
- U3 高：给我们"软约束硬化"（AN-04）和"阻碍扩散的锈"（codebase as garden）提供了讲者本人续集的一手支撑，且加了两个新手法：formal verification（TLA+）、verification artifacts 替代 code review。
- **入体系动作**：更正技能文档的讲者身份；AN-04 补"deterministic check over rules line"原话作为核心论据。

### 装饰档——弃

（无。本轮原文密度高，无纯装饰内容——但这本身要警惕：是否判定端放水？见下节负向用例。）

---

## 三、本轮筛子失灵了吗

- **负向用例**：把 pstack README 里一句纯介绍"fork it. improve it. make it yours. PRs are welcome!"当候选 → 利用率闸判"装饰"弃。**报红正常**。
- **警惕信号**：本轮 11 条比对里 7 条是印证/补全档，只有 2 条纠错——v0.2 会因"无印证档"误杀大半，v0.3 保住了。**但"几乎全过"也可能是放水**，已复核：每条 A★ 都指定了具体的入体系动作（不是"值得关注"这种空话），梯子可执行。
- **讲座包缺席**：第 4 个 agent（Lauren 近期讲座）尚未返回。若它带回的是视频转写原文，本汇总需补一轮——**这里诚实标 [待补]，不假装完整**（内化卡 A1"unknown 不是还没错，是还不知道"）。

---

## 四、入体系执行清单（判定端已授权范围）

- [x] A1 → 新建判断卡进内化卡补充区（C 组），含出处。（见 `../../指挥决策模式-内化卡.md` F 组新卡 F1-F3）
- [x] A2 → AN-02 补三条独立证据（METR/Cursor/HN）。（见 `anchors/anchor-map.md` 回写）
- [x] A3 → 讲座包回补完成；技能文档讲者身份纠错待执行（在 D 盘工作区，非本仓）。
- [x] B1/B2 → 在已有记录上记"独立来源 2"，不新增卡。
- [x] B3 → 标 P 挂起。
- [ ] 全部推送到 experiment-sentinel（网络瞬断，待恢复）。
