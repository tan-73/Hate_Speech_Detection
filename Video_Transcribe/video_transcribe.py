import sys
import os
from faster_whisper import WhisperModel

def transcribe_video(video_path, output_dir="Transcribed"):
    try:
        # Load FasterWhisper model
        model = WhisperModel("base", device="cpu", compute_type="int8")

        # Run transcription
        segments, info = model.transcribe(video_path)

        # Collect text
        transcription = ""
        for segment in segments:
            transcription += segment.text + " "

        # Ensure output folder exists
        os.makedirs(output_dir, exist_ok=True)

        # Save to file in Transcribed folder
        base_name = os.path.basename(video_path).rsplit(".", 1)[0]
        output_file = os.path.join(output_dir, f"{base_name}.txt")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(transcription.strip())

        print(f"Transcription completed and saved at: {output_file}")

    except Exception as e:
        print({"error": f"Transcription failed: {str(e)}"})

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hate_speech.py <video_file>")
    else:
        video_path = sys.argv[1]
        transcribe_video(video_path, output_dir="../Transcribed")
