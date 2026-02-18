# 📖 How to Use DeepFace - Step by Step Guide

## 🎯 Quick Overview

1. **Add faces to database** → Use `/register` endpoint
2. **Compare two faces** → Use `/verify` endpoint  
3. **Find face in database** → Use `/search` endpoint
4. **Analyze face attributes** → Use `/analyze` endpoint

---

## 1️⃣ How to Add Faces to Database

### Method A: Using Python (Recommended)

```python
import requests

# Add a face to the database
response = requests.post(
    "http://localhost:5005/register",
    json={
        "img": "C:/Users/UDAY/Pictures/john_doe.jpg",  # Your image path
        "img_name": "john_doe",                         # Person's name
        "model_name": "Facenet"
    }
)

print(response.json())
# Output: {"message": "Face registered successfully", "id": "abc123"}
```

### Method B: Using curl (Command Line)

```bash
curl -X POST http://localhost:5005/register ^
  -H "Content-Type: application/json" ^
  -d "{\"img\":\"C:/Users/UDAY/Pictures/john_doe.jpg\",\"img_name\":\"john_doe\",\"model_name\":\"Facenet\"}"
```

### Method C: Using the Web Interface

1. Open `web_interface.html` in your browser
2. Scroll to the "Register" card
3. Enter the full path to your image: `C:/Users/UDAY/Pictures/person.jpg`
4. Enter a name for the person
5. Click "Test Register"

### ✅ Verify Face was Added

Check in pgAdmin:
1. Open pgAdmin 4
2. Navigate to: Servers → PostgreSQL 18 → Databases → deepface → Schemas → public → Tables
3. Right-click on `embeddings` → View/Edit Data → All Rows
4. You'll see your registered faces!

---

## 2️⃣ How to Compare Two Faces (Verify)

### Use Case: Check if two photos are of the same person

```python
import requests

response = requests.post(
    "http://localhost:5005/verify",
    json={
        "img1": "C:/Users/UDAY/Pictures/person1.jpg",
        "img2": "C:/Users/UDAY/Pictures/person2.jpg",
        "model_name": "Facenet"
    }
)

result = response.json()
print(f"Same person? {result['verified']}")
print(f"Distance: {result['distance']}")
print(f"Threshold: {result['threshold']}")

# Example output:
# Same person? True
# Distance: 0.25
# Threshold: 0.40
# (Distance < Threshold means same person)
```

### Using Web Interface:

1. Open `web_interface.html`
2. Find the "Verify" card
3. Enter path to first image: `C:/Users/UDAY/Pictures/photo1.jpg`
4. Enter path to second image: `C:/Users/UDAY/Pictures/photo2.jpg`
5. Click "Test Verify"
6. See result: `verified: true` or `false`

---

## 3️⃣ How to Search for a Face in Database

### Use Case: Find who this person is from your database

```python
import requests

response = requests.post(
    "http://localhost:5005/search",
    json={
        "img": "C:/Users/UDAY/Pictures/unknown_person.jpg",
        "model_name": "Facenet",
        "k": 5  # Return top 5 matches
    }
)

result = response.json()
for match in result['results']:
    print(f"Found: {match['img_name']}")
    print(f"Distance: {match['distance']}")
    print(f"Match: {match['verified']}")
    print("---")

# Example output:
# Found: john_doe
# Distance: 0.28
# Match: True
# ---
```

### Using Web Interface:

1. Open `web_interface.html`
2. Find the "Search" card
3. Enter path to image: `C:/Users/UDAY/Pictures/unknown.jpg`
4. Click "Test Search"
5. See matching faces from database

---

## 4️⃣ How to Analyze Face Attributes

### Use Case: Get age, gender, emotion, race from a photo

```python
import requests

response = requests.post(
    "http://localhost:5005/analyze",
    json={
        "img": "C:/Users/UDAY/Pictures/person.jpg",
        "actions": ["age", "gender", "emotion", "race"]
    }
)

result = response.json()
face = result['results'][0]

print(f"Age: {face['age']}")
print(f"Gender: {face['dominant_gender']}")
print(f"Emotion: {face['dominant_emotion']}")
print(f"Race: {face['dominant_race']}")

# Example output:
# Age: 28
# Gender: Man
# Emotion: happy
# Race: white
```

### Using Web Interface:

1. Open `web_interface.html`
2. Find the "Analyze" card
3. Enter path to image: `C:/Users/UDAY/Pictures/person.jpg`
4. Click "Test Analyze"
5. See age, gender, emotion, and race results

---

## 📝 Complete Example: Full Workflow

### Step 1: Add 3 people to database

```python
import requests

people = [
    {"img": "C:/Users/UDAY/Pictures/john.jpg", "name": "john_doe"},
    {"img": "C:/Users/UDAY/Pictures/jane.jpg", "name": "jane_smith"},
    {"img": "C:/Users/UDAY/Pictures/bob.jpg", "name": "bob_wilson"}
]

for person in people:
    response = requests.post(
        "http://localhost:5005/register",
        json={
            "img": person["img"],
            "img_name": person["name"],
            "model_name": "Facenet"
        }
    )
    print(f"Registered: {person['name']} - {response.json()}")
```

### Step 2: Search for someone

