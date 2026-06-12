import serpapi
from dotenv import load_dotenv
import os


load_dotenv()
serpa_api = os.getenv("SERPAPI_KEY")

def get_url(topic):

    client = serpapi.Client(api_key=serpa_api)
    results = client.search({
    "engine": "google",
    "q": topic,
    "num": 5
    })

    urls = []

    for result in results["organic_results"]:
        if result['link'] is None:
            return "No urls found"
        else:
            urls.append(result['link'])
    return urls[:5]
    
    
# if __name__ == "__main__":
#     print(get_url("quantum computing"))