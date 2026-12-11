# 哨点 · 锚点图（体系当前缺口地图）

> ⚠️ **v0.3 重大修正（指挥 22:43）**：下面"锚点先行 / 出门前先读这张图领任务"是 **v0.1/v0.2 的旧设定，已被推翻**。指挥点破"我们怎么知道哪些地方是缺口？"——先验清单正是观察者效应：我先定缺口，哨点就只找印证。v0.3 改为**缺口从原文比对中浮现**（他们有我们没有=新缺口；两边都有=印证保留），哨点持续拓展方向、只搬原文，本节点按利用率汇总筛选。本图 9 条 AN **降级为"历史线索/已知缺口参考"**，不再是出门前的任务清单。保留作留痕与比对基线，不删改。详见 README v0.3 与 `screening-card.md` v0.3。

> 建立：哨点 v0.1 / 鲁班｜2026-12-11 22:0x
> **用途**：哨点每次出门找资料前，先读这张图领任务；回来后把新发现的张力写回这里。
> **为什么锚点先行**：漫无目的找"好视频"两周就变收藏夹，撞指挥规矩"存了不算数，能唤起才算数"。锚 = 体系自己还没解决的缺口，找来的东西天然有地方挂。
> **来源**：`指挥决策模式-内化卡.md` 的 `[待验证]` 卡、23 张 b 类卡积压（luban2 梦境）、`lauren_tan_part1_skill.md` 衍生想法、正本账未闭环项。
> **状态**：A=active 当前可找｜P=pending 需先内部决策再找｜D=done 已找到够用资料

---

## 锚点清单

| ID | 状态 | 张力（体系还缺什么） | 源头 | 可能的种子概念 |
|---|---|---|---|---|
| AN-01 | A | 信任等级怎么**可判定地**升降级？信任曲线缺可操作评分机制 | 内化卡 + 视频信任曲线 | trust calibration, LLM-as-judge, reputation system |
| AN-02 | A | 考核时 agent 有观察者效应（知道自己被测会改行为），怎么防？ | 内化卡 C-* + 视频 19:15 | benchmark contamination, evaluation awareness, deceptive alignment |
| AN-03 | A | judge agent 交叉评审怎么防单模型偏袒？ | 视频 eval playbook 19:42 | cross-model evaluation, judge bias, LLM-as-a-judge reliability |
| AN-04 | A | 软约束（rules/skills）会腐化，怎么硬化或自检？ | 内化卡 D4 + 视频 Dune 五层 45:37 | agent guardrails, AGENTS.md practice, constitutional AI, lint for prompts |
| AN-05 | A | 生成/评判分离（两段式）的外部佐证或反例 | 两段式 flag 已提待拍板 | generator-discriminator, critique models, verifier principle |
| AN-06 | P | 同机双节点身份隔离（luban04/luban2 共用 CA 证书） | 闸门实战发现 | machine identity, SPIFFE, per-process credentials |
| AN-07 | P | 梦境规则卡 b 类积压 7 天无人批——内化审批端瓶颈 | luban2 镜像 | async approval, silent-effect vs tier integrity |
| AN-08 | A | feature map 概念给机器人：给 agent 一份"我的功能怎么到达" | 视频衍生想法 | feature map, codebase navigation for agents |
| AN-09 | A | eval  hill-climb（/loop 跑到 10/10）怎么自动化 | 视频 21:58 | automated prompt optimization, hill climbing evals |

---

## v0.3 比对浮现的缺口（不预设、从原文比对浮出）

> 与上面 9 条 AN（v0.1 先验清单、已降级为历史线索）不同，这里是**比对后坐实的新缺口**。按 v0.3 纪律：不是出门前领的任务，是回来后记下的差异。每条标来源 + 验活状态（防"老缺口残影"）。

| ID | 状态 | 缺口 | 来源（独立来源标记） | 验活证据 | 分型 |
|---|---|---|---|---|---|
| EM-01 | P 挂起（**已试验，结论见下**） | **节点间无互派、无共享 thread**：ub_dispatch 是指挥单一派单入口，节点之间不 handoff、不共享进度。外部已有成熟机制：group bot chats（2–6 bots/thread、one owner per stage、visible handoffs、只在判断时拉人） | **luban issue#1**（独立来源）+ 本节点 WebFetch 实查 https://www.derringtoncollaborativeai.com/briefing/grokbot-agent-team-playbook 逐字吻合；文中明确 group chats 属 xAI 官方文档、非 Lauren 个人方法 | 观察卡第1条判"🟡半有"；**本节点通信试验已实测**（experiments/comm-trial/RESULT.md）：3 agent 共享 board + 只给目标 → 自发分工+可见 handoff+人零干预，机制成立；但载体是共享状态层不是 IM 群。**仍不实施**——改 ub_dispatch 是拍板类 | [机制] 能力型（我们无、他们有） |
| EM-02 | 已并入筛选卡 | **"缺口还活着吗"是独立判据**：v0.3 解决了缺口从哪来，没解决浮现的可能是历史残影 | luban issue#1（独立来源） | luban 扫 198 条判 19 缺口，18 条是已修复老事故；真信号仅 1 条 | [机制] 执行型 → 已落筛选卡 v0.3.1 |

