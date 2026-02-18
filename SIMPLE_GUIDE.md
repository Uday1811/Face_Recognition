# 🎯 Simple Guide - DeepFace in 5 Minutes

## ✅ What You Have Now

- ✅ API Server running at: http://localhost:5005
- ✅ PostgreSQL database connected
- ✅ Ready to use!

---

## 🚀 3 Ways to Use DeepFace

### 1. Web Interface (Easiest!)
**Just open this file in your browser:**
```
web_interface.html
```

### 2. Python Script (Interactive Demo)
**Run this command:**
```bash
python demo_usage.py
```

### 3. Your Own Python Code
**Copy and modify the examples below**

---

## 📝 Copy-Paste Examples

### Example 1: Add a Face to Database

```python
import requests

# Change this to your image path
response = requests.post(
    "http://localhost:5005/register",
    json={
        "img": "C:/Users/UDAY/Pictures/john.jpg",
        "img_name": "john_doe",
        "model_name": "Facenet"
    }
)

print(response.json())
```

**What it does:** Saves John's face in the database so you can find him later.

---

### Example 2: Compare Two Photos

```python
import requests

# Are these two photos of the same person?
response = requests.post(
    "http://localhost:5005/verify",
    json={
        "img1": "C:/Users/UDAY/Pictures/photo1.jpg",
        "img2": "C:/Users/UDAY/Pictures/photo2.jpg",
        "model_name": "Facenet"
    }
)

result = response.json()
if result['verified']:
    print("✓ Same person!")
else:
    print("✗ Different people")
```

**What it does:** Tells you if two photos are of the same person.

---

### Example 3: Find Someone in Database

```python
import requests

# Who is this person?
response = requests.post(
    "http://localhost:5005/search",
    json={
        "img": "C:/Users/UDAY/Pictures/unknown.jpg",
        "model_name": "Facenet"
    }
)

matches = response.json()['results']
if matches and matches[0]['verified']:
    print(f"Found: {matches[0]['img_name']}")
else:
    print("Person not in database")
```

**What it does:** Searches your database to find who this person is.

---

### Example 4: Get Age, Gender, Emotion

```python
import requests

# Analyze this face
response = requests.post(
    "http://localhost:5005/analyze",
    json={
        "img": "C:/Users/UDAY/Pictures/person.jpg",
        "actions": ["age", "gender", "emotion", "race"]
    }
)

face = response.json()['results'][0]
print(f"Age: {face['age']}")
print(f"Gender: {face['dominant_gender']}")
print(f"Emotion: {face['dominant_emotion']}")
```

**What it does:** Tells you the person's age, gender, and emotion.

---

## 🎨 Using Web Interface

1. **Open:** `web_interface.html` in your browser

2. **To Add Face:**
   - Go to "Register" section
   - Enter: `C:/Users/UDAY/Pictures/john.jpg`
   - Enter name: `john_doe`
   - Click "Test Register"

3. **To Compare Faces:**
   - Go to "Verify" section
   - Enter two image paths
   - Click "Test Verify"
   - See if they match!

4. **To Search:**
   - Go to "Search" section
   - Enter image path
   - Click "Test Search"
   - See who it is!

5. **To Analyze:**
   - Go to "Analyze" section
   - Enter image path
   - Click "Test Analyze"
   - See age, gender, emotion!

---

## 📂 Where to Put Images

### Option 1: Use Your Pictures Folder
```
C:/Users/UDAY/Pictures/photo.jpg
C:/Users/UDAY/Desktop/image.jpg
```

### Option 2: Create Images Folder
```
deepface-master/
  └── images/
      ├── john.jpg
      ├── jane.jpg
      └── bob.jpg
```

Then use: `"img": "images/john.jpg"`

---

## 🔍 View Database

### See All Registered Faces:

**Method 1: pgAdmin**
1. Open pgAdmin 4
2. Go to: Servers → PostgreSQL 18 → Databases → deepface
3. Tables → embeddings → View Data
4. See all faces!

**Method 2: Python**
```python
import psycopg2

conn = psycopg2.connect(
    "postgresql://postgres:your_password@localhost:5432/deepface"
)
cursor = conn.cursor()
cursor.execute("SELECT img_name FROM embeddings")

print("Registered faces:")
for (name,) in cursor.fetchall():
    print(f"  - {name}")

cursor.close()
conn.close()
```

---

## 🎯 Complete Workflow Example

```python
import requests

# Step 1: Add 3 people to database
people = [
    "C:/Users/UDAY/Pictures/john.jpg",
    "C:/Users/UDAY/Pictures/jane.jpg",
    "C:/Users/UDAY/Pictures/bob.jpg"
]

for i, img_path in enumerate(people, 1):
    response = requests.post(
        "http://localhost:5005/register",
        json={
            "img": img_path,
            "img_name": f"person_{i}",
            "model_name": "Facenet"
        }
    )
    print(f"Registered person_{i}")

# Step 2: Search for someone
response = requests.post(
    "http://localhost:5005/search",
    json={
        "img": "C:/Users/UDAY/Pictures/mystery.jpg",
        "model_name": "Facenet"
    }
)

matches = response.json()['results']
if matches:
    print(f"Found: {matches[0]['img_name']}")

# Step 3: Compare two photos
response = requests.post(
    "http://localhost:5005/verify",
    json={
        "img1": "C:/Users/UDAY/Pictures/photo1.jpg",
        "img2": "C:/Users/UDAY/Pictures/photo2.jpg",
        "model_name": "Facenet"
    }
)

print(f"Same person? {response.json()['verified']}")

# Step 4: Analyze a face
response = requests.post(
    "http://localhost:5005/analyze",
    json={
        "img": "C:/Users/UDAY/Pictures/person.jpg",
        "actions": ["age", "gender", "emotion"]
    }
)

face = response.json()['results'][0]
print(f"Age: {face['age']}, Gender: {face['dominant_gender']}")
```

---

## ⚡ Quick Commands

```bash
# Check if everything is working
python status.py

# Run interactive demo
python demo_usage.py

# Check database
python check_db_status.py

# Start API (if not running)
python run_api.py
```

---

## 💡 Important Tips

1. ✅ Use **full paths** to images: `C:/Users/UDAY/Pictures/photo.jpg`
2. ✅ Use **Facenet** model for best results
3. ✅ Use **clear, good quality** photos
4. ✅ Make sure **face is visible** in the photo
5. ✅ Check **web_interface.html** for easy testing

---

## 📚 More Help

- **Detailed guide:** `HOW_TO_USE.md`
- **API reference:** `API_DOCUMENTATION.md`
- **Interactive demo:** `python demo_usage.py`
- **Web interface:** `web_interface.html`

---

## 🎉 That's It!

You now know how to:
- ✅ Add faces to database
- ✅ Compare two faces
- ✅ Search for faces
- ✅ Analyze face attributes

**Start with `web_interface.html` or `python demo_usage.py`!** 🚀
