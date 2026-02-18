"""
Demo: Add your images to database and test the system
"""

import requests
import json

API_URL = "http://localhost:5005"

print("="*70)
print(" "*15 + "DeepFace Demo - Adding Your Images")
print("="*70)
print()

# Your images
image1 = r"C:\Users\UDAY\Downloads\Media (1).jpg"
image2 = r"C:\Users\UDAY\Downloads\Media (2).jpg"

# ============================================================================
# Step 1: Add First Image to Database
# ============================================================================
print("📸 Step 1: Adding Media (1).jpg to database...")
print("-" * 70)

try:
    response = requests.post(
        f"{API_URL}/register",
        json={
            "img": image1,
            "img_name": "person_1",
            "model_name": "Facenet"
        },
        timeout=120
    )
    
    if response.status_code == 200:
        print("✅ SUCCESS! Image 1 added to database")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"❌ Failed to add image 1")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.json()}")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*70)
print()

# ============================================================================
# Step 2: Add Second Image to Database
# ============================================================================
print("📸 Step 2: Adding Media (2).jpg to database...")
print("-" * 70)

try:
    response = requests.post(
        f"{API_URL}/register",
        json={
            "img": image2,
            "img_name": "person_2",
            "model_name": "Facenet"
        },
        timeout=120
    )
    
    if response.status_code == 200:
        print("✅ SUCCESS! Image 2 added to database")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"❌ Failed to add image 2")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.json()}")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*70)
print()

# ============================================================================
# Step 3: Compare the Two Images
# ============================================================================
print("🔍 Step 3: Comparing the two images...")
print("-" * 70)
print("   Checking if Media (1).jpg and Media (2).jpg are the same person...")
print()

try:
    response = requests.post(
        f"{API_URL}/verify",
        json={
            "img1": image1,
            "img2": image2,
            "model_name": "Facenet"
        },
        timeout=120
    )
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Comparison complete!")
        print()
        print(f"   Same person? {'YES ✓' if result['verified'] else 'NO ✗'}")
        print(f"   Distance: {result['distance']:.4f}")
        print(f"   Threshold: {result['threshold']:.4f}")
        print()
        print(f"   Explanation: Distance ({result['distance']:.4f}) ", end="")
        if result['verified']:
            print(f"< Threshold ({result['threshold']:.4f}) = SAME PERSON")
        else:
            print(f"> Threshold ({result['threshold']:.4f}) = DIFFERENT PEOPLE")
    else:
        print(f"❌ Comparison failed")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.json()}")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*70)
print()

# ============================================================================
# Step 4: Search for Image 1 in Database
# ============================================================================
print("🔎 Step 4: Searching for Media (1).jpg in database...")
print("-" * 70)

try:
    response = requests.post(
        f"{API_URL}/search",
        json={
            "img": image1,
            "model_name": "Facenet",
            "k": 5
        },
        timeout=120
    )
    
    if response.status_code == 200:
        result = response.json()
        matches = result.get('results', [])
        
        if matches:
            print(f"✅ Found {len(matches)} match(es) in database!")
            print()
            for i, match in enumerate(matches, 1):
                print(f"   Match {i}:")
                print(f"     Name: {match.get('img_name', 'Unknown')}")
                print(f"     Distance: {match.get('distance', 0):.4f}")
                print(f"     Verified: {'YES ✓' if match.get('verified', False) else 'NO ✗'}")
                print()
        else:
            print("❌ No matches found")
    else:
        print(f"❌ Search failed")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.json()}")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*70)
print()

# ============================================================================
# Step 5: Analyze Image 1
# ============================================================================
print("🎭 Step 5: Analyzing Media (1).jpg attributes...")
print("-" * 70)

try:
    response = requests.post(
        f"{API_URL}/analyze",
        json={
            "img": image1,
            "actions": ["age", "gender", "emotion", "race"]
        },
        timeout=120
    )
    
    if response.status_code == 200:
        result = response.json()
        faces = result.get('results', [])
        
        if faces:
            print("✅ Analysis complete!")
            print()
            for i, face in enumerate(faces, 1):
                print(f"   Face {i}:")
                print(f"     Age: {face.get('age', 'Unknown')} years old")
                print(f"     Gender: {face.get('dominant_gender', 'Unknown')}")
                print(f"     Emotion: {face.get('dominant_emotion', 'Unknown')}")
                print(f"     Race: {face.get('dominant_race', 'Unknown')}")
                print()
        else:
            print("❌ No faces detected")
    else:
        print(f"❌ Analysis failed")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.json()}")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*70)
print()

# ============================================================================
# Summary
# ============================================================================
print("📊 SUMMARY")
print("-" * 70)
print()
print("What we did:")
print("  1. ✓ Added Media (1).jpg to database as 'person_1'")
print("  2. ✓ Added Media (2).jpg to database as 'person_2'")
print("  3. ✓ Compared the two images to see if same person")
print("  4. ✓ Searched for Media (1).jpg in database")
print("  5. ✓ Analyzed Media (1).jpg for age, gender, emotion")
print()
print("Your images are now in the database!")
print()
print("Next steps:")
print("  • View database in pgAdmin: Servers → PostgreSQL 18 → deepface → embeddings")
print("  • Run: python check_db_status.py")
print("  • Open: web_interface.html to test more")
print()
print("="*70)
