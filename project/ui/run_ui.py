"""
Simple launcher script for the FBME Web UI.
"""

import sys
import os
from pathlib import Path

# Change to project root directory
project_root = Path(__file__).parent.parent
os.chdir(project_root)

# Add project root to path
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

try:
    from ui.app import app
    
    print("=" * 60)
    print("FBME Web UI - Starting Server")
    print("=" * 60)
    print()
    print(f"Working directory: {os.getcwd()}")
    print(f"Template folder: {app.template_folder}")
    print()
    print("Server will be available at: http://127.0.0.1:5000")
    print("Open your browser and navigate to the URL above")
    print()
    print("Press Ctrl+C to stop the server")
    print()
    
    try:
        app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
    except Exception as e:
        print(f"ERROR starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
        
except ImportError as e:
    print("ERROR: Flask or dependencies are required.")
    print(f"Import error: {e}")
    print()
    print("Install with: pip install flask")
    print("Or install all requirements: pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

