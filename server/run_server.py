# Script to run the Flask server in PyCharm
# This makes it easier to execute and debug from the IDE

import os
import sys
from pathlib import Path

# Add the api directory to the Python path
sys.path.append(str(Path(__file__).parent / "api"))

# Set environment variables for development
os.environ.setdefault('DATABASE_URL', 'postgresql://user:password@localhost/fraud_detector')

# Import and run the Flask app
from api.app import app

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)