# Financial Chatbot Prototype

A rule-based chatbot prototype that answers questions about the financial performance of Microsoft, Tesla, and Apple (fiscal years 2023–2025), built as part of BCG's GenAI Consulting job simulation on Forage.

## What it does

The chatbot answers natural-language questions like *"What was Tesla's net income in 2023?"* by:
1. Scanning the question for a recognized **company**, **financial metric**, and **year**
2. Looking up the matching value from a real dataset (extracted from each company's SEC 10-K filings)
3. Returning a plain-English answer

It also supports:
- **Follow-up questions** without repeating the company name (e.g. "What about net income?" after asking about Tesla)
- **Year-over-year growth questions** ("How has Apple's revenue grown?")
- **Company comparisons** ("Compare Microsoft and Apple in 2025")
- **Graceful handling** of questions it doesn't understand, instead of failing silently

This is intentionally a **rule-based** system — no machine learning or true NLP — built to demonstrate the fundamentals of chatbot logic (query matching, data retrieval, state management, and error handling) before layering on more advanced techniques.

## Files

| File | Purpose |
|---|---|
| `chatbot.py` | The chatbot — data lookup functions, rule-based logic, interactive command-line runner |
| `financial_data.csv` | Financial dataset (Revenue, Net Income, Assets, Liabilities, Operating Cash Flow) for MSFT, TSLA, AAPL, FY2023–2025 |
| `run_tests.py` | Script that runs a batch of sample questions through the chatbot |
| `test_results.txt` | Saved output from that test run |
| `documentation.md` | Full write-up of functionality, design decisions, and known limitations |

## How to run it

1. Make sure [Python](https://www.python.org/downloads/) is installed
2. Clone or download this repo
3. In a terminal, navigate to the folder and install the one dependency:
   ```
   pip install pandas
   ```
4. Run the chatbot:
   ```
   python chatbot.py
   ```
5. Ask it a question at the `You:` prompt, e.g.:
   ```
   What was Tesla's net income in 2023?
   ```
6. Type `quit` to exit.

## Example interaction

```
You: What was Tesla's net income in 2023?
Bot: Tesla's net income in 2023 was $14,974 million.

You: What is Microsoft's revenue in 2025?
Bot: Microsoft's total revenue in 2025 was $281,724 million.

You: What about net income?
Bot: Microsoft's net income in 2025 was $101,832 million.

You: Compare Tesla and Apple in 2024
Bot: In 2024, Tesla's revenue was $97,690M compared to Apple's $391,035M.
```

## Limitations

- Keyword-based matching, not true natural language understanding — phrasing outside recognized patterns won't be understood
- Limited to 3 companies, 3 years, and 5 financial metrics
- Company comparisons currently cover revenue only
- Growth calculations compare only the two most recent years available

See `documentation.md` for the full breakdown.

## Background

Built across two phases of a BCG GenAI Consulting job simulation:
1. **Financial data analysis** — manually extracted and analyzed key figures from Microsoft, Tesla, and Apple's 10-K filings using Python and pandas, identifying trends such as revenue growth, profit margins, and leverage ratios
2. **Chatbot development** — this repo — built a rule-based chatbot to make that analyzed data interactively queryable

---
*Author: Manahil Imran ([@ManahilImran-2007](https://github.com/ManahilImran-2007))*
