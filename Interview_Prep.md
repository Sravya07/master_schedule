# Interview Prep 2027 · Senior GenAI Engineer

**Timeline:** interview sprint **Jan 4 → Mar 28 2027 (12 weeks)** · all times IST

---

## 1. How interviews changed in 2025–26 (what this plan is built around)

The big shift: **coding rounds now come in two modes.** Some companies allow an AI assistant and judge how well you use it. Others ban AI outright and record the session. You need to be good at both.

| Company | Coding round today | Other rounds | What it means for prep |
|---|---|---|---|
| **Google** | Piloting a **Gemini-assisted code-comprehension round**: read, debug and optimize an existing codebase. Reported May 2026 for junior and mid-level roles on select US teams, with expansion planned. Since 2025, at least **one round is in person** again, to counter AI cheating. | **Googleyness & Leadership now includes a technical design talk on your own past work.** System design for senior roles stays largely AI-free. | Expect classic coding *plus* possibly the AI round. Be ready to whiteboard in person. Prepare a 20-min deep dive on one of your systems. |
| **Meta** (optional) | **AI-enabled coding round** (pilot Oct 2025, rolling out through 2026): 60 min in CoderPad with a **multi-file codebase** and a choice of models. Replaces one coding round. You write the code yourself; the assistant can't edit files. | Product and design rounds have little or no AI. | This format is the template others are copying. Practising it makes you fluent for Google's and Microsoft's versions too. |
| **Microsoft** | **One AI-assisted round on some teams** (CoreAI, GitHub, Copilot, Windows), usually alongside 3–4 traditional no-AI rounds. Recruiters have allowed Copilot, Claude, Claude Code and ChatGPT. Not company-wide. | Standard system design and behavioral. | Ask the recruiter which tools are allowed. Debugging and improving the AI's code earns extra credit. |
| **Nvidia** | **No unapproved AI; using it disqualifies you.** Sessions are recorded. Expect building data structures **from scratch** (LRU cache, hashmap, no stdlib shortcuts), C/C++ in online assessments, and multithreading or CUDA follow-ups. | System design on **distributed training, GPU use and node failure**. ML roles add fundamentals: backprop, gradient descent, transformers, positional embeddings. | Strict no-AI practice. Concurrency basics. ML fundamentals refresher for GenAI roles. |

**What every company now scores on AI-assisted rounds** (the sources agree):
1. Break the problem down **before** you prompt.
2. **Review generated code critically.** Find its bug, edge case or inefficiency.
3. Explain complexity and design choices **without** the AI.
4. Know **when not to use it.** Over-reliance gets explicit negative feedback.
5. Read **existing code you didn't write.** Comprehension, extension and debugging have replaced blank-page puzzles in these rounds.

**Ask every recruiter, first call:** *"Is AI allowed in any round? Which tool? Is any round in person? Is there a GenAI or ML-specific round?"*

---

## 2. The four pillars and how time is split

| Pillar | Share of study time | Why |
|---|---|---|
| **A. Coding (two modes)** | 40% | Still the most common reason candidates fail. No-AI is required for Nvidia and most Microsoft and Google rounds; AI-assisted for Meta, the Google pilot and some Microsoft teams. |
| **B. System design (classic + LLM)** | 25% | The senior-level decider. |
| **C. GenAI depth** | 15% | RAG, agents, evals, guardrails, cost. Make each topic crisp out loud. |
| **D. Behavioral + "deep dive on your work"** | 20% | Google's G&L now includes a technical design talk on your past work. Senior bar = ownership, judgment, influence. |

---

## 3. Daily blocks (5 PM – 2 AM shift)

