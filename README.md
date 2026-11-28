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
```bash
python task2_api_client.py
```
1. Fetches the first 5 posts from the API URL within a 10-second timeout.
2. Cleans and transforms them into a readable JSON format.
3. Logs timestamped `INFO`, `ERROR`, and `WARNING` messages.
4. In case of any failure while fetching posts, it falls back to `FALLBACK_DOCUMENTS`.

## Decisions Taken and Reasonings

1. **Rule-based stemming vs. lemmatization:** Chose a lightweight suffix stemmer over `spaCy`/WordNet lemmatization to keep the script fast and free of heavy external models. For a small dataset like this, a lightweight rule-based stemmer is faster and cleaner than pulling in a heavy external NLP library—even with minor tradeoffs like over-stemming (`windows` → `window`).
2. **Using a `set` for stop words:** Stored the stop words in a `set` instead of a `list`, `tuple`, or `dict` because a `list` or `tuple` has to check items one by one to see if a word exists, whereas a `set` can look up a word directly, making filtering faster—and unlike a `dict`, it doesn't add unnecessary key-value pairs.

## Challenges Encountered
1. **Preserving hyphen words like Wi-Fi:** Initially during punctuation removal and tokenization, `"wi-fi"` was being split separately into `"wi"` and `"fi"`, which makes no sense. I used a regex (`(?<=\w)-(?=\w)`) to remove hyphens between word characters first so `"wi-fi"` stays `"wifi"`.
2. **Null and empty queries:** Some tickets had `null` or only blank spaces in the `query` field. If I ran `.strip()` directly on `None`, Python would crash, so I checked if `query` was actually a string first (`isinstance(raw_query, str)`), and then checked `if not cleaned_query:` after stripping whitespace to filter out blank queries.
3. **Handling specific errors instead of one generic `except`:** Before this task, I mostly used `except Exception as e`. Here I had to learn how to catch specific `requests` errors (`Timeout`, `ConnectionError`, `HTTPError`, `RequestException`) in order from specific to general so the logs clearly show what went wrong.
