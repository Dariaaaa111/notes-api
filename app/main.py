from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# kzkzk
app = FastAPI(title="notes-api")
notes: dict[int, str] = {}


class NoteIn(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notes", status_code=201)
def create_note(note: NoteIn):
    note_id = len(notes) + 1
    notes[note_id] = note.text
    return {"id": note_id, "text": note.text}


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="not found")
    return {"id": note_id, "text": notes[note_id]}

@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="not found")
    del notes[note_id]