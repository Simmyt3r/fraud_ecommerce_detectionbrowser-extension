// Popup script for Nigerian E-commerce Fraud Detector
// This script handles the user interface in the extension popup

document.addEventListener('DOMContentLoaded', function() {
    // Get current tab information
    chrome.tabs.query({active: true, currentWindow: true}, function(tabs) {
        const currentTab = tabs[0];
        
        // Send message to background script to analyze current page
        chrome.runtime.sendMessage({
            action: "analyzePage",
            url: currentTab.url
        }, function(response) {
            if (response && response.result) {
                updateUI(response.result);
            } else if (response && response.error) {
                document.getElementById('analysis-result').innerHTML = 
                    '<div class="alert-message">Error: ' + response.error + '</div>';
            }
        });
    });
    
    // Set up report button
    document.getElementById('report-button').addEventListener('click', function() {
        const reason = document.getElementById('report-reason').value;
        if (reason.trim() !== '') {
            submitReport(reason);
        } else {
            alert('Please provide a reason for your report.');
        }
    });
});

function updateUI(analysisResult) {
    // Update trust score
    const trustScoreElement = document.getElementById('trust-score');
    trustScoreElement.textContent = analysisResult.riskScore;
    
    // Add color class based on score
    if (analysisResult.riskScore >= 70) {
        trustScoreElement.className = 'high';
    } else if (analysisResult.riskScore >= 40) {
        trustScoreElement.className = 'medium';
    } else {
        trustScoreElement.className = 'low';
    }
    
    // Update flags
    const flagsList = document.getElementById('flags-list');
    flagsList.innerHTML = '';
    
    if (analysisResult.flags && analysisResult.flags.length > 0) {
        analysisResult.flags.forEach(flag => {
            const li = document.createElement('li');
            li.textContent = flag;
            flagsList.appendChild(li);
        });
    } else {
        const li = document.createElement('li');
        li.textContent = 'No suspicious indicators found';
        flagsList.appendChild(li);
    }
    
    // Update recommendation
    const recommendationText = document.getElementById('recommendation-text');
    recommendationText.textContent = analysisResult.recommendation;
    
    // Show warning if fraudulent
    if (analysisResult.isFraudulent) {
        const analysisResultElement = document.getElementById('analysis-result');
        analysisResultElement.innerHTML = 
            '<div class="alert-message">WARNING: This vendor has been flagged as potentially fraudulent!</div>';
    }
}

function submitReport(reason) {
    // In a complete implementation, this would send the report to the server
    console.log('Report submitted:', reason);
    
    // Show confirmation message
    const reportSection = document.getElementById('report-section');
    reportSection.innerHTML = '<div class="warning-message">Thank you for your report. Our team will review this vendor.</div>';
}