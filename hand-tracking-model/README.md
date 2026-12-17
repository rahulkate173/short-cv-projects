# Hand Tracking Model

Real-time webcam hand landmark detection, handedness classification, styled bounding boxes, and finger-state gesture recognition using **OpenCV** and **MediaPipe**.

## Features

- **Real-time Hand Detection & Tracking**: Uses `mp.solutions.hands` (`model_complexity=0`, detection/tracking confidence `0.5`) on live webcam frames (`cv2.VideoCapture(0)`).
- **Selfie View**: Horizontally flips the camera feed for natural mirror-style interaction.
- **Handedness & Styled Bounding Box**: Draws color-coded hand landmark connections and L-corner bounding boxes (`draw_styled_bbox`) labeled with `<Hand>/<Gesture>`.
- **Gesture Recognition** (`detect_gesture`): Classifies `[Thumb, Index, Middle, Ring, Pinky]` states into:
  - `Open Palm`
  - `Closed Fist`
  - `Peace / Victory`
  - `Pointing Up`
  - `Thumbs Up`
  - `Fingers: <count>` (fallback for other combinations)

## Project Files

- `handtrack.py` — Main webcam hand-tracking and gesture-recognition script.
- `test.py` — Reference snippet for the MediaPipe Tasks `HandLandmarker` (`VisionRunningMode.LIVE_STREAM`) API.
- `requirements.txt` — Pinned dependencies exported from the project `.venv` (Python 3.12.5, `mediapipe==0.10.21`, `opencv-python==4.11.0.86`).
- `.gitignore` — Ignores `.env`, `.venv/`, Python cache files, and IDE/OS artifacts.

## Setup

> **Note:** `handtrack.py` uses `mp.solutions.hands` from `mediapipe==0.10.21` (tested on Python 3.12.5).

### Using `uv`

```powershell
uv venv --python 3.12 .venv
.\.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
```

### Using `python -m venv` & `pip`

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

Run the hand-tracking script with your webcam connected:

```powershell
python handtrack.py
```

Press **`q`** while the `MediaPipe Hands` window is focused to exit.
