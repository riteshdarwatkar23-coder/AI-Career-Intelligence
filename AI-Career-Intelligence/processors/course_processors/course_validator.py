from urllib.parse import urlparse



def validate_course(course):
    required_fields = ["title", "platform"]
    for field in required_fields:
        value = course.get(field)
        if not isinstance(value, str) or not value.strip():
            return False

    external_id = course.get("external_id")
    if not isinstance(external_id, (int,str) or isinstance(external_id, bool)):
        return False
    if isinstance(external_id, str) and not external_id.strip:
        return False

    list_fields = ["skills", "technologies", "languages", "formats"]
    for field in list_fields:
        value = course.get(field)
        if value is not None and not isinstance(value, list):
            return False
    if not validate_url(course.get("url")):
        return False
    return True


def separate_duplicate_courses(courses):
    seen_courses = set()
    duplicate_courses = []
    unique_courses = []

    for course in courses:
        course_key = (course["platform"], course["external_id"])
        if course_key in seen_courses:
            duplicate_courses.append(course)
        else:
            seen_courses.add(course_key)
            unique_courses.append(course)
    return unique_courses, duplicate_courses





def validate_url(url):

    if not isinstance(url, str):
        return False

    parsed_url = urlparse(url)
    if parsed_url.scheme not in ("http", "https"):
        return False
    if not parsed_url.netloc:
        return False
    return True