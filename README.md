<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Adalyn Lou, a product designer who writes the code. I build AI tools that explain themselves, and learning apps that are patient with people. M.S. CS at Northeastern, GPA 4.0. Open to Summer 2027 SDE internships, San Francisco Bay Area.">
</picture>

Hi, I'm Adalyn. I spent five years designing products, at Comcast and at a few small teams,
and now I'm in the M.S. CS program at Northeastern, writing the code myself. I like building for the moment someone is stuck:
a job that won't start, an exam that's coming too soon, an algorithm that won't click.
I'm looking for a **Summer 2027 SDE internship**.

[LinkedIn](https://www.linkedin.com/in/adalynlou) · [TCF Coach (live)](https://tcf-coach-dun.vercel.app) · [trace.run (live)](https://homiel.github.io/trace-run/) · [AlgoQuest (live)](https://homiel.github.io/algo-quest/)

<br>

### [TCF Coach](https://github.com/HomieL/tcf-french-agent) <sub>· [try it, no sign-up](https://tcf-coach-dun.vercel.app)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-tcf-dark.svg">
  <img src="assets/plate-tcf-light.svg" width="100%" alt="FIG. 1: TCF Coach's landing page, headlined 'French practice that remembers what you got wrong.' Annotations: the promise in the learner's own words; start as a guest with no sign-up wall; sessions planned from your recurring mistakes.">
</picture>

A French coach for people preparing for the TCF Canada exam while working full time.
It remembers what you got wrong and brings it back before you forget it.

<details>
<summary><b>How it's built</b></summary>
<br>

- Next.js, Postgres on Neon, Vercel; Claude grades the writing tasks
- A persistent learner model: mastery per concept, an error library, spaced-review state
- Exam facts come from a provenance-tracked rule store, never from the model's memory
- 63 lessons in 19 units, and 3,956 core words with native recordings (93.9% coverage of B2 public-service texts)
- Daily LLM spend caps per user and overall; past a cap it falls back instead of failing
- Unit, integration and Playwright tests

</details>

<br>

### [A Kueue toolset for HolmesGPT](https://github.com/HomieL/holmesgpt-kueue-toolset)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-kueue-dark.svg">
  <img src="assets/plate-kueue-light.svg" width="100%" alt="FIG. 2: a terminal transcript from a real run on a kind cluster. HolmesGPT explains that the Job gpu-train is stuck because its ClusterQueue has 2 GPUs of quota and the Job asks for 3, citing QuotaReserved=False, and suggests two fixes.">
</picture>

[HolmesGPT](https://github.com/HolmesGPT/holmesgpt) is an open-source AI agent for on-call engineers.
I taught it to answer a question that eats hours on GPU clusters: *why is my job still pending?*

<details>
<summary><b>How it's built</b></summary>
<br>

- Six read-only tools that follow a Kueue Workload to its queues, admission checks, pods and events
- Covers six ways a job gets stuck: quota, a broken queue reference, admission checks, unmanaged jobs, pod groups, preemption
- Every LLM-supplied parameter is validated before it reaches the shell
- Least-privilege RBAC and Helm values generated from the toolset itself
- 125 offline tests that run each tool against a stub kubectl, plus six reproducible scenarios on real Kueue

</details>

<br>

### [trace.run](https://github.com/HomieL/trace-run) <sub>· [open it](https://homiel.github.io/trace-run/)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-trace-dark.svg">
  <img src="assets/plate-trace-light.svg" width="100%" alt="FIG. 3: trace.run stepping through Number of Islands, code on the left, the robot guide Bit and the grid on the right. Annotations: tags light up the lines that give a pattern away; Bit explains each of the 105 steps, aloud if asked; the grid redraws as each line runs.">
</picture>

Interview algorithms, one line at a time, with a small robot named Bit explaining each step.
Plain HTML, CSS and JavaScript, no build step.

<br>

### [AlgoQuest](https://github.com/HomieL/algo-quest) <sub>· [play a lesson](https://homiel.github.io/algo-quest/)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plate-algo-dark.svg">
  <img src="assets/plate-algo-light.svg" width="100%" alt="FIG. 4: AlgoQuest's course map with a friendly green mascot and course cards. Annotations: a mascot so practice feels like play; progress lives in the browser with no account; one clear next step, always in reach.">
</picture>

Short, game-like lessons for algorithm patterns, each course ending with a real LeetCode problem.
There's also a playground that draws the recursion tree of your Python.

<br>

### Smaller things

- **[adalyn-interview-prep](https://github.com/HomieL/adalyn-interview-prep)**: a Tauri + Rust desktop coach where one LLM plays interviewer, another coaches and a third grades
- **[sde-interview-prep](https://github.com/HomieL/sde-interview-prep)**: an interview coach that runs inside Claude Code: daily plans, timed mocks, reviews

<br>

### The path here

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/path-dark.svg">
  <img src="assets/path-light.svg" width="100%" alt="From designing to engineering: 2015 UC San Diego, Cognitive Science (HCI); 2019 Pratt Institute, Information Experience Design; 2020 Slang.AI, conversation design; 2021 Comcast / Xfinity, product design; 2021 Designity, AI telemetry UX; 2024 Dabbers, UX and Shopify frontend; 2026 Northeastern, M.S. CS, GPA 4.0; 2027 your team, as an SDE intern.">
</picture>

**Engineering**: Python, Java, Rust, TypeScript · Kubernetes, AWS, Terraform, Docker · Spring Boot, Next.js, Tauri<br>
**AI**: tool calling, agents, RAG, MCP, evals<br>
**Design**: Figma, design systems, interaction and conversation design, research

<sub>The artwork here is drawn in code ([build.py](build.py)) with real screenshots. It follows your light or dark mode, and holds still if you've asked for reduced motion.</sub>
