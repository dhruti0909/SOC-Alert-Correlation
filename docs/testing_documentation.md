
# Testing Documentation

## 1. Unit Testing
Individual modules are tested to verify their functionality.

## 2. Risk Engine Testing
Tests different severity levels and verifies that risk scores remain between 0 and 100.

## 3. Alert Upload Testing
Checks whether valid CSV files are uploaded and invalid files are rejected.

## 4. Alert Correlation Testing
Verifies whether alerts with common source IP addresses are grouped correctly.

## 5. Dashboard Testing
Checks whether alert counts, risk classifications and recent alert information are displayed correctly.

## 6. Database Testing
Verifies whether alert records and analysis results are stored and retrieved successfully.

## Expected Result
The system should process sample security alerts, calculate risk scores, identify related events and display understandable analysis results.
