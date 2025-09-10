# Nigerian E-commerce Fraud Detector

A browser extension for detecting and flagging fraudulent Nigerian e-commerce websites and social media vendors.

## Project Structure

```
browser-extension/
├── client/           # Chrome extension frontend
│   ├── manifest.json # Extension manifest file
│   ├── css/          # Stylesheets
│   ├── js/           # JavaScript files
│   │   ├── content.js    # Content script for page analysis
│   │   ├── background.js # Background script for core logic
│   │   └── popup.js      # Popup UI script
│   ├── icons/        # Extension icons
│   └── ui/           # User interface files
│       └── popup.html # Popup UI
├── server/          # Backend server components
│   ├── api/         # Flask API implementation
│   │   └── app.py
│   ├── database/    # Database schema and management
│   │   └── schema.sql
│   ├── ml/          # Machine learning models
│   │   └── model.py
│   └── requirements.txt # Python dependencies
├── docs/            # Documentation
└── tests/           # Test files
```

## Setting up in PyCharm

### Client-side (Chrome Extension)

1. Open PyCharm
2. Create a new project or open existing one
3. Navigate to `browser-extension/client/` directory
4. For development and testing:
   - Open Chrome browser
   - Go to `chrome://extensions/`
   - Enable "Developer mode" (toggle in top right)
   - Click "Load unpacked" and select the `client` directory

### Server-side (Flask API)

1. In PyCharm, open the `browser-extension/server/` directory as a project
2. Set up a virtual environment:
   - Go to File → Settings → Project → Python Interpreter
   - Click the gear icon → Add → New environment
   - Choose Virtualenv Environment and set the base interpreter to Python 3.9+
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up PostgreSQL database:
   - Install PostgreSQL if not already installed
   - Create a database named `fraud_detector`
   - Execute the schema.sql file to create tables:
     ```bash
     psql -d fraud_detector -f database/schema.sql
     ```
5. Configure environment variables:
   - Create a `.env` file in the server directory
   - Add database connection string:
     ```
     DATABASE_URL=postgresql://username:password@localhost/fraud_detector
     ```
6. Run the Flask server:
   ```bash
   python api/app.py
   ```

## Development Workflow

1. Client-side development:
   - Modify HTML/CSS/JS files in the `client` directory
   - Reload extension in Chrome to see changes

2. Server-side development:
   - Modify files in the `server` directory
   - Restart Flask server to see changes

3. Testing the extension:
   - Navigate to e-commerce websites or social media vendor pages
   - Click the extension icon to see analysis results
   - Submit reports for suspicious vendors using the popup UI

## Features

- Real-time analysis of websites and social media vendor pages
- Trust scoring system for vendors
- Fraudulent vendor detection using:
  - Blacklist/whitelist checking
  - Heuristic analysis of page content
  - Machine learning model for social media vendors
- User reporting system for new fraudulent vendors

## Requirements

- Python 3.9+
- PostgreSQL database
- Google Chrome browser (for testing the extension)

## Dependencies

See `server/requirements.txt` for Python dependencies:
- Flask
- Flask-SQLAlchemy
- psycopg2-binary
- scikit-learn
- pandas
- numpy
- requests

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License

This project is for educational purposes as part of a Bachelor of Science degree requirement in Cyber Security at Nigerian Army University, Biu.