# ✅ Database Successfully Connected!

## Connection Status

Your DeepFace API is now fully connected to PostgreSQL database!

### Database Information:
- **Database Type:** PostgreSQL 18
- **Database Name:** deepface
- **Host:** localhost
- **Port:** 5432
- **Username:** postgres
- **Status:** ✅ Connected and Operational

### Tables Created:
- `embeddings` - Stores face embeddings/vectors
- `embeddings_index` - Index for faster searches

---

## How to Check Connection Status

Run this command anytime to check the status:
```bash
python status.py
```

Or for detailed database info:
```bash
python check_db_status.py
```

---

## Using the Database Features

### 1. Register a Face

**Using curl:**
```bash
curl -X POST http://localhost:5005/register ^
  -H "Content-Type: application/json" ^
  -d "{\"img\":\"path/to/image.jpg\",\"model_name\":\"Facenet\"}"
```

**Using Python:**
```python
import requests

response = requests.post(
    "http://localhost:5005/register",
    json={
        "img": "path/to/image.jpg",
        "model_name": "Facenet"
    }
)
print(response.json())
```

### 2. Search for a Face

**Using curl:**
```bash
curl -X POST http://localhost:5005/search ^
  -H "Content-Type: application/json" ^
  -d "{\"img\":\"path/to/image.jpg\",\"model_name\":\"Facenet\"}"
```

**Using Python:**
```python
import requests

response = requests.post(
    "http://localhost:5005/search",
    json={
        "img": "path/to/image.jpg",
        "model_name": "Facenet"
    }
)
print(response.json())
```

---

## View Database in pgAdmin

1. Open **pgAdmin 4**
2. Navigate to: **Servers → PostgreSQL 18 → Databases → deepface**
3. Expand: **Schemas → public → Tables**
4. Right-click on `embeddings` → **View/Edit Data → All Rows**

You can see all registered faces and their embeddings!

---

## Database Operations

### View all registered faces:
```sql
SELECT * FROM embeddings;
```

### Count registered faces:
```sql
SELECT COUNT(*) FROM embeddings;
```

### Delete all faces:
```sql
TRUNCATE TABLE embeddings;
```

### Delete specific face by ID:
```sql
DELETE FROM embeddings WHERE id = 'your_id_here';
```

---

## Configuration File

Your database connection is stored in:
```
deepface/api/.env
```

Current configuration:
```env
DEEPFACE_DATABASE_TYPE=postgres
DEEPFACE_POSTGRES_URI=postgresql://postgres:****@localhost:5432/deepface
```

---

## Troubleshooting

### If connection is lost:

1. **Check PostgreSQL is running:**
   ```bash
   python status.py
   ```

2. **Restart PostgreSQL service:**
   - Open Services (services.msc)
   - Find "postgresql-x64-18"
   - Right-click → Restart

3. **Restart API server:**
   - Press CTRL+C to stop
   - Run: `python run_api.py`

### If tables are missing:

Tables are created automatically on first use. Just try to register a face and they will be created.

---

## API Endpoints Summary

### With Database (Register/Search):
- ✅ `POST /register` - Add face to database
- ✅ `POST /search` - Find face in database

### Without Database (Direct operations):
- ✅ `POST /verify` - Compare two faces
- ✅ `POST /analyze` - Analyze facial attributes
- ✅ `POST /represent` - Get face embeddings

---

## Next Steps

1. **Test with your own images:**
   - Place images in a folder
   - Use the register endpoint to add them
   - Use the search endpoint to find them

2. **Build your application:**
   - Use the API endpoints in your app
   - Store face embeddings for recognition
   - Search for faces in real-time

3. **Scale up:**
   - Consider using pgvector for better performance
   - Add more face recognition models
   - Implement authentication (DEEPFACE_AUTH_TOKEN)

---

## Useful Commands

```bash
# Check overall status
python status.py

# Check database connection
python check_db_status.py

# Start API server
python run_api.py

# Test installation
python test_installation.py
```

---

## Support

For issues or questions:
1. Check the logs in the API server terminal
2. Review the error messages
3. Consult the main README.md
4. Visit: https://github.com/serengil/deepface

---

**🎉 Congratulations! Your DeepFace API with PostgreSQL database is ready to use!**
