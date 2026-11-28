import json
import re
from collections import Counter
from pathlib import Path


# making a set of stop words
STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to", "from",
    "or", "can", "how", "what", "after", "a", "an", "of", "in",
    "for", "with", "at", "by", "this", "that", "it", "be", "are",
}

def clean_tickets(tickets):
    processed_ids=set()
    cleaned=[]

    for ticket in tickets:
        ticket_id= ticket.get("ticket_id")

    
        if ticket_id in processed_ids:
            continue
        processed_ids.add(ticket_id)

        raw_query = ticket.get("query")
        if not isinstance(raw_query, str):
            continue

        remove_html=re.sub(r"<[^>]+>", " ", raw_query)
        cleaned_query=re.sub(r"\s+", " ", remove_html).strip()

        if not cleaned_query:
            continue

        clean_ticket=ticket.copy()
        clean_ticket["query"]=cleaned_query
        cleaned.append(clean_ticket)
    
    return cleaned

def simple_stem(word):
    if len(word)<=3:
        return word
    
    if word.endswith("ies") and len(word)>4:
        return word[:-3] + "y"
    if word.endswith("ing") and len(word)-3>=3:
        return word[:-3]
    if word.endswith("ed") and len(word) - 2 >= 3:
        return word[:-2]
    if word.endswith(("shes", "ches", "xes", "zes", "sses")) and len(word) - 2 >= 3:
        return word[:-2]
    if word.endswith("s") and not word.endswith("ss"):
        return word[:-1]

    return word

def preprocess_text(text, use_stemming=True):
    """Lowercase text, normalize hyphen/punctuation, tokenize, remove stop words and stem them."""
    text = text.lower()
    text = re.sub(r"(?<=\w)-(?=\w)", "", text)
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens=text.split()
    filtered_tokens= [word for word in tokens if word not in STOP_WORDS]

    if use_stemming:
        filtered_tokens=[simple_stem(word) for word in filtered_tokens]
    
    return filtered_tokens


def analyze_tickets(cleaned_tickets, OUTPUT_PATH=Path("data/cleaned_tickets.json")):

    category_counts=Counter()
    keyword_counts=Counter()
    processed_record=[]

    for ticket in cleaned_tickets:
        tokens = preprocess_text(ticket["query"])

        record = ticket.copy()
        record["tokens"]=tokens
        processed_record.append(record)
        category_counts[ticket["category"]] +=1
        keyword_counts.update(tokens)

    print(f"Number of Valid Tickets Per Category (Total: {sum(category_counts.values())}):")
    print(dict(category_counts))

    print("\nTop 5 most Frequent Keywords:")
    for keyword, count in keyword_counts.most_common(5):
        print(f"-{keyword}: {count}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(processed_record, f, indent=2)
    
    print(f"\nSaved {len(processed_record)} cleaned tickets to {OUTPUT_PATH}")

    return {
        "category_counts": dict(category_counts),
        "top_5_keywords": keyword_counts.most_common(5),
    }


def main():
    INPUT_PATH=Path("data/support_tickets.json")
    OUTPUT_PATH=Path("data/cleaned_tickets.json")

    with INPUT_PATH.open("r", encoding="utf-8") as f:
        raw_tickets=json.load(f)

    cleaned=clean_tickets(raw_tickets)
    analyze_tickets(cleaned, OUTPUT_PATH)


if __name__ == "__main__":
    main()

