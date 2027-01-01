



NON_TECHNICAL_TITLE_KEYWORDS = [
    "recruiter",
    "talent acquisition",
    "human resources",
    "business development",
    "account executive",
    "sales",
    "compensation",
    "marketing",
    "customer success",
    "customer support",
    "operations specialist",
]


TECHNICAL_TITLE_KEYWORDS = [
    # Software engineering
    "software engineer",
    "software developer",
    "software development engineer",
    "backend engineer",
    "frontend engineer",
    "full stack engineer",
    "developer",
    "engineer",
    "engineering",

    # AI and Machine Learning
    "machine learning",
    "ai engineer",
    "ai architect",
    "research engineer",
    "ml ops",

    # Data
    "data engineer",
    "data scientist",
    "analytics engineer",
    "business intelligence",

    # Infrastructure and Cloud
    "devops",
    "platform engineer",
    "cloud engineer",
    "infrastructure",
    "site reliability",
    "sre",
    "network engineer",
    "database administrator",

    # Security
    "security engineer",
    "security lead",

    # Architecture
    "solutions architect",
    "architect",

    # Testing
    "qa engineer",
    "test engineer",
    "sdet",
    "quality engineer",

    # Other technical roles
    "technical support engineer",
    "technical program manager",
]

def classify_job(title: str) -> str:
    if not isinstance(title, str):
        return "unknown"

    normalized_title = title.lower()

    for keyword in NON_TECHNICAL_TITLE_KEYWORDS:
        if keyword in normalized_title:
            return "non_technical"

    for keyword in TECHNICAL_TITLE_KEYWORDS:
        if keyword in normalized_title:
            return "technical"

    return "unknown"