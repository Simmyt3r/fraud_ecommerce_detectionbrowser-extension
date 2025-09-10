import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score
import joblib
import os

class VendorTrustModel:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.is_trained = False
    
    def extract_features(self, vendor_data):
        """
        Extract features from vendor data for ML model
        Based on ResearchGate findings mentioned in the project document
        """
        features = {}
        
        # Account metrics
        features['follower_count'] = self._parse_count(vendor_data.get('followers', 0))
        features['following_count'] = self._parse_count(vendor_data.get('following', 0))
        features['post_count'] = self._parse_count(vendor_data.get('posts', 0))
        
        # Engagement metrics (comments/likes to followers ratio)
        # In a real implementation, we would scrape this data
        features['engagement_ratio'] = 0.05  # Placeholder value
        
        # Profile content features
        bio = vendor_data.get('bio', '')
        features['bio_length'] = len(bio)
        features['has_business_keywords'] = 1 if any(keyword in bio.lower() for keyword in 
                                                     ['business', 'shop', 'vendor', 'retail']) else 0
        
        # Temporal metrics (account age in days)
        # In a real implementation, we would calculate this from account creation date
        features['account_age_days'] = 30  # Placeholder value
        
        # Profile picture check
        # In a real implementation, we would check if profile has picture
        features['has_profile_picture'] = 1  # Placeholder value
        
        return features
    
    def _parse_count(self, count_str):
        """Parse count strings like '1,234' or '1.2K' into integers"""
        if isinstance(count_str, int):
            return count_str
        
        if isinstance(count_str, str):
            # Remove commas
            count_str = count_str.replace(',', '')
            
            # Handle K notation
            if count_str.endswith('K'):
                return int(float(count_str[:-1]) * 1000)
            
            # Handle M notation
            if count_str.endswith('M'):
                return int(float(count_str[:-1]) * 1000000)
            
            # Convert to integer
            try:
                return int(count_str)
            except ValueError:
                return 0
        
        return 0
    
    def train(self, training_data):
        """
        Train the model with training data
        training_data should be a DataFrame with features and a 'is_fraudulent' label column
        """
        if 'is_fraudulent' not in training_data.columns:
            raise ValueError("Training data must include 'is_fraudulent' column")
        
        # Separate features and labels
        X = training_data.drop('is_fraudulent', axis=1)
        y = training_data['is_fraudulent']
        
        # Train the model
        self.model.fit(X, y)
        self.is_trained = True
        
        # Save the trained model
        joblib.dump(self.model, 'vendor_trust_model.pkl')
        
        return self.model
    
    def predict(self, vendor_data):
        """
        Predict trust score for a vendor
        Returns a score between 0-100 (higher means more trustworthy)
        """
        if not self.is_trained:
            # Try to load a pre-trained model
            if os.path.exists('vendor_trust_model.pkl'):
                self.model = joblib.load('vendor_trust_model.pkl')
                self.is_trained = True
            else:
                # If no model exists, return a random score (placeholder)
                return np.random.randint(30, 90)
        
        # Extract features
        features = self.extract_features(vendor_data)
        
        # Convert to DataFrame for prediction
        feature_df = pd.DataFrame([features])
        
        # Get prediction probability (probability of being legitimate)
        try:
            proba = self.model.predict_proba(feature_df)[0]
            # Index 1 corresponds to legitimate class
            trust_score = int(proba[1] * 100) if len(proba) > 1 else int((1 - proba[0]) * 100)
        except:
            # If prediction fails, return a random score (placeholder)
            trust_score = np.random.randint(30, 90)
        
        return trust_score

# Example usage
if __name__ == "__main__":
    # Create model instance
    model = VendorTrustModel()
    
    # Example training data (in a real scenario, this would be loaded from a dataset)
    training_data = pd.DataFrame({
        'follower_count': [100, 5000, 200, 10000, 50],
        'following_count': [150, 3000, 100, 8000, 200],
        'post_count': [50, 500, 10, 1000, 5],
        'engagement_ratio': [0.1, 0.5, 0.02, 0.8, 0.01],
        'bio_length': [50, 200, 20, 300, 10],
        'has_business_keywords': [0, 1, 0, 1, 0],
        'account_age_days': [10, 365, 5, 730, 2],
        'has_profile_picture': [1, 1, 0, 1, 1],
        'is_fraudulent': [1, 0, 1, 0, 1]  # 1 = fraudulent, 0 = legitimate
    })
    
    # Train the model
    model.train(training_data)
    
    # Example prediction
    vendor_example = {
        'followers': '1,200',
        'following': '1,500',
        'posts': '45',
        'bio': 'Official business account. Selling quality products with fast delivery.',
        'accountAge': '3 months'
    }
    
    trust_score = model.predict(vendor_example)
    print(f"Trust score for vendor: {trust_score}")