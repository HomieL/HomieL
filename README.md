<div align="center">
  <h1>Adalyn Lou</h1>
  <p><strong>Software Engineer</strong> · AI Infrastructure · Applied AI · UX Engineering</p>
  <p>I build AI systems with deterministic guardrails and evals, from agent infrastructure to the product surface.</p>
  <p>
    <code>M.S. CS @ Northeastern · GPA 4.0</code>
    <code>5 yrs product design</code>
    <code>Seeking Summer 2027 SWE internships</code>
    <code>SF Bay Area</code>
  </p>
  <p>
    <a href="https://homiel.github.io"><img src="https://img.shields.io/badge/Portfolio-homiel.github.io-B4552F?style=flat-square&logo=githubpages&logoColor=white" alt="Portfolio"/></a>
    <a href="https://www.linkedin.com/in/adalynlou"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
    <a href="mailto:adalyn.design@gmail.com"><img src="https://img.shields.io/badge/Email-adalyn.design%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  </p>
</div>

## Projects

Every number below comes from a results file in its repo, with method and caveats. Upstream pull requests were opened from my second GitHub account, YichenZhou113.

| Project | Problem | How it works | Results | Focus | Links |
|---|---|---|---|---|---|
| **TCF French Learning Platform** | Learners need practice planned from their own mistakes, and AI feedback that cannot quietly corrupt their learning record. | LLM grading through three schema-validated tools inside a deterministic attempt state machine. An offline lexicon grader handles provable errors with no model call. A LoRA fine-tuned Qwen3-1.7B grader is evaluated per item type. Spend caps reserve, then settle, with conditional `UPDATE`s in Postgres. | LoRA vs. the base model on held-out synthetic answers: error recall 63.6% → 88.5%, false corrections 13.6% → 7.8%. Labels are rule-generated and the model is not promoted yet. ([results](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform/blob/main/docs/grading.md#lora-v2-the-same-recipe-on-synth-v2))<br><br>B2 vocabulary coverage of 31 held-out public-service texts: 89.8% → 93.9%. ([method](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform/blob/main/docs/content-quality.md#vocabulary-coverage)) | Applied AI<br>Agent engineering<br>Human-AI interaction | [Code](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform)<br>[Case study](https://homiel.github.io/work/tcf-french-learning-platform/)<br>[Live](https://frenchlearningplatform.vercel.app) |
| **UI Sentinel** | Visual-diff tools flag every change in an AI-written UI pull request, including the changes it was asked to make. | A model compiles the PR's intent into a checklist once, saved as replayable assertions. A layered diff checks the DOM, accessibility tree and geometry before pixels, at three viewports. A Postgres job queue feeds a pool of Playwright browser workers. | Held-out real pages: 10 of 11 regressions caught, with 22 false findings vs. 302 for a pixel-diff baseline. Intent comes from the labels; the model step has not run against the API yet. ([results](https://github.com/HomieL/ui-sentinel/blob/main/README.md#real-pages-measured-2026-12-10))<br><br>8 worker slots give about 7× the throughput of one, after a GIL bottleneck was traced and removed. ([load test](https://github.com/HomieL/ui-sentinel/blob/main/docs/adr/0004-check-service-architecture.md#scaling-measured)) | Applied AI<br>UX engineering<br>Developer tools | [Code](https://github.com/HomieL/ui-sentinel)<br>[Case study](https://homiel.github.io/work/ui-sentinel/) |
| **Contributions to llm-d** | llm-d's vLLM simulator, which llm-d components are tested against without a GPU, could not test resumable generation: no token ids in or out, and no failure once a stream had started. | Three changes to llm-d-inference-sim (Go), each matching vLLM's fields, edge cases and errors: `return_token_ids`, a prompt forwarded as token ids, and four failure types injected after N streamed tokens, by rate or per-request header. Under review: a scaling-advisor gate that missed a saturated Flow Control queue, and idle accelerator-minute KPIs for llm-d-benchmark. | 3 pull requests merged by a maintainer ([#1040](https://github.com/llm-d/llm-d-inference-sim/pull/1040), [#1094](https://github.com/llm-d/llm-d-inference-sim/pull/1094), [#1108](https://github.com/llm-d/llm-d-inference-sim/pull/1108)); 2 open ([#1717](https://github.com/llm-d/llm-d-autoscaling/pull/1717), [#2364](https://github.com/llm-d/llm-d-benchmark/pull/2364)).<br><br>Fault injection: 15 bugs planted on purpose, each caught by a failing test (method in [#1108](https://github.com/llm-d/llm-d-inference-sim/pull/1108)). | LLM inference infrastructure<br>Kubernetes<br>Open source | [Case study](https://homiel.github.io/work/llm-d/)<br>[All llm-d PRs](https://github.com/pulls?q=is%3Apr+author%3AYichenZhou113+org%3Allm-d) |
| **HolmesGPT Kueue toolset** | A GPU job that Kueue holds back looks like any Pending job. The reason is spread across Kueue's queue and quota objects. | Six read-only `kubectl` and `jq` tools follow a Workload to its LocalQueue, ClusterQueue, admission checks and pod group. Every LLM-supplied argument is validated before it reaches the shell. RBAC grants get and list only. Six failure scenarios reproduce on a kind cluster. | 48 injection attempts (8 payloads × 6 tools) are all rejected before `kubectl` runs. ([tests](https://github.com/HomieL/holmesgpt-kueue-toolset/blob/main/tests/test_tool_behavior.py)) | ML infrastructure<br>Kubernetes<br>AI operations | [Code](https://github.com/HomieL/holmesgpt-kueue-toolset)<br>[Case study](https://homiel.github.io/work/kueue-toolset/)<br>[Upstream PR](https://github.com/HolmesGPT/holmesgpt/pull/2375) (closed as stale, not merged) |
| **unwrite** | Undo a bad deploy's writes to DynamoDB and S3 while live traffic keeps writing, without overwriting the writes that came after it. | A botocore hook stamps every write with its deploy, request and read set. A planner replays each item's history without the bad writes. Repairs are compare-and-set writes (DynamoDB conditions, S3 `If-Match`) on a Step Functions Distributed Map. CloudTrail attributes scripts that bypass the hook. | Real AWS, bad deploy under live traffic: 0 items left silently wrong vs. 723–861 for AWS revert-export (simulated shop workload, 2 seeds per method).<br><br>Uninstrumented script: 230 of 230 deletes attributed from CloudTrail. ([results](https://github.com/HomieL/unwrite/blob/main/docs/evaluation.md#real-aws)) | Cloud infrastructure<br>Distributed systems<br>Reliability | [Code](https://github.com/HomieL/unwrite)<br>[Case study](https://homiel.github.io/work/unwrite/) |

## More projects

- [**trace.run**](https://github.com/HomieL/trace-run): an algorithm visualizer that steps through a solution one line at a time, with a guide who explains each step. [Open it](https://homiel.github.io/trace-run/)
- [**AlgoQuest**](https://github.com/HomieL/algo-quest): short, game-like lessons for algorithm patterns, where the algorithm computes every answer. [Play a lesson](https://homiel.github.io/algo-quest/)
- [**Interview Prep**](https://github.com/HomieL/adalyn-interview-prep): a desktop interview coach on Tauri 2 and Rust that streams from three LLM providers.

## Experience

- **Dabbers LLC**, UX/UI Designer · 2024.2 – 2026.3. Built responsive storefront pages and reusable components in Shopify Liquid, HTML, CSS and JavaScript, and used Shopify and Google Analytics data to find and fix usability problems in browsing and checkout.
- **Comcast / Xfinity**, Product Designer · 2021.8 – 2023.7. Designed onboarding and activation flows for Xfinity on iOS and Android, and led the component library's move from Sketch to Figma.
- **Designity**, UX/UI Designer (freelance) · 2021.6 – 2024.6. Designed workflows for an AI telemetry and log-analysis platform with its backend engineers, including how context and data move through LLM inference.
- **Slang.AI**, Conversation Designer · 2020.11 – 2021.5. Designed self-service flows in Dialogflow and revised them from feedback and survey data; the company reported customer satisfaction rising from 50% to 76%.

**Education.** Northeastern University, M.S. Computer Science (2026 – Dec 2027, GPA 4.0) · Pratt Institute, M.S. Information Experience Design (2019 – 2021) · UC San Diego, B.S. Cognitive Science, HCI (2015 – 2019)

## Tech stack

**AI infrastructure and systems.** AWS (Lambda, DynamoDB, S3, Step Functions, CloudTrail, CDK), Kubernetes and Helm, Docker, PostgreSQL, FastAPI, vLLM and SGLang serving APIs, Prometheus. Distributed systems and concurrency: compare-and-set repair, event-driven capture, a Postgres job queue with stalled-job recovery.

**Applied AI and agent engineering.** LLM integration (Claude, Gemini, small models behind an OpenAI-compatible API), tool calling inside deterministic state machines, structured outputs (JSON Schema, Zod), eval harnesses that report recall, false corrections, p50/p95 latency and cost, and LoRA fine-tuning (one experiment, Qwen3-1.7B).

**UX and frontend engineering.** TypeScript, Next.js and React, Playwright, accessibility checks with axe-core, responsive UI across viewports, human-AI interaction design, Figma.

**Languages.** Python, TypeScript, Go, Java, Rust.

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript"/>
  <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java"/>
  <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust"/>
  <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white" alt="AWS"/>
  <img src="https://img.shields.io/badge/DynamoDB-4053D6?style=flat-square&logo=amazondynamodb&logoColor=white" alt="DynamoDB"/>
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white" alt="Playwright"/>
  <img src="https://img.shields.io/badge/Figma-F24E1E?style=flat-square&logo=figma&logoColor=white" alt="Figma"/>
</p>
