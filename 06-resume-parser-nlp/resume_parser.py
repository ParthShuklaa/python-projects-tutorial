"""
Project 06 - Resume Parser using NLP
Learn: reading PDF/TXT, regular expressions, spaCy NER (named entity recognition),
       keyword matching, writing JSON.

Setup:  pip install spacy pypdf
        python -m spacy download en_core_web_sm

Run:    python resume_parser.py sample_resume.txt
        python resume_parser.py my_resume.pdf --jd "Python SQL Azure Power BI"
"""

import argparse
import json
import re

import spacy
from pypdf import PdfReader

# Add or remove skills to match the roles you care about
SKILLS = [
    "python", "sql", "java", "c#", ".net", "javascript", "react", "angular", "fastapi",
    "django", "flask", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "machine learning", "deep learning", "nlp", "power bi", "tableau", "excel",
    "azure", "aws", "gcp", "databricks", "spark", "docker", "kubernetes", "git",
    "generative ai", "llm", "langchain", "rag", "copilot",
]

SECTION_HEADINGS = ["education", "experience", "skills", "projects", "certifications"]

nlp = spacy.load("en_core_web_sm")


def read_text(path):
    if path.lower().endswith(".pdf"):
        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    with open(path, encoding="utf-8") as f:
        return f.read()


def extract_email(text):
    match = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
    return match.group() if match else None


def extract_phone(text):
    match = re.search(r"(\+?\d{1,3}[\s-]?)?\d{5}[\s-]?\d{5}|\(?\d{3}\)?[\s-]?\d{3}[\s-]?\d{4}", text)
    return match.group().strip() if match else None


def extract_name(doc):
    """The first PERSON entity near the top of a resume is usually the candidate's name."""
    for ent in doc.ents:
        if ent.label_ == "PERSON" and ent.start_char < 200:
            return ent.text.strip()
    # fallback: first non-empty line
    return doc.text.strip().splitlines()[0].strip()


def extract_skills(text):
    lower = text.lower()
    found = []
    for skill in SKILLS:
        pattern = r"(?<![\w])" + re.escape(skill) + r"(?![\w])"
        if re.search(pattern, lower):
            found.append(skill)
    return found


def extract_sections(text):
    sections, current = {}, None
    for line in text.splitlines():
        heading = line.strip().lower().rstrip(":")
        if heading in SECTION_HEADINGS:
            current = heading
            sections[current] = []
        elif current and line.strip():
            sections[current].append(line.strip())
    return sections


def match_score(skills, jd_text):
    """Percentage of job-description skills that appear in the resume."""
    jd_skills = extract_skills(jd_text)
    if not jd_skills:
        return None, []
    missing = [s for s in jd_skills if s not in skills]
    score = round(100 * (len(jd_skills) - len(missing)) / len(jd_skills))
    return score, missing


def parse(path, jd=None):
    text = read_text(path)
    doc = nlp(text)
    skills = extract_skills(text)
    result = {
        "name": extract_name(doc),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": skills,
        "organizations": sorted({e.text for e in doc.ents if e.label_ == "ORG"})[:10],
        "sections": extract_sections(text),
    }
    if jd:
        score, missing = match_score(skills, jd)
        result["jd_match_percent"] = score
        result["missing_skills"] = missing
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parse a resume into structured JSON")
    parser.add_argument("file", help="resume .pdf or .txt")
    parser.add_argument("--jd", help="job description text or keywords to score against")
    parser.add_argument("--out", default="parsed_resume.json", help="output JSON file")
    args = parser.parse_args()

    data = parse(args.file, args.jd)
    print(json.dumps(data, indent=2))
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"\nSaved to {args.out}")
