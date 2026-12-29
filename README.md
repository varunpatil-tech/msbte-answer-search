# MSBTE Answer Search

A search engine for MSBTE diploma model answer papers — one search box, all answers.

## The Problem

MSBTE diploma students currently search through 10+ PDFs — Summer 2022, Winter 2023, Summer 2024 — to find one model answer. This app fixes that.

## What It Does

- Search by keyword across **260+ model answers**
- Results tagged by subject, subject code, semester, year, scheme
- Filter by subject / semester / year
- Detail view with full answer
- Multi-word search — question-first, answer-fallback

## Tech Stack

- **Django** (Python)
- **SQLite** (development)
- **HTML / CSS** — vanilla, no framework
- Deployed on **[Render — link added after deploy]**

## Data

- **260+ questions** across **3 subjects**
- Subjects: Java Programming (JPR), Microprocessor (MIC), Software Engineering (SW Engg)
- Source: MSBTE official model answer papers
- Data extracted via **LLM pipeline** — Gemini → CSV → Django
- Full dataset in `questions.csv` in this repo

## Search Logic

- **Question-first** — searches the question text first
- **Answer fallback** — if no question matches, searches answer text
- **Multi-word** — "JDBC connection" matches questions containing both words
- **Case-insensitive** — `icontains` queries

## Local Setup

```bash
git clone https://github.com/varunpatil-tech/msbte-answer-search.git
cd msbte-answer-search
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py import_questions questions.csv
python manage.py createsuperuser
python manage.py runserver
