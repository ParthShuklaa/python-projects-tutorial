# Learn Python by Building: 8 Projects

> **The best way to learn Python? Build projects. Don't just watch tutorials.**

Eight small, working projects that take you from programming logic to APIs, web apps, AI, NLP and machine learning. Every project runs as it is: no fill-in-the-blank code. Lines marked with `#` comments show the values you can change to experiment.

Project list inspired by a post from [@careerwidnadeem](https://x.com/careerwidnadeem). Code, guides and challenges by [Parth Shukla](https://www.linkedin.com/in/parth-shukla-09205239/).

## The roadmap

| # | Project | You learn | Level | Time |
|---|---------|-----------|-------|------|
| 01 | [Calculator](01-calculator/) | functions, loops, if/elif, error handling, dictionaries | Beginner | 1 hr |
| 02 | [Weather App with live APIs](02-weather-app/) | HTTP requests, JSON, query params, CLI args | Beginner | 1–2 hrs |
| 03 | [CRUD Web App with FastAPI + SQL](03-crud-fastapi-sql/) | REST APIs, SQL, validation, automated tests | Intermediate | 2–3 hrs |
| 04 | [AI Chatbot with Streamlit + LLM API](04-ai-chatbot-streamlit/) | web UI, session state, LLM APIs, streaming, secrets | Intermediate | 2 hrs |
| 05 | [File Organizer with os & shutil](05-file-organizer/) | file system, paths, safe "dry run" design | Beginner | 1 hr |
| 06 | [Resume Parser using NLP](06-resume-parser-nlp/) | regex, spaCy NER, PDF reading, JSON output | Intermediate | 2–3 hrs |
| 07 | [House Price Predictor using ML](07-house-price-ml/) | pandas, train/test split, regression, metrics | Intermediate | 2–3 hrs |
| 08 | [Job Tracker using Notion API](08-job-tracker-notion/) | authenticated APIs, JSON payloads, CLI tools | Intermediate | 2 hrs |

Suggested order: 01 → 05 → 02 → 03 → 08 → 06 → 07 → 04. Doing one project a week gives you an 8-week plan.

## One-time setup

```bash
# 1. Get the code
git clone https://github.com/ParthShuklaa/python-projects-tutorial.git
cd python-projects-tutorial

# 2. Create a virtual environment (keeps packages for this repo separate)
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

# 3. Install everything
pip install -r requirements.txt
python -m spacy download en_core_web_sm   # only needed for project 06
```

Python 3.10 or newer is required.

## How to use each project

Every folder has its own `README.md` with:

1. **Goal**: what you're building
2. **Step-by-step build**: the order to write the code in, so you can type it yourself
3. **Run it**: exact commands and expected output
4. **Level up**: 3 challenges to extend it and put your own stamp on it

Tip: read the finished code first, then close it and rebuild it from the steps. That is where the learning happens.

## Show your work

After each project:
- Push your version to your own GitHub
- Add a screenshot or a 30-second screen recording to its README
- Post what you learned on LinkedIn or X and tag me, I'd love to see it

## License

MIT. Use it, share it, teach with it.
