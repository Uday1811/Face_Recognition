"""
Regenerate embeddings for existing customers
This keeps customer data but recreates face embeddings with new configuration
"""
import psycopg
import requests
import base64
import os

DB_URI = "postgresql://postgres:work123@localhost:5432/deepface"
API_URL = "http://localhost:5005"

print("=" * 80)
print("🔄 REGENERATE EMBEDDINGS")
print("=" * 80)
print()
print("This will:")
print("  • Keep all customer data (names, phone, bank info)")
print("  • Delete old embeddings")
print("  • Create new embeddings with ArcFace + RetinaFace")
print()

try:
    conn = psycopg.connect(DB_URI)
    cur = conn.cursor()
    
    # Get all customers with photos
    cur.execute("""
        SELECT customer_id, full_name, photo
        FROM customers
        WHERE photo IS NOT NULL
        ORDER BY customer_id
    """)
    customers = cur.fetchall()
    
    if not customers:
        print("❌ No customers with photos found in database!")
        exit()
    
    print(f"Found {len(customers)} customers with photos")
    print()
    
    response = input("Continue with regeneration? Type 'YES' to confirm: ")
    
    if response != 'YES':
        print("\n❌ Cancelled.")
        exit()
    
    print()
    print("Step 1: Deleting old embeddings...")
    cur.execute("DELETE FROM embeddings")
    deleted = cur.rowcount
    conn.commit()
    print(f"✅ Deleted {deleted} old embeddings")
    
    print()
    print("Step 2: Creating new embeddings...")
    print()
    
    success_count = 0
    failed_count = 0
    
    for customer_id, full_name, photo_data in customers:
        print(f"Processing {customer_id} ({full_name})...", end=" ")
        
        try:
            # Convert photo to base64
            img_b64 = f"data:image/jpeg;base64,{base64.b64encode(photo_data).decode()}"
            
            # Register with API
            response = requests.post(
                f"{API_URL}/register",
                json={
                    "img": img_b64,
                    "img_name": customer_id,
                    "model_name": "ArcFace",
                    "detector_backend": "retinaface",
                    "enforce_detection": True,
                    "align": True,
                    "l2_normalize": False,
                    "normalization": "base"
                },
                timeout=60
            )
            
            if response.ok:
                print("✅")
                success_count += 1
            else:
                error = response.json().get('error', 'Unknown error')
                print(f"❌ {error}")
                failed_count += 1
                
        except Exception as e:
            print(f"❌ {str(e)}")
            failed_count += 1
    
    print()
    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"✅ Successfully regenerated: {success_count}")
    print(f"❌ Failed: {failed_count}")
    print()
    
    if success_count > 0:
        print("🎉 Embeddings regenerated! You can now use group verification.")
    
    print("=" * 80)
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
