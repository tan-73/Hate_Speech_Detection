# Transcription Tool

This project allows transcription of **video files** and **image files**
into text using Faster Whisper and Tesseract OCR.

------------------------------------------------------------------------

## Project Structure

    Video_transcribe/
      └── hate_speech.py

    Image_transcribe/
      └── image.py

    Transcribed/
      └── (all outputs saved here)

------------------------------------------------------------------------

## Installation

1.  Clone the project and navigate into it.

2.  Create a virtual environment:

    ``` bash
    python -m venv env
    env\Scripts\activate   # On Windows
    source env/bin/activate  # On Linux/Mac
    ```

3.  Install dependencies:

    ``` bash
    pip install faster-whisper opencv-python pytesseract pillow
    ```

4.  Install **FFmpeg** (required for Faster Whisper video
    transcription):

    -   Download from: https://ffmpeg.org/download.html

    -   Add the `ffmpeg/bin` folder to your system PATH.

    -   Verify installation:

        ``` bash
        ffmpeg -version
        ```

5.  Install **Tesseract OCR** (for image transcription):

    -   Windows users can download from:
        https://github.com/UB-Mannheim/tesseract/wiki

    -   Add the Tesseract installation path to your system PATH.

    -   Verify installation:

        ``` bash
        tesseract -v
        ```

------------------------------------------------------------------------

## Execution

### Video Transcription

``` bash
cd Video_transcribe
python hate_speech.py <video_file>
```

Example:

``` bash
python hate_speech.py test.mp4
```

### Image Transcription

``` bash
cd Image_transcribe
python image.py <image_file>
```

Example:

``` bash
python image.py test.png
```

------------------------------------------------------------------------

## Outputs

-   All transcription results will be saved in the **Transcribed/**
    folder with the same base name as input file:
    -   For `test.mp4` → `Transcribed/test.txt`
    -   For `test.png` → `Transcribed/test.txt`

------------------------------------------------------------------------

## Common Errors and Fixes

### 1. `Transcription failed: [WinError 2] The system cannot find the file specified`

-   Cause: FFmpeg not installed or not added to PATH.

-   Fix: Reinstall FFmpeg, add to PATH, restart terminal, and run:

    ``` bash
    ffmpeg -version
    ```

### 2. `TesseractNotFoundError`

-   Cause: Tesseract not installed or not in PATH.
-   Fix: Install Tesseract OCR and add its path (usually
    `C:\Program Files\Tesseract-OCR`) to your system PATH.

### 3. Slow transcription on CPU

-   Cause: Faster Whisper defaults to CPU if GPU unavailable.
-   Fix: Install CUDA and use GPU. Alternatively, use the `tiny` or
    `small` model in the code instead of `base`.

------------------------------------------------------------------------

## Notes

-   Large files may take longer to process depending on system hardware.
-   Always ensure the virtual environment is activated before running
    the scripts.
