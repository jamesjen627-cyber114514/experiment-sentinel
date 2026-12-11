# 原文包：agent 信任方法的讨论与反例

## 来源 1
- URL: https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/
- 标题/日期/作者: Research note: Many SWE-bench-Passing PRs Would Not Be Merged into Main / March 10, 2026 / Parker Whitfill, Cheryl Wu, Joel Becker, and Nate Rush
- 原文摘录:
```
Summary: We find that roughly half of test-passing SWE-bench Verified PRs written by mid-2024 to mid/late-2025 agents would not be merged into main by repo maintainers, even after adjusting for noise in maintainer merge decisions. Since the agents are not given a chance to iterate on their solution in response to feedback the way a human developer would, we do not claim that this represents a fundamental capability limitation. Rather, our results indicate that a naive interpretation of benchmark scores may lead one to overestimate how useful agents are without more elicitation or human feedback.

It is often unclear how to translate benchmark scores into real-world usefulness. For example, if a model's SWE-bench Verified score is 60%, does that mean it can resolve 60% of real-world open-source issues? One reason to doubt this is that benchmarks are clean and verifiable in ways the real world is not. To study this quantitatively, we take SWE-bench Verified and zoom in on one such difference — it uses an automated grader rather than the real-world standard of maintainer review.

Figure 1 shows our main result that on average maintainer merge decisions are about 24 percentage points lower than SWE-bench scores supplied by the automated grader. Moreover, the rate of improvement, as measured by percentage points gained per year (pp/yr), is 9.6 pp/yr slower for maintainer merge decisions. However, we believe our results on the rate of improvement are shakier and only provide suggestive evidence that it is slower for maintainer merge decisions.

Our central claim is about comparing a naive interpretation of benchmark scores with a richer view of agent usefulness. It is important to note what we are not doing:

1. We are not claiming that agents have a capability limitation that prevents them from passing maintainer review. It seems likely that better prompting and agent elicitation could resolve many of the remaining problems of code quality, not following repo standards, etc.
2. We are not comparing AI to humans in equal conditions. While models only have one attempt at submitting a solution, human developers iterate with feedback in most cases.
3. We are not claiming benchmarks have no signal or that you should not use benchmarks to compare models. Instead, we are showing that mapping benchmarks to real-world AI capabilities is difficult and has many subtle problems. Therefore, those forecasting AI progress and its real-world impact should view benchmarks as one piece of evidence, rather than as decisive.

To understand why some PRs passed the automated grader but failed maintainer review, Figure 3 breaks out failures by their primary reason, from least serious to most serious problem:

- Code quality: e.g., bad style, not following repo standards.
- Other failure: Undocumented failures.
- Breaks other code: e.g., solving the issue but breaking other code in the repo.
- Core functionality failure: e.g., not solving the problem raised in the issue.
- Failing automated grader.

Our study has many technical limitations, including:

1. We only study a subset of a single benchmark with one agent harness.
2. Our maintainer review is not fully realistic (no CI, issues are old, golden patches were already merged and may be recognized by reviewers).
3. We compared patches statically, based on whether they are correct. But in a real-world setting: patch creation is dynamic; there is a creation, review, and iteration process. An interesting future study would compare time to complete a finished patch by AI agents vs. humans.
4. We use maintainer review as the 'market test' for proper code, but the standards for open source repos may change over time as agents write and review more code. Maintainer review standards may shift substantially as a result.
5. The most recent model in our study is Claude Sonnet 4.5, but more recent models might have different results.
```

## 来源 2
- URL: https://news.ycombinator.com/item?id=50151036
- 标题/日期/作者: Ask HN: How to deal with shipping AI-written code you don't understand? / October 19-20, 2026 / rzk（帖主）；评论作者 edwin0、webarchitect、fractallyte、Bootstrapper909、whysosuresh、ch_sm
- 原文摘录:
```
The part that makes me uneasy is when the AI writes both the code and the tests. They might agree with each other and still miss the same thing. How are people here checking for that without doing the whole job twice?

edwin0: Not sure about that. This was structurally the same before AI: the author of the code wrote the tests. The tests still helped.

webarchitect: I like fault injection (fuzzing, chaos), and mutation testing. I think introducing these helps the AI write better tests and helps having some confidence in the tests that are written.

fractallyte: You should be using two (or even three) different LLMs. For example: Claude to do the coding, and Codex to do an adversarial review. This can go back and forth for several iterations before converging on an acceptably "correct" version of the code... Occasionally, Claude may not be able to fix the issue – and it may turn out that Codex can, because it has a different approach. Either way, at least two LLMs is the only way to get (mostly) reliable code.

Bootstrapper909: We split them. The agent writing the code never writes the checks it's judged by, and those separate checks caught way more than its own tests did.

whysosuresh: Yes, this is exactly the problem that used to worry me. Most of my current repo is written by Claude, and I need to have a method to tests the tests. I've started using Stryker. We have a CI job that mutates the code before running the tests. In the first run, it has returned hundreds of code changes confirming that the tests are biased. I haven't yet fixed those issues, but for now i am banking on this approach.

ch_sm: The author of the code was physically touching the internals and potentially intuiting obvious shortcomings as they worked on it. That very crucial part is now gone.
```

## 来源 3
- URL: https://news.ycombinator.com/item?id=47341645
- 标题/日期/作者: Many SWE-bench-Passing PRs would not be merged（讨论 METR 研究）/ March 10, 2026 / Hacker News 匿名评论者
- 原文摘录:
```
makes sense! we wrote something yesterday about the weaknesses of test-based evals like swe-bench [1] they are definitely useful but they miss the things that are hard to encode in tests, like spec/intent alignment, scope creep, adherence to codebase patterns, team preferences (risk tolerance, etc) and those factors are really important. which means that test-evals should be relied upon more as weak/directional priors than as definitive measures of real-world usefulness

Really interesting note. That echoes thoughts I've had about how much automated benchmark scores really reflect production-ready code. For me the big takeaway is that passing doesn't automatically mean it is maintainable, follows established patterns / conventions or have unexpected side effects that real reviewers care about.

This makes sense to me based on personal experience. LLM's will do anything to pass tests and get a working result, and it will do very weird things in order to get there. For fun I've tried to get it to do stuff while being purposely ambiguous about the implementation details and sometimes the stuff it does makes me literally laugh out loud. It can write some very strange code. But hey, the tests pass! If I force it to use plan mode for everything and babysit it, it can work really well, but it's really just acting as a faster typer for me, which is great. But it requires an experienced dev steering it.

Anecdote time! I had Codex GPT 5.4 xhigh generate a Rust proc macro. It's pretty straightforward: use sqlparser to parse a SQL statement and extract the column names of any row-producing queries. It generated an implementation that worked well, but I hated the ~480 lines of code. The structure and flow was just... weird. It was hard to follow and I was seriously bugged by it. So I asked it to reimplement it with some simplifications I gave it. It dutifully executed, producing a result >600 lines long. The flow was simpler and easier to follow, but still seemed excessive for the task at hand. So I rolled up my sleeves and started deleting code and making changes manually. A little bit later, I had it down to <230 lines with a flow that was extremely easy to read and understand. So yeah, I can totally see many SWE-bench-passing PRs being functionally correct but still terrible code that I would not accept.

This paper doesn't really tell us much. The cutoff was September of 2025. The models have improved so much that I just don't know what you can take away from this experiment.
```
