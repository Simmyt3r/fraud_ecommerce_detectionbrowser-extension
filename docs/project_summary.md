# Nigerian E-commerce Fraud Detector - Project Summary

## Overview

This project implements a browser extension designed to detect and flag fraudulent Nigerian e-commerce websites and social media vendors. It addresses the specific limitations of global security tools that are not context-aware of the unique Nigerian fraud landscape.

## Key Features Implemented

1. **Chrome Extension Client**:
   - Content script for data extraction from web pages
   - Background script for core detection logic
   - Popup UI for displaying analysis results
   - Vendor reporting functionality

2. **Server-Side Components**:
   - Flask API for processing vendor analysis requests
   - PostgreSQL database schema for storing vendor information
   - Machine learning model for social media vendor trust scoring
   - Heuristic rule engine for detecting Nigerian-specific fraud patterns

3. **Hybrid Detection Approach**:
   - Tier 1: Blacklist/Whitelist checking for known vendors
   - Tier 2: Heuristic analysis of page content for fraud indicators
   - Tier 3: Machine learning analysis for social media vendor profiles

## Technology Stack

- **Client-Side**: HTML5, CSS3, JavaScript (ES6+)
- **Browser Target**: Google Chrome (Manifest V3)
- **Server-Side**: Python 3.9+, Flask
- **Database**: PostgreSQL
- **ML Library**: Scikit-learn
- **Development Environment**: PyCharm compatible structure

## How to Run in PyCharm

1. **Client-Side**:
   - Open Chrome and load the unpacked extension from the `client` directory
   - No PyCharm setup required for the extension itself

2. **Server-Side**:
   - Open the `server` directory as a PyCharm project
   - Set up a virtual environment with Python 3.9+
   - Install dependencies: `pip install -r requirements.txt`
   - Run the server: Execute `run_server.py`

## Project Structure

The project is organized into the following directories:
- `client/`: Chrome extension frontend files
- `server/`: Backend API and ML components
- `docs/`: Documentation including user guide
- `tests/`: Test files and demo scripts

## Implementation Status

This prototype includes:
- Complete browser extension structure with all required files
- Functional content and background scripts
- UI popup with analysis display and reporting features
- Flask API with vendor analysis endpoints
- PostgreSQL database schema
- Machine learning model framework
- Comprehensive documentation

## Next Steps for Full Implementation

1. **Database Integration**:
   - Set up actual PostgreSQL database
   - Populate with initial blacklist/whitelist data
   - Add heuristic rules based on Nigerian fraud patterns

2. **Machine Learning Model Training**:
   - Collect and label Nigerian vendor data
   - Train the ML model on this dataset
   - Validate model accuracy and adjust features

3. **Server Deployment**:
   - Deploy Flask API to a cloud server
   - Set up database on server
   - Configure security and scalability features

4. **Extension Enhancement**:
   - Improve social media data extraction
   - Add more sophisticated UI elements
   - Implement real-time communication with server

## Academic Context

This project was developed as part of the requirements for the Bachelor of Science degree in Cyber Security at the Nigerian Army University, Biu. It represents an innovative approach to addressing region-specific cybersecurity challenges through context-aware detection mechanisms.