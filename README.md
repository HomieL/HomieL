I’m Adalyn Lou, a software engineer working on backend and AI infrastructure. I’m doing a master’s in computer science at Northeastern (GPA 4.0), and before that I was a product designer for five years, at Comcast, Slang.AI, Designity and Dabbers.

I live in the Bay Area and I’m looking for a summer 2027 internship.

[Portfolio](https://homiel.github.io) · [LinkedIn](https://www.linkedin.com/in/adalynlou) · [adalyn.design@gmail.com](mailto:adalyn.design@gmail.com)

### llm-d

Four merged pull requests to an open-source project for serving LLMs on Kubernetes. Three are in its vLLM simulator and one is in its autoscaling advisor.

<table>
<thead><tr><th align="left" width="20%">Pull request</th><th align="left" width="48%">What I did</th><th align="left" width="32%">Result</th></tr></thead>
<tbody>
<tr><td valign="top"><a href="https://github.com/llm-d/llm-d-inference-sim/pull/1040">#1040</a></td><td valign="top">Returned token IDs on chat and text completions, in the fields vLLM uses.</td><td valign="top"><b>A client knows exactly what it has received</b></td></tr>
<tr><td valign="top"><a href="https://github.com/llm-d/llm-d-inference-sim/pull/1094">#1094</a></td><td valign="top">Let a request send its prompt as token IDs. Bad input gets the same 400s as vLLM.</td><td valign="top"><b>An answer can continue from the token where it stopped</b></td></tr>
<tr><td valign="top"><a href="https://github.com/llm-d/llm-d-inference-sim/pull/1108">#1108</a></td><td valign="top">Added four ways for a stream to break after a chosen token.</td><td valign="top"><b>Retry code can be tested without a GPU</b></td></tr>
<tr><td valign="top"><a href="https://github.com/llm-d/llm-d-autoscaling/pull/1717">#1717</a></td><td valign="top">Fixed a scaling check that read rejected requests as on time, so it could suggest less capacity during an overload.</td><td valign="top"><b>Rejected requests now count as misses. It had read 95% on time at 20 times the load</b></td></tr>
</tbody>
</table>

### Projects

<table>
<thead><tr><th align="left" width="20%">Project</th><th align="left" width="48%">What I did</th><th align="left" width="32%">Result</th></tr></thead>
<tbody>
<tr><td valign="top"><a href="https://github.com/durable-inference/resume-verify">resume-verify</a></td><td valign="top">Cut 10 real vLLM answers at six points each and resumed them from the text and from the token IDs. Traced the mismatches to the chat template.</td><td valign="top"><b>Text matched 27 of 60, token IDs matched 60 of 60</b></td></tr>
<tr><td valign="top"><a href="https://github.com/HomieL/unwrite">Unwrite</a></td><td valign="top">Built a tool that takes one bad deploy’s writes back out of DynamoDB and S3 while traffic keeps coming. Ran it on AWS against AWS’s own undo tool.</td><td valign="top"><b>0 records left wrong without a warning, against 723 and 861</b></td></tr>
<tr><td valign="top"><a href="https://github.com/HomieL/ui-sentinel">UI Sentinel</a></td><td valign="top">Built a checker for UI pull requests from coding agents. It compares page structure and layout before pixels.</td><td valign="top"><b>10 of 11 bugs found with 22 false alarms. A pixel diff found 2 with 302</b></td></tr>
<tr><td valign="top"><a href="https://github.com/HomieL/holmesgpt-kueue-toolset">Kueue toolset</a></td><td valign="top">Wrote six tools that let HolmesGPT, an AI on-call agent, work out why a GPU job is stuck in a queue.</td><td valign="top"><b>Follows a job through its queue, quota and pods with read-only access</b></td></tr>
<tr><td valign="top"><a href="https://github.com/HomieL/TCF-Agentic-French-Learning-Platform">TCF French</a></td><td valign="top">Designed and built a French course for the TCF Canada exam, <a href="https://frenchlearningplatform.vercel.app">live here</a>. Fine-tuned a 1.7B model to grade answers, which isn’t in the app yet.</td><td valign="top"><b>The model catches 88.5% of errors in a synthetic test set, up from 63.6%</b></td></tr>
</tbody>
</table>

### Smaller projects

<table>
<thead><tr><th align="left" width="20%">Project</th><th align="left" width="80%">What I did</th></tr></thead>
<tbody>
<tr><td valign="top"><a href="https://github.com/HomieL/adalyn-interview-prep">Interview Prep</a></td><td valign="top">Wrote a desktop app for practicing interviews, with a Rust backend that streams from Claude, Gemini and OpenAI.</td></tr>
<tr><td valign="top"><a href="https://homiel.github.io/trace-run/">trace.run</a></td><td valign="top">Made 11 interview problems you can step through one line at a time, with the data structure drawn next to the code.</td></tr>
<tr><td valign="top"><a href="https://homiel.github.io/algo-quest/">AlgoQuest</a></td><td valign="top">Made short lessons on algorithm patterns. In the stack game, the right move is worked out by running the algorithm.</td></tr>
</tbody>
</table>

### Tools

Python, Go, TypeScript, Java, Rust and SQL. vLLM, SGLang, PyTorch and LoRA. Kubernetes, AWS, Docker, Terraform, PostgreSQL and Prometheus. Figma.
