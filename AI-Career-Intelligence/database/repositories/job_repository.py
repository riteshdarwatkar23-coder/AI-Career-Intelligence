
import ast
import math
from datetime import datetime

from sqlalchemy import select

from database_models import Job
from database.session import SessionLocal


def parse_list(value):
    if isinstance(value, list):
        return value

    if value is None:
        return None

    if isinstance(value, float) and math.isnan(value):
        return None

    if isinstance(value, str):
        if not value.strip():
            return None

        parsed_value = ast.literal_eval(value)

        if isinstance(parsed_value, list):
            return parsed_value

    raise ValueError(f"Expected a list, received: {value}")


def parse_datetime(value):
    if value is None:
        return None

    if isinstance(value, datetime):
        return value

    if isinstance(value, float) and math.isnan(value):
        return None

    if isinstance(value, str):
        if not value.strip() or value in ("NaT", "nan"):
            return None

        return datetime.fromisoformat(value)

    raise ValueError(f"Expected a datetime value, received: {value}")


def save_jobs(jobs_data: list[dict]) -> int:
    db = SessionLocal()

    try:
        existing_urls = set(
            db.scalars(
                select(Job.application_url).where(
                    Job.application_url.is_not(None)
                )
            ).all()
        )

        seen_urls = set(existing_urls)
        new_jobs = []

        for job_data in jobs_data:
            application_url = job_data.get("application_url")

            if not application_url:
                continue

            if application_url in seen_urls:
                continue

            seen_urls.add(application_url)

            job_values = {
                **job_data,
                "location_options": parse_list(job_data.get("location_options")),
                "extracted_skills": parse_list(job_data.get("extracted_skills")),
                "normalized_skills": parse_list(job_data.get("normalized_skills")),
                "title_skills": parse_list(job_data.get("title_skills")),
                "combined_skills": parse_list(job_data.get("combined_skills")),
                "date_posted": parse_datetime(job_data.get("date_posted")),
                "date_updated": parse_datetime(job_data.get("date_updated")),
            }

            job = Job(**job_values)
            new_jobs.append(job)

        db.add_all(new_jobs)
        db.commit()

        return len(new_jobs)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
