# Day 3 — LangChain LCEL Chains & Automated Testing

Refactored the bakery assistant into a LangChain LCEL pipeline with chat history and CSV-based testing.

## What's Covered

- Building an LCEL chain (`prompt | llm | StrOutputParser()`)
- Managing chat history with `ChatPromptTemplate` and `MessagesPlaceholder("history")`
- Running automated prompt checks against [`test.csv`](./test.csv)

## Files

- [`agenticAI_Day3.ipynb`](./agenticAI_Day3.ipynb) — Google Colab notebook
- [`test.csv`](./test.csv) — Sample questions and expected keywords (`must_include`)
- [`.env.example`](./.env.example) — Template for `GROQ_API_KEY`

## How to Run

1. Open [`agenticAI_Day3.ipynb`](./agenticAI_Day3.ipynb) in Google Colab with `GROQ_API_KEY` in **Secrets**.
2. Upload [`test.csv`](./test.csv) to `/content/test.csv`.
3. Run all cells to view the chat demo and test results.
