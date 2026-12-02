from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.storage import get_storage

app = FastAPI(title="notes-api")
storage = get_storage()


class NoteIn(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notes", status_code=201)
def create_note(note: NoteIn):
    note_id = storage.create(note.text)
    return {"id": note_id, "text": note.text}


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    text = storage.get(note_id)
    if text is None:
        raise HTTPException(status_code=404, detail="not found")
    return {"id": note_id, "text": text}


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    if not storage.delete(note_id):
        raise HTTPException(status_code=404, detail="not found")