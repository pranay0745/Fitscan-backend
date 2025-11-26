from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "ok"}

@app.post("/api/body-scan")
async def body_scan(
    front: UploadFile = File(...),
    side: UploadFile = File(...),
):
    if not front.content_type.startswith("image/") or not side.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Files must be images")

    # Fake AI analysis (no storage, no external API)
    body_fat = round(random.uniform(14.0, 25.0), 1)
    posture_score = round(random.uniform(5.0, 9.5), 1)
    muscle_balance = random.choice(["balanced", "left-dominant", "right-dominant"])

    if body_fat > 22:
        goal = "lean_muscle"
    elif body_fat > 18:
        goal = "shredded"
    else:
        goal = "bulk"

    return {
        "status": "ok",
        "body_fat": body_fat,
        "posture_score": posture_score,
        "muscle_balance": muscle_balance,
        "goal": goal,
    }
