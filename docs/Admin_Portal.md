# 1. Police Dashboard Overview

## 1.1 Introduction

The Police Dashboard is the primary operational workspace for investigators, cybercrime analysts, forensic specialists, supervisors, and administrators.

Unlike conventional case management systems, SentinelAI combines investigation management, digital evidence processing, graph intelligence, Retrieval-Augmented Generation (RAG), explainable AI, and collaborative workflows within a unified interface.

The dashboard is designed to accelerate investigations while ensuring transparency, accountability, and human oversight over every AI-generated recommendation.

---

# 2. Objectives

The Police Dashboard is designed to:

- Manage cybercrime investigations efficiently.
- Centralize complaint and evidence management.
- Provide AI-assisted investigative support.
- Visualize relationships between entities.
- Reduce manual investigative effort.
- Improve inter-department collaboration.
- Generate explainable recommendations.
- Maintain complete auditability.
- Enable secure access to sensitive data.

---

# 3. User Roles

Different personnel interact with the dashboard according to their responsibilities.

### Cybercrime Investigator

Responsible for:

- Managing assigned cases
- Reviewing evidence
- Conducting investigations
- Updating case status

---

### Investigation Supervisor

Responsible for:

- Reviewing investigations
- Assigning officers
- Monitoring workloads
- Approving case closures

---

### Digital Forensics Officer

Responsible for:

- Evidence validation
- Metadata analysis
- OCR verification
- Digital artifact examination

---

### Cyber Intelligence Analyst

Responsible for:

- Graph analysis
- Pattern discovery
- Fraud ring identification
- Threat intelligence

---

### System Administrator

Responsible for:

- User management
- Role management
- System configuration
- Monitoring
- Audit review

---

# 4. Functional Requirements

The dashboard shall support:

### Investigation

- Case Assignment
- Investigation Workspace
- Status Updates
- Timeline Management

---

### Evidence

- Evidence Upload
- OCR Review
- Metadata Analysis
- Chain of Custody

---

### AI

- Complaint Analysis
- Fraud Detection
- Entity Resolution
- RAG Search
- Recommendation Engine
- Report Generation

---

### Intelligence

- Graph Visualization
- Similar Case Search
- Risk Assessment
- Pattern Analysis

---

### Administration

- User Management
- Audit Logs
- Analytics
- Dashboard Configuration

---

# 5. Non-Functional Requirements

| Category | Requirement |
|-----------|-------------|
| Availability | 99.9% |
| Authentication | JWT + RBAC |
| Authorization | Role-Based |
| Audit Logging | Complete |
| Dashboard Response | <2 Seconds |
| AI Recommendation | <6 Seconds |
| Evidence Search | <1 Second |
| Graph Rendering | <3 Seconds |
| Accessibility | WCAG 2.1 AA |

---

# 6. Investigation Workflow

Every investigation follows a standardized workflow.

```text
Complaint Received

↓

AI Initial Analysis

↓

Officer Assignment

↓

Evidence Review

↓

Entity Extraction

↓

Graph Analysis

↓

Risk Assessment

↓

Investigation

↓

Report Generation

↓

Supervisor Review

↓

Case Closure
```

This workflow ensures consistency across investigations while allowing authorized officers to revisit earlier stages if new evidence emerges.

---

# 7. Dashboard Architecture

```text
Police Dashboard

↓

FastAPI Gateway

↓

Authentication

↓

Investigation Service

↓

Evidence Service

↓

AI Orchestrator

↓

Knowledge Layer

↓

PostgreSQL

ChromaDB

NetworkX

MinIO
```

The Police Dashboard communicates exclusively through authenticated APIs and never accesses the persistence layer directly.

---

# 8. Authentication & Authorization

Access to the dashboard is restricted to authorized personnel.

Supported authentication methods include:

- Username & Password
- Two-Factor Authentication
- Single Sign-On (Future)
- Hardware Security Keys (Future)

---

Authorization is enforced using Role-Based Access Control (RBAC).

Example permissions:

| Role | Access |
|--------|--------|
| Investigator | Assigned Cases |
| Supervisor | Department Cases |
| Intelligence Analyst | Graph Intelligence |
| Administrator | Full System Access |

Every action is authenticated, authorized, and recorded within immutable audit logs.

---

# 9. Dashboard Home

After login, officers are presented with an operational overview.

