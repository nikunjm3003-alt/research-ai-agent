from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)

def synthesize(topic, scraped_data):

    sources = ""
    for i, (url, text) in enumerate(scraped_data):
        sources += f"Source {i+1}: {url}\n{text}\n\n"

    
    prompt = f"""You are an experienced research analyst.

Research topic: {topic}


Below are scraped texts from multiple sources. Read all of them carefully.

{sources}

Using only the information from the sources above, write a structured research report that includes:
- A clear title
- An executive summary
- 3 to 5 thematic sections with headings
- A references section at the end listing all source URLs

Do not hallucinate. Do not use any information outside the provided sources."""

   
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    
    urls = [url for url, text in scraped_data]
    return response.text, urls



# if __name__ == "__main__":
#     from utlis.searcher import get_url
#     from utlis.scraper import scrape_urls

#     topic = "quantum computing"
#     urls = get_url(topic)
#     scraped_data = scrape_urls(urls)
#     report, citations = synthesize(topic, scraped_data)
#     print(report)
#     print("\nCitations:")
#     for url in citations:
#         print(url)