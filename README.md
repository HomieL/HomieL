<div align="center">
  <h1>Adalyn Lou</h1>
  <p><b>I work on failures that look like success.</b></p>
  <p>Backend and AI infrastructure, mostly for the cases where<br/>everything returns 200 and something is still wrong.</p>
  <p>
    <code>M.S. CS @ Northeastern · GPA 4.0</code>
    <code>SF Bay Area</code>
    <code>Looking for a Summer 2027 internship</code>
  </p>
  <p>
    <a href="https://homiel.github.io">Portfolio</a> ·
    <a href="https://www.linkedin.com/in/adalynlou">LinkedIn</a> ·
    <a href="mailto:adalyn.design@gmail.com">adalyn.design@gmail.com</a>
  </p>
</div>

<table>
<tr>
<th width="20%" align="left">Project</th>
<th width="21%" align="left">It looks fine</th>
<th width="26%" align="left">It isn’t</th>
<th width="33%" align="left">What I built, and what changed</th>
</tr>
<tr><td colspan="4"><b>LLM inference and Kubernetes</b></td></tr>
<tr>
<td valign="top"><b><a href="https://github.com/durable-inference/resume-verify">resume-verify</a></b><br/><sub>LLM stream recovery<br/>Python, vLLM</sub></td>
<td valign="top">A cut-off LLM response resumes and returns 200.</td>
<td valign="top">The chat template closed <code>&lt;think&gt;</code>, so the model skipped the rest of its reasoning.</td>
<td valign="top">Resume from token IDs instead. Output identical to an uninterrupted run: <a href="https://github.com/durable-inference/resume-verify#results"><b>0/33 → 33/33</b></a>.</td>
</tr>
<tr>
<td valign="top"><b><a href="https://homiel.github.io/work/llm-d/">llm-d simulator</a></b><br/><sub>CNCF open source<br/>Go</sub></td>
<td valign="top">A client that survives a failed request looks fault tolerant.</td>
<td valign="top">The simulator could only fail a request before its first token, which is the easy case.</td>
<td valign="top">Four ways to break a stream halfway, and token IDs to resume from. <b>3 PRs merged</b>: <a href="https://github.com/llm-d/llm-d-inference-sim/pull/1040">#1040</a>, <a href="https://github.com/llm-d/llm-d-inference-sim/pull/1094">#1094</a>, <a href="https://github.com/llm-d/llm-d-inference-sim/pull/1108">#1108</a>.</td>
</tr>
<tr>
<td valign="top"><b><a href="https://homiel.github.io/work/llm-d/">llm-d autoscaling</a></b><br/><sub>CNCF open source<br/>Python, PromQL</sub></td>
<td valign="top">Queues are short and <b>95%</b> of requests look on time.</td>
<td valign="top">Load is at 20× (simulated). The router is holding requests, and rejected ones count as instant.</td>
<td valign="top">The scaling advisor now checks the router queue and counts rejections as misses. <b>Merged</b>: <a href="https://github.com/llm-d/llm-d-autoscaling/pull/1717">#1717</a>.</td>
</tr>
<tr>
<td valign="top"><b><a href="https://github.com/HomieL/holmesgpt-kueue-toolset">Kueue toolset</a></b><br/><sub>AI on-call for GPU jobs<br/>Python, Bash, Helm</sub></td>
<td valign="top">The GPU job is just Pending.</td>
<td valign="top">The quota is full, the queue name has a typo, or a higher-priority job took its place.</td>
<td valign="top">Six read-only tools let HolmesGPT work out which. In live runs it <a href="https://homiel.github.io/work/kueue-toolset/"><b>found all three</b></a>.</td>
</tr>
<tr><td colspan="4"><b>Backend and cloud</b></td></tr>
<tr>
<td valign="top"><b><a href="https://github.com/HomieL/unwrite">Unwrite</a></b><br/><sub>Rollback for DynamoDB and S3<br/>Python, AWS</sub></td>
<td valign="top">The bad deploy has been reverted.</td>
<td valign="top">So have good writes that came after it. <b>723 to 861</b> records are wrong and nothing says so.</td>
<td valign="top">Only the bad writes are undone, while traffic keeps flowing. Silently wrong on real AWS: <a href="https://github.com/HomieL/unwrite/blob/main/docs/evaluation.md#real-aws"><b>0</b></a>. What needs a person gets flagged.</td>
</tr>
<tr>
<td valign="top"><b><a href="https://github.com/HomieL/ui-sentinel">UI Sentinel</a></b><br/><sub>Review for AI-written UI<br/>Python, PostgreSQL</sub></td>
<td valign="top">The AI’s pull request does what was asked.</td>
<td valign="top">It also changed something nobody asked for.</td>
<td valign="top">Checks the page against the PR’s intent. Caught <a href="https://github.com/HomieL/ui-sentinel#real-pages-measured-2026-12-10"><b>10 of 11</b></a> regressions, pixel diff caught 2. False alarms: 302 → <b>22</b>.</td>
</tr>
<tr><td colspan="4"><b>AI product</b></td></tr>
<tr>
<td valign="top"><b><a href="https://frenchlearningplatform.vercel.app">TCF French</a></b><br/><sub>French tutor, <a href="https://frenchlearningplatform.vercel.app">live</a> · <a href="https://github.com/HomieL/TCF-Agentic-French-Learning-Platform">code</a><br/>TypeScript, PostgreSQL</sub></td>
<td valign="top">The AI tutor sounds sure of its correction.</td>
<td valign="top">It can be “correcting” something you never wrote.</td>
<td valign="top">The app drops claims that don’t quote you, and the model never writes your record. Error recall after LoRA: <a href="https://github.com/HomieL/TCF-Agentic-French-Learning-Platform/blob/main/docs/grading.md#lora-v2-the-same-recipe-on-synth-v2"><b>63.6% → 88.5%</b></a> on synthetic answers.</td>
</tr>
</table>

