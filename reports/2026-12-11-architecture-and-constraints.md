# 哨点候选 · 架构与约束（3 条）

## 候选 1｜Instruction Files Are Code: Writing AGENTS.md Agents Actually Follow
- URL：https://blog.catalex.co/instruction-files-are-code
- 来源：CatalEx Engineering 官方博客（2026-09-22）
- 【对应张力】缺口 1（软约束会腐化 → 如何硬化/自检）。
- 【一句话为什么相关】它把"软约束硬化"写成了一套可执行分层：每条能被代码判定的规则降级为 lint/Semgrep/test/CI，"绝不能做的动作"交给 hook 硬拦，并引用 IFScale 基准（500 条指令时最强模型仅 68% 遵循率）证明 prose 堆叠必然失效，还给出"prompt-audit + CI 检查根文件大小/链接/paths glob"的规范自检清单——几乎是我们"软→硬"路径的现成施工图。
- 【验证梯子】10 分钟跳读两处即可定夺：①直接拉到 "The taxonomy: where each instruction belongs" 表格，看它把规则分成 root/模块/path-rule/skill/lint/hook 六层，对照我们现有 rules/skills 能否一一归位；②看 "A worked example" 的 Before/After，"never edit gen/" 如何从第 640 行文字变成 CI+hook——若这两处能直接套用，就值得全读。
- 【成本量级】文章标注 18 分钟阅读，约 3600–4500 英文词（含表格与清单，实际跳读 10 分钟够）。

## 候选 2｜Constitutional AI / Self Critique（BTABoK 模式条目）
- URL：https://www.iasaglobal.org/browse/btabok/3.2/core-site/article/constitutional-ai-self-critique
- 来源：IASA Global · BTABoK（业务技术知识体系）模式库条目
- 【对应张力】缺口 2（生成/评判分离、constitution/critique 的佐证与反例）。
- 【一句话为什么相关】它明确写出"Generation vs. evaluation asymmetry：模型评判文本比一次生成正确文本更强"，并把 generate → critique → revise 做成三段式、critique 阶段可用更小更便宜的模型；这正是我们"先验只注入选择端、不塞生成端"的成人版——附带成本/幻觉循环/反馈循环等反例清单，可直接拿来检验我们的两段式边界该切在哪。
- 【验证梯子】10 分钟只看三段：①"Forces" 段里 Generation vs. evaluation asymmetry 与 Constitution specificity 两条（验证"评判端更强、宪法必须可测"的断言）；②"Constitution maintenance" 段（Treat the constitution as code: version/PR-review/test——顺带给缺口 1 补刀）；③"Risks & mitigations" 表里的 Hallucination loop，判断我们的 critique 端是否也会"自信地改错"。
- 【成本量级】页面标注 18 分钟阅读，约 3600–4500 英文词。

## 候选 3｜Agent-Friendly Architecture（project-noemi/agents 仓文档）
- URL：https://github.com/project-noemi/agents/blob/develop/docs/examples/agent-friendly-architecture.md
- 来源：GitHub 开源仓 project-noemi/agents（改写自 AI Engineer CODE 2026 演讲 "All Code Is Slop (Except Mine)"）
- 【对应张力】缺口 3（为最笨的 agent 设计代码库/知识库，最短路径=最佳路径）。
- 【一句话为什么相关】开篇即我们的原话："the shortest path through the code is also the correct one"，并给了可抄的实施法——边界在目录树里可见、安全 helper 必须是 agent 最先找到的那个、不安全捷径要"不存在"而非"被劝阻"、一事实一来源且生成物带 source 头并由 CI 查过期、用"新 agent + 小任务 + 观察它打开哪些文件"来验收结构——把"最短路径=最佳路径"从口号变成了可勾选的 Done Bar。
- 【验证梯子】10 分钟照它的 "Procedure for Your Repository" 五步，拿我们仓做一次纸面演练：列出顶层目录各一句职责 → 找出"同一敏感操作的两条路径"→ 检查生成物有无 source 头与过期校验 → 量根规范行数 → 派一个 fresh agent 小任务看它先开哪些文件；若三处以上对不上，就是我们要补的结构缺口。
- 【成本量级】短文档，约 400–500 英文词，5 分钟可读完（链接到 codebase-as-memory、agent-gardeners 等延伸文档另计）。
