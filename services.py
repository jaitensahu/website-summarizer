import os
from groq import Groq
from dotenv import load_dotenv
from scrapers import scrap_website
load_dotenv()
client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
)
def get_summary(website_data):
  messages = [
      {
          "role": "system",
          "content": "You are an expert web content summarizer. Provide a structured summary with an overview and core takeaways."
      },
      {
          "role": "user", 
          "content": f"Please summarize this webpage:\n\nTITLE: {website_data['title']}\n\nCONTENT:\n{website_data['content']}"
      }
  ]
  response = client.chat.completions.create(messages=messages, model='llama-3.3-70b-versatile', max_tokens=2000)
  return response.choices[0].message.content


