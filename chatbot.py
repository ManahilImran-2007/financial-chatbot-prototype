"""
GFC Financial Insights Chatbot — Prototype
BCG GenAI Consulting Team | Task 2

A rule-based (no ML/NLP) chatbot that answers predefined questions about
Microsoft, Tesla, and Apple's financial performance (FY2023-FY2025),
using the dataset produced in Task 1.
"""

import pandas as pd

# ---------------------------------------------------------------------------
# STAGE 2: DATA LAYER
# Load the dataset once when the chatbot starts, and provide small helper
# functions that fetch one specific number at a time. Keeping "data access"
# separate from "conversation logic" means we could swap this CSV for a
# database or an API later without touching the chatbot logic below.
# ---------------------------------------------------------------------------

df = pd.read_csv("financial_data.csv")

# Recognized companies (used to detect company names in user input)
COMPANIES = ["microsoft", "tesla", "apple"]

# Maps a "metric keyword" the user might type -> the actual column name in our data
METRICS = {
    "revenue": "Total Revenue",
    "net income": "Net Income",
    "income": "Net Income",
    "profit": "Net Income",
    "assets": "Total Assets",
    "liabilities": "Total Liabilities",
    "cash flow": "Operating Cash Flow",
    "operating cash flow": "Operating Cash Flow",
}


def get_value(company, year, metric_col):
    """Fetch a single financial figure for a company/year/metric."""
    row = df[(df["Company"].str.lower() == company.lower()) & (df["Year"] == year)]
    if row.empty:
        return None
    return row.iloc[0][metric_col]


def get_growth(company, metric_col):
    """
    Calculate the most recent year-over-year % change for a company/metric,
    comparing the latest year available (2025) to the prior year (2024).
    """
    company_data = df[df["Company"].str.lower() == company.lower()].sort_values("Year")
    if len(company_data) < 2:
        return None
    latest = company_data.iloc[-1]
    prior = company_data.iloc[-2]
    pct_change = ((latest[metric_col] - prior[metric_col]) / prior[metric_col]) * 100
    return pct_change, prior["Year"], latest["Year"]


# ---------------------------------------------------------------------------
# STAGE 3: CHATBOT LOGIC (rule-based matching + state management)
# ---------------------------------------------------------------------------

class FinancialChatbot:
    def __init__(self):
        # STATE MANAGEMENT: remember the last company mentioned, so a
        # follow-up question like "what about net income?" doesn't require
        # the user to repeat the company name every time.
        self.last_company = None

    def _detect_company(self, text):
        for c in COMPANIES:
            if c in text:
                return c
        return self.last_company  # fall back to whatever was last mentioned

    def _detect_year(self, text):
        for year in [2023, 2024, 2025]:
            if str(year) in text:
                return year
        return 2025  # default to most recent year if none specified

    def _detect_metric(self, text):
        # Check longer phrases first (e.g. "net income" before just "income")
        for phrase in sorted(METRICS, key=len, reverse=True):
            if phrase in text:
                return METRICS[phrase]
        return None

    def respond(self, user_input):
        text = user_input.lower().strip()

        # ERROR HANDLING: empty input
        if not text:
            return "I didn't catch that — could you ask me a question about revenue, net income, assets, liabilities, or cash flow?"

        company = self._detect_company(text)
        metric_col = self._detect_metric(text)

        # RULE 1: growth / change questions
        if "grow" in text or "change" in text or "increase" in text or "decrease" in text:
            if not company:
                return "Which company would you like the trend for — Microsoft, Tesla, or Apple?"
            if not metric_col:
                metric_col = "Total Revenue"  # sensible default for a vague "how has it changed" question
            result = get_growth(company, metric_col)
            if result is None:
                return f"Sorry, I don't have enough data to calculate a trend for {company.title()}."
            pct, prior_year, latest_year = result
            direction = "increased" if pct >= 0 else "decreased"
            self.last_company = company
            return (f"{company.title()}'s {metric_col.lower()} {direction} by "
                    f"{abs(pct):.1f}% from {int(prior_year)} to {int(latest_year)}.")

        # RULE 2: direct value lookup (e.g. "What is Apple's net income in 2024?")
        if metric_col:
            if not company:
                return "Sure — which company? I can answer for Microsoft, Tesla, or Apple."
            year = self._detect_year(text)
            value = get_value(company, year, metric_col)
            self.last_company = company
            if value is None:
                return f"Sorry, I don't have {metric_col.lower()} data for {company.title()} in {year}."
            return f"{company.title()}'s {metric_col.lower()} in {year} was ${value:,.0f} million."

        # RULE 3: comparison questions
        if "compare" in text or ("vs" in text) or ("versus" in text):
            mentioned = [c for c in COMPANIES if c in text]
            if len(mentioned) == 2:
                year = self._detect_year(text)
                c1, c2 = mentioned
                v1 = get_value(c1, year, "Total Revenue")
                v2 = get_value(c2, year, "Total Revenue")
                return (f"In {year}, {c1.title()}'s revenue was ${v1:,.0f}M compared to "
                        f"{c2.title()}'s ${v2:,.0f}M.")
            return "To compare companies, please mention two of: Microsoft, Tesla, Apple."

        # ERROR HANDLING: unrecognized query — guide the user instead of a dead end
        return ("Sorry, I can only answer questions about revenue, net income, total assets, "
                "total liabilities, and operating cash flow for Microsoft, Tesla, and Apple "
                "(2023-2025). Try asking, for example: 'What was Tesla's net income in 2024?'")


# ---------------------------------------------------------------------------
# STAGE 4: RUNNING THE CHATBOT INTERACTIVELY (command line)
# ---------------------------------------------------------------------------

def run_interactive():
    bot = FinancialChatbot()
    print("GFC Financial Insights Chatbot (type 'quit' to exit)")
    print("Ask me about Microsoft, Tesla, or Apple's revenue, net income, assets, liabilities, or cash flow.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower().strip() in ("quit", "exit"):
            print("Bot: Thanks for chatting! Goodbye.")
            break
        print("Bot:", bot.respond(user_input))


if __name__ == "__main__":
    run_interactive()
