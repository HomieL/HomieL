<div align="center">
  <img src="assets/hello.svg" alt="Hi, I’m Adalyn Lou" width="400"/>
  <p><strong>I work on backend and AI infrastructure: LLM serving, undoing bad writes on AWS, and tools for AI agents.</strong></p>
  <p><strong>🎯 Looking for a Summer 2027 SWE / AI Infra internship</strong></p>
  <p>
    <code>🎓 M.S. CS @ Northeastern · GPA 4.0</code>
    <code>📍 SF Bay Area</code>
    <code>✏️ 5 years in product design</code>
  </p>
  <p>
    <a href="https://homiel.github.io"><img src="https://img.shields.io/badge/Portfolio-2B4DFF?style=flat-square" alt="Portfolio"/></a>
    <a href="https://www.linkedin.com/in/adalynlou"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square" alt="LinkedIn"/></a>
    <a href="mailto:adalyn.design@gmail.com"><img src="https://img.shields.io/badge/Email-17171C?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  </p>
</div>

<table>
<tr>
<td valign="top" width="50%">

#### 🎓 Education
<p>
<strong>Northeastern University</strong>, M.S. Computer Science<br/><code>Expected Dec 2027</code><br/>
<strong>Pratt Institute</strong>, M.S. Information Experience Design<br/><code>2019 – 2021</code><br/>
<strong>UC San Diego</strong>, B.S. Cognitive Science (HCI)<br/><code>2015 – 2019</code>
</p>

#### 💼 Experience
<p>
<strong>Dabbers</strong>, UX/UI Designer · Shopify<br/><code>2024 – 2026</code><br/>
<strong>Designity</strong>, UX/UI Designer · AI log analysis<br/><code>2021 – 2024</code><br/>
<strong>Comcast / Xfinity</strong>, Product Designer · onboarding<br/><code>2021 – 2023</code><br/>
<strong>Slang.AI</strong>, Conversation Designer · phone calls<br/><code>2020 – 2021</code>
</p>

</td>
<td valign="top" width="50%">

#### ⚡ Highlights

