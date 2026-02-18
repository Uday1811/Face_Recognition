# DeepFace API Documentation

## Base URL
```
http://localhost:5005
```

## Important Notes

⚠️ **All endpoints (except `/`) require POST requests, not GET requests!**

You cannot access them directly in a browser. Use:
- The web interface: `web_interface.html`
- curl commands
- Postman
- Python requests library

---

## Authentication

Currently, authentication is disabled by default. To enable it, set in `.env`:
```env
DEEPFACE_AUTH_TOKEN=your_secret_token_here
```

Then include in headers:
```
Authorization: Bearer your_secret_token_here
```

---

## Endpoints

### 1. Home (GET)
```
GET /
```

**Response:**
```html
<h1>Welcome to DeepFace API v0.0.99!</h1>
```

---

### 2. Verify (POST)
Compare two faces to determine if they belong to the same person.

**Endpoint:** `POST /verify`

**Request Body:**
```json
{
  "img1": "path/to/image1.jpg",
  "img2": "path/to/image2.jpg",
  "model_name": "Facenet",
  "detector_backend": "opencv",
  "distance_metric": "cosine",
  "align": true,
  "enforce_detection": true,
  "anti_spoofing": false
}
```

**Parameters:**
- `img1` (required): First image (path, URL, or base64)
- `img2` (required): Second image (path, URL, or base64)
- `model_name` (optional): Recognition model (default: "VGG-Face")
  - Options: VGG-Face, Facenet, OpenFace, DeepFace, DeepID, ArcFace, Dlib, SFace, GhostFaceNet
- `detector_backend` (optional): Face detector (default: "opencv")
  - Options: opencv, ssd, dlib, mtcnn, retinaface, mediapipe, yolov8, yunet
- `distance_metric` (optional): Similarity metric (default: "cosine")
  - Options: cosine, euclidean, euclidean_l2, angular
- `align` (optional): Align faces (default: true)
- `enforce_detection` (optional): Raise error if no face detected (default: true)
- `anti_spoofing` (optional): Check if face is real (default: false)

**Example with curl:**
```bash
curl -X POST http://localhost:5005/verify ^
  -H "Content-Type: application/json" ^
  -d "{\"img1\":\"C:/images/person1.jpg\",\"img2\":\"C:/images/person2.jpg\",\"model_name\":\"Facenet\"}"
```

**Response:**
```json
{
  "verified": true,
  "distance": 0.25,
  "threshold": 0.40,
  "model": "Facenet",
  "detector_backend": "opencv",
  "similarity_metric": "cosine"
}
```

---

### 3. Analyze (POST)
Analyze facial attributes: age, gender, emotion, and race.

**Endpoint:** `POST /analyze`

**Request Body:**
```json
{
  "img": "path/to/image.jpg",
  "actions": ["age", "gender", "emotion", "race"],
  "detector_backend": "opencv",
  "enforce_detection": true,
  "align": true,
  "anti_spoofing": false
}
```

**Parameters:**
- `img` (required): Image (path, URL, or base64)
- `actions` (optional): List of analyses (default: ["age", "gender", "emotion", "race"])
- `detector_backend` (optional): Face detector (default: "opencv")
- `enforce_detection` (optional): Raise error if no face detected (default: true)
- `align` (optional): Align faces (default: true)
- `anti_spoofing` (optional): Check if face is real (default: false)

**Example with curl:**
```bash
curl -X POST http://localhost:5005/analyze ^
  -H "Content-Type: application/json" ^
  -d "{\"img\":\"C:/images/person.jpg\",\"actions\":[\"age\",\"gender\",\"emotion\"]}"
```

**Response:**
```json
{
  "results": [
    {
      "age": 28,
      "gender": {
        "Woman": 2.5,
        "Man": 97.5
      },
      "dominant_gender": "Man",
      "emotion": {
        "angry": 0.1,
        "disgust": 0.0,
        "fear": 0.2,
        "happy": 95.5,
        "sad": 1.2,
        "surprise": 2.0,
        "neutral": 1.0
      },
      "dominant_emotion": "happy",
      "race": {
        "asian": 5.2,
        "indian": 3.1,
        "black": 1.5,
        "white": 85.2,
        "middle eastern": 3.0,
        "latino hispanic": 2.0
      },
      "dominant_race": "white",
      "region": {
        "x": 100,
        "y": 120,
        "w": 150,
        "h": 150
      }
    }
  ]
}
```

