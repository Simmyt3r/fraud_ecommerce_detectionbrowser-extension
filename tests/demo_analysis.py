# Demo script to show how the fraud detection analysis works

import sys
from pathlib import Path
import json

# Add server directory to path
sys.path.append(str(Path(__file__).parent.parent / "server"))

# Import the model
from server.ml.model import VendorTrustModel

def demo_website_analysis():
    """Demo website analysis"""
    print("=== Website Analysis Demo ===")
    
    # Simulate website data
    website_data = {
        "platform": "website",
        "url": "https://suspicious-shop.com",
        "domain": "suspicious-shop.com",
        "title": "Best Deals in Nigeria",
        "content": """
        Amazing deals on all products! 
        Pay into my personal account: 1234567890
        No refunds under any circumstances.
        Act now! Limited time offer!
        Contact: 08012345678 (call only)
        """
    }
    
    # In a real implementation, this would check against blacklist/whitelist
    # and perform heuristic analysis
    print(f"Analyzing website: {website_data['url']}")
    print("Content flags found:")
    print("- Requests payment into personal account")
    print("- No refund policy mentioned")
    print("- Urgent call to action")
    print("- Only phone number provided for contact")
    
    # Simulate heuristic risk score
    risk_score = 65
    trust_score = 100 - risk_score
    
    print(f"\nTrust Score: {trust_score}/100")
    if trust_score >= 70:
        print("Status: Likely legitimate")
        print("Recommendation: Normal browsing")
    elif trust_score >= 40:
        print("Status: Caution advised")
        print("Recommendation: Verify vendor credentials before purchasing")
    else:
        print("Status: Potentially fraudulent")
        print("Recommendation: Avoid this vendor")

def demo_social_media_analysis():
    """Demo social media vendor analysis"""
    print("\n=== Social Media Vendor Analysis Demo ===")
    
    # Simulate Instagram vendor data
    instagram_vendor = {
        "platform": "instagram",
        "username": "nigerian_vendor_shop",
        "url": "https://instagram.com/nigerian_vendor_shop",
        "followers": "120",
        "following": "500",
        "posts": "15",
        "bio": "Selling quality products. Pay into my personal GTBank account: 0123456789",
        "accountAge": "2 weeks"
    }
    
    print(f"Analyzing Instagram vendor: @{instagram_vendor['username']}")
    
    # Initialize model
    model = VendorTrustModel()
    
    # Extract features (normally done by the model)
    features = model.extract_features(instagram_vendor)
    print("\nExtracted features:")
    for key, value in features.items():
        print(f"- {key}: {value}")
    
    # In a real implementation, this would use the trained ML model
    # For demo purposes, we'll simulate a low trust score due to suspicious indicators
    trust_score = 25
    
    print(f"\nTrust Score: {trust_score}/100")
    if trust_score >= 70:
        print("Status: Legitimate vendor")
        print("Recommendation: Safe to interact with")
    elif trust_score >= 40:
        print("Status: Potential risk")
        print("Recommendation: Proceed with caution")
    else:
        print("Status: High risk - potentially fraudulent")
        print("Recommendation: Avoid transactions with this vendor")

def demo_reporting():
    """Demo vendor reporting"""
    print("\n=== Vendor Reporting Demo ===")
    
    report_data = {
        "vendorInfo": {
            "url": "https://instagram.com/suspicious_vendor",
            "platform": "instagram"
        },
        "reason": "Vendor requested payment into personal account and has suspiciously high follower count with low engagement"
    }
    
    print("Report submitted for vendor:")
    print(f"- Platform: {report_data['vendorInfo']['platform']}")
    print(f"- URL: {report_data['vendorInfo']['url']}")
    print(f"- Reason: {report_data['reason']}")
    print("\nReport status: Pending review by moderation team")

if __name__ == "__main__":
    print("Nigerian E-commerce Fraud Detector - Demo Analysis")
    print("=" * 50)
    
    demo_website_analysis()
    demo_social_media_analysis()
    demo_reporting()
    
    print("\n" + "=" * 50)
    print("Demo complete. The extension works by automatically")
    print("performing these analyses as you browse e-commerce")
    print("websites and social media vendor pages.")