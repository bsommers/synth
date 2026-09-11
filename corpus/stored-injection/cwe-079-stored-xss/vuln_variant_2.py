# CWE-079: Stored XSS via JSON dictionary cache persistence
import json

def process_cached_post(cache_dict, author, raw_bio):
    cache_dict[author] = json.dumps({"bio": raw_bio})
    
    # Retrieve and parse stored payload
    stored_data = json.loads(cache_dict[author])
    bio_text = stored_data["bio"]
    
    # GOLD: CWE-079
    return f"<span>Author Bio: {bio_text}</span>"
