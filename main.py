from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    resume_text: str
    job_description: str

@app.get("/")
def read_root():
    return {"message": "SmartATS AI Service Running"}

def extract_keywords(text: str):
    # Basic keyword extraction (splitting by non-alphanumeric and filtering stop words could be better but this is a start)
    words = re.findall(r'\b\w+\b', text.lower())
    # Filter out common stop words (very basic list)
    stop_words = {"a", "an", "the", "and", "or", "but", "is", "are", "was", "were", "in", "on", "at", "to", "for", "of", "with", "by"}
    return set([w for w in words if w not in stop_words and len(w) > 2])

@app.post("/analyze")
def analyze_resume(request: AnalyzeRequest):
    resume_keywords = extract_keywords(request.resume_text)
    job_keywords = extract_keywords(request.job_description)
    
    if not job_keywords:
        return {"match_score": 0, "missing_keywords": []}

    common_keywords = resume_keywords.intersection(job_keywords)
    missing_keywords = list(job_keywords - resume_keywords)
    
    # Calculate score
    match_score = int((len(common_keywords) / len(job_keywords)) * 100)
    
    return {
        "match_score": match_score,
        "missing_keywords": missing_keywords[:10], # Return top 10 missing
        "common_keywords": list(common_keywords)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
