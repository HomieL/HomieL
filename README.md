<div align="center">

# Adalyn Lou

**Product designer turned software engineer** · cloud infrastructure, AI agents, developer tools

🎯 Seeking a **Summer 2027 SDE internship** &nbsp;·&nbsp; 🎓 M.S. CS, Northeastern (Dec 2027) · GPA 4.0 &nbsp;·&nbsp; 📍 SF Bay Area

[**Portfolio**](https://homiel.github.io) &nbsp;·&nbsp; [**LinkedIn**](https://www.linkedin.com/in/adalynlou) &nbsp;·&nbsp; [**adalyn.design@gmail.com**](mailto:adalyn.design@gmail.com)

</div>

---

### In 30 seconds

- **I build systems that recover from failure, and measure it.** [Unwrite](https://github.com/HomieL/unwrite) repairs a bad deploy on real AWS with **0** items left silently wrong, where AWS's own revert tool left **723–861**.
- **I report the honest number.** [UI Sentinel](https://github.com/HomieL/ui-sentinel) publishes its held-out result (**10 of 11** regressions caught on unseen pages) next to its tuned one, and says which is which.
- **I start from the person who is stuck.** Five years of product design (Comcast / Xfinity, Slang.AI) before computer science; my projects are tools for on-call engineers, reviewers and learners.

### Featured work

<table>
<tr>
<td valign="top" width="50%">

#### ⏪ [Unwrite](https://github.com/HomieL/unwrite)
Undo a bad deploy's writes to DynamoDB and S3 **while traffic keeps flowing**, without losing legitimate writes.

**Built** · write provenance on every boto3 call (~25 µs), history replay that rebases `stock -= 1` instead of overwriting, compare-and-set repair on Step Functions Distributed Map

**Result** · on real AWS with 8 writer threads, **0** items left silently wrong vs **723–861** for AWS revert-export; 52 repairs planned in **5.2 s**, applied in **4.9 s**

`AWS CDK` `DynamoDB` `S3` `Lambda` `Step Functions` `Python`
<br>[Case study →](https://homiel.github.io/work/unwrite/)

</td>
<td valign="top" width="50%">

#### 🛡️ [UI Sentinel](https://github.com/HomieL/ui-sentinel)
Check whether an **AI-written UI pull request** did what it was asked, and nothing else.

**Built** · one cached model call compiles intent into Playwright assertions; a layered diff checks DOM and accessibility, then geometry, then pixels; a Postgres-queued service that survives killed workers

**Result** · **10 of 11** regressions caught on unseen real pages; false findings **375 → 0** vs a pixel diff; **7×** throughput after tracing a ceiling to the GIL

`Python` `Playwright` `FastAPI` `PostgreSQL` `Docker` `C++`
<br>[Case study →](https://homiel.github.io/work/ui-sentinel/)

</td>
</tr>
<tr>
<td valign="top" width="50%">

#### ☸️ [Kueue toolset for HolmesGPT](https://github.com/HomieL/holmesgpt-kueue-toolset)
Teach a **CNCF Sandbox** AI on-call agent to explain why a GPU or batch job is stuck, with evidence.

**Built** · six read-only tools that walk Job → Workload → queues → admission checks; validated shell parameters; least-privilege RBAC; [upstream PR #2375](https://github.com/HolmesGPT/holmesgpt/pull/2375)

**Result** · **6 of 6** failure scenarios diagnosed on a kind cluster running real Kueue, each answer citing the exact condition it read

`Kubernetes` `Kueue` `Bash` `jq` `Python` `kind`
<br>[Case study →](https://homiel.github.io/work/kueue-toolset/)

</td>
<td valign="top" width="50%">

#### 🇫🇷 [TCF Coach](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform) · [live](https://tcf-coach-dun.vercel.app)
A French exam coach that remembers what you got wrong, where the **model can suggest but never write** the learner's record.

**Built** · Claude grading behind a deterministic state machine that drops any correction not quoted verbatim; spaced review; exam facts from a source-tracked rule store; per-user AI budgets

**Result** · B2 vocabulary coverage **89.8% → 93.9%** on held-out texts; live, usable without an account

`Next.js` `TypeScript` `Postgres` `Claude` `Vercel`
<br>[Case study →](https://homiel.github.io/work/tcf-coach/)

</td>
</tr>
</table>

### More projects

| Project | What it is | Links |
|---|---|---|
| **Adalyn Interview Prep** | Desktop interview coach: a Rust backend streams three LLM providers; study notes come from three parallel calls over the source | [code](https://github.com/HomieL/adalyn-interview-prep) · [case study](https://homiel.github.io/work/interview-prep/) |
| **trace.run** | Interview algorithms one line at a time, narrated by a robot named Bit; 11 problems in one file, no build step | [live](https://homiel.github.io/trace-run/) · [code](https://github.com/HomieL/trace-run) |
| **AlgoQuest** | Duolingo-style algorithm lessons where every answer is computed by the algorithm itself | [live](https://homiel.github.io/algo-quest/) · [code](https://github.com/HomieL/algo-quest) |

### Experience & education

<table>
<tr>
<td valign="top" width="58%">

**Dabbers LLC** · UX/UI Designer · <sub>2024 – 2026</sub><br>
Built Shopify storefront components in Liquid and JavaScript; used analytics to find and fix friction in browsing and checkout.

**Comcast / Xfinity** · Product Designer · <sub>2021 – 2023</sub><br>
Onboarding and activation for Xfinity on iOS and Android; led the component migration from Sketch to Figma.

**Designity** · UX/UI Designer, freelance · <sub>2021 – 2024</sub><br>
Workflows for an AI telemetry and log-analysis platform, defined with its backend engineers.

**Slang.AI** · Conversation Designer · <sub>2020 – 2021</sub><br>
Conversational self-service flows in Dialogflow; reported customer satisfaction rose from **50% to 76%**.

</td>
<td valign="top" width="42%">

**Northeastern University**<br>
M.S. Computer Science · GPA 4.0 · <sub>Dec 2027</sub><br>
<sub>Distributed Systems, Cloud Computing, Algorithms, OOD</sub>

**Pratt Institute**<br>
M.S. Information Experience Design · <sub>2021</sub>

**UC San Diego**<br>
B.S. Cognitive Science, HCI · <sub>2019</sub>

</td>
</tr>
</table>

### Skills

**Languages** · Python, TypeScript, Java, Rust, C++, SQL, Bash<br>
**Cloud & infra** · AWS (DynamoDB, S3, Lambda, Step Functions, CDK), Kubernetes, Terraform, Docker, PostgreSQL<br>
**AI systems** · LLM tool calling, structured outputs, agents, evaluation design, MCP<br>
**Testing** · pytest, Playwright, Vitest, JUnit, property-based and mutation testing<br>
**Design** · Figma, design systems, interaction and conversation design, product analytics

---

<div align="center">
<sub>Every number above comes from a results file or a real run in its repo. The <a href="https://homiel.github.io">case studies</a> show the method and the caveats.</sub>
</div>