### Dashboard Widgets

- Assigned Cases
- High-Risk Cases
- Pending Reviews
- AI Alerts
- Recent Notifications
- Investigation Queue
- Department Statistics
- System Health (Admin)

---

### Quick Actions

- Open Assigned Case
- Search Complaint
- Upload Evidence
- AI Investigation Assistant
- Generate Report
- View Fraud Network

---

### Layout

```text
------------------------------------------------------

Navigation

------------------------------------------------------

Assigned Cases

High Risk Cases

Notifications

------------------------------------------------------

AI Alerts

Department Metrics

Quick Actions

------------------------------------------------------

Recent Activity

------------------------------------------------------
```

---

# 10. Case Management

The Case Management module serves as the central workspace for investigations.

Investigators can:

- View complaint details
- Update case status
- Assign priorities
- Link related complaints
- Record investigation notes
- Request additional evidence
- Escalate cases
- Close investigations

---

## Case Overview

Each case includes:

- Complaint Information
- Citizen Details
- Assigned Officer
- Priority
- Risk Score
- Timeline
- Related Complaints
- Evidence Summary
- AI Recommendations
- Investigation Notes

---

## Case Status Lifecycle

```text
Assigned

↓

Investigation Started

↓

Evidence Review

↓

Analysis

↓

Pending External Response

↓

Final Review

↓

Closed
```

The workflow supports reopening cases when new evidence is submitted.

---

---

# 11. AI Investigation Workspace

## 11.1 Overview

The AI Investigation Workspace is the central operational environment where investigators interact with AI-powered investigation tools.

Rather than switching between multiple modules, investigators perform all core investigative tasks within a unified workspace that combines complaint information, evidence, AI analysis, graph intelligence, and investigation notes.

---

## Workspace Objectives

- Centralize investigation activities
- Reduce context switching
- Accelerate evidence analysis
- Improve AI-assisted decision making
- Maintain complete auditability

---

## Workspace Layout

```text
------------------------------------------------------------

Navigation

------------------------------------------------------------

Case Details

Citizen Information

AI Summary

------------------------------------------------------------

Evidence

Graph Intelligence

Timeline

------------------------------------------------------------

AI Recommendations

Notes

Tasks

------------------------------------------------------------
```

---

# 12. AI Case Summary

Immediately after opening a case, investigators receive an automatically generated summary.

The AI summarizes:

- Incident Overview
- Fraud Category
- Estimated Financial Loss
- Number of Evidence Files
- Similar Complaints
- Connected Entities
- Overall Risk Score
- Recommended Next Actions

---

## Example

```text
Case Summary

Category:
UPI Fraud

Estimated Loss:
₹75,000

Evidence:
6 Files

Related Complaints:
4

Connected Entities:
11

Risk Score:
91 (Critical)

Recommended Action:

Freeze Account

Contact Receiving Bank

Request Transaction Trail
```

The summary links directly to supporting evidence and can be refreshed after new information is added.

---

# 13. Investigation Timeline Workspace

Every investigative action is displayed chronologically.

Timeline events include:

- Complaint Submission
- Officer Assignment
- Evidence Upload
- AI Analysis
- Entity Extraction
- Graph Updates
- Investigation Notes
- Report Generation
- Case Closure

---

## Timeline Workflow

```text
Complaint

↓

Evidence Uploaded

↓

OCR Completed

↓

Entities Extracted

↓

Fraud Analysis

↓

Officer Notes

↓

Recommendations

↓

Closure
```

Each event records:

- Timestamp
- User
- Description
- Related Documents
- Audit Reference

---

# 14. Evidence Management

Evidence management ensures secure handling of all digital artifacts.

---

## Supported Evidence

### Images

- Screenshots
- Photographs
- Scanned Documents

---

### Documents

- PDF
- DOCX
- TXT

---

### Audio

- Call Recordings
- Voice Messages

---

### Video

- Screen Recordings
- CCTV Clips

---

### Digital Records

- Bank Statements
- Chat Exports
- Email Archives
- Browser Logs

---

# 15. Evidence Viewer

Each evidence item can be previewed directly within the dashboard.

Supported viewers include:

- Image Viewer
- PDF Viewer
- Audio Player
- Video Player
- Text Viewer

Investigators can:

