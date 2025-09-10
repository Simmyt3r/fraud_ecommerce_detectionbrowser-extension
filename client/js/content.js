// Content script to extract information from web pages
// This script runs on every page the user visits

console.log("Nigerian E-commerce Fraud Detector content script loaded");

// Extract URL information
const url = window.location.href;
const domain = window.location.hostname;

// Extract page content
const pageContent = document.body.innerText;

// For social media platforms, extract specific vendor information
let vendorInfo = {};

if (domain.includes("instagram.com")) {
    // Extract Instagram vendor information
    vendorInfo = {
        platform: "instagram",
        username: window.location.pathname.split("/")[1],
        url: url,
        followers: 0,
        following: 0,
        posts: 0,
        bio: "",
        accountAge: ""
    };
    
    // Try to extract additional information
    try {
        const profileHeader = document.querySelector("header section");
        if (profileHeader) {
            const stats = profileHeader.querySelectorAll("ul li");
            if (stats.length >= 3) {
                vendorInfo.posts = stats[0].querySelector("span")?.textContent || 0;
                vendorInfo.followers = stats[1].querySelector("span")?.textContent || 0;
                vendorInfo.following = stats[2].querySelector("span")?.textContent || 0;
            }
            
            const bioElement = document.querySelector("header section > div > span");
            if (bioElement) {
                vendorInfo.bio = bioElement.textContent;
            }
        }
    } catch (error) {
        console.log("Could not extract Instagram profile information:", error);
    }
} else if (domain.includes("facebook.com")) {
    // Extract Facebook vendor information
    vendorInfo = {
        platform: "facebook",
        username: window.location.pathname.split("/")[1],
        url: url,
        followers: 0,
        following: 0,
        posts: 0,
        bio: "",
        accountAge: ""
    };
    
    // Try to extract additional information
    try {
        // Facebook page extraction logic would go here
        // This is a simplified version as Facebook's structure is complex
        const pageNameElement = document.querySelector("h1");
        if (pageNameElement) {
            vendorInfo.pageName = pageNameElement.textContent;
        }
    } catch (error) {
        console.log("Could not extract Facebook page information:", error);
    }
} else {
    // For regular websites
    vendorInfo = {
        platform: "website",
        url: url,
        domain: domain,
        title: document.title,
        content: pageContent
    };
}

// Send extracted information to background script
chrome.runtime.sendMessage({
    action: "analyzePage",
    vendorInfo: vendorInfo
}, function(response) {
    console.log("Analysis result:", response);
});