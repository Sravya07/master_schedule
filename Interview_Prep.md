# Interview Prep · Senior GenAI Engineer

A 12-week sprint, Feb 8 to May 2 2027, after the AWS exam. All times IST.

## How coding rounds changed
- Some rounds allow an AI assistant and judge how you use it. Others ban it. Practise both.
- AI-assisted rounds reward: planning before prompting, reviewing generated code, explaining trade-offs without help.
- Expect to read and extend existing code, not only write from a blank page.
- Before any round, confirm whether AI is allowed, which tool, and the format.

## Time split
| Pillar | Share |
|---|---|
| Coding (with and without AI) | 40% |
| System design (classic and LLM) | 25% |
| GenAI depth | 15% |
| Behavioral and past-project deep dive | 20% |

## Weekly blocks
| Day | Time | Content |
|---|---|---|
| Mon / Wed / Fri | 1:00-2:15 PM | Coding + system design (Fri: AI-assisted codebase drill + GenAI depth) |
| Tue / Thu | 12:30-2:15 PM | Coding + LLM system design (Tue) or behavioral (Thu) |
| Sat | 3:00-4:30 PM | Mock session and debrief |
| Sun | 12:30-1:30 PM | Error-log review (optional) |

## Coding ladder (no AI)
| Week | Patterns |
|---|---|
| 1 | Arrays, two pointers, hashing |
| 2 | Sliding window, strings |
| 3 | Stacks and queues |
| 4 | Binary search, intervals |
| 5 | Linked lists, LRU and hashmap from scratch |
| 6 | Trees, BFS and DFS |
| 7 | Graphs, topological sort |
| 8 | Heaps, greedy |
| 9 | Dynamic programming |
| 10 | Backtracking, tries |
| 11 | Concurrency basics |
| 12 | Mixed timed sets |

## AI-assisted drill (45 min)
- 10 min: read the code without AI and summarise it.
- 25 min: do the task with narrow prompts. Read every line before accepting it.
- 10 min: explain what you changed and the complexity.

## System design
| Week | Topic |
|---|---|
| 1 | Framework: requirements, estimates, API, data, scale |
| 2 | Caching and rate limiting |
| 3 | Queues and delivery guarantees |
| 4 | Databases, sharding, replication |
| 5 | LLM serving and routing |
| 6 | Retrieval (RAG) at scale |
| 7 | Agent systems |
| 8 | Guardrails and audit logs |
| 9 | LLM evaluation and observability |
| 10 | Feed, chat, notifications |
| 11 | Distributed training and failure recovery |
| 12 | Full mocks |

## GenAI depth (explain each in 2 minutes)
- Attention, KV cache and context cost
- Retrieval miss vs generation error
- Agent loops, tool errors and cost limits
- Golden sets and regression gates
- Batching, quantization, prompt caching
- Prompt injection and data redaction
- Fine-tuning vs RAG vs prompting

## Behavioral
- Keep one story each for: hardest system, scale, ambiguity, mistake, changing requirements.
- Prepare a 20-minute walkthrough of one system: problem, diagram, three decisions, one failure.
- Use only numbers you can back up.

## Checkpoints
| Phase | Dates | Gate |
|---|---|---|
| Rebuild | Feb 8 - Mar 7 | 70% of timed mediums in 35 min, two design mocks passed |
| Sharpen | Mar 8 - Apr 4 | Weekly mocks |
| Final | Apr 5 - May 2 | Walkthrough rehearsed twice |

## Resources
- LeetCode, NeetCode 150
- Hello Interview, ByteByteGo, AI Engineering (Chip Huyen)
