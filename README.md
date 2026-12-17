<div align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=900&color=B4552F&center=true&vCenter=true&width=620&lines=Hi%2C+I'm+Adalyn+Lou+%F0%9F%91%8B;Product+designer+%E2%86%92+software+engineer;I+build+for+the+moment+something+breaks" alt="Hi, I'm Adalyn Lou"/>
  <p>
    <strong>A bad deploy, a stuck GPU job, a UI change nobody asked for: I write the software that explains it and fixes it.</strong>
  </p>
  <p>
    <a href="https://homiel.github.io"><img src="https://img.shields.io/badge/Portfolio-homiel.github.io-B4552F?style=flat-square&logo=githubpages&logoColor=white"/></a>
    <a href="https://www.linkedin.com/in/adalynlou"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white"/></a>
    <a href="mailto:adalyn.design@gmail.com"><img src="https://img.shields.io/badge/Email-adalyn.design%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white"/></a>
    <img src="https://img.shields.io/badge/📍_SF_Bay_Area-555555?style=flat-square"/>
  </p>
  <p>
    <a href="#-featured-projects">🚀 Projects</a> ·
    <a href="#-experience--education">💼 Experience</a> ·
    <a href="#%EF%B8%8F-tech-stack">🛠️ Stack</a> ·
    <a href="#-lets-talk">📫 Contact</a>
  </p>
</div>

<table>
<tr>
<td align="center" width="25%">🎯 <b>Looking for</b><br/>Summer 2027<br/><sub>SDE internship</sub></td>
<td align="center" width="25%">🎓 <b>Studying</b><br/>M.S. CS @ Northeastern<br/><sub>GPA 4.0 · Dec 2027</sub></td>
<td align="center" width="25%">🎨 <b>Before code</b><br/>5 years of product design<br/><sub>Comcast / Xfinity · startups</sub></td>
<td align="center" width="25%">🔭 <b>Right now</b><br/>Upstreaming to HolmesGPT<br/><sub><a href="https://github.com/HolmesGPT/holmesgpt/pull/2375">CNCF Sandbox · PR #2375</a></sub></td>
</tr>
</table>

## 🚀 Featured projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://homiel.github.io/work/unwrite/"><img src="assets/unwrite.jpg" alt="unwrite comparing three recovery methods on the same bad deploy"/></a>

### ⏪ [unwrite](https://github.com/HomieL/unwrite)
**A bad deploy corrupted your data. Undo only its writes, while traffic keeps flowing.**

<img src="https://img.shields.io/badge/silently_wrong_on_real_AWS-0_vs_723--861-B4552F?style=flat-square"/>
<img src="https://img.shields.io/badge/52_repairs-5.2s_plan_·_4.9s_apply-B4552F?style=flat-square"/>

Tags every write to DynamoDB and S3 with the deploy that made it, replays history without the bad ones, then repairs with compare-and-set on Step Functions.

