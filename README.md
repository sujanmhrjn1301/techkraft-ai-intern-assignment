# AI Intern — Take-Home Assignment

This repository contains my submission for the AI Intern take-home assignment, including data cleaning and basic NLP preprocessing (Part 1), public API integration with error handling (Part 2), and written AI/RAG/safety responses in `ANSWERS.md` (Part 3).

## Project Structure

```text
.
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── requirements.txt
├── ANSWERS.md
└── README.md
```

## Environment Setup

1. **Clone the repository and navigate into the folder:**
   ```bash
   git clone https://github.com/sujanmhrjn1301/techkraft-ai-intern-assignment.git
   cd techkraft-ai-intern-assignment
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Scripts

### Part 1: `task1_nlp_cleaner.py`
```bash
python task1_nlp_cleaner.py
```
Reads `data/support_tickets.json`, cleans and normalizes the tickets, prints valid ticket counts per category and the top 5 most frequent keywords, and saves the processed records to `data/cleaned_tickets.json`.

### Part 2: `task2_api_client.py`
*(To be added once Part 2 is complete.)*

## Decisions Taken and Reasonings

1. **Rule-based stemming vs. lemmatization:** Chose a lightweight suffix stemmer over `spaCy`/WordNet lemmatization to keep the script fast and free of heavy external models. For a small dataset like this, a lightweight rule-based stemmer is faster and cleaner than pulling in a heavy external NLP library—even with minor tradeoffs like over-stemming (`windows` → `window`).
2. **Using a `set` for stop words:** Stored the stop words in a `set` instead of a `list`, `tuple`, or `dict` because a `list` or `tuple` has to check items one by one to see if a word exists, whereas a `set` can look up a word directly (`O(1)`), making filtering faster—and unlike a `dict`, it doesn't add unnecessary key-value pairs.
