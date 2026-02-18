# DeepFace Quick Start Guide

## Installation Complete! ✓

All requirements have been installed and the project is ready to use.

## Running the API Server

The DeepFace API server is currently running at:
- **Local:** http://localhost:5005
- **Network:** http://192.168.1.50:5005

### To start the server (if stopped):
```bash
python run_api.py
```

### To stop the server:
Press `CTRL+C` in the terminal where the server is running.

## Testing the Installation

Run the test script to verify everything is working:
```bash
python test_installation.py
```

## Using DeepFace in Python

```python
from deepface import DeepFace

# Verify if two images are of the same person
result = DeepFace.verify(img1_path="img1.jpg", img2_path="img2.jpg")

# Analyze facial attributes
objs = DeepFace.analyze(img_path="img.jpg", actions=['age', 'gender', 'race', 'emotion'])

# Find faces in a database
dfs = DeepFace.find(img_path="img.jpg", db_path="C:/my_db")

# Get face embeddings
embeddings = DeepFace.represent(img_path="img.jpg")
```

## API Endpoints

### 1. Verify (Face Verification)
```bash
curl -X POST http://localhost:5005/verify -d '{"img1":"img1.jpg", "img2":"img2.jpg"}'
```

### 2. Analyze (Facial Attributes)
```bash
curl -X POST http://localhost:5005/analyze -d '{"img":"img.jpg", "actions":["age","gender","emotion","race"]}'
```

### 3. Represent (Face Embeddings)
```bash
curl -X POST http://localhost:5005/represent -d '{"img":"img.jpg", "model_name":"Facenet"}'
```

### 4. Register (Add to Database)
```bash
curl -X POST http://localhost:5005/register -d '{"img":"img.jpg", "model_name":"Facenet"}'
```

### 5. Search (Find in Database)
```bash
curl -X POST http://localhost:5005/search -d '{"img":"img.jpg", "model_name":"Facenet"}'
```

## Available Models

### Face Recognition Models:
- VGG-Face
- Facenet
- OpenFace
- DeepFace
- DeepID
- ArcFace
- Dlib
- SFace
- GhostFaceNet
- Buffalo_L

### Face Detection Models:
- opencv (default)
- ssd
- dlib
- mtcnn
- retinaface
- mediapipe
- yolov8, yolov11, yolov12
- yunet
- centerface

## Next Steps

1. Check the full documentation in `README.md`
2. Explore the Postman collection in `deepface/api/postman/`
3. Try the example notebooks in `benchmarks/` and `experiments/`
4. Read the onboarding guide in `.codeboarding/on_boarding.md`

## Troubleshooting

If you encounter any issues:
1. Make sure all dependencies are installed: `pip install -r requirements.txt`
2. Check that tf-keras is installed: `pip install tf-keras`
3. Verify the API is running: `python test_api.py`

## Resources

- GitHub: https://github.com/serengil/deepface
- Documentation: See README.md
- API Examples: See deepface/api/postman/
