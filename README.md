<div align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=900&color=B4552F&center=true&vCenter=true&width=600&lines=Hi%2C+I'm+Adalyn+Lou+%F0%9F%91%8B;Product+designer+%E2%86%92+software+engineer;Cloud+infra+%C2%B7+AI+agents+%C2%B7+Developer+tools" alt="Hi, I'm Adalyn Lou"/>
  <p>
    <img src="https://raw.githubusercontent.com/MartinHeinz/MartinHeinz/master/wave.gif" width="24px" height="24px"/>
    <strong>I build software for the moment something goes wrong: a bad deploy, a stuck GPU job, a UI change nobody asked for.</strong>
  </p>
  <p><strong>🎯 Seeking Summer 2027 SDE internships</strong></p>
  <p>
    <code>🎓 M.S. CS @ Northeastern · GPA 4.0</code>
    <code>🎨 5 years in product design</code>
    <code>📍 SF Bay Area</code>
  </p>
  <p>
    <a href="https://homiel.github.io"><img src="https://img.shields.io/badge/Portfolio-homiel.github.io-B4552F?style=flat-square&logo=githubpages&logoColor=white"/></a>
    <a href="https://www.linkedin.com/in/adalynlou"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white"/></a>
    <a href="mailto:adalyn.design@gmail.com"><img src="https://img.shields.io/badge/Email-adalyn.design%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white"/></a>
  </p>
</div>

<table>
<tr>
<td valign="top" width="50%">

#### 🎓 Education
<p>
<strong>Northeastern University</strong> — M.S. Computer Science<br/><code>2026 – Dec 2027</code><br/>
<strong>Pratt Institute</strong> — M.S. Information Experience Design<br/><code>2019 – 2021</code><br/>
<strong>UC San Diego</strong> — B.S. Cognitive Science (HCI)<br/><code>2015 – 2019</code>
</p>

#### 🌱 Experience
<p>
<strong>Dabbers LLC</strong> — UX/UI Designer, Shopify frontend<br/><code>2024.2 – 2026.3</code><br/>
<strong>Comcast / Xfinity</strong> — Product Designer, iOS & Android onboarding<br/><code>2021.8 – 2023.7</code><br/>
<strong>Designity</strong> — UX/UI Designer, AI telemetry platform<br/><code>2021.6 – 2024.6</code><br/>
<strong>Slang.AI</strong> — Conversation Designer<br/><code>2020.11 – 2021.5</code>
</p>

</td>
<td valign="top" width="50%">

#### ⚡ Highlights

