
import os
import threading
import chess
import chess.engine

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="LC0 Chess Calculator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://hudaruto.github.io",
        "http://localhost",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

ENGINE_PATH = os.getenv("LC0_PATH", "/usr/local/bin/lc0")
ENGINE_TIMEOUT = 30

engine_lock = threading.Lock()


class AnalyzeRequest(BaseModel):
    fen: str
    time_limit: float = Field(default=1.0, ge=0.1, le=10.0)


@app.get("/")
def home():
    return {
        "name": "LC0 Chess Calculator API",
        "status": "online"
    }


@app.get("/api/health")
def health():
    return {
        "api": "online",
        "engine": os.path.isfile(ENGINE_PATH),
        "engine_path": ENGINE_PATH
    }


@app.post("/api/analyze")
def analyze(request: AnalyzeRequest):
    try:
        board = chess.Board(request.fen)

        if not board.is_valid():
            raise HTTPException(
                status_code=400,
                detail="Invalid chess position"
            )

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid FEN"
        )

    if not os.path.isfile(ENGINE_PATH):
        raise HTTPException(
            status_code=503,
            detail="Lc0 engine is not installed yet"
        )

    with engine_lock:
        engine = None

        try:
            engine = chess.engine.SimpleEngine.popen_uci(
                ENGINE_PATH,
                timeout=ENGINE_TIMEOUT
            )

            result = engine.analyse(
                board,
                chess.engine.Limit(
                    time=request.time_limit
                )
            )

            move = result.get("pv", [None])[0]

            return {
                "best_move": (
                    board.uci(move) if move else None
                ),
                "evaluation": (
                    result["score"].white().score(mate_score=100000)
                    if "score" in result else None
                ),
                "depth": result.get("depth"),
                "nodes": result.get("nodes"),
                "engine": "Lc0"
            }

        except Exception as error:
            raise HTTPException(
                status_code=500,
                detail=str(error)
            )

        finally:
            if engine is not None:
                engine.quit()
