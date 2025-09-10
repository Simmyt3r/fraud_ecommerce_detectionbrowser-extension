# Nigerian E-commerce Fraud Detector - User Guide

## Introduction

The Nigerian E-commerce Fraud Detector is a browser extension designed to protect Nigerian consumers from fraudulent online vendors. It provides real-time analysis and trust scoring for e-commerce websites and social media vendors on platforms like Instagram and Facebook.

## Installation

1. Open Google Chrome browser
2. Navigate to `chrome://extensions/`
3. Enable "Developer mode" (toggle in the top right corner)
4. Click "Load unpacked"
5. Select the `browser-extension/client` directory
6. The extension icon should now appear in your browser toolbar

## Using the Extension

### Automatic Analysis
The extension automatically analyzes every webpage you visit. For Nigerian e-commerce websites and social media vendor pages, it will:
- Check against a curated blacklist of known fraudulent vendors
- Analyze page content for common Nigerian scam indicators
- Apply machine learning to assess trustworthiness of social media vendors

### Viewing Analysis Results
To view the analysis results for the current page:
1. Click the extension icon in your browser toolbar
2. A popup will appear showing:
   - Trust Score (0-100, higher means more trustworthy)
   - Risk Indicators (specific issues found)
   - Recommendation (action to take)

### Reporting Suspicious Vendors
If you encounter a vendor you suspect is fraudulent:
1. Click the extension icon
2. In the popup, describe why you think the vendor is suspicious in the text area
3. Click "Submit Report"
4. Your report will be reviewed and may be added to the blacklist

## Trust Score Interpretation

- **70-100**: Legitimate vendor - Low risk
- **40-69**: Caution advised - Some risk indicators found
- **0-39**: High risk - Avoid this vendor

## How It Works

### Tier 1: Blacklist/Whitelist Check
The extension first checks if a vendor is in its local blacklist or whitelist database:
- Whitelisted vendors are immediately marked as safe
- Blacklisted vendors trigger an immediate warning

### Tier 2: Heuristic Analysis
For unknown vendors, the extension analyzes page content for common scam patterns:
- Requests for payment into personal bank accounts
- No refund policies
- Urgent calls to action
- Only phone numbers provided for contact
- Poor grammar or spelling

### Tier 3: Machine Learning Analysis
For social media vendors, the extension uses a machine learning model trained on Nigerian vendor data:
- Follower count analysis
- Engagement metrics
- Account age verification
- Profile content evaluation

## Privacy Considerations

The extension only analyzes publicly available information and does not:
- Access private messages or personal data
- Store browsing history
- Collect personal information about users

## Technical Requirements

- Google Chrome browser (Manifest V3 compatible)
- Internet connection for server communication
- Python 3.9+ and PostgreSQL for server components (for development)

## Troubleshooting

### Extension Not Working
1. Ensure you've installed it correctly using "Load unpacked"
2. Check that all files are in place in the `client` directory
3. Try reloading the extension by clicking the reload icon in `chrome://extensions/`

### Analysis Taking Too Long
1. Check your internet connection
2. The server might be temporarily unavailable
3. Try refreshing the page

### Submitting Reports
1. Make sure to provide a detailed reason for your report
2. Reports are stored locally until synchronized with the server
3. Verified reports help improve the extension's detection capabilities

## Contributing to the Database

The strength of this extension comes from community contributions. When you report suspicious vendors:
- Your reports help build a more comprehensive database
- Verified reports are added to the blacklist
- This protects other users from falling victim to the same scams

## Support

For issues with the extension or to contribute to the project, please contact the development team at Nigerian Army University, Biu.