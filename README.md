# 💧 Water Management

A Streamlit app that analyses water meter readings and suggests how to reduce consumption.

## Features

- Table of all meters with total, average and month-to-month variation
- Supply network drawing with consumption on each connection
- Monthly chart for each meter
- AI-written suggestions based on the readings

## How it works

pandas summarises the readings, NetworkX draws the network, and a language model on Groq receives the monthly readings of the chosen meter and writes suggestions.

Required Excel columns: `Meter Number`, `Vendor Name`, `Revenue Month` and `Consumption (HCF)`. One HCF is 100 cubic feet.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/water-management.git
cd water-management
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # then add your API key to .env
streamlit run app.py
```

The app opens at http://localhost:8501.

## API key

The key is read from an environment variable and is never stored in the code.

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Create one at https://console.groq.com/keys |
| `GROQ_MODEL` | No | Another [Groq model](https://console.groq.com/docs/models). The default is `openai/gpt-oss-20b` |

- **On your computer:** put the key in `.env`. Git ignores this file, so it is not uploaded.
- **On Hugging Face Spaces:** open the Space's **Settings**, then **Variables and secrets**, and add a **secret** named `GROQ_API_KEY`.
- **On Streamlit Community Cloud:** open the app's **Settings**, then **Secrets**, and add `GROQ_API_KEY = "your-key"`.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `analysis.py` | Summaries, network drawing and prompt |
| `llm.py` | Groq API wrapper |
| `data/water.xlsx` | Sample data: 25 billing records from New York City |
| `test_app.py`, `test_llm.py` | Tests |
| `.env.example` | Template for the API key |

## Tests

```bash
pip install pytest
python -m pytest
```

The tests need no API key and make no paid requests.

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
