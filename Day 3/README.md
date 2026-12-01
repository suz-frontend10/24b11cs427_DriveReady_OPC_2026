# 🔗 Day 3 — LangChain LCEL Chains, Chat Memory & Automated Testing

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-1C3C3C?style=for-the-badge)
![Testing](https://img.shields.io/badge/Eval-CSV%20Test%20Suite-0E7C6B?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR

Switched from raw API dictionaries to **LangChain Expression Language (`prompt | llm | StrOutputParser()`)**, added conversation memory using **`MessagesPlaceholder("history")`**, and built an automated **`run_tests()`** function that checks replies against a `test.csv` file.

---

## 📂 Files in This Folder

| File | Purpose |
| :--- | :--- |
| [`agenticAI_Day3.ipynb`](./agenticAI_Day3.ipynb) | Day 3 Colab notebook with LCEL chain, history memory, and `run_tests()` |
| [`test.csv`](./test.csv) | 5 customer questions and expected keywords (`must_include`) |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | Detailed, simple-language notes for Day 3 |

---

## 📖 Detailed Concepts (In Simple Language)

### 1. The Pipe Operator (`|`) in LangChain (LCEL)
Instead of writing boilerplate loops to format prompts and unpack `response.choices[0].message.content`, LangChain lets us connect building blocks like Lego pieces:

```python
chain = prompt | llm | StrOutputParser()
```

1. **`prompt`** (`ChatPromptTemplate`) fills in the `SYSTEM` rules, past chat `history`, and the new `{question}`.
2. **`llm`** (`ChatGroq`) generates the reply.
3. **`StrOutputParser()`** pulls out the clean string text automatically.

### 2. Remembering Past Turns (`MessagesPlaceholder`)
- `MessagesPlaceholder("history")` acts like an empty slot inside the prompt template.
- Every time `ask(question)` runs, we append `("human", question)` and `("ai", answer)` to `history` so the bot remembers things like *"Hi, I'm Ravi"* on the next question (*"What's my name?"*).

### 3. Automated Testing with `test.csv`
Instead of manually typing 5 test questions after every prompt edit, `run_tests()` reads `test.csv` and checks whether `must_include` appears in each answer:

- **What our run showed (3/5 passed — 60%):**
  - **Passed:** Plum cake price (`500`), Kakinada delivery (`owner`), and 6 cupcakes (`480`).
  - **Failed & Why It's Useful:**
    1. *"Do you make eggless cakes?"* returned `"egg‑less"` (with a hyphen), which didn't match `"eggless"`!
    2. *"Can I get a cake today evening?"* triggered *"I'll check with the owner"* instead of mentioning the **24 hours' notice** rule.
- Automated tests catch these exact edge cases before real customers see them.
