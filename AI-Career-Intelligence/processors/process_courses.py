from processors.course_processors.itdrills_processor import process_itdrills_courses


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


if __name__ == "__main__":
    main()