---

### 4. Represent (POST)
Get face embeddings/vector representation.

**Endpoint:** `POST /represent`

**Request Body:**
```json
{
  "img": "path/to/image.jpg",
  "model_name": "Facenet",
  "detector_backend": "opencv",
  "enforce_detection": true,
  "align": true,
  "anti_spoofing": false,
  "max_faces": null
}
```

**Parameters:**
- `img` (required): Image (path, URL, or base64)
- `model_name` (optional): Recognition model (default: "VGG-Face")
- `detector_backend` (optional): Face detector (default: "opencv")
- `enforce_detection` (optional): Raise error if no face detected (default: true)
- `align` (optional): Align faces (default: true)
- `anti_spoofing` (optional): Check if face is real (default: false)
- `max_faces` (optional): Maximum number of faces to process (default: null = all)

**Example with curl:**
```bash
curl -X POST http://localhost:5005/represent ^
  -H "Content-Type: application/json" ^
  -d "{\"img\":\"C:/images/person.jpg\",\"model_name\":\"Facenet\"}"
```

**Response:**
```json
{
  "results": [
    {
      "embedding": [0.123, -0.456, 0.789, ...],
      "facial_area": {
        "x": 100,
        "y": 120,
        "w": 150,
        "h": 150
      },
      "face_confidence": 0.99
    }
  ]
}
```

---

### 5. Register (POST)
Register a face in the database for later search.

**Endpoint:** `POST /register`

**Request Body:**
```json
{
  "img": "path/to/image.jpg",
  "img_name": "person_name",
  "model_name": "Facenet",
  "detector_backend": "opencv",
  "enforce_detection": true,
  "align": true,
  "l2_normalize": false,
  "expand_percentage": 0,
  "normalization": "base",
  "anti_spoofing": false
}
```

**Parameters:**
- `img` (required): Image (path, URL, or base64)
- `img_name` (optional): Name/identifier for the face
- `model_name` (optional): Recognition model (default: "VGG-Face")
- `detector_backend` (optional): Face detector (default: "opencv")
- `enforce_detection` (optional): Raise error if no face detected (default: true)
- `align` (optional): Align faces (default: true)
- `l2_normalize` (optional): L2 normalize embeddings (default: false)
- `expand_percentage` (optional): Expand face region (default: 0)
- `normalization` (optional): Normalization method (default: "base")
- `anti_spoofing` (optional): Check if face is real (default: false)

**Example with curl:**
```bash
curl -X POST http://localhost:5005/register ^
  -H "Content-Type: application/json" ^
  -d "{\"img\":\"C:/images/john.jpg\",\"img_name\":\"john_doe\",\"model_name\":\"Facenet\"}"
```

**Response:**
```json
{
  "message": "Face registered successfully",
  "id": "abc123",
  "img_name": "john_doe"
}
```

---

### 6. Search (POST)
Search for a face in the database.

**Endpoint:** `POST /search`

**Request Body:**
```json
{
  "img": "path/to/image.jpg",
  "model_name": "Facenet",
  "detector_backend": "opencv",
  "enforce_detection": true,
  "align": true,
  "distance_metric": "cosine",
  "l2_normalize": false,
  "search_method": "exact",
  "expand_percentage": 0,
  "normalization": "base",
  "anti_spoofing": false,
  "similarity_search": false,
  "k": 5
}
```

**Parameters:**
- `img` (required): Image (path, URL, or base64)
- `model_name` (optional): Recognition model (default: "VGG-Face")
- `detector_backend` (optional): Face detector (default: "opencv")
- `enforce_detection` (optional): Raise error if no face detected (default: true)
- `align` (optional): Align faces (default: true)
- `distance_metric` (optional): Similarity metric (default: "cosine")
- `l2_normalize` (optional): L2 normalize embeddings (default: false)
- `search_method` (optional): "exact" or "ann" (approximate nearest neighbor) (default: "exact")
- `expand_percentage` (optional): Expand face region (default: 0)
- `normalization` (optional): Normalization method (default: "base")
- `anti_spoofing` (optional): Check if face is real (default: false)
- `similarity_search` (optional): Return similarity scores (default: false)
- `k` (optional): Number of results to return (default: 5)