- Zoom
- Rotate
- Annotate
- Highlight
- Download (subject to permissions)
- Compare versions

---

# 16. Chain of Custody

Every evidence item maintains a complete chain of custody.

Recorded information includes:

- Evidence ID
- Uploaded By
- Upload Time
- SHA-256 Hash
- Current Status
- Access History
- Modifications
- Verification Status

---

## Chain of Custody Workflow

```text
Upload

↓

Hash Generated

↓

Stored

↓

Access Logged

↓

Reviewed

↓

Archived
```

This ensures evidentiary integrity and legal admissibility.

---

# 17. OCR Review Workspace

OCR results are presented alongside the original document.

Layout

```text
Original Image

|

Extracted Text

|

Confidence Score

|

Corrections
```

Investigators may:

- Correct OCR output
- Accept OCR
- Re-run OCR
- Compare OCR versions

Corrections are versioned and attributed to the reviewing officer.

---

# 18. Metadata Intelligence

Metadata extracted from evidence is displayed in structured form.

Examples:

### Images

- Resolution
- Camera Model
- GPS Coordinates
- Creation Date

---

### Documents

- Author
- Creation Date
- Modification Date
- Application

---

### Audio

- Duration
- Codec
- Sample Rate

---

### Video

- Resolution
- FPS
- Duration
- Codec

Metadata assists investigators in establishing authenticity and identifying anomalies.

---

# 19. Entity Intelligence

The Entity Intelligence module aggregates all extracted entities associated with a case.

Supported entity types include:

- Person
- Phone Number
- Email Address
- Bank Account
- UPI ID
- Credit Card
- Device ID
- IMEI
- IP Address
- Domain
- URL
- Cryptocurrency Wallet
- Social Media Handle
- Transaction ID

---

## Entity Table

| Entity | Type | Confidence | Source |
|----------|------|------------|--------|
| Rahul Sharma | Person | 98% | OCR |
| 9876543210 | Phone | 100% | Complaint |
| abc@upi | UPI | 99% | Screenshot |

Each entity links to all associated evidence and related cases.

---

# 20. Entity Resolution Workspace

The AI identifies duplicate or related entities.

Example

```text
Rahul Sharma

R. Sharma

Rahul S.
```

↓

Suggested Merge

↓

Officer Review

↓

Approved

↓

Graph Updated

Investigators retain final authority over entity merges.

---

# 21. Graph Intelligence Dashboard

The Graph Dashboard visualizes relationships between entities.

Node types include:

- Citizens
- Suspects
- Devices
- Accounts
- UPI IDs
- Phone Numbers
- Emails
- Complaints
- Evidence

---

## Relationship Types

- OWNS
- TRANSFERRED_TO
- CONTACTED
- USED_BY
- REGISTERED_WITH
- ASSOCIATED_WITH
- REPORTED_IN

---

## Graph Features

- Zoom
- Pan
- Search
- Filter
- Community Highlighting
- Risk Coloring
- Expand/Collapse Nodes
- Export Graph

---

# 22. Fraud Ring Detection

The Graph Agent automatically identifies suspicious communities.

Displayed information:

- Community ID
- Number of Members
- Connected Complaints
- Shared Devices
- Shared Accounts
- Overall Risk

---

Example

```text
Fraud Ring #12

Members:
18

Complaints:
46

Shared UPI IDs:
7

Risk:
Critical
```

---

# 23. Similar Case Discovery

The RAG Agent identifies investigations with semantic similarity.

Similarity factors include:

- Complaint Description
- Fraud Pattern
- Shared Entities
- Financial Indicators
- Investigation Notes
- OCR Content

---

Displayed information:

- Similarity Score
- Complaint Number
- Fraud Type
- Resolution Status
- Assigned Officer

Investigators can open similar cases for comparison.

---

# 24. Risk Assessment Dashboard

The Risk Dashboard combines outputs from multiple AI agents.

Contributing factors include:

- Fraud Probability
- Graph Connectivity
- Historical Complaints
- Financial Exposure
- AI Confidence
- Community Membership

---

## Risk Visualization

```text
Risk Score

91 / 100

█████████████

Critical
```

Trend charts illustrate how risk evolves as the investigation progresses.

---

# 25. AI Recommendation Panel

The Recommendation Agent proposes investigative actions.

Examples:

