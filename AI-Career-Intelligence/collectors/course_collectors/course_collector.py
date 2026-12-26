import json
from pathlib import Path
from collectors.job_collectors.request_utils import make_request

API_URL = "https://itdrills.com/api/v1/courses"

def collect_itdrills_courses(source):
    all_courses = []
    page = 1
    api_endpoint = source["api_endpoint"]
    page_size = source["config"]["page_size"]
    pagination = source["config"]["pagination"]


    while True:
        url = f"{API_URL}?page={page}&limit={page_size}"
        response = make_request(url)
        response_data = response.json()
        courses = response_data["data"]
        all_courses.extend(courses)

        if not pagination:
            break

        total_pages = response_data["meta"]["pages"]
        if page >= total_pages:
            break
        page += 1
    return all_courses


def save_courses(courses):
    output_path = Path("data/courses/raw_itdrills_courses.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(courses,file,indent=4,ensure_ascii=False)
    print(f"Saved {len(courses)} courses to {output_path}")
