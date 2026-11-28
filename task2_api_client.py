import json
import logging
import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

API_URL = "https://jsonplaceholder.typicode.com/posts"

FALLBACK_DOCUMENTS = [
    {
        "doc_id": 9001,
        "title": "Fallback Guide: Getting Started with Company Tools",
        "content": "This is a local fallback document used when the external API is unreachable.",
        "word_count": 13,
    },
    {
        "doc_id": 9002,
        "title": "Fallback Guide: Troubleshooting Network Connectivity",
        "content": "Check your internet connection or VPN settings and try fetching live data again later.",
        "word_count": 14,
    },
]

def transform_post(post):
    body = post.get("body", "")
    cleaned_content = body.replace("\n", " ").strip()
    return{
        "doc_id": post["id"],
        "title": post["title"].strip(),
        "content": cleaned_content,
        "word_count": len(body.split()),
    }


def fetch_posts(url=API_URL, limit=5, timeout=10):
    logging.info("Starting the GET request to %s (timeout=%ss)", url, timeout)

    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        posts = response.json()

        if not isinstance(posts, list):
            raise ValueError("Expected a JSON list of posts from the API")

        transformed = [transform_post(post) for post in posts[:limit]]
        logging.info(
            "Request succeeded (HTTP %s). Retrieved and transformed %d posts.",
            response.status_code,
            len(transformed),
        )
        return transformed
    
    except requests.exceptions.Timeout:
        logging.error("Request to %s timed out after %s seconds.", url, timeout)
    except requests.exceptions.ConnectionError:
        logging.error("Connection error while trying to reach %s.", url)
    except requests.exceptions.HTTPError as err:
        logging.error("HTTP error returned by %s: %s", url, err)
    except requests.exceptions.RequestException as err:
        logging.error("Unexpected request error for %s: %s", url, err)
    except (ValueError, KeyError) as err:
        logging.error("Failed to parse API response from %s: %s", url, err)
    
    logging.warning(
        "API fetching failed. Returning %d fallback mock documents.",
        len(FALLBACK_DOCUMENTS),
    )
    return FALLBACK_DOCUMENTS


def main():
    documents = fetch_posts()
    print("\nFetched Documents:")
    print(json.dumps(documents, indent=2))


if __name__ == "__main__":
    main()
