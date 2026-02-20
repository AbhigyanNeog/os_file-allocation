"""
Simple script to run the web application
"""

import sys
import subprocess

def check_dependencies():
    """Check if Flask is installed"""
    try:
        import flask
        import flask_cors
        return True
    except ImportError:
        return False

def install_dependencies():
    """Install Flask dependencies"""
    print("Installing Flask and dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "flask", "flask-cors"])
    print("Dependencies installed successfully!")

if __name__ == "__main__":
    if not check_dependencies():
        print("Flask not found. Installing dependencies...")
        try:
            install_dependencies()
        except Exception as e:
            print(f"Error installing dependencies: {e}")
            print("\nPlease install manually:")
            print("  pip install flask flask-cors")
            sys.exit(1)
    
    # Import and run the app
    from app import app
    print("\n" + "=" * 80)
    print("Starting File Allocation Simulator Web Application")
    print("=" * 80)
    print("\nOpen your browser and navigate to: http://localhost:5000")
    print("Press Ctrl+C to stop the server\n")
    print("=" * 80 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
