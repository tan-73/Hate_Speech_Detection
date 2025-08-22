import os
from faster_whisper import WhisperModel

def transcribe_video(video_path, output_dir="Transcribed"):
    try:
        model = WhisperModel("base", device="cpu", compute_type="int8")
        segments, _ = model.transcribe(video_path)

        transcription = " ".join([segment.text for segment in segments])
        os.makedirs(output_dir, exist_ok=True)

        base_name = os.path.basename(video_path).rsplit(".", 1)[0]
        output_file = os.path.join(output_dir, f"{base_name}.txt")

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(transcription.strip())

        return {"status": "success", "output_file": output_file, "text": transcription.strip()}
    except Exception as e:
        return {"status": "error", "message": str(e)}
