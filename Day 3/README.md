# 🔗 Day 3 — LangChain LCEL Chains, Chat Memory & Automated Testing

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-1C3C3C?style=for-the-badge)
![Testing](https://img.shields.io/badge/Eval-CSV%20Test%20Suite-0E7C6B?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR (Quick Summary)

Today we replaced manual API code with **LangChain** so our code is cleaner and easier to test. We:
1. Built an **LCEL pipeline** (`prompt | llm | StrOutputParser()`).
2. Added automatic chat history using **`MessagesPlaceholder("history")`**.
3. Wrote an automated test script **`run_tests()`** that reads questions from **`test.csv`** and grades our bot automatically!

---

## 📂 Files in This Folder

| File | What It Does |
| :--- | :--- |
| [`agenticAI_Day3.ipynb`](./agenticAI_Day3.ipynb) | Day 3 Colab notebook with LangChain chain, chat history, and `run_tests()` |
| [`test.csv`](./test.csv) | 5 sample customer questions and expected keywords (`must_include`) |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | These study notes |

---

## 🪜 Step-by-Step Beginner Guide

### Step 1: What is an LCEL Chain (`|`)?
Think of `|` (the pipe symbol) like a **factory assembly line**:

```python
chain = prompt | llm | StrOutputParser()
```

1. **`prompt`** (`ChatPromptTemplate`): Takes your `SYSTEM` instructions, inserts past chat messages, and plugs in the customer's `{question}`.
2. **`llm`** (`ChatGroq`): Sends that finished prompt to Groq and gets the AI's raw response object.
3. **`StrOutputParser()`**: Pulls out just the clean plain text string (so you don't have to write `.choices[0].message.content` every time).

When you call `chain.invoke({"history": history, "question": question})`, data flows straight through all 3 steps automatically!

### Step 2: Chat Memory with `MessagesPlaceholder("history")`
```python
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])
```
- `MessagesPlaceholder("history")` is like a **reserved seat** in the prompt where all previous `("human", ...)` and `("ai", ...)` messages sit.
- Each time `ask(question)` runs, it adds both the question and the AI's answer to `history`.
- **Result:** When Ravi says *"Hi, I'm Ravi. Do you make eggless cakes?"* and then asks *"What's my name?"*, the bot replies *"Your name is Ravi."*

### Step 3: Testing Your Prompt Automatically (`test.csv`)
Whenever you tweak your `SYSTEM` prompt, how do you know you didn't accidentally break an old answer? Manually typing 10 questions every time is boring and slow!

Instead, we store questions and expected keywords in [`test.csv`](./test.csv):

| Question | `must_include` | Why We Test This |
| :--- | :---: | :--- |
| How much is a plum cake? | `500` | Checks menu price accuracy |
| Do you make eggless cakes? | `eggless` | Checks eggless rule |
| Can I get a cake today evening? | `24` | Checks 24 hours' notice rule |
| Do you deliver to Kakinada? | `owner` | Checks unknown-info rule (*"I'll check with the owner"*) |
| What is the price of 6 cupcakes? | `480` | Checks simple math (`6 x 80 = 480`) |

- In our Colab test run, **3/5 passed (60%)**!
- Look at what the **2 failures** taught us:
  1. The bot wrote `"egg‑less"` (with a special hyphen), which didn't match `"eggless"` in simple text matching.
  2. For *"today evening"*, it said *"I'll check with the owner"* instead of stating the **24 hours' notice** rule!
- That's why automated tests are gold—they reveal exact weaknesses in your prompt before customers see them.

---

## 📖 Key Terms to Remember

| Term | Simple Meaning |
| :--- | :--- |
| **LCEL** | LangChain Expression Language — connecting components with `\|` |
| **`ChatPromptTemplate`** | A reusable template with `{placeholders}` for variables |
| **`MessagesPlaceholder`** | A slot inside a prompt template where a list of chat history goes |
| **`StrOutputParser`** | A helper that converts an AI message object into a plain Python `str` |
| **Prompt Evaluation** | Running a fixed test file (`test.csv`) to measure how accurate your prompt is |

---

## ▶️ How to Run (For Quick Recheck)

1. Open [`agenticAI_Day3.ipynb`](./agenticAI_Day3.ipynb) in Google Colab.
2. Upload [`test.csv`](./test.csv) to `/content/test.csv` in Colab's left file panel.
3. Run all cells to see both the memory demo and the `PASS / FAIL` test report.
