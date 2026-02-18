"""
Complete Demo: How to use DeepFace API
This script shows you how to:
1. Add faces to database
2. Compare two faces
3. Search for faces
4. Analyze face attributes
"""

import requests
import json

API_URL = "http://localhost:5005"

print("="*70)
print(" "*20 + "DeepFace API Demo")
print("="*70)
print()

# ============================================================================
# 1. ADD FACES TO DATABASE (Register)
# ============================================================================
print("1️⃣  ADDING FACES TO DATABASE")
print("-" * 70)
print()

# Example: Register a face
# Replace with your actual image path
image_path = input("Enter path to image to register (or press Enter to skip): ").strip()

if image_path:
    person_name = input("Enter person's name: ").strip()
    
    print(f"\nRegistering {person_name}...")
    
    try:
        response = requests.post(
            f"{API_URL}/register",
            json={
                "img": image_path,
                "img_name": person_name,
                "model_name": "Facenet"
            },
            timeout=60
        )
        
        if response.status_code == 200:
            print("✓ Face registered successfully!")
            print(f"  Response: {json.dumps(response.json(), indent=2)}")
        else:
            print(f"✗ Registration failed: {response.status_code}")
            print(f"  Error: {response.json()}")
    except Exception as e:
        print(f"✗ Error: {e}")
else:
    print("Skipped registration demo")

print()
print("="*70)
print()

# ============================================================================
# 2. COMPARE TWO FACES (Verify)
# ============================================================================
print("2️⃣  COMPARING TWO FACES")
print("-" * 70)
print()

img1 = input("Enter path to first image (or press Enter to skip): ").strip()

if img1:
    img2 = input("Enter path to second image: ").strip()
    
    print(f"\nComparing faces...")
    
    try:
        response = requests.post(
            f"{API_URL}/verify",
            json={
                "img1": img1,
                "img2": img2,
                "model_name": "Facenet"
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✓ Comparison complete!")
            print(f"  Same person? {result['verified']}")
            print(f"  Distance: {result['distance']:.4f}")
            print(f"  Threshold: {result['threshold']:.4f}")
            print(f"  (Distance < Threshold = Same person)")
        else:
            print(f"✗ Verification failed: {response.status_code}")
            print(f"  Error: {response.json()}")
    except Exception as e:
        print(f"✗ Error: {e}")
else:
    print("Skipped verification demo")

print()
print("="*70)
print()

# ============================================================================
# 3. SEARCH FOR FACE IN DATABASE
# ============================================================================
print("3️⃣  SEARCHING FOR FACE IN DATABASE")
print("-" * 70)
print()

search_img = input("Enter path to image to search (or press Enter to skip): ").strip()

if search_img:
    print(f"\nSearching for face in database...")
    
    try:
        response = requests.post(
            f"{API_URL}/search",
            json={
                "img": search_img,
                "model_name": "Facenet",
                "k": 5  # Return top 5 matches
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            matches = result.get('results', [])
            
            if matches:
                print(f"✓ Found {len(matches)} match(es)!")
                for i, match in enumerate(matches, 1):
                    print(f"\n  Match {i}:")
                    print(f"    Name: {match.get('img_name', 'Unknown')}")
                    print(f"    Distance: {match.get('distance', 0):.4f}")
                    print(f"    Verified: {match.get('verified', False)}")
            else:
                print("✗ No matches found in database")
        else:
            print(f"✗ Search failed: {response.status_code}")
            print(f"  Error: {response.json()}")
    except Exception as e:
        print(f"✗ Error: {e}")
else:
    print("Skipped search demo")

print()
print("="*70)
print()

# ============================================================================
# 4. ANALYZE FACE ATTRIBUTES
# ============================================================================
print("4️⃣  ANALYZING FACE ATTRIBUTES")
print("-" * 70)
print()

analyze_img = input("Enter path to image to analyze (or press Enter to skip): ").strip()

if analyze_img:
    print(f"\nAnalyzing face...")
    
    try:
        response = requests.post(
            f"{API_URL}/analyze",
            json={
                "img": analyze_img,
                "actions": ["age", "gender", "emotion", "race"]
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            faces = result.get('results', [])
            
            if faces:
                print(f"✓ Found {len(faces)} face(s)!")
                for i, face in enumerate(faces, 1):
                    print(f"\n  Face {i}:")
                    print(f"    Age: {face.get('age', 'Unknown')}")
                    print(f"    Gender: {face.get('dominant_gender', 'Unknown')}")
                    print(f"    Emotion: {face.get('dominant_emotion', 'Unknown')}")
                    print(f"    Race: {face.get('dominant_race', 'Unknown')}")
            else:
                print("✗ No faces detected")
        else:
            print(f"✗ Analysis failed: {response.status_code}")
            print(f"  Error: {response.json()}")
    except Exception as e:
        print(f"✗ Error: {e}")
else:
    print("Skipped analysis demo")

print()
print("="*70)
print()
print("Demo completed!")
print()
print("📚 For more information:")
print("  - Read: HOW_TO_USE.md")
print("  - Open: web_interface.html")
print("  - Check: API_DOCUMENTATION.md")
print()
