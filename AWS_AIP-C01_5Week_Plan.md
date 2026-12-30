# AWS Certified Generative AI Developer – Professional (AIP-C01) · 5-Week Plan

> **Runs in parallel.** The master schedule reserves no time for this plan; fit its hours in yourself.

**Dates:** Mon Jan 4 → **Sat Feb 6 2027** (exam day) · all times IST
**Replaces:** `AWS_SAP-C02_9Day_Plan.md`. AWS retired SAP-C02 on Nov 16 2026, so that plan is archived.

---

## Why AIP-C01, and why 5 weeks

- **It fits the target role.** The exam tests building GenAI apps on AWS: model integration, RAG, agents, guardrails, cost and evaluation. It is practical, hands-on material.
- **The stated bar.** AWS asks for about 2 years of building on AWS and 1 year of hands-on GenAI. With that background, prep is mostly filling gaps and learning the exam's style.
- **Why 5 weeks:** 9 days was a cram. Eight weeks or more would delay the next study block. Five weeks at about 8 hours a week gives roughly 40 focused hours. That's enough for 3 full practice exams with full review, plus one week per domain group.
- **SAP-C03 is parked.** It's worth considering later in 2027 once its practice material matures (it launched Nov 17 2026).

---

## Exam facts (check before booking)

| Item | Value | Source |
|---|---|---|
| Passing score | 750 / 1000, compensatory (pass overall, not per domain) | AWS exam guide |
| Scored questions | 65 scored + 10 unscored | AWS exam guide |
| Question types | Multiple choice, multiple response; the beta also had ordering and matching | AWS guide, Tutorials Dojo |
| Duration / price | Beta was 85 questions, 204 min, $150. **The general-release format may differ. Check the official page when booking.** | Tutorials Dojo (Jan 2026) |

### Domain weights

| Domain | Weight | Week |
|---|---|---|
| 1 · Foundation model integration, data management and compliance | **31%** | 1–2 |
| 2 · Implementation and integration | **26%** | 2 |
| 3 · AI safety, security and governance | **20%** | 3 |
| 4 · Operational efficiency and optimization | **12%** | 3 |
| 5 · Testing, validation and troubleshooting | **11%** | 4 |

**Booking:** Sat Feb 6, start **11:30 AM–12:00 PM** (you sleep 2:45 to 10:00 AM). Eat a full breakfast at 10:20; lunch is after the exam, around 3:30 PM. Online-proctored or at a Pearson VUE test centre. Book in week 1. A fixed date is what keeps a 5-week plan honest.

---

## Where the hours come from (5 PM – 2 AM shift)

| Day | Block | AIP-C01 time | Rest of the block |
|---|---|---|---|
| Mon / Wed / Fri (strength days) | 1:00–2:15 PM | 50 min | 25 min DSA, no AI (keeps coding warm) |
| Tue / Thu (yoga/walk days) | 12:30–2:15 PM | 80 min | 25 min DSA |
| Sat | 3:00–6:15 PM, after the 2:30 lunch (replaces the hobby and behavioral slots for 5 weeks) | about 3 hrs; practice-exam Saturdays run to 6:25 PM, then the 6:30 snack | — |
| Sun | 12:30–1:30 PM | 1 hr error-log review | Rest of the day stays rest and batch prep |

**About 8 hours a week on AIP-C01, plus about 2 hours of DSA maintenance.**

---

## Week-by-week

> The services below are the ones that usually appear for these domains. **In week 1, match each one to the official exam guide's task statements.** The guide decides what's in scope, not this list.

### Week 1 (Jan 4–10) · Baseline + Domain 1, part 1
- **Mon:** take the free AWS or Tutorials Dojo sampler **cold**, untimed. Log every miss by domain. This is your baseline.
- Model choice and invocation: Bedrock model catalogue, inference parameters, the Converse API, streaming, on-demand vs cross-Region inference.
- RAG data path: Bedrock Knowledge Bases, chunking strategies, embedding models, vector store options and their trade-offs, sync and ingestion.
- **Compliance:** KMS encryption, data residency, what Bedrock does and doesn't keep.
- **Sat:** read the official exam guide line by line and tick each task statement Confident / Shaky / New.

