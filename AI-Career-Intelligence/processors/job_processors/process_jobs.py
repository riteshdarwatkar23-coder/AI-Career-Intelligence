import json
from pathlib import Path
import pandas as pd
from urllib.parse import urlparse


from processors.job_processors.job_cleaner import (
    clean_greenhouse_job,
    clean_lever_job,
    create_jobs_dataframe,
)
from processors.job_processors.skill_extractor import (
    clean_html_description,
    extract_skills,
    normalize_skills,
)

from processors.job_processors.skill_dictionary import SKILL_DICTIONARY
from processors.job_processors.job_classifier import classify_job

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"

SOURCE_INVENTORY_PATH = DATA_DIR / "source_inventory.json"

def load_source_inventory():
    with open(SOURCE_INVENTORY_PATH, "r", encoding="utf-8") as file:
        sources = json.load(file)

    return sources

def get_enabled_sources():
    sources = load_source_inventory()

    enabled_sources = [
        source for source in sources
        if source["enabled"] is True
    ]

    return enabled_sources


def get_raw_file_path(company_name):
    filename = f"raw_{company_name.lower().replace(' ', '_')}_jobs.json"

    return DATA_DIR / filename



def load_raw_jobs(raw_file_path):
    with open(raw_file_path, "r", encoding="utf-8") as file:
        jobs = json.load(file)

    return jobs



def clean_company_jobs(source, raw_jobs):
    platform = source["platform"]
    company_name = source["company"]

    cleaned_jobs = []

    for job in raw_jobs:
        if platform == "Greenhouse":
            cleaned_job = clean_greenhouse_job(job, company_name)

        elif platform == "Lever":
            cleaned_job = clean_lever_job(job, company_name)

        else:
            raise ValueError(f"Unsupported platform: {platform}")

        cleaned_jobs.append(cleaned_job)

    return cleaned_jobs



def process_all_jobs():
    enabled_sources = get_enabled_sources()

    all_cleaned_jobs = []

    for source in enabled_sources:
        company = source["company"]

        raw_file_path = get_raw_file_path(company)
        raw_jobs = load_raw_jobs(raw_file_path)

        cleaned_jobs = clean_company_jobs(source, raw_jobs)

        all_cleaned_jobs.extend(cleaned_jobs)

    return all_cleaned_jobs



def create_processed_jobs_dataframe():
    all_cleaned_jobs = process_all_jobs()

    jobs_df = create_jobs_dataframe(all_cleaned_jobs)

    return jobs_df


def enrich_jobs_dataframe(jobs_df):
    enrich_jobs_df = jobs_df.copy()

    enrich_jobs_df["cleaned_description"] = enrich_jobs_df["description"].apply(clean_html_description)

    enrich_jobs_df["extracted_skills"] = enrich_jobs_df["cleaned_description"].apply(
        lambda description: extract_skills(description, SKILL_DICTIONARY)
    )

    enrich_jobs_df["normalized_skills"] = enrich_jobs_df["extracted_skills"].apply(
        lambda skills: normalize_skills(skills, SKILL_DICTIONARY)
    )

    enrich_jobs_df["title_skills"] = enrich_jobs_df["title"].apply(
        lambda title: normalize_skills(extract_skills(title,SKILL_DICTIONARY), SKILL_DICTIONARY)
    )

    enrich_jobs_df["combined_skills"] = enrich_jobs_df.apply(
        lambda row: list(dict.fromkeys(row["normalized_skills"]+row["title_skills"])), axis= 1
    )

    enrich_jobs_df["job_type"] = enrich_jobs_df["title"].apply(classify_job)

    return enrich_jobs_df

def save_enriched_jobs_dataframe(enriched_jobs_df):
    output_path = DATA_DIR / "jobs" / "processed_jobs_enriched.csv"

    enriched_jobs_df.to_csv(output_path, index=False)

    print(f"\nEnriched dataset saved to: {output_path}")
    print(f"Total enriched jobs: {len(enriched_jobs_df)}")



def is_valid_application_url(url):
    parsed_url = urlparse(url)

    if (
        parsed_url.scheme == "https"
        and parsed_url.hostname
        and parsed_url.path
    ):
        return True

    return False


if __name__ == "__main__":
    jobs_df = create_processed_jobs_dataframe()

    jobs_df["is_valid_url"] = jobs_df["application_url"].apply(
        is_valid_application_url
    )

    print("\nApplication URL validation:")
    print(jobs_df["is_valid_url"].value_counts())

    date_comparison = (
        jobs_df["date_updated"].notna()
        & jobs_df["date_posted"].notna()
    )

    invalid_dates = jobs_df[
        date_comparison
        & (
            jobs_df["date_updated"]
            < jobs_df["date_posted"]
        )
    ]

    print("\nJobs with updated date earlier than posted date:")
    print(len(invalid_dates))

    print("\nDuplicate application URLs:")
    print(jobs_df["application_url"].duplicated().sum())

    print("\nDuplicate company-title-location combinations:")

    duplicate_jobs = jobs_df[
        jobs_df.duplicated(
            subset=["company", "title", "location"],
            keep=False
        )
    ]

    print(len(duplicate_jobs))
    print("\nPossible duplicate job records:")

    print(
        duplicate_jobs[
            [
                "company",
                "title",
                "location",
                "application_url",
                "date_posted",
                "source"
            ]
        ].sort_values(
            by=["company", "title", "location"]
        ).to_string(index=False)
    )

    print("\nNormalized location counts:")
    print(jobs_df["normalized_location"].value_counts())

    print("\nOriginal and normalized location pairs:")

    print(
        jobs_df[
            ["location", "normalized_location"]
        ]
        .drop_duplicates()
        .sort_values(
            by=["normalized_location", "location"]
        )
        .to_string(index=False)
    )
    output_path = DATA_DIR / "processed_jobs_production.csv"

    jobs_df.drop(columns=["is_valid_url"]).to_csv(output_path, index=False)

    print(f"\nProduction dataset saved to: {output_path}")
    print(f"Total exported jobs: {len(jobs_df)}")