<sub>Numbers link to the runs behind them, caveats included. My llm-d pull requests are under my other account, <a href="https://github.com/pulls?q=is%3Apr+author%3AYichenZhou113+org%3Allm-d">YichenZhou113</a>.</sub>

### Open one

<table>
<tr>
<td width="33%" valign="top">
<a href="https://frenchlearningplatform.vercel.app"><img src="assets/tcf-coach.jpg" alt="Today screen of the TCF French learning platform"/></a><br/>
<b><a href="https://frenchlearningplatform.vercel.app">TCF French</a></b><br/><sub>Start as a guest, no account needed</sub>
</td>
<td width="33%" valign="top">
<a href="https://homiel.github.io/trace-run/"><img src="assets/trace-run.jpg" alt="trace.run stepping through Number of Islands"/></a><br/>
<b><a href="https://homiel.github.io/trace-run/">trace.run</a></b><br/><sub>Watch an algorithm run line by line</sub>
</td>
<td width="33%" valign="top">
<a href="https://homiel.github.io/algo-quest/"><img src="assets/algoquest.jpg" alt="An AlgoQuest lesson about stacks"/></a><br/>
<b><a href="https://homiel.github.io/algo-quest/">AlgoQuest</a></b><br/><sub>Algorithm patterns as short lessons</sub>
</td>
</tr>
</table>

Also on the desk: [Interview Prep](https://github.com/HomieL/adalyn-interview-prep), a desktop app with a Rust backend (Tauri) that streams from three LLM providers.

### Before this

I was a product designer for five years. I still start from the same question: what does the person looking at this believe, and is it true?

- **Dabbers**, 2024 to 2026: storefront pages and components in JavaScript and Shopify Liquid
- **Designity**, 2021 to 2024: workflows for an AI telemetry and log-analysis platform
- **Comcast / Xfinity**, 2021 to 2023: onboarding and activation on iOS and Android
- **Slang.AI**, 2020 to 2021: self-service conversation flows; reported satisfaction went from 50% to 76%

Before Northeastern I studied information experience design at Pratt (M.S.) and cognitive science at UC San Diego (B.S.).

### What I work in

Python, Go, TypeScript, Java, Rust, SQL<br/>
vLLM, SGLang, PyTorch, LoRA, tool calling, evals<br/>
Kubernetes, AWS, Docker, Terraform, PostgreSQL, Prometheus<br/>
React, Next.js, Playwright, Figma
