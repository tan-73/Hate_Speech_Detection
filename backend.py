from fastapi import FastAPI, UploadFile, File
import os
import shutil
from fastapi.middleware.cors import CORSMiddleware



# Function imports
from image_transcribe import transcribe_image
from video_transcribe import transcribe_video

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://127.0.0.1:5500"] if serving via Live Server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get('/')
def root () : 
    return {'message' : 'Hello World'}

@app.post('/upload/')
async def transcribe_image_endpoint (file: UploadFile = File(...)) : 
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    with open(file_path, "wb") as buffer : 
        shutil.copyfileobj(file.file, buffer)

    result = transcribe_image(file_path)

    os.remove(file_path)

    return result

@app.post('/upload')
async def transcribe_video_endpoint (file: UploadFile = File(...)) :
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open (file_path, "wb") as buffer : 
        shutil.copyfileobj(file.file, buffer)

    result = transcribe_video(file_path)

    os.remove(file_path)

    return result

