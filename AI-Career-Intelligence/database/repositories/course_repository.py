from sqlalchemy import select

from database_models import Course
from database.session import SessionLocal

def save_courses(courses_data: list[dict]) -> int:
    db = SessionLocal()
    try:
        new_courses = []
        seen_courses = set()
        for course_data in courses_data:
            platform = course_data["platform"]
            external_id = str(course_data["external_id"])

            course_key = (platform, external_id)

            if course_key in seen_courses:
                continue
            seen_courses.add(course_key)
            statement = select(Course).where(
            Course.platform == platform,
            Course.external_id == external_id
            )

            existing_course = db.execute(statement).scalar_one_or_none()
            if existing_course is not None:
                continue
            course_values = {
                **course_data,
                "external_id": external_id
                }
            course = Course(**course_values)
            new_courses.append(course)
        db.add_all(new_courses)
        db.commit()
        return(len(new_courses))

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()