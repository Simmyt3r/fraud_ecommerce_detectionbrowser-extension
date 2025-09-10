// Background script for the Nigerian E-commerce Fraud Detector extension
// This script handles the core detection logic and communication with the server

console.log("Nigerian E-commerce Fraud Detector background script loaded");

// Listen for messages from content script
chrome.runtime.onMessage.addListener(function(request, sender, sendResponse) {
    if (request.action === "analyzePage") {
        // Send vendor information to server for analysis
        analyzeVendor(request.vendorInfo)
            .then(result => {
                sendResponse({result: result});
            })
            .catch(error => {
                console.error("Analysis error:", error);
                sendResponse({error: error.message});
            });
        
        // Return true to indicate async response
        return true;
    }
});

// Function to send vendor info to server for analysis
async function analyzeVendor(vendorInfo) {
    console.log("Analyzing vendor:", vendorInfo);
    
    // In a complete implementation, this would send a request to the server
    // For now, we'll simulate a response
    
    // Simulate server communication delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    // Return a mock analysis result
    return {
        riskScore: Math.floor(Math.random() * 100),
        isFraudulent: Math.random() > 0.7,
        flags: ["Suspicious payment method", "No physical address"],
        recommendation: "Proceed with caution"
    };
}

// Listen for extension installation
chrome.runtime.onInstalled.addListener(function() {
    console.log("Nigerian E-commerce Fraud Detector installed");
    
    // Initialize local storage for blacklist cache
    chrome.storage.local.set({
        blacklist: [],
        whitelist: []
    }, function() {
        console.log("Initialized blacklist and whitelist cache");
    });
});