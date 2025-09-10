# Test file for the Nigerian E-commerce Fraud Detector extension

import unittest
import json
import sys
from pathlib import Path

# Add server directory to path for testing
sys.path.append(str(Path(__file__).parent.parent / "server"))

class TestExtension(unittest.TestCase):
    
    def test_manifest_structure(self):
        """Test that manifest.json has the correct structure"""
        manifest_path = Path(__file__).parent.parent / "client" / "manifest.json"
        
        with open(manifest_path, 'r') as f:
            manifest = json.load(f)
        
        # Check required fields
        self.assertIn('manifest_version', manifest)
        self.assertIn('name', manifest)
        self.assertIn('version', manifest)
        self.assertIn('description', manifest)
        self.assertIn('permissions', manifest)
        self.assertIn('background', manifest)
        self.assertIn('content_scripts', manifest)
        self.assertIn('action', manifest)
        
        # Check manifest version
        self.assertEqual(manifest['manifest_version'], 3)
        
    def test_content_script_exists(self):
        """Test that content script file exists"""
        content_script_path = Path(__file__).parent.parent / "client" / "js" / "content.js"
        self.assertTrue(content_script_path.exists())
        
    def test_background_script_exists(self):
        """Test that background script file exists"""
        background_script_path = Path(__file__).parent.parent / "client" / "js" / "background.js"
        self.assertTrue(background_script_path.exists())
        
    def test_popup_exists(self):
        """Test that popup HTML file exists"""
        popup_path = Path(__file__).parent.parent / "client" / "ui" / "popup.html"
        self.assertTrue(popup_path.exists())
        
    def test_requirements_file_exists(self):
        """Test that requirements.txt file exists"""
        requirements_path = Path(__file__).parent.parent / "server" / "requirements.txt"
        self.assertTrue(requirements_path.exists())

if __name__ == '__main__':
    unittest.main()