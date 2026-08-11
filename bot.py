import json
import requests
import urllib.parse
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# 1. The input payload
# Read the payload from the .env file, or fallback to the default provided
env_payload = os.getenv("INPUT_PAYLOAD")
if env_payload:
    input_payload = json.loads(env_payload)
else:
    input_payload = {
        "0": {
            "json": {
                "annotationProjectId": "a1d39753-ae51-41df-8c86-2b7e73c6bd6b",
                "pipelineStageId": None,
                "attempters": None,
                "search": None,
                "sortBy": "default",
                "sortOrder": "desc",
                "limit": 10,
                "offset": 0,
                "categories": {
                    "ed78f414-d4ac-4c6e-8be9-548203ea20b5": [
                        "751541f8-ef58-4ced-8c10-c0458c433e43"
                    ]
                },
                "priorityLevel": None
            },
            "meta": {
                "values": {
                    "pipelineStageId": ["undefined"],
                    "attempters": ["undefined"],
                    "search": ["undefined"],
                    "priorityLevel": ["undefined"]
                },
                "v": 1
            }
        }
    }

# 2. Serialize and encode the query parameters
input_json = json.dumps(input_payload)
query_params = urllib.parse.urlencode({
    "batch": "1",
    "input": input_json
})

# Construct the final target URL
url = f"https://ai.joinhandshake.com/api/trpc/task.getAllClaimableTasksForFellow?{query_params}"

# 3. Your authentication cookie and headers
# Read cookie from .env or use the hardcoded one if not present
default_cookie = ""
raw_cookie = os.getenv("RAW_COOKIE", default_cookie)

headers = {
    "cookie": raw_cookie,
    "user-agent": os.getenv("USER_AGENT", "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:153.0) Gecko/20100101 Firefox/153.0"),
    "accept": os.getenv("ACCEPT", "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"),
    "accept-language": os.getenv("ACCEPT_LANGUAGE", "en-US,en;q=0.9"),
    "accept-encoding": os.getenv("ACCEPT_ENCODING", "gzip, deflate, br, zstd"),
    "connection": os.getenv("CONNECTION", "keep-alive"),
    "upgrade-insecure-requests": os.getenv("UPGRADE_INSECURE_REQUESTS", "1"),
    "sec-fetch-dest": os.getenv("SEC_FETCH_DEST", "document"),
    "sec-fetch-mode": os.getenv("SEC_FETCH_MODE", "navigate"),
    "sec-fetch-site": os.getenv("SEC_FETCH_SITE", "none"),
    "sec-fetch-user": os.getenv("SEC_FETCH_USER", "?1"),
    "priority": os.getenv("PRIORITY", "u=0, i"),
    "te": os.getenv("TE", "trailers")
}

# Add referer if it exists
referer = os.getenv("REFERER", "")
if referer:
    headers["referer"] = referer

# 4. Make the GET request
print("Fetching tasks...")
response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    # Safely extract tasks based on tRPC batch payload structure
    try:
        tasks = data[0]["result"]["data"]["json"]["tasks"]
        print(f"Success! Fetched {len(tasks)} claimable tasks.")
        print(json.dumps(tasks, indent=2))
    except KeyError:
        print("Success, but couldn't find 'tasks' in the response structure. Here is the raw response:")
        print(json.dumps(data, indent=2))
else:
    print(f"Request failed with status code: {response.status_code}")
    print("Response text:", response.text)
headers = {
    "cookie": raw_cookie,
    "user-agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
    "accept": "application/json",
    "referer": "https://ai.joinhandshake.com/fellow/a1d39753-ae51-41df-8c86-2b7e73c6bd6b/tasks",
}

# 4. Make the GET request
print("Fetching tasks...")
response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    # Safely extract tasks based on tRPC batch payload structure
    try:
        tasks = data[0]["result"]["data"]["json"]["tasks"]
        print(f"Success! Fetched {len(tasks)} claimable tasks.")
        print(json.dumps(tasks, indent=2))
    except KeyError:
        print("Success, but couldn't find 'tasks' in the response structure. Here is the raw response:")
        print(json.dumps(data, indent=2))
else:
    print(f"Request failed with status code: {response.status_code}")
    print("Response text:", response.text)