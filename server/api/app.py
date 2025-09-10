from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import re
import os

app = Flask(__name__)

# Configure database
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'postgresql://user:password@localhost/fraud_detector')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Define database models
class Vendor(db.Model):
    __tablename__ = 'vendors'
    
    vendor_id = db.Column(db.Integer, primary_key=True)
    url_or_handle = db.Column(db.String(255), nullable=False)
    vendor_type = db.Column(db.String(50), nullable=False)  # 'website', 'instagram', 'facebook'
    status = db.Column(db.String(50), nullable=False)  # 'blacklisted', 'whitelisted', 'unverified'
    last_checked_date = db.Column(db.DateTime, nullable=False)
    
    def to_dict(self):
        return {
            'vendor_id': self.vendor_id,
            'url_or_handle': self.url_or_handle,
            'vendor_type': self.vendor_type,
            'status': self.status,
            'last_checked_date': self.last_checked_date.isoformat() if self.last_checked_date else None
        }

class Report(db.Model):
    __tablename__ = 'reports'
    
    report_id = db.Column(db.Integer, primary_key=True)
    vendor_id = db.Column(db.Integer, db.ForeignKey('vendors.vendor_id'), nullable=False)
    user_id = db.Column(db.Integer, nullable=True)  # Optional for trusted reporters
    report_reason = db.Column(db.Text, nullable=False)
    submission_date = db.Column(db.DateTime, nullable=False)
    verification_status = db.Column(db.String(50), nullable=False)  # 'pending', 'verified', 'rejected'
    
    def to_dict(self):
        return {
            'report_id': self.report_id,
            'vendor_id': self.vendor_id,
            'user_id': self.user_id,
            'report_reason': self.report_reason,
            'submission_date': self.submission_date.isoformat() if self.submission_date else None,
            'verification_status': self.verification_status
        }

class HeuristicRule(db.Model):
    __tablename__ = 'heuristic_rules'
    
    rule_id = db.Column(db.Integer, primary_key=True)
    rule_description = db.Column(db.Text, nullable=False)
    pattern_to_match = db.Column(db.Text, nullable=False)
    risk_score = db.Column(db.Integer, nullable=False)
    
    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'rule_description': self.rule_description,
            'pattern_to_match': self.pattern_to_match,
            'risk_score': self.risk_score
        }

# Initialize database
with app.app_context():
    db.create_all()

# Fraud detection functions
def check_blacklist(vendor_info):
    """Check if vendor is in blacklist"""
    vendor = Vendor.query.filter_by(
        url_or_handle=vendor_info.get('url') or vendor_info.get('domain'),
        status='blacklisted'
    ).first()
    
    return vendor is not None

def check_whitelist(vendor_info):
    """Check if vendor is in whitelist"""
    vendor = Vendor.query.filter_by(
        url_or_handle=vendor_info.get('url') or vendor_info.get('domain'),
        status='whitelisted'
    ).first()
    
    return vendor is not None

def heuristic_analysis(page_content):
    """Analyze page content for fraud indicators"""
    risk_score = 0
    flags = []
    
    # Load heuristic rules from database
    rules = HeuristicRule.query.all()
    
    for rule in rules:
        # Check if pattern matches content
        if re.search(rule.pattern_to_match, page_content, re.IGNORECASE):
            risk_score += rule.risk_score
            flags.append(rule.rule_description)
    
    return risk_score, flags

def ml_analysis(vendor_features):
    """Analyze vendor features using machine learning model"""
    # In a complete implementation, this would load a trained model
    # For now, we'll simulate a prediction
    
    # Example features that would be used in a real implementation:
    # - follower_count
    # - following_count
    # - post_count
    # - engagement_ratio
    # - account_age_days
    # - bio_length
    # - has_profile_picture
    
    # Simulate ML prediction
    trust_score = 100 - (vendor_features.get('risk_indicators', 0) * 10)
    trust_score = max(0, min(100, trust_score))  # Clamp between 0 and 100
    
    return trust_score

@app.route('/analyze', methods=['POST'])
def analyze_vendor():
    """API endpoint for vendor analysis"""
    data = request.get_json()
    
    if not data or 'vendorInfo' not in data:
        return jsonify({'error': 'Missing vendor information'}), 400
    
    vendor_info = data['vendorInfo']
    
    # Tier 1: Blacklist/Whitelist check
    if check_whitelist(vendor_info):
        return jsonify({
            'riskScore': 95,
            'isFraudulent': False,
            'flags': [],
            'recommendation': 'This vendor is verified as legitimate'
        })
    
    if check_blacklist(vendor_info):
        return jsonify({
            'riskScore': 10,
            'isFraudulent': True,
            'flags': ['Vendor is blacklisted'],
            'recommendation': 'Avoid this vendor - known fraudulent entity'
        })
    
    # Tier 2: Heuristic analysis
    if vendor_info.get('content'):
        risk_score, flags = heuristic_analysis(vendor_info['content'])
    else:
        risk_score, flags = 0, []
    
    # Tier 3: Machine learning analysis (for social media vendors)
    if vendor_info.get('platform') in ['instagram', 'facebook']:
        trust_score = ml_analysis(vendor_info)
    else:
        # For websites, use heuristic score
        trust_score = 100 - risk_score
    
    # Determine if fraudulent based on trust score
    is_fraudulent = trust_score < 40
    
    # Generate recommendation
    if trust_score >= 70:
        recommendation = 'This vendor appears to be legitimate'
    elif trust_score >= 40:
        recommendation = 'Proceed with caution - some risk indicators found'
    else:
        recommendation = 'High risk - avoid this vendor'
    
    return jsonify({
        'riskScore': trust_score,
        'isFraudulent': is_fraudulent,
        'flags': flags,
        'recommendation': recommendation
    })

@app.route('/report', methods=['POST'])
def submit_report():
    """API endpoint for submitting fraud reports"""
    data = request.get_json()
    
    if not data or 'vendorInfo' not in data or 'reason' not in data:
        return jsonify({'error': 'Missing vendor information or report reason'}), 400
    
    vendor_info = data['vendorInfo']
    reason = data['reason']
    
    # Check if vendor exists in database
    vendor = Vendor.query.filter_by(
        url_or_handle=vendor_info.get('url') or vendor_info.get('domain')
    ).first()
    
    # If not, create new vendor entry
    if not vendor:
        vendor = Vendor(
            url_or_handle=vendor_info.get('url') or vendor_info.get('domain'),
            vendor_type=vendor_info.get('platform'),
            status='unverified'
        )
        db.session.add(vendor)
        db.session.commit()
    
    # Create report entry
    report = Report(
        vendor_id=vendor.vendor_id,
        report_reason=reason,
        verification_status='pending'
    )
    
    db.session.add(report)
    db.session.commit()
    
    return jsonify({'message': 'Report submitted successfully', 'report_id': report.report_id})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')