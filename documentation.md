# GFC Financial Insights Chatbot — Documentation

**Prepared by:** Manahil Imran, Data Scientist, BCG GenAI Consulting Team
**Task:** Task 2 — AI-Powered Financial Chatbot Prototype

## What it does

This is a **rule-based prototype chatbot** (no machine learning or true NLP) that answers
questions about the financial performance of Microsoft, Tesla, and Apple for fiscal years
2023–2025, using the dataset produced in Task 1.

It works by scanning the user's typed question for keywords — a company name, a financial
metric (e.g. "revenue," "net income"), a year, and/or words like "compare" or "changed" — and
uses that combination to decide what to answer. It then looks up the actual number from the
Task 1 dataset rather than returning a fixed, pre-written sentence, so its answers stay accurate
if the underlying data is updated.

## Supported query types

1. **Direct lookups** — "What is Tesla's net income in 2023?"
2. **Year-over-year trend questions** — "How has Apple's revenue grown?" (compares the two most
   recent years available)
3. **Company comparisons** — "Compare Microsoft and Apple in 2025" (currently compares revenue)
4. **Follow-up questions** — "What about net income?" (the bot remembers the company from the
   previous question, so the user doesn't have to repeat it)

Recognized companies: Microsoft, Tesla, Apple
Recognized metrics: Total Revenue, Net Income, Total Assets, Total Liabilities, Operating Cash Flow

## Error handling

- If no year is mentioned, the bot defaults to the most recent year (2025).
- If no company is mentioned and none was mentioned previously in the conversation, the bot asks
  the user to specify one rather than guessing.
- If the question doesn't match any recognized pattern (e.g. "What is the weather today?"), the
  bot explains what it *can* answer instead of failing silently.
- Empty input is handled without crashing.

## Limitations

- **No real natural language understanding.** The bot matches keywords, not meaning. A
  differently-phrased question that doesn't contain a recognized keyword (e.g. "Is Tesla doing
  well?") will not be understood, even though a human would understand it easily.
- **Only 3 companies, 3 years, 5 metrics.** It has no data outside the Task 1 dataset and cannot
  answer questions about any other company, year, or financial concept (e.g. it doesn't know
  what a P/E ratio is).
- **Comparisons are revenue-only.** The "compare" feature only compares Total Revenue between two
  companies; it doesn't yet generalize to other metrics.
- **Growth calculations are limited to the latest two years.** It can't currently answer "how did
  revenue change between 2023 and 2024" specifically — only the most recent year-over-year change.
- **No conversation memory beyond the last company mentioned.** It doesn't track anything else
  from earlier in the conversation (e.g. a previously mentioned year or metric).
- **This is a prototype**, built to demonstrate rule-based logic per the task scope. A production
  version would need real NLP (to handle open-ended phrasing), a larger and live-updating dataset,
  and more robust conversation memory — which is exactly why this project has dedicated NLP and
  ML engineering roles beyond this task.

## Files included

- `chatbot.py` — the chatbot source code (data layer + rule-based logic + interactive runner)
- `financial_data.csv` — the Task 1 dataset the chatbot reads from
- `run_tests.py` — script used to test the chatbot with a batch of sample queries
- `test_results.txt` — saved output from the test run above
- `documentation.md` — this file
