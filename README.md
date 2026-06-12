# Research Agent 🔍

An autonomous research agent that searches the web, scrapes multiple sources, synthesizes findings using Google Gemini, and generates a downloadable PDF report — all from a single topic input.

🔗 **Live Demo:** https://research-ai-agent-evbwdc4ffh5edtbnrckf5k.streamlit.app/

---

## Features

- 🌐 Real-time web search via SerpAPI
- 📄 Multi-source content scraping with trafilatura
- 🤖 AI-powered synthesis using Gemini 2.5 Flash
- 📑 Downloadable PDF report with citations
- ⚡ Clean, modern Streamlit UI

---

## Tech Stack

| Component | Tool |
|---|---|
| LLM | Google Gemini 2.5 Flash |
| Search | SerpAPI |
| Scraping | trafilatura |
| PDF Generation | fpdf2 |
| UI | Streamlit |
| Deployment | Render |

---

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/nikunjmishra/research_agent.git
   cd research_agent
   ```

2. Create a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Mac/Linux
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the root folder
   ```
   GEMINI_API_KEY=your_key_here
   SERPAPI_KEY=your_key_here
   ```

5. Run the app
   ```bash
   streamlit run app.py
   ```

---

## Project Structure

```
research_agent/
├── app.py                  # Streamlit UI
├── utils/
│   ├── __init__.py
│   ├── searcher.py         # SerpAPI web search
│   ├── scraper.py          # trafilatura content extraction
│   ├── synthesizer.py      # Gemini synthesis + citations
│   ├── report_generator.py # fpdf2 PDF generation
│   └── style.py            # UI styling
├── .gitignore
├── requirements.txt
└── README.md
```

---

## How It Works

```
User enters topic
      ↓
searcher.py  →  SerpAPI fetches top 5 URLs
      ↓
scraper.py   →  trafilatura extracts clean text
      ↓
synthesizer.py  →  Gemini synthesizes a structured report
      ↓
report_generator.py  →  fpdf2 builds a PDF with citations
      ↓
Streamlit displays report + download button
```

---

## Author

**Nikunj Mishra**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/nikunj-mishra-68b7052bb/)

---

*Built as part of an AI engineering portfolio — demonstrating agentic reasoning, real tool use, retrieval, generation, and deployment.*