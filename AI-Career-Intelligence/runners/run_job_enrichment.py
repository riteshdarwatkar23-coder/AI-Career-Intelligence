from pathlib import Path
import pandas as pd
from database.repositories.job_repository import save_jobs

from processors.job_processors.process_jobs import (
    enrich_jobs_dataframe,
    save_enriched_jobs_dataframe
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data" / "jobs"

INPUT_FILE = DATA_DIR / "processed_jobs_production.csv"


def load_production_jobs():
    jobs_df = pd.read_csv(INPUT_FILE)

    print(f"Loaded production jobs: {len(jobs_df)}")

    return jobs_df


def run_job_enrichment():
    jobs_df = load_production_jobs()

    enriched_jobs_df = enrich_jobs_dataframe(jobs_df)

    save_enriched_jobs_dataframe(enriched_jobs_df)

    jobs_data = enriched_jobs_df.to_dict(orient= "records")
    saved_count = save_jobs(jobs_data)

    print(f"New job saved to postgresql: {saved_count}")
    print("\nJob enrichment completed successfully.")




if __name__ == "__main__":
    run_job_enrichment()