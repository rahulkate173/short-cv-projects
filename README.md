# Short CV Projects

A collection of small, focused Computer Vision projects built with Python, OpenCV, and MediaPipe.

## Projects

| Directory | Description |
| --- | --- |
| [`hand-tracking-model`](./hand-tracking-model/README.md) | Real-time webcam hand landmark tracking, styled bounding boxes, and finger-state gesture recognition. |

## Repository Structure

```text
short-cv-projects/
├── hand-tracking-model/
│   ├── handtrack.py
│   ├── test.py
│   ├── requirements.txt
│   ├── .gitignore
│   └── README.md
├── .gitignore
├── requirements.txt
└── README.md
```

## Environment Setup

Each project may have its own `requirements.txt` and `.venv` tailored to specific library versions (for example, `hand-tracking-model` pins `mediapipe==0.10.21` on Python 3.12 for `mp.solutions.hands`, while the root `requirements.txt` reflects the Python 3.14 environment with `mediapipe==1.4.0` and `opencv-python==5.1.0.95`).

### Root Environment

Using `uv`:

```powershell
uv venv .venv
.\.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
```

Or using `pip`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

To run a specific project, follow the instructions in that project's `README.md`.