- Freeze Account
- Contact Payment Gateway
- Notify CERT-In
- Link Related Complaint
- Request Additional Evidence
- Escalate Investigation
- Issue Preservation Request

---

Each recommendation displays:

- Priority
- Confidence
- Supporting Evidence
- Related Entities
- Legal References

Investigators may:

- Accept
- Reject
- Defer
- Add Notes

---

# 26. Explainability Panel

Every AI recommendation is accompanied by a detailed explanation.

Example

```text
Recommendation

Freeze Account

Reason

Linked to

5 confirmed fraud complaints

Confidence

97%

Evidence

Transaction Records

Shared Device

Shared UPI

Graph Analysis
```

The Explainability Panel also displays:

- Feature importance
- Graph contribution
- Retrieval sources
- Confidence score
- Model version

This ensures investigators understand why a recommendation was generated.

---

# 27. Investigation Notes

Investigators maintain structured case notes.

Supported note types:

- Observation
- Interview
- Evidence Review
- AI Review
- Supervisor Comment
- Action Item

Features include:

- Rich text editor
- Attachments
- Mentions
- Version history
- Search

---

# 28. Task Management

Investigators can create and assign tasks.

Example tasks:

- Verify Bank Records
- Contact Victim
- Review CCTV
- Analyze Device
- Request ISP Logs

Task fields include:

- Title
- Description
- Priority
- Due Date
- Assigned Officer
- Status

---

# 29. Collaboration Workspace

Multiple officers can collaborate on complex investigations.

Features include:

- Shared Notes
- Internal Comments
- Task Assignment
- Case Mentions
- Activity Feed
- Supervisor Feedback

All collaborative actions are recorded within the audit log.

---

# 30. Investigation Workspace Summary

The AI Investigation Workspace integrates case management, evidence intelligence, graph analytics, and explainable AI into a unified environment.

### Key Capabilities

- AI-generated case summaries
- Comprehensive investigation timelines
- Secure evidence management
- Chain of custody tracking
- OCR review and correction
- Metadata intelligence
- Entity extraction and resolution
- Interactive graph visualization
- Fraud ring detection
- Similar case discovery
- Risk assessment dashboard
- Explainable AI recommendations
- Structured investigation notes
- Collaborative task management

By combining these capabilities within a single interface, the Police Dashboard enables investigators to conduct faster, more informed, and evidence-driven investigations while preserving transparency, accountability, and human oversight.

---


---

# 31. AI Investigation Assistant

## 31.1 Overview

The AI Investigation Assistant acts as an intelligent co-investigator, helping officers analyze evidence, retrieve relevant information, summarize investigations, and recommend next steps.

Unlike generic chatbots, the assistant operates exclusively within the scope of the current investigation and relies on the **Retrieval-Augmented Generation (RAG)** pipeline and the **Agentic AI Framework**.

---

## Capabilities

The assistant can:

- Summarize investigations
- Explain fraud patterns
- Identify connected suspects
- Search previous investigations
- Recommend investigative actions
- Explain AI recommendations
- Generate investigation timelines
- Answer legal and procedural questions
- Retrieve relevant SOPs
- Compare similar cases

---

## Example Queries

```
Summarize this case.

Identify all connected UPI IDs.

Show similar fraud cases.

Why is the risk score so high?

Generate investigation summary.

Recommend next actions.

Explain this graph.

Show evidence mentioning this phone number.
```

---

## AI Workflow

```text
Officer Query

↓

AI Orchestrator

↓

RAG Retrieval

↓

Graph Retrieval

↓

Context Builder

↓

LLM

↓

Explainability Agent

↓

Response
```

Every answer includes citations to supporting evidence and investigation artifacts.

---

# 32. Global Intelligence Search

The Global Search feature enables investigators to search across all authorized datasets from a single interface.

---

## Search Categories

- Complaints
- Citizens
- Suspects
- Evidence
- OCR Text
- Audio Transcripts
- Reports
- Investigation Notes
- Phone Numbers
- Emails
- UPI IDs
- Bank Accounts
- Devices
- IP Addresses
- URLs
- Domains

---

## Search Modes

### Keyword Search

Uses PostgreSQL Full Text Search.

---

### Semantic Search

Uses ChromaDB embeddings.

---

### Graph Search

Uses NetworkX relationship traversal.

---

### Hybrid Search

Combines all search strategies and ranks results based on relevance.

