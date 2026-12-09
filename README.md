# Sieve 🔍
### AI-Powered Alert Triage System for SOC Analysts

Sieve is an ongoing cybersecurity project focused on automating security event analysis and helping SOC analysts identify, organize, and prioritize potentially suspicious activity.

The system uses Sysmon event data to build a modular pipeline for event ingestion, detection, alert generation, correlation, and risk scoring.

> **Project Status:** Under Active Development 🚧

## 🎯 Problem Statement

Security Operations Center (SOC) analysts handle large volumes of security events. Manually reviewing these events can be time-consuming and makes prioritization challenging.

Sieve aims to simplify this process by processing system events and transforming relevant findings into structured, prioritized alerts.

## ⚙️ Current Features

- **Sysmon Event Ingestion:** Load Windows Sysmon events from XML files.
- **Event Parsing:** Extract event IDs and event data into Python dictionaries.
- **Event Processing:** Summarize events and export structured JSON data.
- **Rule-Based Detection:** Identify selected suspicious command-line indicators.
- **Alert Generation:** Convert detected events into structured alerts.
- **Alert Correlation:** Group repeated alerts based on process, command line, and detection reason.
- **Risk Scoring:** Assign initial risk scores and severity levels to alerts.

## 🛠️ Tech Stack

- Python
- Sysmon
- XML and JSON
- Git and GitHub

**Planned technologies:** FastAPI, Streamlit and an AI model integration.

## 🏗️ Project Architecture

```text
Windows System
     |
    Sysmon
     |
XML Event Collection
     |
Event Parsing
     |
Event Processing
     |
Rule-Based Detection
     |
Alert Generation
     |
Alert Correlation
     |
Risk Scoring
     |
AI-Powered Triage (Planned)
     |
FastAPI Backend (Planned)
     |
Streamlit Dashboard (Planned)
```

## 🧪 Current Testing

The initial implementation has been tested using Windows Sysmon event samples and controlled test dictionaries.

Current test results include:
- Successful parsing of 20 Sysmon events.
- Successful execution of the initial detection rule against a controlled test event.
- Successful generation and grouping of three identical test alerts.
- Successful assignment of initial risk scores and severity levels.

The current sample produced zero suspicious-event matches. This reflects the limited detection rules currently implemented, not proof that the system detects all suspicious activity.

## 🗺️ Roadmap

- [x] Sysmon XML ingestion
- [x] Event parsing and processing
- [x] Initial rule-based detection
- [x] Structured alert generation
- [x] Basic alert correlation
- [x] Initial risk scoring
- [ ] AI-powered alert triage
- [ ] FastAPI backend integration
- [ ] Streamlit SOC dashboard
- [ ] Expanded detection rules and testing
- [ ] Improved event collection and monitoring

## ⚠️ Current Limitations

- Detection currently relies on a small set of command-line indicators.
- Risk scores are initial project-defined weights and are not calibrated against a validated dataset.
- Alert correlation currently groups identical alerts rather than reconstructing attack sequences.
- Live event collection and AI analysis are not yet implemented.

## 👩‍💻 Development

Sieve is being developed incrementally, with each module designed to be independently maintainable and testable.

This repository documents the project's ongoing development.

## Disclaimer

Sieve is an educational cybersecurity project. Its current detection capabilities are experimental and should not be used as a replacement for production security monitoring systems.