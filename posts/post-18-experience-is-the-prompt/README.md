# Post #18 — Experience Is the Prompt

**Question:** If AI output is only as good as the experience instructing it, what happens when the junior rungs that produce experience automate first?

**Headline:** Field experiments show juniors gain the most output from AI coding assistants (+21–40% completed tasks vs +7–16% for seniors), but a randomized trial shows they keep less of the skill: 50% vs 67% on a mastery quiz, widest gap on debugging. Experience is a stock built by a flow of junior work, errors and review; agents draw on the stock while automating the flow. Descriptive synthesis, not causal.

**Data:** Cui, Demirer, Jaffe, Musolff, Peng & Salz, three field experiments, 4,867 developers (Microsoft, Accenture, anonymous Fortune 100): +26.08% completed tasks pooled (SE 10.3), task unit mainly pull requests, code quality unmeasured (no code access). Shen & Tamkin (Anthropic, Jan 2026), RCT, 52 mostly junior engineers learning the Trio library: quiz 50% (AI) vs 67% (hand-coding), d=0.738, p=0.01; completion-time difference not significant.

**Reproduce:** `python3 code/make_chart18.py` → `chart.png`.
