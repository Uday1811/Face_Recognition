# Setup Guide - Bank Customer Verification System

## Quick Start

### 1. Prerequisites
- Python 3.8+
- PostgreSQL database
- Git

### 2. Installation

```bash
# Clone the repository
git clone https://github.com/Uday1811/Face_Recognition.git
cd Face_Recognition

# Install dependencies
pip install deepface flask psycopg pillow opencv-python
```

### 3. Database Setup

Create PostgreSQL database:
```sql
CREATE DATABASE deepface;
```

Run the SQL scripts in pgAdmin:
1. Navigate to: `deepface-master/deepface-master/deepface-master/add_groups_support.sql`
2. Run: `ADD_SPEED_INDEXES.sql` (for performance)

### 4. Configure Database Connection

Edit `deepface-master/deepface-master/deepface-master/web_bank_system.py`:
```python
DB_URI = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/deepface"
```

Also edit `run_api.py` in the root folder:
```python
DB_URI = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/deepface"
```

### 5. Start the System

**Terminal 1 - Start API Server:**
```bash
python run_api.py
```
Wait for: "Running on http://0.0.0.0:5005"

**Terminal 2 - Start Web Application:**
```bash
cd deepface-master/deepface-master/deepface-master
python web_bank_system.py
```

**Open Browser:**
```
http://localhost:5001
```

## Project Structure

```
Face_Recognition/
├── run_api.py                          # API server (port 5005)
├── deepface/                           # DeepFace library
├── deepface-master/
│   └── deepface-master/
│       └── deepface-master/
│           ├── web_bank_system.py      # Main web app (port 5001)
│           ├── templates/
│           │   └── bank_system.html    # UI
│           ├── add_groups_support.sql  # Database setup
│           ├── ADD_SPEED_INDEXES.sql   # Performance indexes
│           └── uploads/                # Photo storage
├── .gitignore
└── README.md
```

## Features

- **Customer Registration**: Register with photo and details
- **Group Management**: Create and manage customer groups
- **Group Verification**: Verify multiple customers in group photos
- **High Accuracy**: ArcFace + RetinaFace (99%+ accuracy)

## Models Used

- **Face Recognition**: ArcFace (most accurate)
- **Face Detection**: RetinaFace (best for groups)
- **Distance Metric**: Cosine Similarity
- **Threshold**: 0.55 (balanced for group photos)

## Troubleshooting

### Face not detected
- Use better quality photo
- Ensure good lighting
- Face should be clearly visible

### Wrong person matched
- Re-register with better photo
- Check threshold setting (0.55)
- Ensure unique customer_id

### Slow processing
- Run ADD_SPEED_INDEXES.sql
- Images are auto-optimized
- Check system resources

## Database Schema

**customers** table:
- customer_id (PRIMARY KEY) - unique ID like Aadhaar
- full_name
- age, phone, bank_name, account_number, ifsc_code
- group_name (NULL if not in any group)

**groups** table:
- group_name (PRIMARY KEY)
- description

**embeddings** table (managed by DeepFace):
- id, img_name (customer_id), embedding, model_name, detector_backend

## Important Notes

1. Each customer needs a UNIQUE customer_id
2. Photos stored in embeddings table (not customers table)
3. Group verification only compares with selected group members
4. Each customer can only match once per photo
5. Green boxes = Present, Red boxes = Absent/Proxy

## Support

For issues or questions, visit: https://github.com/Uday1811/Face_Recognition

## Author

Uday Kiran