### Week 2 (Jan 11–17) · Domain 1, part 2 + Domain 2
- Data pipelines feeding GenAI apps: S3, Glue or Lambda pre-processing, metadata filtering.
- Agents: Bedrock Agents and action groups, AgentCore, tool use, Lambda and Step Functions orchestration, prompt management and flows.
- Integration: API Gateway + Lambda front ends, async patterns (SQS/EventBridge).
- **Sat build (3 hrs):** a small RAG + agent in your own account. Hands-on memory beats re-reading.

### Week 3 (Jan 18–24) · Domain 3 + Domain 4
- **Governance:** Guardrails (content filters, denied topics, PII redaction, contextual grounding), IAM least privilege, VPC endpoints/PrivateLink, model invocation logging, CloudTrail, audit retention.
- Responsible AI: bias, transparency, human review points.
- **Optimization:** on-demand vs provisioned throughput vs batch inference, prompt caching, model distillation and smaller-model routing, response caching, quotas and throttling.
- **Sat:** first **full timed practice exam** (3:00–6:25 PM). Then review every question, right or wrong.

### Week 4 (Jan 25–31) · Domain 5 + weak spots
- Evaluation: Bedrock model evaluation, RAG evaluation, LLM-as-judge, human evaluation, regression sets.
- Troubleshooting: throttling, quota increases, latency, poor retrieval vs poor generation, hallucination diagnosis, CloudWatch metrics and alarms.
- Drill whichever domain scored lowest in practice exam 1.
- **Sat:** **practice exam 2**, timed (3:00–6:25 PM).
- **Gate (Sun Jan 31):** **75% or higher** on practice exam 2 → keep Feb 6. **Below 70%** → move the exam 1 week (check AWS's reschedule window when you book).

### Week 5 (Feb 1–6) · Sharpen and sit
- **Mon–Tue:** go back through the error log. Re-explain every miss in one line ("chose X because… correct is Y because…").
- **Tue + Thu:** **practice exam 3, split in two timed halves.** Do about 40 questions in each 12:30–2:15 PM block at exam pace. No weekday block fits a full 3½-hour exam, so two timed halves is the honest substitute.
- **Wed:** weak-domain drills only.
- **Fri:** light. Flashcards for 30 min, then stop. Normal sleep.
- **Sat Feb 6 · exam.** Normal breakfast, 4-7-8 breathing before you start, no studying that morning.

---

## Exam-day pacing (kept from the SAP plan)
- Finish the first pass with about 30 min left; spend it on flagged questions.
- **FLAG → SKIP → RETURN** on anything over about 3 min.
- Multiple-response questions: count how many answers it asks for before reading the options.
- Two answers both look right → pick the one that meets *every* requirement in the question (cost, latency, compliance), not the most powerful service.

## Error log format (same one you used for SAP)
```
Date · Practice set · Q#
Domain · Concept (e.g. Guardrails contextual grounding)
Why I chose wrong · What the right answer depends on
Re-test date
```

---

## Resources
- **Primary:** official exam guide + AWS official practice question set (Skill Builder).
- **Practice exams:** Tutorials Dojo AIP-C01 practice exams (free sampler first).
- **Docs:** Amazon Bedrock user guide (Knowledge Bases, Agents, Guardrails, Evaluations, Inference).
- **Hands-on:** your own AWS account for the week-2 build; free tier where it applies, so check costs first.

## Sources
- [AWS AIP-C01 exam guide](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01.html)
- [AWS certification page](https://aws.amazon.com/certification/certified-generative-ai-developer-professional)
- [Tutorials Dojo AIP-C01 study path](https://tutorialsdojo.com/aws-certified-generative-ai-developer-professional-study-path/)
- [Pluralsight: AIP-C01 overview](https://www.pluralsight.com/resources/blog/cloud/new-aws-aip-c02-exam)
- [AWS: SAP-C02 retirement / SAP-C03 launch](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

**Last updated:** Dec 30 2026
