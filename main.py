from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer, util
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load models globally on startup
print("Loading AI Models...")
models = {
    "fast": SentenceTransformer('all-MiniLM-L6-v2'),
    "accurate": SentenceTransformer('all-mpnet-base-v2')
}
print("AI Models Loaded!")

class AnalyzeRequest(BaseModel):
    resume_text: str
    job_description: str
    model: str = "fast" # "fast" or "accurate"

@app.get("/")
def read_root():
    return {"message": "SmartATS AI Service (Multi-Model Enabled)"}

@app.post("/analyze")
def analyze_resume(request: AnalyzeRequest):
    if not request.resume_text or not request.job_description:
         raise HTTPException(status_code=400, detail="Missing text")

    selected_model = models.get(request.model, models["fast"])

    # Encode sentences to get their embeddings
    embeddings = selected_model.encode([request.resume_text, request.job_description], convert_to_tensor=True)
    
    # Compute cosine similarity
    cosine_scores = util.cos_sim(embeddings[0], embeddings[1])
    
    # Get the score as a percentage
    match_score = float(cosine_scores[0][0]) * 100
    
    # Extract keywords (simple overlap for display purposes)
    def simple_tokenize(text):
        import re
        words = re.findall(r'\b\w+\b', text.lower())
        stop_words = {"a", "an", "the", "and", "or", "but", "is", "are", "in", "on", "for", "with", "to", "at", "of"}
        return set([w for w in words if w not in stop_words and len(w) > 2])

    resume_words = simple_tokenize(request.resume_text)
    job_words = simple_tokenize(request.job_description)
    
    common_keywords = list(resume_words.intersection(job_words))
    missing_keywords = list(job_words - resume_words)

    return {
        "model_used": request.model,
        "match_score": int(match_score),
        "missing_keywords": missing_keywords[:10],
        "common_keywords": common_keywords[:10]
    }

@app.post("/interview_questions")
def get_interview_questions(request: AnalyzeRequest):
    if not request.resume_text or not request.job_description:
         raise HTTPException(status_code=400, detail="Missing text")

    # Reuse the tokenization logic to find keywords
    def simple_tokenize(text):
        import re
        words = re.findall(r'\b\w+\b', text.lower())
        stop_words = {"a", "an", "the", "and", "or", "but", "is", "are", "in", "on", "for", "with", "to", "at", "of"}
        return set([w for w in words if w not in stop_words and len(w) > 2])

    resume_words = simple_tokenize(request.resume_text)
    job_words = simple_tokenize(request.job_description)
    
    # 1. Identity Missing Keywords (Skills the job wants but user lacks)
    missing_keywords = list(job_words - resume_words)
    
    # 2. Identify Common Keywords (Skills user HAS that are relevant)
    common_keywords = list(resume_words.intersection(job_words))

    questions = []
    
    # Import banks
    from question_bank import TECHNICAL_QUESTIONS, BEHAVIORAL_QUESTIONS, MISSING_SKILL_TEMPLATES
    import random

    # A. Add Technical Questions for Common Skills
    for kw in common_keywords:
        if kw in TECHNICAL_QUESTIONS:
            # Pick one random question for this skill
            questions.append({
                "type": "Technical",
                "question": random.choice(TECHNICAL_QUESTIONS[kw]),
                "context": f"Because you know {kw}"
            })
    
    # B. Add Challenge Questions for Missing Skills (Top 2 missing)
    for kw in missing_keywords[:2]:
        template = random.choice(MISSING_SKILL_TEMPLATES)
        questions.append({
            "type": "Challenge",
            "question": template.format(skill=kw.title()),
            "context": f"Missing skill: {kw}"
        })

    # C. Add Behavioral Questions (Pick 2 random)
    for q in random.sample(BEHAVIORAL_QUESTIONS, 2):
        questions.append({
            "type": "Behavioral",
            "question": q,
            "context": "General Fit"
        })

    return {"questions": questions}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
