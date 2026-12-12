<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Hi, I'm Adalyn. Product designer turned software engineer. I design and build software for the moment someone gets stuck, and I try to be kind to them while they are. Now: M.S. Computer Science at Northeastern, GPA 4.0. Before: five years in product design, at Comcast and startups. Seeking: Summer 2027 SDE internship. Based in the San Francisco Bay Area.">
</picture>

**Portfolio:** [homiel.github.io](https://homiel.github.io), with interactive, annotated case studies

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-work-dark.svg">
  <img src="assets/section-work-light.svg" width="100%" alt="Selected work">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-unwrite-dark.svg">
  <img src="assets/plate-unwrite-light.svg" width="100%" alt="01 Unwrite: undoes a bad deploy's writes while traffic keeps flowing. Terminal transcript of a real run on AWS: a bad deploy reprices items to $0 while eight threads keep writing; Unwrite plans 52 repairs in 5.2 s and Step Functions applies them in 4.9 s. Notes: the repair runs while eight threads keep writing; 48 repairs raced a live write and each was re-planned; nothing was left silently wrong, where AWS's revert-export left 723 to 861 items wrong.">
</picture>

[Source](https://github.com/HomieL/unwrite) · [Case study](https://homiel.github.io/work/unwrite/)

<details>
<summary>How it's built</summary>
<br>

- A botocore hook stamps every write with its deploy, request and the item versions it read, for about 25 µs per call
- DynamoDB Streams feed a capture Lambda that keeps each item's history; the planner replays an item without the bad writes, so later writes survive and counters like `stock -= 1` are rebased, not overwritten
- Repairs are compare-and-set writes fanned out on Step Functions Distributed Map; a write that lands mid-repair triggers a re-plan instead of being clobbered
- Read lineage follows bad values downstream and sorts what it finds into act-now and a watchlist
- Measured against DynamoDB point-in-time restore and AWS's own revert-export, in simulation and on real AWS: 0 items left silently wrong, versus 723–861 for revert-export

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-tcf-dark.svg">
  <img src="assets/plate-tcf-light.svg" width="100%" alt="02 TCF Coach: a French exam coach that remembers what you got wrong. Landing page, headlined 'French practice that remembers what you got wrong.' Notes: the promise, in the learner's own words; start as a guest, with no sign-up wall; each session is planned from your own recurring mistakes.">
</picture>

[Try it, no sign-up](https://tcf-coach-dun.vercel.app) · [Source](https://github.com/HomieL/tcf-french-agent)

<details>
<summary>How it's built</summary>
<br>

- Next.js, Postgres on Neon, Vercel; Claude grades the writing tasks
- A persistent learner model: mastery per concept, an error library, spaced-review state
- Exam facts come from a provenance-tracked rule store, never from the model's memory
- 63 lessons in 19 units, and 3,956 core words with native recordings
- Daily LLM spend caps per user and overall; past a cap it falls back instead of failing
- Unit, integration and Playwright tests

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-kueue-dark.svg">
  <img src="assets/plate-kueue-light.svg" width="100%" alt="03 A Kueue toolset for HolmesGPT: helps an open-source AI on-call agent explain why a GPU job is stuck. A terminal transcript of a real run: HolmesGPT explains that the Job gpu-train is stuck because its ClusterQueue has 2 GPUs of quota and the Job asks for 3, citing QuotaReserved=False, and suggests two fixes.">
</picture>

[Source](https://github.com/HomieL/holmesgpt-kueue-toolset) · [HolmesGPT](https://github.com/HolmesGPT/holmesgpt)

<details>
<summary>How it's built</summary>
<br>

- Six read-only tools that follow a Kueue Workload to its queues, admission checks, pods and events
- Covers six ways a job gets stuck: quota, a broken queue reference, admission checks, unmanaged jobs, pod groups, preemption
- Every LLM-supplied parameter is validated before it reaches the shell
- Least-privilege RBAC and Helm values generated from the toolset itself
- 125 offline tests that run each tool against a stub kubectl, plus six reproducible scenarios on real Kueue

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-trace-dark.svg">
  <img src="assets/plate-trace-light.svg" width="100%" alt="04 trace.run: interview algorithms, one line at a time, with a small guide named Bit. Stepping through Number of Islands. Notes: tags light up the lines that give a pattern away; Bit explains each of the 105 steps, out loud if you like; the grid redraws as each line runs.">
</picture>

[Open it](https://homiel.github.io/trace-run/) · [Source](https://github.com/HomieL/trace-run)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-algo-dark.svg">
  <img src="assets/plate-algo-light.svg" width="100%" alt="05 AlgoQuest: short, game-like lessons for algorithm patterns. The course map. Notes: a mascot, so practice feels like play; progress lives in the browser, no account needed; one clear next step, always within reach.">
</picture>

[Play a lesson](https://homiel.github.io/algo-quest/) · [Source](https://github.com/HomieL/algo-quest)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-also-dark.svg">
  <img src="assets/section-also-light.svg" width="100%" alt="Also on GitHub">
</picture>

- [**adalyn-interview-prep**](https://github.com/HomieL/adalyn-interview-prep): a Tauri and Rust desktop coach where one model asks, one coaches and one grades
- [**sde-interview-prep**](https://github.com/HomieL/sde-interview-prep): an interview coach that runs inside Claude Code, with daily plans and timed mocks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-path-dark.svg">
  <img src="assets/section-path-light.svg" width="100%" alt="The path here">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/path-dark.svg">
  <img src="assets/path-light.svg" width="100%" alt="From designing to engineering: 2015 UC San Diego, Cognitive Science (HCI); 2019 Pratt Institute, Information Experience Design; 2020 Slang.AI, conversation design; 2021 Comcast / Xfinity, product design; 2021 Designity, AI telemetry UX; 2024 Dabbers, UX and Shopify frontend; 2026 Northeastern, M.S. CS, GPA 4.0; 2027 your team, as an SDE intern.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-toolkit-dark.svg">
  <img src="assets/section-toolkit-light.svg" width="100%" alt="Toolkit">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/toolkit-dark.svg">
  <img src="assets/toolkit-light.svg" width="100%" alt="Design: Figma, design systems, interaction design, conversation design, product analytics. Engineering: Python, Java, Rust, TypeScript; AWS, Kubernetes, Terraform; Spring Boot, Next.js, Tauri; Docker, Postgres, DynamoDB; pytest, JUnit. AI systems: LLM tool calling, agents and orchestration, RAG, MCP, evals, structured outputs.">
</picture>

<sub>Set in Fraunces, Inter and JetBrains Mono, typeset in code by [build.py](build.py) with real screenshots.</sub>
