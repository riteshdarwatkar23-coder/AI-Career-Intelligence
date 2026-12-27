from processors.course_processors.itdrills_processor import process_itdrills_courses
from database.repositories.course_repository import save_courses


def main():
    report = process_itdrills_courses()

    print("\nCourse Processing Report")
    print("------------------------")

    for key, value in report["statistics"].items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    if report["errors"]:
        print("\nProcessing Errors:")
        for error in report["errors"]:
            print(error)


def process_and_save_itdrills_courses():
    result = process_itdrills_courses()

    saved_count = save_courses(result["courses"])

    result["statistics"]["saved"] = saved_count

    return result


if __name__ == "__main__":
    main()