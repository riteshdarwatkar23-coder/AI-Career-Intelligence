import json
from pathlib import Path
from datetime import date
from processors.course_processors.course_validator import validate_course,separate_duplicate_courses


def load_raw_courses():
    input_path = Path("data/courses/raw_itdrills_courses.json")
    with input_path.open("r", encoding= "utf-8" ) as file:
        courses = json.load(file)
    return courses


def transform_course(course):
    transformed_course = {
        "title": course["title"]["en"],
        "platform": "ITDrills",
        "description": course["description"]["en"],
        "subtitle": course["subtitle"]["en"],
        "outcome": (course["outcome"]["en"]if course["outcome"] else None),
        "category": course["category"],
        "technologies": course["technologies"],
        "skills": course["skills"]["en"],
        "level": course["difficulty"],
        "duration": (f"{course['training_days']} days"if course["training_days"] and course["training_days"] > 0 else None),
        "duration_minutes": (course["estimated_minutes"]if course["estimated_minutes"] and course["estimated_minutes"] > 0 else None),
        "access": course["access"],
        "certification": course["certification"],
        "released": (date.fromisoformat(course["released"])if course["released"] else None),
        "repository": course["repository"],
        "external_id": course["id"],
        "prerequisites": (course["prerequisites"]["en"]if course["prerequisites"]else None),
        "languages": course["languages"],
        "formats": course["formats"],
        "url": course["url"],
    }
    return transformed_course

def process_itdrills_courses(courses=None):
    if courses is None:
        courses = load_raw_courses()
    processed_courses = []
    invalid_courses = []
    processing_errors = []


    for course in courses:
        try:
            processed_course = transform_course(course)
        except (KeyError, TypeError, ValueError) as error:
            processing_errors.append({"external_id": course.get("id"), "error": str(error), "error_type": type(error).__name__})
            continue
        if validate_course(processed_course):
            processed_courses.append(processed_course)
        else:
            invalid_courses.append(processed_course)
    unique_courses,duplicate_courses = separate_duplicate_courses(processed_courses)
    return {
        "courses": unique_courses,
        "statistics": {
            "total": len(courses),
            "valid": len(processed_courses),
            "invalid": len(invalid_courses),
            "duplicates": len(duplicate_courses),
            "unique": len(unique_courses),
            "processing_errors": len(processing_errors)
        },
        "errors": processing_errors,
        "invalid_courses": invalid_courses,
        "duplicate_courses": duplicate_courses
    }
