"""
Optimized API Runner for Windows
Pre-loads models for faster first request
"""

import os
import sys

# Set environment variables for optimization
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # Reduce TensorFlow logging
os.environ['DEEPFACE_FACE_RECOGNITION_MODELS'] = 'ArcFace'
os.environ['DEEPFACE_FACE_DETECTION_MODELS'] = 'retinaface'

# Set database connection for /search and /register endpoints
os.environ['DEEPFACE_DATABASE_TYPE'] = 'postgres'
os.environ['DEEPFACE_CONNECTION_DETAILS'] = 'postgresql://postgres:work123@localhost:5432/deepface'

print("=" * 60)
print("DeepFace API - Optimized Mode")
print("=" * 60)
print()
print("⚡ Optimizations enabled:")
print("  • Pre-loading ArcFace model")
print("  • Pre-loading RetinaFace detector")
print("  • Database connection configured")
print("  • Reduced logging")
print("  • Faster first request")
print()
print("Starting API server...")
print("This may take 30-60 seconds on first run (downloading models)")
print()

# Change to API directory
api_dir = os.path.join(os.path.dirname(__file__), 'deepface', 'api', 'src')
os.chdir(api_dir)

# Import and run Flask app
from app import create_app

app = create_app()

if __name__ == '__main__':
    print()
    print("=" * 60)
    print("✅ API Server Running!")
    print("=" * 60)
    print()
    print("API URL: http://localhost:5005")
    print()
    print("Available endpoints:")
    print("  • POST /verify    - Compare two faces")
    print("  • POST /analyze   - Analyze facial attributes")
    print("  • POST /represent - Get face embeddings")
    print("  • POST /register  - Register face in database")
    print("  • POST /search    - Search for face in database")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    # Run Flask app
    app.run(
        host='0.0.0.0',
        port=5005,
        debug=False,
        threaded=True,
        use_reloader=False
    )
