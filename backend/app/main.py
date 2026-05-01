from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
from .data import QUESTIONS, QUESTIONS_BY_ID

app = FastAPI(title="DevAI Learning Hub API", version="1.0.0")


class QuestionOut(BaseModel):
    id: str
    topic: str
    question: str
    options: List[str]


class CheckRequest(BaseModel):
    question_id: str = Field(..., examples=["q1"])
    answer_index: int = Field(..., ge=0, le=3)


class CheckResponse(BaseModel):
    correct: bool
    correct_index: int
    feedback: str


@app.get("/api/quiz", response_model=List[QuestionOut])
def get_quiz():
    return [
        {"id": q["id"], "topic": q["topic"], "question": q["question"], "options": q["options"]}
        for q in QUESTIONS
    ]


@app.post("/api/quiz/check", response_model=CheckResponse)
def check_answer(body: CheckRequest):
    q = QUESTIONS_BY_ID.get(body.question_id)
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    return {
        "correct": body.answer_index == q["correct_index"],
        "correct_index": q["correct_index"],
        "feedback": q["feedback"],
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}