<sub>Python · AWS CDK · Lambda · Step Functions · CloudTrail</sub><br/>
[**Case study →**](https://homiel.github.io/work/unwrite/) · [Code](https://github.com/HomieL/unwrite)

</td>
<td width="50%" valign="top">
<a href="https://homiel.github.io/work/ui-sentinel/"><img src="assets/ui-sentinel.jpg" alt="UI Sentinel flagging one intended change and one regression on a product page"/></a>

### 🛡️ [UI Sentinel](https://github.com/HomieL/ui-sentinel)
**An AI agent changed your UI. Did it do what you asked, and nothing else?**

<img src="https://img.shields.io/badge/caught_on_unseen_pages-10%2F11-B4552F?style=flat-square"/>
<img src="https://img.shields.io/badge/false_findings-375_→_0-B4552F?style=flat-square"/>
<img src="https://img.shields.io/badge/throughput-7×_after_a_GIL_fix-B4552F?style=flat-square"/>

Compiles the request into Playwright assertions once, then checks the PR layer by layer: DOM, then geometry, then pixels.

<sub>Python · FastAPI · Playwright · PostgreSQL queue · C++</sub><br/>
[**Case study →**](https://homiel.github.io/work/ui-sentinel/) · [Code](https://github.com/HomieL/ui-sentinel)

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://homiel.github.io/work/kueue-toolset/"><img src="assets/kueue-toolset.jpg" alt="HolmesGPT explaining why a GPU job is stuck in Pending"/></a>

### ☸️ [Kueue toolset for HolmesGPT](https://github.com/HomieL/holmesgpt-kueue-toolset)
**A GPU training job has been Pending for 20 minutes. Why?**

<img src="https://img.shields.io/badge/scenarios_diagnosed-6%2F6_on_real_Kueue-B4552F?style=flat-square"/>
<a href="https://github.com/HolmesGPT/holmesgpt/pull/2375"><img src="https://img.shields.io/badge/upstream-PR_%232375-555555?style=flat-square&logo=github"/></a>

Read-only tools that let the on-call agent walk Job → Workload → queues → admission checks and name the root cause, under least-privilege RBAC.

<sub>Python · Kubernetes · Kueue · kind · LLM evals</sub><br/>
[**Case study →**](https://homiel.github.io/work/kueue-toolset/) · [Code](https://github.com/HomieL/holmesgpt-kueue-toolset)

</td>
<td width="50%" valign="top">
<a href="https://frenchlearningplatform.vercel.app"><img src="assets/tcf-coach.jpg" alt="TCF French Learning Platform Today screen"/></a>

### 📚 [TCF French Learning Platform](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform)
**An exam coach where the model can suggest, but never write, the learner's record.**

<img src="https://img.shields.io/badge/B2_vocab_coverage-89.8%25_→_93.9%25-B4552F?style=flat-square"/>
<a href="https://frenchlearningplatform.vercel.app"><img src="https://img.shields.io/badge/live-no_sign--up-2EA44F?style=flat-square&logo=vercel&logoColor=white"/></a>

A persistent learner model with spaced review. Claude grades writing behind a state machine that owns every write.

<sub>TypeScript · Next.js · Postgres · Claude · Vercel</sub><br/>
[**Case study →**](https://homiel.github.io/work/tcf-coach/) · [Code](https://github.com/HomieL/TCF-Agentic-French-Learning-Platform) · [Live](https://frenchlearningplatform.vercel.app)

</td>
</tr>
</table>

### 🧩 Also built

<table>
<tr>
<td width="33%" valign="top">
  <a href="https://homiel.github.io/work/interview-prep/"><img src="assets/interview-prep.jpg" alt="Adalyn Interview Prep desktop app"/></a>
  <p><b><a href="https://github.com/HomieL/adalyn-interview-prep">Interview Prep</a></b><br/><sub>Desktop interview coach. A Rust backend streams three LLM providers.</sub><br/><sub>Tauri 2 · Rust</sub></p>
</td>
<td width="33%" valign="top">
  <a href="https://homiel.github.io/trace-run/"><img src="assets/trace-run.jpg" alt="trace.run stepping through Number of Islands"/></a>
  <p><b><a href="https://github.com/HomieL/trace-run">trace.run</a></b> · <a href="https://homiel.github.io/trace-run/">live</a><br/><sub>Interview algorithms one line at a time, narrated by a robot named Bit.</sub><br/><sub>One file · no build step</sub></p>
</td>
<td width="33%" valign="top">
  <a href="https://homiel.github.io/algo-quest/"><img src="assets/algoquest.jpg" alt="AlgoQuest stack lesson"/></a>
  <p><b><a href="https://github.com/HomieL/algo-quest">AlgoQuest</a></b> · <a href="https://homiel.github.io/algo-quest/">live</a><br/><sub>Bite-size algorithm lessons where every answer is computed by the algorithm itself.</sub><br/><sub>JavaScript · Python in the browser</sub></p>
</td>
</tr>
</table>

## 💼 Experience & education

<table>
<tr>
<td valign="top" width="55%">

**🌱 Experience**

**Dabbers LLC** · UX/UI Designer <code>2024.2 – 2026.3</code><br/>
<sub>Built Shopify storefront components in Liquid + JS</sub>

**Comcast / Xfinity** · Product Designer <code>2021.8 – 2023.7</code><br/>
<sub>iOS & Android onboarding · Figma migration</sub>

**Designity** · UX/UI Designer <code>2021.6 – 2024.6</code><br/>
<sub>Workflows for an AI telemetry platform</sub>

**Slang.AI** · Conversation Designer <code>2020.11 – 2021.5</code><br/>
<sub>Conversational self-service flows in Dialogflow · CSAT **50% → 76%**</sub>

</td>
<td valign="top" width="45%">

**🎓 Education**

**Northeastern University** <code>2026 – Dec 2027</code><br/>
<sub>M.S. Computer Science · GPA 4.0</sub>

**Pratt Institute** <code>2019 – 2021</code><br/>
<sub>M.S. Information Experience Design</sub>

**UC San Diego** <code>2015 – 2019</code><br/>
<sub>B.S. Cognitive Science (HCI)</sub>

</td>
</tr>
</table>

## 🛠️ Tech stack

**Languages** &nbsp;
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white"/>
<img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white"/>
<img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white"/>
<img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white"/>
<img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white"/>

**Cloud & infra** &nbsp;
<img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white"/>
<img src="https://img.shields.io/badge/DynamoDB-4053D6?style=flat-square&logo=amazondynamodb&logoColor=white"/>
<img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white"/>
<img src="https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/>
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white"/>

**Frameworks & AI** &nbsp;
<img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white"/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white"/>
<img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white"/>
<img src="https://img.shields.io/badge/Tauri-24C8D8?style=flat-square&logo=tauri&logoColor=white"/>
<img src="https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white"/>
<img src="https://img.shields.io/badge/Claude_·_MCP-111111?style=flat-square&logo=anthropic&logoColor=white"/>

**Design** &nbsp;
<img src="https://img.shields.io/badge/Figma-F24E1E?style=flat-square&logo=figma&logoColor=white"/>
<img src="https://img.shields.io/badge/Design_systems-B4552F?style=flat-square"/>
<img src="https://img.shields.io/badge/User_research-B4552F?style=flat-square"/>

## 📫 Let's talk

<div align="center">
  <a href="mailto:adalyn.design@gmail.com"><img src="https://img.shields.io/badge/Email_me-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
  <a href="https://www.linkedin.com/in/adalynlou"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
  <a href="https://homiel.github.io"><img src="https://img.shields.io/badge/All_case_studies-B4552F?style=for-the-badge&logo=githubpages&logoColor=white"/></a>
  <br/><br/>
  <sub>Every number above comes from a results file or a real run in its repo. Each <a href="https://homiel.github.io">case study</a> lists the method and the caveats.</sub>
</div>
