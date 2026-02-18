# Bank Customer Verification System

A face recognition-based customer verification system for banking applications using DeepFace, ArcFace, and RetinaFace models.

## Features

- **Customer Registration**: Register customers with photos and personal information
- **Group Management**: Create and manage customer groups
- **Group Verification**: Verify multiple customers in group photos
- **High Accuracy**: Uses ArcFace + RetinaFace (99%+ accuracy)
- **Real-time Detection**: Identifies present/absent members in group photos
- **Modern UI**: Clean, responsive web interface

## Technology Stack

- **Backend**: Python, Flask
- **Face Recognition**: DeepFace, ArcFace model
- **Face Detection**: RetinaFace detector
- **Database**: PostgreSQL
- **Frontend**: HTML, CSS, JavaScript

## Models Used

- **Face Recognition**: ArcFace (most accurate, 99.4% accuracy)
- **Face Detection**: RetinaFace (best for group photos)
- **Distance Metric**: Cosine Similarity
- **Threshold**: 0.55 (balanced for group photos)

## Installation

### Prerequisites

- Python 3.8+
- PostgreSQL database
- Git

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Uday1811/Face_Recognition.git
cd Face_Recognition
```

2. Install dependencies:
```bash
pip install deepface flask psycopg pillow opencv-python
```

3. Setup PostgreSQL database:
```sql
CREATE DATABASE deepface;
```

4. Run database setup:
```bash
# In pgAdmin, run:
# - add_groups_support.sql
# - ADD_SPEED_INDEXES.sql
```

5. Configure database connection in `web_bank_system.py`:
```python
DB_URI = "postgresql://postgres:your_password@localhost:5432/deepface"
```

## Usage

### Start the System

1. Start DeepFace API server:
```bash
python run_api.py
```

2. Start web application:
```bash
cd deepface-master/deepface-master/deepface-master/deepface-master
python web_bank_system.py
```

3. Open browser:
```
http://localhost:5001
```

### Register Customers

1. Go to "Register Customer" tab
2. Fill in customer details
3. Upload a clear, front-facing photo
4. Select group (optional)
5. Click "Register Customer"

### Verify Group

1. Go to "Verify Group" tab
2. Select group to verify
3. Upload group photo
4. View results: Green boxes = Present, Red boxes = Absent

## Project Structure

```
Face_Recognition/
├── deepface-master/
│   ├── deepface-master/
│   │   ├── deepface-master/
│   │   │   └── deepface-master/
│   │   │       ├── web_bank_system.py      # Main application
│   │   │       ├── templates/
│   │   │       │   └── bank_system.html    # UI
│   │   │       ├── add_groups_support.sql  # Database setup
│   │   │       ├── ADD_SPEED_INDEXES.sql   # Performance indexes
│   │   │       └── uploads/                # Photo storage
│   │   └── deepface/                       # DeepFace library
│   └── run_api.py                          # API server
├── .gitignore
└── README.md
```

## Configuration

### Database Connection
```python
DB_URI = "postgresql://postgres:password@localhost:5432/deepface"
```

### API URL
```python
API_URL = "http://localhost:5005"
```

### Threshold (Accuracy vs Leniency)
```python
MATCH_THRESHOLD = 0.55  # 0.40-0.60 range
# Lower = stricter (fewer false positives)
# Higher = lenient (fewer false negatives)
```

## Performance

- **Registration**: ~2-3 seconds per photo
- **Group Verification**: ~8-12 seconds (optimized)
- **Accuracy**: 99%+ with good quality photos
- **Supports**: Multiple faces, various angles, different lighting

## Photo Requirements

For best results:
- ✅ Clear, front-facing photos
- ✅ Good lighting
- ✅ Face fills frame (not too far)
- ✅ High resolution (640x480 minimum)
- ✅ Eyes open, looking at camera
- ❌ No group photos for registration
- ❌ No blurry or side-angle photos

## Database Schema

### Tables

**customers**
- customer_id (PRIMARY KEY)
- full_name
- age
- phone
- bank_name
- account_number
- ifsc_code
- group_name

**groups**
- group_name (PRIMARY KEY)
- description

**embeddings** (managed by DeepFace)
- id
- img_name (customer_id)
- embedding (face vector)
- model_name
- detector_backend

## Troubleshooting

### Face not detected
- Use better quality photo
- Ensure good lighting
- Face should be clearly visible

### Wrong person matched
- Re-register with better photo
- Check threshold setting
- Ensure unique customer_id for each person

### Slow processing
- Run ADD_SPEED_INDEXES.sql
- Use smaller image sizes
- Check system resources

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is for educational and commercial use.

## Author

Uday Kiran

## Acknowledgments

- DeepFace library
- ArcFace model
- RetinaFace detector
