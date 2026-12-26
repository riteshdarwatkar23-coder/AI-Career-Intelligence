import json
from collectors.job_collectors.request_utils import make_request

def collect_greenhouse_jobs(board_token, output_file= None):
    api_url = f"https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs?content=true"
    response = make_request(api_url)
    data = response.json()
    jobs = data["jobs"]
    if output_file is None:
        output_file = f"data/raw_{board_token}_jobs.json"
    with open(output_file,"w") as file:
        json.dump(jobs, file, indent=4)
    print("Total saved jobs:", len(jobs))
    return jobs
