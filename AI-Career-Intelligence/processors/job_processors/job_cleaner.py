import pandas as pd


LOCATION_MAPPING = {
    "Pune, IN": "Pune, India",
    "Pune": "Pune, India",
    "Pune, Maharashtra, India": "Pune, India",
    "Ahmedabad, IN": "Ahmedabad, India",
    "Bengaluru, Karnataka, India": "Bengaluru, India",
    "Denver, CO": "Denver, USA",
    "New York City, NY, United States": "New York City, USA",
    "San Francisco, California, United States": "San Francisco, USA",
    "United States": "United States",
    "Mountain View, California, United States": "Mountain View, USA",
    "Chennai, Tamil Nadu, India": "Chennai, India",
    "Mumbai": "Mumbai, India",
    "Bangalore, India": "Bengaluru, India",
    "Redwood City, CA (Hybrid)": "Redwood City, USA",
    "Tokyo, Japan": "Tokyo, Japan",
    "Bangalore": "Bengaluru, India",
    "Bengaluru": "Bengaluru, India",
    "San Francisco": "San Francisco, USA",
    "San Francisco, CA": "San Francisco, USA",
    "New York": "New York City, USA",
    "New York, NY": "New York City, USA",
    "London": "London, UK",
    "London, England, United Kingdom": "London, UK",
    "Prague": "Prague, Czechia",
    "Prague, CZ": "Prague, Czechia",
    "Singapore": "Singapore",
    "Singapore, Singapore": "Singapore",
    "USA": "United States",
    "NYC": "New York City, USA",
    "New York City": "New York City, USA",
    "Pune, Maharashtra": "Pune, India",
    "US": "United States",
    "U.S.": "United States",
    "Bangalore, Karnataka, India": "Bengaluru, India",
}


CANONICAL_COLUMNS = [
    "title",
    "company",
    "location",
    "normalized_location",
    "location_options",
    "application_url",
    "description",
    "date_posted",
    "date_updated",
    "workplace_type",
    "commitment",
    "department",
    "team",
    "source"
]


def normalize_location(location):
    if not isinstance(location, str):
        return location

    location = location.strip()

    return LOCATION_MAPPING.get(location, location)

def split_location_options(location):
    if not isinstance(location, str):
        return []

    location_parts = location.replace(" or ", ";").split(";")

    location_options = []

    for part in location_parts:
        normalized_part = normalize_location(part)

        if normalized_part and normalized_part not in location_options:
            location_options.append(normalized_part)

    return location_options


def normalize_date(value, unit=None):
    if value is None:
        return None
    return pd.to_datetime(value,unit=unit,utc=True)


def clean_greenhouse_job(job, company_name=None):
    location_data = job.get("location") or {}
    location = location_data.get("name")
    departments = job.get("departments") or []
    department_names = [
        item.get("name")
        for item in departments
        if item.get("name")
    ]

    department = ", ".join(department_names) or None
    cleaned_job = {
        "title": job.get("title"),
        "company": company_name or job.get("company_name"),
        "location": job.get("location", {}).get("name"),
        "application_url": job.get("absolute_url"),
        "description": job.get("content"),
        "date_posted": normalize_date(job.get("first_published")),
        "date_updated": normalize_date(job.get("updated_at")),
        "normalized_location": normalize_location(location),
        "location_options": split_location_options(location),
        "workplace_type": None,
        "commitment": None,
        "department": department,
        "team": None,
        "source": "Greenhouse"
    }
    return cleaned_job


def clean_lever_job(job, company_name):
    categories = job.get("categories") or {}
    cleaned_job = {
        "title": job.get("text"),
        "company": company_name,
        "location": categories.get("location"),
        "application_url": job.get("applyUrl"),
        "description": job.get("descriptionBodyPlain") or job.get("descriptionPlain"),
        "date_posted": normalize_date(job.get("createdAt"),unit="ms"),
        "date_updated": None,
        "normalized_location": normalize_location(
        categories.get("location")
        ),
        "location_options": split_location_options(
        categories.get("location")
        ),
        "workplace_type": job.get("workplaceType"),
        "commitment": categories.get("commitment"),
        "department": categories.get("department"),
        "team": categories.get("team"),
        "source": "Lever"
    }
    return cleaned_job



def create_jobs_dataframe(cleaned_jobs):
    jobs_df = pd.DataFrame(cleaned_jobs, columns=CANONICAL_COLUMNS)

    return jobs_df
