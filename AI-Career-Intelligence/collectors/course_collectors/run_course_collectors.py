import json
from collectors.course_collectors.course_collector import collect_itdrills_courses, save_courses
from processors.process_courses import process_and_save_itdrills_courses

COLLECTOR_REGISTRY = {
    "ITDrills": collect_itdrills_courses
}

def load_course_sources():
    with open("data/courses/source_inventory.json", "r") as file:
        sources = json.load(file)
    return sources



if __name__ == "__main__":
    sources = load_course_sources()
    for source in sources:
        if not source.get("enabled", False):
            print(f"Skipping {source["provider"]}: source disabled")
            continue
        collector = COLLECTOR_REGISTRY.get(source["provider"])

        if collector is None:
            print(f"No collector registered for {source["provider"]}")
            continue

        print(f"Collecting sources from {source["provider"]}...")
        courses = collector(source)
        save_courses(courses)
        result = process_and_save_itdrills_courses()
        print("Processing statistics:", result["statistics"])
        print(f"Collected {len(courses)} courses from {source['provider']}")
