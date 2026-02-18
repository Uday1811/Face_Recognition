"""
Render.com startup script for Bank Customer Verification System
Combines API and Web app into single service
"""
import os
import sys
from threading import Thread
import time

# Add deepface-master paths to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'deepface-master', 'deepface-master', 'deepface-master'))

def start_api():
    """Start DeepFace API server"""
    print("🚀 Starting DeepFace API server...")
    from deepface.api.src.app import create_app
    
    # Get database URL from environment
    db_url = os.environ.get('DATABASE_URL', '')
    if db_url.startswith('postgres://'):
        db_url = db_url.replace('postgres://', 'postgresql://', 1)
    
    os.environ['DB_URI'] = db_url
    
    app = create_app()
    app.run(host='0.0.0.0', port=5005, debug=False, use_reloader=False)

def start_web():
    """Start Web application"""
    print("🌐 Starting Web application...")
    time.sleep(5)  # Wait for API to start
    
    # Import and configure web app
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'deepface-master', 'deepface-master', 'deepface-master'))
    
    from web_bank_system import app
    
    # Get database URL from environment
    db_url = os.environ.get('DATABASE_URL', '')
    if db_url.startswith('postgres://'):
        db_url = db_url.replace('postgres://', 'postgresql://', 1)
    
    # Update app configuration
    app.config['DB_URI'] = db_url
    
    # Get port from environment (Render provides this)
    port = int(os.environ.get('PORT', 10000))
    
    print(f"✅ Web app starting on port {port}")
    
    # Use gunicorn for production
    from gunicorn.app.base import BaseApplication
    
    class StandaloneApplication(BaseApplication):
        def __init__(self, app, options=None):
            self.options = options or {}
            self.application = app
            super().__init__()
        
        def load_config(self):
            for key, value in self.options.items():
                self.cfg.set(key.lower(), value)
        
        def load(self):
            return self.application
    
    options = {
        'bind': f'0.0.0.0:{port}',
        'workers': 2,
        'timeout': 300,
        'worker_class': 'sync',
        'accesslog': '-',
        'errorlog': '-',
        'loglevel': 'info'
    }
    
    StandaloneApplication(app, options).run()

if __name__ == '__main__':
    print("\n" + "="*70)
    print("  BANK CUSTOMER VERIFICATION SYSTEM - RENDER DEPLOYMENT")
    print("="*70)
    print()
    
    # Start API in background thread
    api_thread = Thread(target=start_api, daemon=True)
    api_thread.start()
    
    # Start web app in main thread
    start_web()
