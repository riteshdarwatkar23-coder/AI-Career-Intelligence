import json
from collectors.job_collectors.request_utils import make_request

def collect_lever_jobs(board_identifier, output_file=None):
    api_url = f"https://api.lever.co/v0/postings/{board_identifier}?mode=json"
    response = make_request(api_url)
    jobs = response.json()
    if output_file is None:
        output_file = f"data/raw_{board_identifier}_jobs.json"
    with open(output_file, "w") as file:
        json.dump(jobs, file, indent=4)
    print("Total jobs saved: ", len(jobs))
    return jobs