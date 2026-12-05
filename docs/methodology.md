
# Methodology

The project follows a modular development approach.

1. Requirement Analysis: Identify the requirements for collecting, analyzing and prioritizing SOC alerts.

2. Dataset Preparation: Prepare sample cybersecurity alert records containing source IP, username, event type, severity and timestamp.

3. Alert Processing: Read and validate alert records using Python and Pandas.

4. Risk Prioritization: Calculate risk scores using predefined rules based on alert severity, event type and repeated occurrences.

5. Alert Correlation: Group related alerts using common source IP addresses to identify repeated suspicious activities.

6. Explainable Analysis: Generate understandable explanations describing why an alert received a particular risk score.

7. Dashboard Development: Display alert statistics, risk distribution and investigation details through a Flask-based web interface.

8. Testing: Test individual modules and verify the complete system using sample alert data.
