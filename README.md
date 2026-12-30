# Night-Shift Operating System

A single-page, day-by-day planner for a **5 PM – 2 AM night shift (IST)**: sleep, meals with macros, workouts, ankle mobility, skin and hair care, and interview prep.

**→ [Open the planner](index.html)** · works on any device, no install.

---

## What's in it

| File | What it is |
|---|---|
| [index.html](index.html) | Interactive planner. Pick a day to see its timeline. Cycle-phase chips switch the drink, seeds and fruit of the day. ☰ Plans opens the reference tabs. |
| [Master_Schedule.md](Master_Schedule.md) | Readable summary: weekday A/B days, weekends, weekly anchors, current phases |
| [Balanced_Week_Menu.md](Balanced_Week_Menu.md) | 7-day menu with estimated macros per meal |
| [Morning_Drinks_and_Sprouts_Prep.md](Morning_Drinks_and_Sprouts_Prep.md) | How to make the morning drinks and sprouts |
| [AWS_AIP-C01_5Week_Plan.md](AWS_AIP-C01_5Week_Plan.md) | AWS exam plan, run in parallel (not part of the daily schedule) |
| [Roadmap.md](Roadmap.md) | Long-range fitness roadmap in blocks |
| [Interview_Prep.md](Interview_Prep.md) | 12-week senior GenAI interview sprint, Jan 4 – Mar 28 |

## The day at a glance

| Time | Block |
|---|---|
| 10:00 AM | Wake · morning drink · skincare · ankle mobility |
| 11:00 | Strength (Mon/Wed/Fri) or yoga/walk (Tue/Thu) |
| 12:20 PM | Breakfast (after training) |
| 1:00–2:15 | Interview prep |
| 2:30 | Lunch (biggest meal) |
| 5:00 PM – 2:00 AM | Work · 7:30 snack · 9:30 dinner break |
| 2:10–2:45 AM | Skincare · diary · sleep (7¼ hrs, every day) |

## How it's built
- One self-contained HTML file: plain JavaScript, no framework, no tracking.
- Each day is generated from rules (weekday type, cycle phase, plan week), so there is no year-long table to maintain.
- The public copy is produced from a private master by a script that strips personal details and fails if any remain.

*Estimates (macros, timings) are general guidance, not professional advice.*
