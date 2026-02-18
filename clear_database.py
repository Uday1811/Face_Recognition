"""
Clear all data from the database
WARNING: This will delete ALL customers and embeddings!
"""
import psycopg

DB_URI = "postgresql://postgres:work123@localhost:5432/deepface"

print("=" * 80)
print("⚠️  DATABASE CLEANUP SCRIPT")
print("=" * 80)
print()
print("This will DELETE ALL data from:")
print("  • customers table (customer info and photos)")
print("  • embeddings table (face recognition data)")
print()

response = input("Are you sure you want to continue? Type 'YES' to confirm: ")

if response != 'YES':
    print("\n❌ Cancelled. No data was deleted.")
    exit()

try:
    conn = psycopg.connect(DB_URI)
    cur = conn.cursor()
    
    # Count before deletion
    cur.execute("SELECT COUNT(*) FROM customers")
    customer_count = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM embeddings")
    embedding_count = cur.fetchone()[0]
    
    print()
    print(f"Found {customer_count} customers and {embedding_count} embeddings")
    print()
    print("Deleting...")
    
    # Delete all embeddings first (foreign key constraint)
    cur.execute("DELETE FROM embeddings")
    deleted_embeddings = cur.rowcount
    
    # Delete all customers
    cur.execute("DELETE FROM customers")
    deleted_customers = cur.rowcount
    
    # Commit the changes
    conn.commit()
    
    print()
    print("✅ Database cleared successfully!")
    print(f"   Deleted {deleted_customers} customers")
    print(f"   Deleted {deleted_embeddings} embeddings")
    print()
    print("You can now register customers fresh with the new ArcFace + RetinaFace configuration.")
    print("=" * 80)
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
