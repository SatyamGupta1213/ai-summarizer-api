from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    text: str

def summarize_text(text):
    sentences = text.split(".")
    return ".".join(sentences[:2])

@app.get("/")
def home():
    return {"message": "AI Summarizer API is running"}

@app.post("/summarize")
def summarize(input: TextInput):
    summary = summarize_text(input.text)
    return {
        "original_length": len(input.text),
        "summary": summary
    }