---

## Search Filters

- Date Range
- Fraud Type
- District
- State
- Officer
- Risk Level
- Complaint Status
- Entity Type
- Evidence Type

---

# 33. Advanced Investigation Search

Investigators can build complex queries.

Examples

```text
UPI Fraud

AND

Risk > 80

AND

Shared Device

AND

Last 30 Days
```

---

```text
Phone Number

+

Bank Account

+

Resolved Cases

+

Critical Risk
```

Saved searches can be reused and shared within authorized teams.

---

# 34. Investigation Analytics Dashboard

The dashboard provides real-time operational analytics.

---

## Complaint Analytics

- Total Complaints
- Open Cases
- Closed Cases
- Average Resolution Time
- Complaint Growth
- Fraud Categories

---

## Investigation Analytics

- Cases per Investigator
- Investigation Duration
- Pending Reviews
- High Priority Cases
- Escalated Cases

---

## AI Analytics

- AI Recommendations Generated
- Recommendation Acceptance Rate
- Average AI Confidence
- Fraud Detection Accuracy
- Similar Case Retrieval Success

---

## Evidence Analytics

- Uploaded Files
- OCR Success Rate
- Audio Processing Statistics
- Metadata Extraction Rate

---

# 35. Fraud Intelligence Dashboard

The Fraud Intelligence Dashboard provides strategic insights into cybercrime patterns.

---

## Key Metrics

- Active Fraud Rings
- Connected Devices
- Shared UPI IDs
- High-Risk Accounts
- Frequently Used IP Addresses
- Emerging Scam Trends

---

## Trend Analysis

Visualizations include:

- Complaint Trends
- Fraud Category Distribution
- Geographic Heatmaps
- Time-Series Analysis
- Financial Loss Trends

---

# 36. Department Performance Dashboard

Supervisors monitor operational efficiency through department-wide analytics.

---

## Metrics

- Cases Assigned
- Cases Completed
- Average Investigation Time
- Officer Workload
- AI Usage
- Evidence Processing Time
- Citizen Response Time

---

## Performance Indicators

| Indicator | Description |
|-----------|-------------|
| Investigation Efficiency | Cases resolved per officer |
| SLA Compliance | Timely completion of investigations |
| AI Utilization | Adoption of AI recommendations |
| Workload Balance | Distribution of active cases |

---

# 37. Supervisor Workspace

The Supervisor Workspace supports oversight and quality assurance.

---

## Responsibilities

- Assign investigators
- Reassign cases
- Approve closures
- Review recommendations
- Monitor workloads
- Escalate investigations
- Review departmental performance

---

## Approval Workflow

```text
Investigator

↓

Submit Closure

↓

Supervisor Review

↓

Approve

↓

Case Closed
```

---

## Case Escalation

Cases may be escalated when:

- High financial loss
- Organized fraud suspected
- Multi-state involvement
- National security implications
- Cross-border transactions

Escalation history becomes part of the investigation record.

---

# 38. Report Generation

The Report Generation module creates standardized investigation reports.

---

## Supported Reports

- Investigation Summary
- Evidence Summary
- Entity Intelligence Report
- Fraud Network Report
- Risk Assessment Report
- Executive Summary
- AI Recommendation Report
- Case Closure Report

---

## Report Workflow

```text
Investigation Data

↓

Evidence

↓

AI Summary

↓

Template

↓

PDF

↓

Officer Review

↓

Export
```

---

## Export Formats

- PDF
- DOCX
- CSV
- JSON

Export permissions are controlled by RBAC policies.

---

# 39. Audit & Compliance

Every operational activity is recorded in immutable audit logs.

---

## Logged Activities

- Login
- Logout
- Complaint Access
- Evidence Access
- AI Queries
- Graph Exploration
- Report Generation
- User Management
- Configuration Changes
- Data Export

---

## Audit Record

```text
Timestamp

User

Action

Target Resource

IP Address

Outcome
```

Audit records support internal reviews and regulatory compliance.

---

# 40. Notification & Alert Center

Investigators receive actionable alerts through a centralized notification system.

---

## Notification Types

### Investigation Alerts

- New Assignment
- Case Escalation
- Evidence Uploaded
- Citizen Response

---

### AI Alerts

- High-Risk Detection
- Fraud Ring Identified
- Similar Case Found
- Low Confidence Warning