- 🔧 **[llm-d](https://homiel.github.io/work/llm-d/)**: **4 merged pull requests** in the simulator and the autoscaler ([#1040](https://github.com/llm-d/llm-d-inference-sim/pull/1040), [#1094](https://github.com/llm-d/llm-d-inference-sim/pull/1094), [#1108](https://github.com/llm-d/llm-d-inference-sim/pull/1108), [#1717](https://github.com/llm-d/llm-d-autoscaling/pull/1717))
- 🔁 **[resume-verify](https://github.com/durable-inference/resume-verify)**: resuming an LLM answer from token IDs matches the original **60 of 60** times, from text only 27
- ☸️ **[Kueue toolset](https://github.com/HomieL/holmesgpt-kueue-toolset)**: **six read-only tools** that let an AI on-call agent find out why a GPU job is stuck
- ⏪ **[Unwrite](https://github.com/HomieL/unwrite)**: undoes a bad deploy on real AWS with **0 records** silently wrong, where the method in AWS’s revert-export left 723 and 861
- 🔍 **[UI Sentinel](https://github.com/HomieL/ui-sentinel)**: catches **10 of 11** UI bugs on pages it hadn’t seen, a pixel diff catches 2
- 🇫🇷 **[TCF French](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform)**: a French course I designed and built, [live here](https://frenchlearningplatform.vercel.app)

</td>
</tr>
</table>

### ☁️ LLM Serving & Kubernetes

| Project | What I did | Measured |
|---|---|---|
| [**llm‑d&nbsp;simulator**](https://github.com/llm-d/llm-d-inference-sim)<br/>[#1040](https://github.com/llm-d/llm-d-inference-sim/pull/1040)&nbsp;·&nbsp;[#1094](https://github.com/llm-d/llm-d-inference-sim/pull/1094)&nbsp;·&nbsp;[#1108](https://github.com/llm-d/llm-d-inference-sim/pull/1108) | Added token IDs to its responses and prompts, and streams that break after a chosen token, so resume and retry code can be tested without a GPU | **4** ways to break a stream · bad input gets the same 400s as vLLM |
| [**llm‑d&nbsp;autoscaling**](https://github.com/llm-d/llm-d-autoscaling)<br/>[#1717](https://github.com/llm-d/llm-d-autoscaling/pull/1717) | Fixed a scaling check that could suggest less capacity during an overload, because rejected requests were logged as almost no wait | the old check read **95%** on time at 20× load · rejected requests now count as late |
| [**resume‑verify**](https://github.com/durable-inference/resume-verify) | Cut real vLLM answers midway, resumed them from text and from token IDs, traced the mismatches to the chat template | token IDs **60/60** identical · text 27/60, and 0/33 when cut during reasoning |
| [**Kueue&nbsp;toolset**](https://github.com/HomieL/holmesgpt-kueue-toolset) | Wrote six tools that HolmesGPT, an AI on-call agent, calls to find out why a GPU job is stuck: workload, queue, quota, pods | **6** failures reproduced on a real Kueue cluster · get and list access only |

### 🗄️ Backend & AI Products

| Project | What I did | Measured |
|---|---|---|
| [**Unwrite**](https://github.com/HomieL/unwrite) | Built a way to take one bad deploy’s writes out of DynamoDB and S3 under live traffic: write provenance, history replay, compare-and-set repairs on Step Functions | **0** silent errors vs 723 and 861 with the method in AWS’s revert-export · about 25 µs per write |
| [**UI&nbsp;Sentinel**](https://github.com/HomieL/ui-sentinel) | Built a checker for UI pull requests from coding agents: compares page structure before pixels, Postgres as the job queue, pixel diff in C++ | **10/11** bugs, 22 false alarms vs 2/11 and 302 for a pixel diff · 20.9 → **33.9** checks/min on 8 threads |
| [**TCF&nbsp;French**](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform)<br/>[live](https://frenchlearningplatform.vercel.app) | Designed and built a French course for the TCF Canada exam: rule-based daily planner, AI corrections checked before they count, a LoRA-tuned 1.7B grader (not in the app yet) | errors caught 63.6% → **88.5%** on synthetic answers · failed calls 43 → **1** of 178 |

### 📱 Apps & Learning Tools

| Project | What it is |
|---|---|
| [**Interview&nbsp;Prep**](https://github.com/HomieL/adalyn-interview-prep) | Desktop app for interview practice · Tauri with a Rust backend, streaming from Claude, Gemini and OpenAI |
| [**trace.run**](https://github.com/HomieL/trace-run)<br/>[open](https://homiel.github.io/trace-run/) | 11 interview problems you step through one line at a time, with the data structure drawn next to the code |
| [**AlgoQuest**](https://github.com/HomieL/algo-quest)<br/>[play](https://homiel.github.io/algo-quest/) | Short lessons on algorithm patterns · the stack game works out each right move by running the algorithm |

### 🛠️ Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" alt="Go"/>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript"/>
  <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java"/>
  <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust"/>
  <img src="https://img.shields.io/badge/SQL-4169E1?style=flat-square" alt="SQL"/><br/>
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes"/>
  <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square" alt="AWS"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white" alt="Terraform"/>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white" alt="Prometheus"/><br/>
  <img src="https://img.shields.io/badge/vLLM-30A2FF?style=flat-square&logo=vllm&logoColor=white" alt="vLLM"/>
  <img src="https://img.shields.io/badge/SGLang-444444?style=flat-square" alt="SGLang"/>
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js"/>
  <img src="https://img.shields.io/badge/Figma-F24E1E?style=flat-square&logo=figma&logoColor=white" alt="Figma"/>
</p>

<div align="center">
  <sub>The numbers come from runs kept in each repo or pull request, with the setup and the caveats next to them.</sub>
</div>