- ⏪ **[unwrite](https://github.com/HomieL/unwrite)**: undoes a bad deploy's writes to **DynamoDB + S3** while traffic keeps flowing; on real AWS, **0** items left silently wrong vs **723–861** for AWS revert-export
- 🛡️ **[ui-sentinel](https://github.com/HomieL/ui-sentinel)**: checks AI-written UI PRs; caught **10 of 11** regressions on real pages it had never seen
- ☸️ **[holmesgpt-kueue-toolset](https://github.com/HomieL/holmesgpt-kueue-toolset)**: teaches a **CNCF Sandbox** AI SRE agent to explain stuck GPU jobs; [upstream PR](https://github.com/HolmesGPT/holmesgpt/pull/2375)
- 🇫🇷 **[TCF Coach](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform)** · [live](https://tcf-coach-dun.vercel.app): a French exam coach where the model can **suggest, never write**, the learner's record
- 🎮 **[trace-run](https://github.com/HomieL/trace-run)** · **[algo-quest](https://github.com/HomieL/algo-quest)**: algorithm visualizers with **781** narrated steps

</td>
</tr>
</table>

### ☁️ Cloud Infrastructure & Reliability

| Project | What it is | Measured |
|---|---|---|
| [**unwrite**](https://github.com/HomieL/unwrite) · [case study](https://homiel.github.io/work/unwrite/) | Undo a bad deploy, script or migration on DynamoDB and S3 without losing legitimate writes: a botocore hook stamps every write with its deploy and reads (~25 µs per call), the planner replays each item's history without the bad writes (rebasing `stock -= 1` instead of overwriting), and repairs are compare-and-set writes on Step Functions Distributed Map · CDK, Lambda, Streams, CloudTrail | items left silently wrong on real AWS, 8 writer threads: **0** vs 723–861 (revert-export) · 52 repairs planned in **5.2 s**, applied in **4.9 s** while traffic kept writing |
| [**holmesgpt-kueue-toolset**](https://github.com/HomieL/holmesgpt-kueue-toolset) · [case study](https://homiel.github.io/work/kueue-toolset/) | Six read-only tools that let HolmesGPT walk a stuck Kubernetes batch job from Job → Workload → LocalQueue → ClusterQueue → admission checks, citing the exact condition it read · validated shell parameters, least-privilege RBAC, [upstream PR #2375](https://github.com/HolmesGPT/holmesgpt/pull/2375) | **6 / 6** failure scenarios diagnosed on a kind cluster running real Kueue · found a pod-finalizer deadlock that hung eval teardown |

### 🤖 AI Agents & Developer Tools

| Project | What it is | Measured |
|---|---|---|
| [**ui-sentinel**](https://github.com/HomieL/ui-sentinel) · [case study](https://homiel.github.io/work/ui-sentinel/) | Checks whether an AI-written UI pull request did what it was asked, and nothing else: one cached model call compiles the intent into Playwright assertions, then a layered diff (DOM and accessibility tree → geometry → pixels only where structure can't explain) labels each change intended, regression or incomplete · FastAPI, PostgreSQL queue, crash recovery | **10 / 11** regressions caught on unseen real pages · false findings **375 → 0** vs a pixel-diff baseline · **7×** throughput at 8 workers after tracing a ceiling to the GIL |
| [**TCF Coach**](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform) · [live](https://tcf-coach-dun.vercel.app) · [case study](https://homiel.github.io/work/tcf-coach/) | Adaptive French for the TCF Canada exam: a persistent learner model, spaced review, and Claude grading behind a deterministic state machine that drops any correction not quoted verbatim; exam facts come from a provenance-tracked rule store · Next.js, Postgres, Vercel | B2 vocabulary coverage on held-out texts **89.8% → 93.9%** · per-user AI budgets that fall back to answer-key grading instead of failing |

### 📱 Apps & Learning Tools

| Project | What it is |
|---|---|
| [**adalyn-interview-prep**](https://github.com/HomieL/adalyn-interview-prep) · [case study](https://homiel.github.io/work/interview-prep/) | Desktop interview coach · Tauri 2 with a Rust backend that streams three LLM providers, three-way parallel study-note synthesis, layered JSON recovery |
| [**trace-run**](https://github.com/HomieL/trace-run) · [live](https://homiel.github.io/trace-run/) | Interview algorithms one line at a time, narrated by a robot named Bit · 11 problems, one file, no build step |
| [**algo-quest**](https://github.com/HomieL/algo-quest) · [live](https://homiel.github.io/algo-quest/) | Duolingo-style algorithm lessons where every answer is computed by the algorithm itself, plus a recursion-tree playground |

### 🛠️ Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white"/>
  <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white"/>
  <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white"/>
  <img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white"/>
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white"/>
</p>
<p>
  <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white"/>
  <img src="https://img.shields.io/badge/DynamoDB-4053D6?style=flat-square&logo=amazondynamodb&logoColor=white"/>
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white"/>
  <img src="https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white"/>
</p>
<p>
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white"/>
  <img src="https://img.shields.io/badge/Tauri-24C8D8?style=flat-square&logo=tauri&logoColor=white"/>
  <img src="https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white"/>
  <img src="https://img.shields.io/badge/Claude_·_MCP-111111?style=flat-square&logo=anthropic&logoColor=white"/>
  <img src="https://img.shields.io/badge/Figma-F24E1E?style=flat-square&logo=figma&logoColor=white"/>
</p>

<div align="center">
  <sub>Every number above comes from a results file or a real run in its repo. Each <a href="https://homiel.github.io">case study</a> lists the method and the caveats.</sub>
</div>