---

### System Alerts

- Service Degradation
- Storage Capacity
- Backup Failure
- Security Events

Notifications are prioritized by severity.

---

# 41. Security Operations

The dashboard incorporates security monitoring features.

---

## Security Features

- Active Session Monitoring
- Login History
- Failed Login Detection
- Device Tracking
- Suspicious Activity Alerts
- Access Revocation
- Password Expiry Notifications

---

## Administrative Controls

Administrators may:

- Disable Accounts
- Force Password Reset
- Terminate Sessions
- Lock Investigations
- Review Security Logs

---

# 42. Dashboard Personalization

Each investigator can customize the interface.

Supported preferences include:

- Theme (Light/Dark)
- Dashboard Widgets
- Default Landing Page
- Notification Preferences
- Language
- Date & Time Format

Personalization settings are stored within the user profile.

---

# 43. Performance Targets

| Feature | Target |
|----------|---------|
| Dashboard Load | < 2 Seconds |
| Global Search | < 1 Second |
| Complaint Retrieval | < 1 Second |
| Graph Rendering | < 3 Seconds |
| AI Assistant Response | < 6 Seconds |
| Report Generation | < 10 Seconds |
| Analytics Refresh | < 5 Seconds |

Performance targets are monitored continuously through system observability tools.

---

# 44. Accessibility

The Police Dashboard complies with WCAG 2.1 AA guidelines.

Features include:

- Keyboard Navigation
- High Contrast Mode
- Screen Reader Support
- Adjustable Font Sizes
- Focus Indicators
- Accessible Forms
- Descriptive Icons
- Color-Blind Friendly Charts

Accessibility ensures usability across diverse operational environments.

---

# 45. Future Enhancements

The dashboard architecture supports future capabilities.

### Phase 2

- Real-time collaborative investigations
- Live graph synchronization
- Geospatial crime intelligence
- AI-generated investigation timelines

---

### Phase 3

- Vision-Language Models for evidence understanding
- Automatic fraud modus operandi detection
- Predictive case prioritization
- Multilingual AI investigation assistant

---

### Phase 4

- Cross-agency intelligence federation
- Autonomous multi-agent investigation planning
- Federated AI learning
- National cyber threat intelligence integration

---

# 46. Police Dashboard Architecture

```text
                      Police Dashboard

                              │

                              ▼

                    Authentication Gateway

                              │

                              ▼

                      FastAPI Backend

                              │

      ┌───────────────┬──────────────┬──────────────┐

      ▼               ▼              ▼              ▼

 Investigation   Evidence      Notification     AI Services

    Service       Service          Service

      │               │              │              │

      └───────────────┼──────────────┴──────────────┘

                      ▼

                AI Orchestrator

                      │

      ┌───────────────┬──────────────┬──────────────┐

      ▼               ▼              ▼              ▼

 OCR Agent     Graph Agent     RAG Agent     Fraud Agent

                      │

                      ▼

PostgreSQL • ChromaDB • NetworkX • MinIO • Ollama
```

---

# 47. Police Dashboard Summary

The SentinelAI Police Dashboard provides investigators with an integrated operational environment that combines case management, evidence intelligence, graph analytics, explainable AI, and organizational oversight.

### Core Capabilities

- Comprehensive investigation workspace
- AI-powered investigation assistant
- Hybrid global intelligence search
- Interactive graph intelligence
- Entity extraction and resolution
- Fraud ring detection
- Similar case discovery
- Explainable AI recommendations
- Secure evidence management
- Department and performance analytics
- Supervisor approval workflows
- Automated report generation
- Immutable audit logging
- Operational security monitoring
- Role-based access control
- Accessibility and personalization

The dashboard transforms cybercrime investigations from a collection of isolated activities into a coordinated, AI-assisted investigative workflow. By integrating advanced analytics, agentic AI, and explainable decision support into a single platform, SentinelAI empowers investigators to resolve cases more efficiently while maintaining transparency, accountability, and human control over every critical decision.

---

# End of 07_Police_Dashboard.md

This document defines the complete operational specification of the Police Dashboard, including investigation workflows, AI-assisted analysis, evidence intelligence, graph analytics, reporting, supervision, security, analytics, and user experience. Together with the Citizen Portal, it forms the primary interaction layer of the SentinelAI platform.