import os
from fastapi import FastAPI

VERSION = "1.0.0"

app = FastAPI(title="Devoir Cloud Native - Simon NGUEMA")

@app.get("/")
def root():
    return {
        "prenom": "Simon",
        "nom": "NGUEMA",
        "version": VERSION,
        "commit": os.getenv("COMMIT_SHA", "local"),
    }