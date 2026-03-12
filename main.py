import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import services.youtube_transcript_service as TranscriptService
import services.generate_questions_service as QuestionsService
from models.questions import Quiz
from config import DEFAULT_QUIZ_LIMIT

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    video_id: str
    limit: int = DEFAULT_QUIZ_LIMIT

@app.post("/generate", response_model=Quiz)
async def generate(request: GenerateRequest) -> Quiz:
    logger.info("Generating quiz for video_id=%s limit=%d", request.video_id, request.limit)
    transcript = TranscriptService.get_transcript(video_id=request.video_id)
    quiz = QuestionsService.generate_questions(str(transcript), limit=request.limit)
    logger.info("Quiz generated: %d questions for video_id=%s", len(quiz.questions), request.video_id)
    return quiz
