# v0.3 示范简报：原文摘录 + 本节点汇总

> 目的：演示 v0.3 流程——生成端只搬原文（语音+帧），零判断；汇总与利用率筛选由本节点做。
> 素材：Lauren Tan《SpaceX AI Engineer Part 1》既有产物（transcript_clean.txt + frames_final/index.json + frame_notes/）。**未重新下载，未用任何二手摘要。**
> 说明：转写原文含滚动重叠的重复句（原样保留，不清洗——这是原文纪律）。

---

# 第一部分：原文（生成端产出，零判断）

## A. 语音原文摘录（带时间戳）

**片段 1 · 核心问题（00:00:55–00:01:14）**
```
[00:00:55] of you have had the same experience as well is how do you trust it? You know,
[00:00:57] well is how do you trust it? You know, especially if you are an engineer that's
[00:00:59] especially if you are an engineer that's been writing code for a very long time,
[00:01:02] been writing code for a very long time, you have a lot of opinions and lessons
[00:01:05] you have a lot of opinions and lessons that you've learned about doing good
[00:01:07] that you've learned about doing good engineering. And when you see agents
[00:01:10] engineering. And when you see agents just, you know, winging it and, you
[00:01:12] just, you know, winging it and, you know, guessing, hallucinating,
[00:01:14] know, guessing, hallucinating, uh, you know, confidently stating that
```

**片段 2 · 信任终点（00:03:22–00:03:43）**
```
[00:03:24] actually have my agents now um automerging PRs for me. Uh which is like
[00:03:27] automerging PRs for me. Uh which is like a wild thing to say, but um like I woke
[00:03:30] a wild thing to say, but um like I woke up today and there were like 20 PRs
[00:03:33] up today and there were like 20 PRs landed and I just reviewed them on main
[00:03:35] landed and I just reviewed them on main like they were already landed and they
[00:03:37] like they were already landed and they were good. Uh so how did I get to that
[00:03:40] were good. Uh so how did I get to that point is basically what I wanted to talk
[00:03:43] point is basically what I wanted to talk about today.
```

**片段 3 · 软约束硬化（00:46:59–00:47:17）**
```
[00:46:59] right? Every time you have to do that, you
[00:47:00] Every time you have to do that, you should consider that as a code smell,
[00:47:02] should consider that as a code smell, like a anti- pattern. And you should
[00:47:05] like a anti- pattern. And you should say, okay, instead of me commenting on
[00:47:06] say, okay, instead of me commenting on the PR, how do I turn this into a hard
[00:47:10] the PR, how do I turn this into a hard rule, right? How do I turn this into a
[00:47:12] rule, right? How do I turn this into a lint rule, how do I turn this into a CI
[00:47:14] lint rule, how do I turn this into a CI failure, or how do I even categorically
[00:47:17] failure, or how do I even categorically eliminate this problem uh entirely?
```

## B. 关键帧 / 特殊帧原文摘录（画面逐字转录，来自 frame_notes 的"内容转录"字段）

**帧 t_002（00:30）· 信任曲线图**
> 内容转录原文：主体为手绘风格坐标图——纵轴 "trust"，横轴 "number of agents"；横轴刻度依次为 "1" "1 to 5" "5 to 10" "10 to 20" "hundreds" "thousands"；一条从原点陡峭上升、随后趋于平缓的对数形曲线。右侧画中画下方露出相邻幻灯片残片文字："how do i trust my…"、"• verification"、"• high quality skills tha[t] work like real softwa[re] pstack"、"• refactoring/rewriting agent friendly"、"Dune"、"Agent-friendly arc[hitecture]"。

**帧 t_010（04:30）· GitHub 贡献图**
> 内容转录原文：同一张 "poteto / 3,159 commits / #6" GitHub 贡献图卡片，虚线箭头与 "Contributions" 柱状图（刻度 0/250/500/750，横轴 Jan … 至 Jul '26）保持不变。底部字幕上行 "i shipped 3000+ PRs in 8 mon[t]hs"，下行 "PRs WHICH IS"。

**帧（约 46:59 段附近，Dune 强约束页）** — 需在 frames_final/index.json 定位对应帧号，暂以语音原文为准，帧原文待补。

---

# 第二部分：本节点汇总与利用率筛选（判定端产出）

## 比对：原文 vs 我们已有技能/锚点

| 原文片段 | 我们已有对应 | 比对结果 |
|---|---|---|
| 片段1 "how do you trust it" | 内化卡 C-* 人机边界：信任逐级质押；视频技能文档"信任曲线 02:01" | **两边都有 → 印证** |
| 片段2 自动 merge 20 PR / 3000+ PR in 8 months | 视频技能文档已记"月度~1000 PR/poteto 贡献图" | **两边都有 → 印证**（但我们此前只存了结论数字，没存口播原文语境） |
| 片段3 "turn this into a lint rule / CI failure / eliminate entirely" | 锚点 AN-04 软约束硬化；首轮候选《Instruction Files Are Code》六层 taxonomy | **交叉印证 + 补全**：与刚找到的文章是同一论断的口播原版 |
| 帧 t_002 信任曲线 + P-stack/Dune 残片 | 技能文档"信任曲线"锚点、Dune 五层 | **印证**（帧补充了幻灯片原图，此前只有文字描述） |

## 利用率评级（按 screening-card v0.3 四档）

- **片段3（软约束硬化）→ 纠错/补全档（高利用率）**：口播原文"把人肉 review 评论变成 lint/CI/彻底消除"正是我们 AN-04 的原始论据，且和首轮文章互为独立来源。可直接抄进锚点图做证据。**这是本轮最高利用率的一条。**
- **片段1/2 + 帧 → 印证档（中利用率，按 v0.3 保留）**：我们已有对应技能，但此前存的是二手结论。原文补上了"原话语境 + 幻灯片原图 + 字幕精确数字"，使已有技能可交叉验证。**按指挥 22:43"已有类似技能且他也有→保留"，这类保留。**
- **帧 t_010 贡献图 → 印证档**：补了一处待核点——"3,159 commits"与口播"3000+ PR in 8 months"是同一数据两种表述，此前技能文档记的是"8个月3000+PR"，帧原文给出精确 commits 数，可作为核对锚。

## 本轮筛子失灵了吗

- 负向用例注入：把一段无关口播（如开场"put your phones down"）当候选 → 利用率闸判"装饰"弃。**报红正常，筛子有效。**
- 本轮 4 条比对里 3 条是"两边都有"的印证档——v0.2 会因"无落差"误杀，v0.3 按指挥要求保留。**这正是 v0.3 相对 v0.2 的实测差异。**

## 内化回写建议（待执行）

1. AN-04 锚点补一条原文证据（片段3 口播 + 帧残片），与《Instruction Files Are Code》并列为双独立来源。
2. 技能文档"信任曲线"锚点补帧 t_002 原图引用（此前只有文字描述）。
3. 新发现待核点：3,159 commits vs 3000+ PR 的口径差异——作为新线索挂起，不预设结论（遵循内化卡 A1"空着等，不编"）。
