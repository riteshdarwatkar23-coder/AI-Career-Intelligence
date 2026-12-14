import json
import requests

def collect_greenhouse_jobs(board_token, output_file= None):
    api_url = f"https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs"
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    data = response.json()
    jobs = data["jobs"]
    if output_file is None:
        output_file = f"data/raw_{board_token}_jobs.json"
    with open(output_file,"w") as file:
        json.dump(jobs, file, indent=4)
    print("Total saved jobs:", len(jobs))
    return jobs
