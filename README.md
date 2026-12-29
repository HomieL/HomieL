<a href="https://homiel.github.io"><img src="assets/banner.svg" width="100%" alt="Adalyn Lou. I build backend and AI infrastructure."/></a>

I’m doing an M.S. in computer science at Northeastern (GPA 4.0) and I live in the Bay Area. Before this I was a product designer for five years, at Comcast, Designity, Slang.AI and Dabbers.

I’m looking for a **summer 2027 internship**. [Portfolio](https://homiel.github.io) · [LinkedIn](https://www.linkedin.com/in/adalynlou) · [adalyn.design@gmail.com](mailto:adalyn.design@gmail.com)

<br/>

<a href="https://homiel.github.io/work/llm-d/"><img src="assets/llm-d.svg" align="right" width="400" alt="100 requests: 5 got in and 95 were turned away, but the dashboard says 95% on time."/></a>

### llm-d

<sub>Go, Python, PromQL. These are under my other account, <a href="https://github.com/pulls?q=is%3Apr+author%3AYichenZhou113+org%3Allm-d">YichenZhou113</a>.</sub>

An open-source project for running LLMs on Kubernetes. I have four pull requests merged.

Three are in its vLLM simulator, so you can break a response halfway and test your recovery without a GPU ([#1040](https://github.com/llm-d/llm-d-inference-sim/pull/1040), [#1094](https://github.com/llm-d/llm-d-inference-sim/pull/1094), [#1108](https://github.com/llm-d/llm-d-inference-sim/pull/1108)). The fourth is in the autoscaling advisor. It was counting rejected requests as fast ones, so a simulated service at 20 times its load still looked 95% on time ([#1717](https://github.com/llm-d/llm-d-autoscaling/pull/1717)).

<br clear="all"/>

<a href="https://github.com/durable-inference/resume-verify"><img src="assets/resume-verify.svg" align="left" width="400" alt="Is 221 prime? Resumed from the text, the model says yes. Resumed from token IDs, it says no, 221 is 13 times 17."/></a>

### resume-verify

<sub>Python, vLLM</sub>

If a server dies while a model is answering, you can hand the text so far to another one and ask it to carry on. This checks whether you still get the same answer.

If the cut came while the model was thinking, I never did: [0 of 33 matched](https://github.com/durable-inference/resume-verify#results), because the chat template closes the thinking block early. With token IDs it was 33 of 33, in vLLM’s batch-invariant mode.

<br clear="all"/>

<a href="https://github.com/HomieL/unwrite"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/unwrite-still.svg"/><img src="assets/unwrite.svg" align="right" width="400" alt="A shop table where a bad deploy sets every price to $0, then the prices are fixed and the sales are kept."/></picture></a>

### Unwrite

<sub>Python, DynamoDB, S3, Lambda, Step Functions</sub>

A bad deploy sets your prices to $0 while people are shopping. Restore the backup and you lose their orders.

Unwrite goes through the history and takes out only what the deploy wrote. On real AWS with traffic running, it left [0 records wrong without a warning](https://github.com/HomieL/unwrite/blob/main/docs/evaluation.md#real-aws). AWS’s own revert-export left 723 to 861. Whatever it can’t decide goes on a list for a person.

<br clear="all"/>

<a href="https://github.com/HomieL/ui-sentinel"><img src="assets/ui-sentinel.svg" align="left" width="400" alt="Before and after a pull request. The button turned blue as asked, but the price got cut off."/></a>

### UI Sentinel

<sub>Python, Playwright, FastAPI, PostgreSQL</sub>

You ask a coding agent for a blue button. You get one, and the price next to it is now cut off.

UI Sentinel compares the page with what the pull request said it would do. On pages it hadn’t seen before it [caught 10 of 11 regressions](https://github.com/HomieL/ui-sentinel#real-pages-measured-2026-12-10) with 22 false alarms. A plain pixel diff caught 2, with 302.

<br clear="all"/>

<a href="https://github.com/HomieL/holmesgpt-kueue-toolset"><img src="assets/kueue-toolset.svg" align="right" width="400" alt="Three jobs that all say Pending: the GPU quota is full, the queue name has a typo, a higher priority job took its place."/></a>

### Kueue toolset

<sub>Python, Bash, Helm, Kubernetes RBAC</sub>

When Kueue holds back a GPU job, all you see is Pending. The reason is spread over four or five other objects.

I wrote six read-only tools that let HolmesGPT, an AI on-call assistant, go and look. Then I broke a test cluster three different ways and asked it what was wrong. It [got all three](https://homiel.github.io/work/kueue-toolset/).

<br clear="all"/>

<a href="https://frenchlearningplatform.vercel.app"><img src="assets/tcf-french.svg" align="left" width="400" alt="A learner’s sentence. One correction is kept because it quotes the sentence, another is dropped because it doesn’t."/></a>

### TCF French

<sub>TypeScript, Next.js, PostgreSQL, LoRA. <a href="https://github.com/HomieL/TCF-Agentic-French-Learning-Platform">Code</a></sub>

A free French course for the TCF Canada exam. You can [try it as a guest](https://frenchlearningplatform.vercel.app).

An AI tutor corrects your writing, and the app throws out any correction that doesn’t quote something you wrote. I’m also fine-tuning a small model to grade. On synthetic answers it went from catching 63.6% of the mistakes to [88.5%](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform/blob/main/docs/grading.md#lora-v2-the-same-recipe-on-synth-v2). It isn’t in the app yet.

<br clear="all"/>

### Smaller things

<a href="https://homiel.github.io/trace-run/"><img src="assets/trace-run.jpg" width="32%" alt="trace.run stepping through Number of Islands"/></a>
<a href="https://homiel.github.io/algo-quest/"><img src="assets/algoquest.jpg" width="32%" alt="An AlgoQuest lesson about stacks"/></a>
<a href="https://github.com/HomieL/adalyn-interview-prep"><img src="assets/interview-prep.jpg" width="32%" alt="The coding practice screen in Interview Prep"/></a>

[trace.run](https://homiel.github.io/trace-run/) plays an algorithm back one line at a time. [AlgoQuest](https://homiel.github.io/algo-quest/) teaches the common patterns in short lessons. [Interview Prep](https://github.com/HomieL/adalyn-interview-prep) is a desktop app with a Rust backend, for practicing with Claude, Gemini or OpenAI.

### Tools I use

Python, Go, TypeScript, Java, Rust and SQL. For models, vLLM, SGLang, PyTorch and LoRA. For everything around them, Kubernetes, AWS, Docker, Terraform, PostgreSQL and Prometheus. Figma for design.
