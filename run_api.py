"""
Run DeepFace API Server on Windows
Starts the DeepFace API on port 5005
"""
import sys
import os

# Set database connection for /search and /register endpoints
os.environ['DEEPFACE_DATABASE_TYPE'] = 'postgres'
os.environ['DEEPFACE_CONNECTION_DETAILS'] = 'postgresql://postgres:work123@localhost:5432/deepface'

# Add the deepface package to path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import the app
from deepface.api.src.app import create_app

if __name__ == '__main__':
    print("\n" + "="*70)
    print("  DEEPFACE API SERVER")
    print("="*70)
    print("\n🚀 Starting DeepFace API...")
    print("📍 API will be available at: http://localhost:5005")
    print("💾 Database: postgresql://postgres:***@localhost:5432/deepface")
    print("\n⚠️  IMPORTANT: Keep this window open!")
    print("   The web system needs this API to work.")
    print("\n" + "="*70 + "\n")
    
    app = create_app()
    app.run(host='0.0.0.0', port=5005, debug=False, threaded=True)