| Day | Block | Content |
|---|---|---|
| **Mon / Wed / Fri** (strength) | **1:00–2:15 PM** | 45 min coding (Mon/Wed **no AI**, Fri **AI-assisted codebase drill**) + 30 min system design (Mon/Wed) or GenAI depth (Fri) |
| **Tue / Thu** (yoga/walk) | **12:30–2:15 PM** | 45 min coding (no AI) + 60 min LLM system design (Tue) or behavioral and deep-dive practice (Thu) |
| **Sat** | **3:00–4:30 PM** | **Mock interview** 60 min + 30 min debrief. Rotate: no-AI coding → system design → AI-assisted coding → LLM system design |
| **Sat** | 5:30–6:15 PM | Story practice out loud, recorded |
| **Sun** | 12:30–1:30 PM (optional) | Error-log review |
| Work breaks | 5 min, twice a week | One easy problem on paper, or re-read one story |

**Interview slots:** book **11:30 AM–3:30 PM IST** so you finish before the 4:15 get-ready. Take leave or a half day for full loops. Never take a loop after a short sleep.

---

## 4. Pillar A · Coding

### A1. No-AI ladder (Java · 12 weeks, two patterns a week)
| Week | Patterns | Anchor problems |
|---|---|---|
| 1 | Arrays + two pointers · hashing / prefix sums | LC 1, 15, 560 |
| 2 | Sliding window · strings | LC 3, 76, 438 |
| 3 | Stacks (monotonic) · queues / deque | LC 739, 42, 239 |
| 4 | Binary search (incl. on the answer) · intervals | LC 33, 875, 56 |
| 5 | Linked lists · **design from scratch: LRU, hashmap** (Nvidia) | LC 146, 706, 23 |
| 6 | Trees / BST · BFS / DFS | LC 102, 236, 230 |
| 7 | Graphs · topological sort | LC 200, 207, 210 |
| 8 | Heaps / top-K · greedy | LC 347, 621, 435 |
| 9 | DP I (1-D) · DP II (2-D / strings) | LC 322, 1143, 72 |
| 10 | Backtracking · tries | LC 46, 79, 208 |
| 11 | **Concurrency basics** (thread-safe cache, producer-consumer) · company-tagged sets | Nvidia / Microsoft tagged |
| 12 | Mixed timed sets · maintenance during loops | — |

Rule per problem: **think and speak for 5 min before coding**, state complexity, test with edge cases out loud. One new problem + one error-log redo per session.

### A2. AI-assisted codebase drills (Fridays + every 4th mock)
Set up a practice repo with 3–5 files (an API, a service, a test file). Weekly drill (45 min):
1. **10 min:** read the code **without AI**. Write a 3-line summary of what it does.
2. **25 min:** do the task (add an endpoint, fix a failing test, handle a new constraint). Prompt for *narrow* pieces only. **Read every line before accepting it.**
3. **10 min:** explain out loud what the AI got wrong or what you changed, and the complexity.
Tools: rotate Claude, Copilot and Gemini so no single assistant's habits become a crutch.

---

## 5. Pillar B · System design

| Week | Topic |
|---|---|
| 1 | Framework: requirements → estimates → API → data → scale → trade-offs |
| 2 | Caching, CDNs, rate limiting |
| 3 | Queues, async, exactly-once vs at-least-once |
| 4 | Databases: SQL vs NoSQL, sharding, replication |
| 5 | **LLM serving & routing:** fallback, cost-aware routing, quotas |
| 6 | **RAG at scale:** ingestion, chunking, hybrid retrieval, re-ranking, freshness |
| 7 | **Agent systems:** tool use, state, retries, human-in-the-loop, sandboxing |
| 8 | **Guardrails & governance:** PII, policy enforcement, audit logs, block vs log |
| 9 | **LLM evaluation & observability:** offline evals, online metrics, LLM-as-judge, drift |
| 10 | Classics: feed, chat, notifications |
| 11 | **Nvidia-flavoured:** distributed training, GPU scheduling, failure recovery |
| 12 | Full mocks only |

For every design, finish with **cost, latency, failure modes, and how you'd evaluate it**. That's the senior signal in GenAI design.

---

