from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from scrapers import scrap_website
from services import get_summary

# Define the structured data schema for incoming requests
class SummaryRequest(BaseModel):
    url: HttpUrl

app = FastAPI()

@app.post("/summarize")
def summarize_website(request: SummaryRequest):
    try:
        url = str(request.url)
        website_data = scrap_website(url)
        summary = get_summary(website_data)
        return {
            "url": url,
            "title": website_data["title"],
            "summary": summary,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to summarize website: {e}")

