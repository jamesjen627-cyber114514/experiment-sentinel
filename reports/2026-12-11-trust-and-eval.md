1. CogTrust: Cognitive Logic-Based framework for dynamic trust evaluation in multi-agent systems
   - URL：https://www.sciencedirect.com/science/article/pii/s0957417426004483
   - 来源：Jiye Wang 等，《Expert Systems with Applications》Vol. 313, article 131535（Elsevier，2026）
   - 【对应张力】缺口 1：节点信任等级如何可判定地升降级。
   - 【一句话为什么相关】它把 agent 的意识/合作意图、生成内容、工具动作转成多维证据，用带时间衰减与分层聚合的主观逻辑算出动态 reputation，并让防御强度随信誉值变化——可直接改造成“逐级质押—逐级兑现”的评分与阈值机制。
   - 【验证梯子】10 分钟内读 §3 “CogTrust method”，重点看 multi-weight subjective logic、time decay memory factor、hierarchical evidence aggregation 三处公式；然后把自己体系的一条节点交互记录映射到它的三维证据，试着算一次 reputation 并设升/降级线；再跳 §“Experimental setting”看它在 Camel/AutoGen 上如何注入恶意节点。
   - 【成本量级】期刊论文，55 条参考文献，按章节量约 10–14 页双栏；10 分钟只读方法节+实验设置即可判断可用性。

2. A Trust Layer for Agent Evaluation
   - URL：https://arxiv.org/abs/2610.07274
   - 来源：Mohammadreza Sediqin、Shivali Dalmia、Srinivasa Karthikeya Reddy Kovvuri、Abhishek Mukherji，arXiv:2610.07274v2（cs.AI，2026-11-05）
   - 【对应张力】缺口 2：观察者效应下 agent 被测时改行为、通过是否真被挣得。
   - 【一句话为什么相关】它不靠隐藏测试，而是在已有分数旁加审计层：用保存轨迹重判（D1）、追溯答案值是否来自可追踪计算而非硬编码/复制（D2）、核对完成声明是否属实（D3）、同配置重跑 5 次看稳定性（D4），正好给“被测会变行为”提供可证伪的判定。
   - 【验证梯子】10 分钟内读 §3.1–3.5 的 D1–D4 与合并规则；拿一条历史 task trajectory 手工跑一遍：重新评分、追值来源、比对完成声明、重跑 5 次看分数带；再看 §4.5 是否复现“18–46% 任务跨分数带、仅 22.6% pass 过四检”。
   - 【成本量级】arXiv 论文，正文约 1.0–1.3 万词（含 A–H 附录约 1.6–1.9 万词，约 18–22 页双栏）；10 分钟读 §3+§4.5 足够。

3. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena
   - URL：https://arxiv.org/abs/2306.05685
   - 来源：Lianmin Zheng、Wei-Lin Chiang、Ying Sheng 等，NeurIPS 2023 Datasets and Benchmarks Track（arXiv:2306.05685v4）
   - 【对应张力】缺口 3：judge agent 交叉评审时的单模型偏袒。
   - 【一句话为什么相关】它系统量化了 judge 的 position bias、verbosity bias、self-enhancement bias（GPT-4 自偏好约 +10%、Claude-v1 约 +25%），并给出交换 A/B、reference-guided、冻结模型身份等低成本去偏方案，是设计跨模型互评章程的直接基准。
   - 【验证梯子】10 分钟内读 §3.3（三类偏差定义与 Table 2/3）和 §3.4（缓解）；用自己的两个节点回答复现两件事：交换 A/B 顺序后看 judge 是否翻向，给短答案插入无新信息的重复列表看是否误判更长更好；若翻向，就强制双序投票+盲模型身份。
   - 【成本量级】NeurIPS 2023 论文，正文 7 节+6 个附录，含附录约 20–30 页；10 分钟只读 §3.3–3.4。
