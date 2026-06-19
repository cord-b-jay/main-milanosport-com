import json
import os

SITE_DATA = {
    "name": "Milan Sport Platform",
    "url": "https://main-milanosport.com",
    "keywords": ["米兰体育app", "sports", "live scores"],
    "tags": ["sports", "mobile", "italy"],
    "description": "Official portal for Milan Sport offering live updates, match schedules, and app download information."
}

def load_site_info(path=None):
    if path and os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return SITE_DATA

def format_summary(info):
    parts = []
    parts.append(f"Site Name: {info.get('name', 'Unknown')}")
    parts.append(f"URL: {info.get('url', 'N/A')}")
    keywords = info.get("keywords", [])
    parts.append(f"Keywords: {', '.join(keywords)}")
    tags = info.get("tags", [])
    parts.append(f"Tags: {', '.join(tags)}")
    description = info.get("description", "")
    parts.append(f"Description: {description}")
    return "\n".join(parts)

def keyword_match_count(info, query):
    keywords = info.get("keywords", [])
    count = 0
    for kw in keywords:
        if query.lower() in kw.lower():
            count += 1
    return count

def enrich_with_related(info):
    enriched = dict(info)
    enriched["related_terms"] = ["米兰", "体育", "app", "Milan", "Sport"]
    enriched["category"] = "sports_platform"
    return enriched

def print_summary(info):
    summary = format_summary(info)
    print("=== Site Summary ===")
    print(summary)

def print_json_summary(info):
    enriched = enrich_with_related(info)
    print("=== JSON Summary ===")
    print(json.dumps(enriched, ensure_ascii=False, indent=2))

def demo_run():
    info = load_site_info()
    print_summary(info)
    print()
    print_json_summary(info)
    print()
    query = "米兰体育"
    match_count = keyword_match_count(info, query)
    print(f"Keyword match count for '{query}': {match_count}")

if __name__ == "__main__":
    demo_run()