## 6. Pillar C · GenAI depth (be able to explain each in 2 minutes)
- Transformer basics: attention, positional embeddings, KV cache, why context length costs what it does
- RAG failure modes: retrieval miss vs generation error, and how you tell them apart
- Agents: planning loops, tool-call errors, loop limits, cost blow-ups
- Evals: golden sets, LLM-as-judge bias, regression gates in CI
- Serving: batching, quantization, prompt caching, provisioned vs on-demand
- Safety: prompt injection, guardrails, PII redaction, audit trails
- Fine-tuning vs RAG vs prompting: when each wins


---

## 7. Pillar D · Behavioral and the "deep dive on your work"

### Story coverage
Prepare one story each for: hardest system, scale and reliability, ambiguity, catching a risk early, data rigor, a trade-off, a mistake, changing requirements.
Use only numbers you can back with a dashboard, ticket or doc. End every story with its outcome.

### Deep-dive prep
Prepare a 20-minute walkthrough of one system: the problem, the architecture diagram, 3 key decisions with the alternatives you rejected, one failure and what you changed, and what you'd do differently. Practise it at a whiteboard.

## 8. Phases and checkpoints

| Phase | Dates | Focus |
|---|---|---|
| **1 · Rebuild** | Jan 4 – Jan 31 (wks 1–4) | Ladder wks 1–4 · design wks 1–4 · first two mocks · **start referral outreach in week 3** |
| **2 · Apply + sharpen** | Feb 1 – Feb 28 (wks 5–8) | Applications and recruiter screens · LLM design wks 5–8 · weekly mocks |
| **3 · Loops** | Mar 1 – Mar 28 (wks 9–12) | Company-specific prep · interview-week override |

### Readiness gates
- **Jan 31 (before applying):** about 70% of timed mediums solved in 35 min, no AI · 2 system design mocks rated "hire" by a peer or platform · story numbers checked · AI-assisted drill done 4×.
- **Before each loop:** recruiter answers to the four questions in §1 · company-tagged set done · deep dive rehearsed twice.

### Interview-week override
- 2 maintenance workouts (walk or yoga) · maintenance calories for the 3 days around the loop
- Study = only that company's format, plus stories
- **Sleep stays 2:45–10:00 AM.** Book loops from 11:30 AM, take leave on loop day.

---

## 9. Mock debrief log
```
Date · Company (if any) · Type: Coding-noAI | Coding-AI | SD | LLM-SD | Behavioral
Result: hire / lean hire / no hire (self or peer)
What went wrong · root cause · fix
AI use (if allowed): when I prompted · what I rejected · what I'd do differently
Timing · Anxiety 1–10
```

## 10. Resources
- **Coding:** LeetCode (company tags) · NeetCode 150
- **System design:** Hello Interview · ByteByteGo · *AI Engineering* (Chip Huyen) for LLM systems
- **Mocks:** interviewing.io · Exponent · peers (rotate no-AI and AI-allowed)
- **Format updates:** re-check the sources below before each company's loop. These formats are changing every few months.

## Sources
- [Google pilot: AI-assisted coding round (UMiami Career, May 2026)](https://customcareer.miami.edu/blog/2026/05/14/googles-ai-assisted-coding-interview-2026-guide/)
- [Google pilot details and candidate reports (Aced)](https://www.aced.io/blog/google-ai-coding-interview)
- [Google brings back in-person interviews (Axios, Aug 2025)](https://www.axios.com/2025/08/12/in-person-task-interview-artificial-intelligence)
- [Meta AI-enabled coding interview (AmigoHelp)](https://www.amigohelp.ai/blog/meta-ai-enabled-coding-interview/)
- [AI-assisted coding at Google and Meta (Refonte, Jun 2026)](https://www.refontelearning.com/blog/ai-assisted-coding-interviews-at-google-and-meta-in-2026)
- [Microsoft AI-assisted coding interview (Educative)](https://www.educative.io/interview/companies/microsoft/ai-assisted-coding-interview)
- [Nvidia SWE interview guide (Aced)](https://www.aced.io/guides/nvidia-software-engineer-interview)

*Note: most format details come from prep sites and candidate reports, not official company statements. Treat them as likely, and confirm with your recruiter.*

**Last updated:** Dec 30 2026
