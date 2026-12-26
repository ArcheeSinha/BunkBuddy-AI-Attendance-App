# BunkBuddy – Intelligent AI Attendance

BunkBuddy is a Streamlit-based AI attendance management system using **Face Recognition** (dlib + scikit-learn SVC) and **Voice Recognition** (Resemblyzer + Librosa), backed by **Supabase**.

## Features

- **Home Portal**: Role selection for Students and Teachers.
- **Student Portal**:
  - FaceID login and profile registration (with optional voice enrollment).
  - Subject enrollment via subject code or `?join-code=<code>` QR/link.
  - Subject unenrollment and attendance statistics (total classes, attended classes, attendance percentage).
- **Teacher Portal**:
  - Secure username/password registration and login (`bcrypt`).
  - Subject creation and QR/link sharing (`segno`).
  - Multi-photo classroom Face AI attendance analysis and confirmation dialog.
  - Classroom Voice AI bulk speaker verification attendance.
  - Attendance records summary view.

## Prerequisites

- **OS**: Windows 11 (or Windows 10/11)
- **Python**: 3.10 (`venv` virtual environment)
- **Supabase**: Configured `.streamlit/secrets.toml` with:
  ```toml
  SUPABASE_URL = "your-supabase-url"
  SUPABASE_KEY = "your-supabase-anon-or-service-key"
  ```

## Installation

1. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
2. Install or update dependencies:
   ```powershell
   .\venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
   > **Note**: `setuptools<81` is pinned in `requirements.txt` because `face_recognition_models` depends on `pkg_resources`, which was removed in `setuptools >= 82`.

## Running the Application

Run from the project root using the `venv` Python interpreter:

```powershell
.\venv\Scripts\python.exe -m streamlit run app.py
```

Then open the local URL printed in the terminal (default: `http://localhost:8501`).