```python
# Take a photo of someone and find them in database
response = requests.post(
    "http://localhost:5005/search",
    json={
        "img": "C:/Users/UDAY/Pictures/mystery_person.jpg",
        "model_name": "Facenet"
    }
)

matches = response.json()['results']
if matches and matches[0]['verified']:
    print(f"Found: {matches[0]['img_name']}")
else:
    print("Person not found in database")
```

### Step 3: Verify if two photos match

```python
# Check if two photos are the same person
response = requests.post(
    "http://localhost:5005/verify",
    json={
        "img1": "C:/Users/UDAY/Pictures/john_photo1.jpg",
        "img2": "C:/Users/UDAY/Pictures/john_photo2.jpg",
        "model_name": "Facenet"
    }
)

if response.json()['verified']:
    print("✓ Same person!")
else:
    print("✗ Different people")
```

### Step 4: Analyze someone's face

```python
# Get details about a person
response = requests.post(
    "http://localhost:5005/analyze",
    json={
        "img": "C:/Users/UDAY/Pictures/person.jpg",
        "actions": ["age", "gender", "emotion"]
    }
)

face = response.json()['results'][0]
print(f"This person is a {face['age']} year old {face['dominant_gender']}")
print(f"They look {face['dominant_emotion']}")
```

---

## 🖼️ Where to Put Your Images

### Option 1: Use Full Paths
```python
"img": "C:/Users/UDAY/Pictures/photo.jpg"
"img": "C:/Users/UDAY/Desktop/images/face.jpg"
"img": "D:/Photos/person.jpg"
```

### Option 2: Create a Folder in Project
```
deepface-master/
  ├── images/
  │   ├── john.jpg
  │   ├── jane.jpg
  │   └── bob.jpg
```

Then use:
```python
"img": "images/john.jpg"
```

### Option 3: Use URLs
```python
"img": "https://example.com/photo.jpg"
```

---

## 🎨 Using the Web Interface

### Open the Interface:
1. Navigate to: `C:\Users\UDAY\Downloads\deepface-master\deepface-master`
2. Double-click: `web_interface.html`
3. It opens in your browser

### Test Each Feature:

**Register (Add to Database):**
- Image Path: `C:/Users/UDAY/Pictures/john.jpg`
- Name: `john_doe`
- Click "Test Register"

**Verify (Compare Two Faces):**
- Image 1: `C:/Users/UDAY/Pictures/photo1.jpg`
- Image 2: `C:/Users/UDAY/Pictures/photo2.jpg`
- Click "Test Verify"

**Search (Find in Database):**
- Image Path: `C:/Users/UDAY/Pictures/unknown.jpg`
- Click "Test Search"

**Analyze (Get Attributes):**
- Image Path: `C:/Users/UDAY/Pictures/person.jpg`
- Click "Test Analyze"

---

## 📊 View Database Contents

### Method 1: Using pgAdmin
1. Open pgAdmin 4
2. Navigate to: Servers → PostgreSQL 18 → Databases → deepface
3. Expand: Schemas → public → Tables → embeddings
4. Right-click → View/Edit Data → All Rows
5. See all registered faces!

### Method 2: Using Python
```python
import psycopg2

conn = psycopg2.connect(
    "postgresql://postgres:your_password@localhost:5432/deepface"
)
cursor = conn.cursor()

cursor.execute("SELECT id, img_name FROM embeddings")
faces = cursor.fetchall()

print("Registered faces:")
for face_id, name in faces:
    print(f"  - {name} (ID: {face_id})")

cursor.close()
conn.close()
```

---

## 🔍 Understanding the Results

### Verify Result:
```json
{
  "verified": true,        // Same person? true/false
  "distance": 0.25,        // Lower = more similar
  "threshold": 0.40,       // If distance < threshold, same person
  "model": "Facenet"
}
```

### Search Result:
```json
{
  "results": [
    {
      "id": "abc123",
      "img_name": "john_doe",
      "distance": 0.28,      // How similar (lower = better match)
      "verified": true       // Is this a match?
    }
  ]
}
```

### Analyze Result:
```json
{
  "results": [
    {
      "age": 28,
      "dominant_gender": "Man",
      "dominant_emotion": "happy",
      "dominant_race": "white",
      "gender": {"Man": 97.5, "Woman": 2.5},
      "emotion": {"happy": 95.5, "neutral": 2.0, ...}
    }
  ]
}
```

---

## ⚡ Quick Commands

### Check if API is running:
```bash
python status.py
```

### Check database:
```bash
python check_db_status.py
```

### Start API server:
```bash
python run_api.py
```

---

## 💡 Tips

1. **Use absolute paths** for images: `C:/Users/UDAY/Pictures/photo.jpg`
2. **Use Facenet model** for best accuracy
3. **Register multiple photos** of the same person for better recognition
4. **Use good quality images** with clear faces
5. **Check database** in pgAdmin to see registered faces

---

## 🎯 Summary

| Task | Endpoint | What it does |
|------|----------|--------------|
| Add face to DB | `/register` | Store face for later search |
| Compare 2 faces | `/verify` | Check if same person |
| Find in DB | `/search` | Find matching faces |
| Get attributes | `/analyze` | Age, gender, emotion, race |

**All endpoints need POST requests with JSON data!**

Use `web_interface.html` for easy testing! 🚀