**Example with curl:**
```bash
curl -X POST http://localhost:5005/search ^
  -H "Content-Type: application/json" ^
  -d "{\"img\":\"C:/images/unknown.jpg\",\"model_name\":\"Facenet\",\"k\":3}"
```

**Response:**
```json
{
  "results": [
    {
      "id": "abc123",
      "img_name": "john_doe",
      "distance": 0.25,
      "threshold": 0.40,
      "verified": true
    },
    {
      "id": "def456",
      "img_name": "jane_smith",
      "distance": 0.55,
      "threshold": 0.40,
      "verified": false
    }
  ]
}
```

---

## Image Input Formats

DeepFace API accepts images in three formats:

### 1. File Path
```json
{
  "img": "C:/images/photo.jpg"
}
```

### 2. URL
```json
{
  "img": "https://example.com/photo.jpg"
}
```

### 3. Base64 Encoded
```json
{
  "img": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

### 4. File Upload (multipart/form-data)
```bash
curl -X POST http://localhost:5005/verify ^
  -F "img1=@C:/images/photo1.jpg" ^
  -F "img2=@C:/images/photo2.jpg" ^
  -F "model_name=Facenet"
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Exception while processing: Face could not be detected"
}
```

### 401 Unauthorized
```json
{
  "message": "Invalid or missing authentication token"
}
```

### 405 Method Not Allowed
```
Method Not Allowed
The method is not allowed for the requested URL.
```
**Solution:** Use POST instead of GET

### 500 Internal Server Error
```json
{
  "error": "Database connection details must be provided"
}
```

---

## Testing the API

### Option 1: Web Interface (Easiest)
Open `web_interface.html` in your browser for a visual interface.

### Option 2: Python
```python
import requests

response = requests.post(
    "http://localhost:5005/verify",
    json={
        "img1": "C:/images/person1.jpg",
        "img2": "C:/images/person2.jpg",
        "model_name": "Facenet"
    }
)

print(response.json())
```

### Option 3: curl (Windows)
```bash
curl -X POST http://localhost:5005/verify ^
  -H "Content-Type: application/json" ^
  -d "{\"img1\":\"C:/images/person1.jpg\",\"img2\":\"C:/images/person2.jpg\"}"
```

### Option 4: Postman
1. Import the collection from `deepface/api/postman/deepface-api.postman_collection.json`
2. Set the base URL to `http://localhost:5005`
3. Test the endpoints

---

## Available Models

### Face Recognition Models:
- **VGG-Face** - Default, good balance
- **Facenet** - High accuracy, recommended
- **OpenFace** - Fast, lightweight
- **DeepFace** - Facebook's model
- **DeepID** - Chinese model
- **ArcFace** - State-of-the-art accuracy
- **Dlib** - Classic, reliable
- **SFace** - Fast and accurate
- **GhostFaceNet** - Lightweight

### Face Detection Models:
- **opencv** - Default, fast
- **ssd** - Good balance
- **dlib** - Reliable
- **mtcnn** - High accuracy
- **retinaface** - Best accuracy (slower)
- **mediapipe** - Google's detector
- **yolov8/yolov11/yolov12** - YOLO variants
- **yunet** - OpenCV's detector
- **centerface** - Lightweight

---

## Tips

1. **Use Facenet or ArcFace** for best accuracy
2. **Use opencv detector** for speed
3. **Use retinaface detector** for accuracy
4. **Set enforce_detection=false** if faces might not be detected
5. **Use anti_spoofing=true** to detect fake faces
6. **Use search_method="ann"** for faster searches on large databases

---

## Database Status

Check database connection:
```bash
python check_db_status.py
```

View registered faces in pgAdmin:
```
Servers → PostgreSQL 18 → Databases → deepface → Schemas → public → Tables → embeddings
```

---

## Support

- Documentation: See README.md
- GitHub: https://github.com/serengil/deepface
- Issues: Check server logs for detailed error messages
