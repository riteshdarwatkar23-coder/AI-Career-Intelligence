import html
import re


def clean_html_description(raw_description: str) -> str:
    if not isinstance(raw_description, str):
        return ""
    description = html.unescape(html.unescape(raw_description))
    cleaned_description = re.sub(r"<[^>]+>", " ", description)
    cleaned_description = re.sub(r"\s+", " ", cleaned_description).strip()

    return cleaned_description


def extract_skills(description: str, skill_dictionary: dict[str, list[str]]) -> list[str]:

    if not isinstance(description, str):
        return []

    extracted_skills = []

    for conical_skills, aliases in skill_dictionary.items():
        for alias in aliases:
            if conical_skills == "Go" and alias == "Go":
                go_patterns = [
                    r"\bGo\s+programming\s+language\b",
                    r"\bGo[- ]based\b",
                    r"\bGo[- ]specific\b",
                    r"\b(?:Python|Java|Rust|C\+\+|C#)\s*,?\s*(?:or|and)?\s+Go\b",
                    r"\bGo\s*,?\s*(?:or|and)\s+(?:Python|Java|Rust|C\+\+|C#)\b",
                    r"\b(?:experience|proficiency|proficient|skills?)\s+(?:with|in)\s+Go\b",
                    r"\bGo\s*,\s*(?:TypeScript|Python|Java|Rust|C\+\+|C#)\b",
                    r"\b(?:TypeScript|Python|Java|Rust|C\+\+|C#)\s*,\s*Go\b",
                    r"\bGo\s*,\s*(?:TypeScript|Python|Java|Rust|C\+\+|C#)\b",
                    r"\b(?:TypeScript|Python|Java|Rust|C\+\+|C#)\s*,\s*Go\b",
                ]
                matched = any(re.search(pattern, description, re.IGNORECASE) 
                            for pattern in go_patterns)
            else:
                pattern = rf"\b{re.escape(alias)}\b"
                matched = bool(re.search(pattern, description, re.IGNORECASE))
            
                
            if matched:
                extracted_skills.append(alias)
    return extracted_skills



def normalize_skills(extracted_skills: list[str], skill_dictionary: dict[str, list[str]]) -> list[str]:
    alias_to_canonical = {}
    for canonical_skill, aliases in skill_dictionary.items():
        for alias in aliases:
            alias_to_canonical[alias.lower()] = canonical_skill

    normalized_skills = []
    for skill in extracted_skills:
        canonical_skill = alias_to_canonical.get(skill.lower())
        if canonical_skill and canonical_skill not in normalized_skills:
            normalized_skills.append(canonical_skill)
    
    return normalized_skills
