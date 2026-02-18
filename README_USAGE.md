# 🎯 DeepFace API - Complete Usage Guide

## ⚠️ Important: Why "Method Not Allowed"?

You're seeing "Method Not Allowed" because:

**The API endpoints require POST requests, NOT GET requests!**

You cannot access them by typing the URL in a browser address bar. The browser sends GET requests, but these endpoints only accept POST requests with data.

---

## ✅ How to Use the API

### Option 1: Web Interface (Recommended for Testing)

**Open the web interface:**
```bash
# Just open this file in your browser:
web_interface.html
```

This provides a visual interface to test all endpoints!

---

### Option 2: Python (Recommended for Development)

```python
import requests

# Example: Verify two faces
response = requests.post(
    "http://localhost:5005/verify",
    json={
        "img1": "C:/path/to/image1.jpg",
        "img2": "C:/path/to/image2.jpg",
        "model_name": "Facenet"
    }
)

print(response.json())
```

---

### Option 3: curl (Command Line)

**Windows:**
```bash
curl -X POST http://localhost:5005/verify ^
  -H "Content-Type: application/json" ^
  -d "{\"img1\":\"C:/images/person1.jpg\",\"img2\":\"C:/images/person2.jpg\",\"model_name\":\"Facenet\"}"
```

**Linux/Mac:**
```bash
curl -X POST http://localhost:5005/verify \
  -H "Content-Type: application/json" \
  -d '{"img1":"path/to/image1.jpg","img2":"path/to/image2.jpg","model_name":"Facenet"}'
```

---

### Option 4: Postman

1. Open Postman
2. Import collection from: `deepface/api/postman/deepface-api.postman_collection.json`
3. Set base URL: `http://localhost:5005`
4. Test the endpoints

---

## 📋 Quick Examples

### 1. Verify Two Faces

**Check if two images are of the same person:**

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

result = response.json()
print(f"Same person: {result['verified']}")
print(f"Distance: {result['distance']}")
```

---

### 2. Analyze Face Attributes

**Get age, gender, emotion, and race:**

```python
import requests

response = requests.post(
    "http://localhost:5005/analyze",
    json={
        "img": "C:/images/person.jpg",
        "actions": ["age", "gender", "emotion", "race"]
    }
)

result = response.json()
for face in result['results']:
    print(f"Age: {face['age']}")
    print(f"Gender: {face['dominant_gender']}")
    print(f"Emotion: {face['dominant_emotion']}")
    print(f"Race: {face['dominant_race']}")
```

---

### 3. Get Face Embeddings

**Extract face vector representation:**

```python
import requests

response = requests.post(
    "http://localhost:5005/represent",
    json={
        "img": "C:/images/person.jpg",
        "model_name": "Facenet"
    }
)

result = response.json()
embedding = result['results'][0]['embedding']
print(f"Embedding vector length: {len(embedding)}")
print(f"First 5 values: {embedding[:5]}")
```

---

### 4. Register Face in Database

**Add a face to the database:**

```python
import requests

response = requests.post(
    "http://localhost:5005/register",
    json={
        "img": "C:/images/john_doe.jpg",
        "img_name": "john_doe",
        "model_name": "Facenet"
    }
)

result = response.json()
print(f"Registered: {result}")
```

---

### 5. Search for Face in Database

**Find matching faces:**

```python
import requests

response = requests.post(
    "http://localhost:5005/search",
    json={
        "img": "C:/images/unknown_person.jpg",
        "model_name": "Facenet",
        "k": 5  # Return top 5 matches
    }
)

result = response.json()
for match in result['results']:
    print(f"Match: {match['img_name']}")
    print(f"Distance: {match['distance']}")
    print(f"Verified: {match['verified']}")
    print("---")
```

---

## 🌐 All Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Welcome page (only GET endpoint) |
| `/verify` | POST | Compare two faces |
| `/analyze` | POST | Analyze facial attributes |
| `/represent` | POST | Get face embeddings |
| `/register` | POST | Register face in database |
| `/search` | POST | Search for face in database |

---

## 📊 Check System Status

```bash
# Check if everything is running
python status.py

# Check database connection
python check_db_status.py

# Test API connectivity
python test_api.py
```

---

## 🔧 Common Issues

### Issue: "Method Not Allowed"
**Cause:** Trying to access POST endpoints with GET (in browser)
**Solution:** Use web interface, Python, curl, or Postman

### Issue: "Connection refused"
**Cause:** API server not running
**Solution:** Run `python run_api.py`

### Issue: "Face could not be detected"
**Cause:** No face in the image or poor quality
**Solution:** 
- Use better quality images
- Set `enforce_detection: false`
- Try different detector: `detector_backend: "retinaface"`

### Issue: "Database connection error"
**Cause:** PostgreSQL not running or not configured
**Solution:** 
- Check: `python check_db_status.py`
- Start PostgreSQL service
- Run: `python create_deepface_db.py`

---

## 📁 Documentation Files

- `API_DOCUMENTATION.md` - Complete API reference
- `web_interface.html` - Visual testing interface
- `DATABASE_CONNECTED.md` - Database usage guide
- `QUICK_START.md` - Quick start guide
- `status.py` - System status checker

---

## 🎨 Web Interface Features

The `web_interface.html` provides:
- ✅ Visual status indicator
- ✅ Test all endpoints
- ✅ See responses in real-time
- ✅ No coding required
- ✅ Works in any browser

**Just open it in your browser!**

---

## 💡 Tips for Best Results

1. **Use high-quality images** with clear faces
2. **Use Facenet or ArcFace** models for best accuracy
3. **Use retinaface detector** for better face detection
4. **Set anti_spoofing=true** to detect fake faces
5. **Use consistent models** for register and search
6. **Check database status** before using register/search

---

## 🚀 Next Steps

1. **Test with web interface:** Open `web_interface.html`
2. **Read API docs:** See `API_DOCUMENTATION.md`
3. **Build your app:** Use the Python examples above
4. **Check Postman collection:** Import from `deepface/api/postman/`

---

## 📞 Need Help?

1. Check server logs in the terminal
2. Run `python status.py` to check system status
3. See `API_DOCUMENTATION.md` for detailed docs
4. Visit: https://github.com/serengil/deepface

---

**Remember: These are POST endpoints! Use the web interface, Python, curl, or Postman - not your browser's address bar!** 🎯
