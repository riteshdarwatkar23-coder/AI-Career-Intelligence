from collectors.job_collectors.greenhouse_collector import collect_greenhouse_jobs
from collectors.job_collectors.lever_collector import collect_lever_jobs
import json

def load_sources():
    with open("data/jobs/source_inventory.json", "r", encoding="utf-8") as file:
        sources = json.load(file)
    return sources


def run_job_collectors():
    sources = load_sources()

    for source in sources:
        if not source.get("enabled", False):
            print(f"Skipping {source['company']}: source disabled")
            continue

        if source["platform"] == "Greenhouse":
            print(f"Collecting jobs from {source['company']}...")

            jobs = collect_greenhouse_jobs(
                source["board_identifier"],
                f"data/jobs/raw_{source['company'].lower().replace(' ', '_')}_jobs.json"
            )

            print(f"Collected {len(jobs)} jobs from {source['company']}")

        elif source["platform"] == "Lever":
            print(f"Collecting jobs from {source['company']}...")

            jobs = collect_lever_jobs(
                source["board_identifier"],
                f"data/jobs/raw_{source['company'].lower().replace(' ', '_')}_jobs.json"
            )

            print(f"Collected {len(jobs)} jobs from {source['company']}")

        else:
            print(f"Skipping {source['company']}: unsupported platform")

if __name__ == "__main__":
    run_job_collectors()