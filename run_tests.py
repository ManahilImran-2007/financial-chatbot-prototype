from chatbot import FinancialChatbot

test_queries = [
    "What is the total revenue for Microsoft in 2025?",
    "What is Tesla's net income in 2023?",
    "How has net income changed for Tesla?",
    "What are Apple's total assets in 2024?",
    "What is the total liabilities for Microsoft in 2023?",
    "What is the operating cash flow for Apple in 2025?",
    "Compare Microsoft and Apple in 2025",
    "How has revenue grown for Apple?",
    "What about net income?",  # follow-up, tests state management (should still be Apple)
    "What is the weather today?",  # tests error handling — unrecognized query
    "",  # tests error handling — empty input
]

bot = FinancialChatbot()

with open("test_results.txt", "w") as f:
    f.write("GFC Financial Chatbot — Test Run\n")
    f.write("=" * 50 + "\n\n")
    for q in test_queries:
        response = bot.respond(q)
        line_q = f"User: {q if q else '[empty input]'}"
        line_a = f"Bot:  {response}"
        print(line_q)
        print(line_a)
        print()
        f.write(line_q + "\n" + line_a + "\n\n")

print("Test results saved to test_results.txt")
