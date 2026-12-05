
# System Architecture

The system follows a modular architecture consisting of five major components.

## 1. Frontend Layer
Provides the user interface through login, dashboard, alerts, correlation and investigation pages.

## 2. Backend Layer
Uses Flask to handle user requests, process uploaded alerts and communicate with the database.

## 3. Alert Processing Layer
Reads incoming security alerts, validates their information and prepares them for analysis.

## 4. Risk Analysis and Correlation Layer
Calculates risk scores based on severity, event type and repeated activity. Groups alerts sharing common source IP addresses.

## 5. Database Layer
SQLite stores alert records, risk scores, explanations and investigation information.

## System Workflow
1. User logs into the system.
2. Security alerts are uploaded through CSV files.
3. Backend processes and validates the alerts.
4. Risk engine calculates risk scores.
5. Correlation module identifies related alerts.
6. Explanation module generates reasons for risk classification.
7. Dashboard displays the analyzed results.
