-- Database schema for Nigerian E-commerce Fraud Detector

-- Vendors table
CREATE TABLE vendors (
    vendor_id SERIAL PRIMARY KEY,
    url_or_handle VARCHAR(255) NOT NULL,
    vendor_type VARCHAR(50) NOT NULL,  -- 'website', 'instagram', 'facebook'
    status VARCHAR(50) NOT NULL,       -- 'blacklisted', 'whitelisted', 'unverified'
    last_checked_date TIMESTAMP
);

-- Reports table
CREATE TABLE reports (
    report_id SERIAL PRIMARY KEY,
    vendor_id INTEGER NOT NULL REFERENCES vendors(vendor_id),
    user_id INTEGER,                   -- Optional for trusted reporters
    report_reason TEXT NOT NULL,
    submission_date TIMESTAMP NOT NULL,
    verification_status VARCHAR(50) NOT NULL  -- 'pending', 'verified', 'rejected'
);

-- Heuristic rules table
CREATE TABLE heuristic_rules (
    rule_id SERIAL PRIMARY KEY,
    rule_description TEXT NOT NULL,
    pattern_to_match TEXT NOT NULL,
    risk_score INTEGER NOT NULL
);

-- Insert sample heuristic rules for Nigerian fraud detection
INSERT INTO heuristic_rules (rule_description, pattern_to_match, risk_score) VALUES
('Requests payment into personal account', 'pay.*personal.*account|transfer.*personal.*account', 25),
('No refund policy mentioned', 'no.*refund|absolutely.*no.*refund', 15),
('Urgent call to action', 'act.*now|limited.*time|urgent.*response|required.*immediately', 10),
('Only phone number provided for contact', 'contact.*only.*phone|call.*[0-9]{11}', 20),
('Poor grammar or spelling', '[a-z]*[0-9][a-z]*\.[a-z]*[0-9][a-z]*', 5);