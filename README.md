# Face Recognition Attendance

A small Python prototype that builds face encodings from a local image directory, recognizes faces from a webcam, and records attendance in a CSV file.

## Requirements

- Python 3.9–3.11
- A webcam
- CMake and a C++ build toolchain may be needed to install `dlib` on your platform

Install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Add your own face images

Create one directory per consenting participant. The directory name becomes the label:

```text
Images/
├── person_one/
│   └── photo.jpg
└── person_two/
    └── photo.jpg
```

Use clear images with a visible face. The project does not include the original sample photos, face embeddings, or attendance records because these are sensitive biometric and personal data.

## Run

From the repository root, generate encodings:

```bash
python encode.py
```

This writes `face_enc`, a local pickle file containing face embeddings. Then start webcam recognition:

```bash
cp attendance.csv.example attendance.csv
python recognize.py
```

Press `q` in the video window to quit. Attendance is written to `attendance.csv`. The CSV and generated encodings are ignored by Git.

## Privacy and limitations

Face embeddings are biometric data. Get informed consent before collecting or processing anyone's face images, restrict access to the local dataset and generated files, and delete them when no longer needed. This educational prototype uses a simple face match and is not suitable as the sole basis for consequential attendance decisions. Recognition can be inaccurate across lighting, pose, camera, and demographic differences. Review records manually.

## Project files

- `encode.py` — creates face embeddings from `Images/`
- `recognize.py` — recognizes faces from the default webcam and records attendance
- `requirements.txt` — Python dependencies

## License

No license has been selected. Until one is added, standard copyright applies and others do not have permission to reuse, modify, or distribute this code. Choose a license before inviting contributions or publishing a reusable project.
