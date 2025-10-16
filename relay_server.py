from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import os, uuid, time, uvicorn

app = FastAPI()
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# --------------- Laptop A → Relay ----------------
@app.post("/upload")
async def upload_frame(file: UploadFile = File(...)):
    """Laptop A uploads an image frame here."""
    data = await file.read()
    fname = f"{int(time.time())}_{uuid.uuid4().hex}.jpg"
    fpath = os.path.join(UPLOAD_DIR, fname)
    with open(fpath, "wb") as f:
        f.write(data)
    print(f"✅ Stored {fname} ({len(data)} bytes)")
    return {"status": "stored", "filename": fname}

# --------------- Laptop B → Relay ----------------
@app.get("/next_frame")
def next_frame():
    """Laptop B requests the newest frame."""
    files = sorted(os.listdir(UPLOAD_DIR))
    if not files:
        return {"status": "empty"}
    latest = os.path.join(UPLOAD_DIR, files[-1])
    print(f"📤 Serving {latest}")
    return FileResponse(latest, media_type="image/jpeg")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