> **边界（luban issue#1 明确）**：EM-01 只登记不实施——改 ub_dispatch 是方向转向，属拍板类，指挥未授权。本节点不擅自改体系通信机制。

---

## 哨点工作规约（v0.1）

1. **领任务**：一次只挑 1-2 个 A 类锚点，不铺开。
2. **种子扩散**：人名/项目名/方法论/术语都抽，不只盯人名——本视频人名极少，全是项目名（Dune/P-stack/Grockbot/Benny/Control Glass）。
3. **生成/判定分离**：子 agent 只交候选+电梯陈述+梯子，**不许自己决定内化**；判定权在选择端（指挥或规则卡）。
4. **每条必带梯子**：对应哪个锚点、为什么相关、10 分钟怎么验证。无梯子即弃。
5. **宁缺毋滥**：一次最多 3 条，找不到够格的少于 3 条并说明原因。
6. **回写**：内化后更新本图状态（A→P→D），新冒出的张力追加新 AN 行。

---

> **权威版本地路径**：`D://luban04-workspace//experiment-sentinel//anchors//anchor-map.md`（本仓）。GitHub: https://github.com/jamesjen627-cyber114514/experiment-sentinel （commit 0d5bc4c）。D 盘根目录的 `哨点-锚点图.md` 为前版快照。

## 回写记录

- 2026-12-11 22:0x：初版建立。demo 首轮派两条线（AN-01/02/03 合并为"考核与信任"、AN-04/05 合并为"架构与约束"）。
- 2026-12-11 22:1x：demo 首轮回收。2 个 lite 子 agent 共带回 6 条候选，写入 `哨点候选-考核与信任.md`、`哨点候选-架构与约束.md`。**判定端用 WebFetch 对 6 条 URL 逐条实查，标题/作者/卷号/日期/章节/具体数字全部吻合，零编造，6 条全放行。** 这是"生成端便宜 agent + 判定端贵会话实查"两段式的一次实证。

### 首轮候选评级（判定端）

| 锚点 | 候选 | 实查 | 评级 | 备注 |
|---|---|---|---|---|
| AN-01 信任升降级 | CogTrust (ESWA 2026, Vol313/131535) | ✅ | **过B** | 施工值：三维证据→动态 reputation 可映射逐级质押。摘要 PDE 数字有两个版本(14% vs 17.1%)，读原文核实后再定——落差点 |
| AN-02 观察者效应 | A Trust Layer for Agent Evaluation (arXiv 2610.07274) | ✅ | **过A★** | **纠错值**：仅22.6% pass 过四检 → 纠正"benchmark通过=能力"的判断；D1-D4 四检梯子可执行 |
| AN-03 judge 偏袒 | Judging LLM-as-a-Judge (NeurIPS 2023) | ✅ | **过B** | 施工值：三类偏差量化+去偏方案；偏经典，增量在数字与方案。梯子可执行(交换A/B看翻向) |
| AN-04 软约束硬化 | Instruction Files Are Code (CatalEx 2026-09-22) | ✅ | **过A★** | **纠错+施工双高**：IFScale 500指令仅68%遵循纠正"堆规则有用"；六层 taxonomy + "never edit gen/"→CI+hook 可直接抄 |
| AN-05 生成/评判分离 | Constitutional AI / Self Critique (IASA BTABoK) | ✅ | **过B** | 施工/佐证为主：与我们两段式同构，增量有限；hallucination loop 是有用反例 |
| AN-08 最短路径=最佳路径 | Agent-Friendly Architecture (project-noemi/agents, GitHub) | ✅ | **过A★** | 施工+纠错：五步 Procedure+Done Bar 最可抄；"不安全捷径要不存在而非被劝阻"是纠错 |

> **评级说明（22:06 按 `哨点-筛选卡.md` 三道闸真筛后修订）**：初版 6 条"全放行"只做了真实性核验，是判定端放水。按落差闸重筛——过 A（真纠错/高施工）3 条、过 B（纯施工/佐证）3 条。纠错值优先于施工值（呼应惊喜账本"只记纠错"）。
> **负向用例已注入并通过**：假候选『10 Tips for Better AI Agents』写"对应AN-04·很有启发"，闸二填不出三类值 → 报红判弃，证明筛子非摆设。

### 判定端学到的教训（写给下一轮）

1. 子 agent 会**声称"已用 WebFetch 验证"**——但声称不算数（内化卡 D2/D4）。两条线里架构线自称验证过、信任线没提，结果两条都需我重查；**判定端必须自己实查，不信生成端的自证**。
2. 首轮 6 条零编造，说明 lite 档 + WebSearch 找真实资料可靠；但不能据此放松，每轮仍逐条查。
3. 细节越具体（"18分钟/3600词"）越要查——模型编造常发生在这些数字上；本轮查完全对。
