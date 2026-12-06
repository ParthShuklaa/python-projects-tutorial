# 06 · Resume Parser: NLP with spaCy

**Goal:** turn a resume (PDF or TXT) into structured JSON (name, email, phone, skills, organizations, sections) and score it against a job description.

## Setup

```bash
pip install spacy pypdf
python -m spacy download en_core_web_sm
```

## Step-by-step build

1. **Read the file**: `pypdf.PdfReader` for PDFs, plain `open()` for `.txt`.
2. **Extract email and phone with regular expressions.** These have predictable patterns, so regex beats AI here.
3. **Find the name with spaCy NER**: run `nlp(text)` and take the first `PERSON` entity near the top.
4. **Match skills** against a keyword list using word-boundary regex, so "java" doesn't match "javascript".
5. **Split sections** by detecting heading lines like "Education" or "Experience".
6. **Score against a job description**: what % of the JD's skills appear in the resume, and which are missing?
7. **Save the result** as JSON.

## Run it

```bash
python resume_parser.py sample_resume.txt
python resume_parser.py sample_resume.txt --jd "Python SQL Azure Databricks Power BI"
python resume_parser.py my_resume.pdf
```

```json
{
  "name": "Priya Sharma",
  "email": "priya.sharma@example.com",
  "phone": "+91 98765 43210",
  "skills": ["python", "sql", "pandas", ...],
  "jd_match_percent": 80,
  "missing_skills": ["databricks"]
}
```

Notice that `organizations` is noisy. A small pre-trained model makes mistakes, which is a useful lesson: always check NLP output.

## Level up

1. Extract years of experience from date ranges like "Jan 2024 to Present".
2. Parse a whole folder of resumes into one CSV and rank candidates for a JD.
3. Replace the keyword list with an LLM call that returns JSON, then compare accuracy.
