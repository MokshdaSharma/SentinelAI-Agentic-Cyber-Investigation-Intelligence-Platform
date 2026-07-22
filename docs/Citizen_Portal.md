# 1. Citizen Portal Overview

## 1.1 Introduction

The Citizen Portal is the public-facing component of SentinelAI that enables citizens to securely report cybercrime incidents, submit digital evidence, track investigation progress, communicate with investigators, and receive AI-assisted guidance.

Unlike traditional complaint systems that only collect forms, SentinelAI provides an intelligent and interactive experience that simplifies complaint filing while improving the quality of information received by investigators.

The portal is designed to be intuitive, secure, multilingual, mobile-responsive, and accessible to users with varying levels of technical expertise.

---

# 2. Objectives

The Citizen Portal has the following objectives:

- Simplify cybercrime reporting.
- Reduce incomplete complaint submissions.
- Assist users using AI during complaint filing.
- Enable secure digital evidence uploads.
- Improve communication between citizens and investigators.
- Provide real-time complaint tracking.
- Increase transparency in investigation progress.
- Protect citizen privacy and sensitive information.
- Support multiple Indian languages.
- Operate efficiently on desktop and mobile devices.

---

# 3. User Personas

The portal is intended for a diverse range of users.

### Primary Personas

• General Citizens

Individuals reporting cybercrime incidents.

---

• Senior Citizens

Users requiring simplified interfaces and accessibility features.

---

• Students

Victims of online fraud, cyberbullying, identity theft, and phishing.

---

• Small Business Owners

Reporting financial fraud or digital attacks affecting their businesses.

---

• Corporate Representatives

Authorized personnel reporting incidents on behalf of organizations.

---

# 4. Functional Requirements

The Citizen Portal shall support:

### Account Management

- Registration
- Login
- Password Reset
- Profile Management
- Two-Factor Authentication

---

### Complaint Management

- Create Complaint
- Edit Draft Complaint
- Submit Complaint
- Upload Evidence
- AI-Assisted Complaint Writing
- Save Draft
- Complaint History

---

### Investigation Tracking

- View Complaint Status
- Timeline View
- Assigned Officer Information (when permissible)
- Investigation Updates

---

### Communication

- Secure Messaging
- Notification Center
- Additional Information Requests
- Evidence Resubmission

---

### AI Services

- Complaint Assistant
- AI Guidance
- Frequently Asked Questions
- Cyber Safety Tips

---

# 5. Non-Functional Requirements

| Category | Requirement |
|-----------|-------------|
| Availability | 99.5% |
| Authentication | JWT |
| Encryption | TLS |
| Mobile Responsive | Yes |
| Offline Draft Saving | Supported |
| Accessibility | WCAG 2.1 AA |
| Average Response Time | <2 seconds |
| Maximum Upload Size | Configurable |
| Supported Browsers | Chrome, Edge, Firefox, Safari |

---

# 6. Citizen Journey

The overall user journey is shown below.

```text
Home Page

↓

Register / Login

↓

Dashboard

↓

Create Complaint

↓

AI Complaint Assistant

↓

Upload Evidence

↓

Review

↓

Submit

↓

Receive Complaint ID

↓

Track Investigation

↓

Receive Updates

↓

View Final Resolution
```

---

# 7. Portal Architecture

```text
React Frontend

↓

Citizen Portal

↓

FastAPI Gateway

↓

Authentication

↓

Complaint Service

↓

Evidence Service

↓

Notification Service

↓

AI Services

↓

Database Layer
```

The portal communicates only through authenticated REST APIs exposed by the backend.

---

# 8. Authentication & Registration

Citizens can register using:

- Email Address
- Mobile Number

---

Registration process:

```text
Registration

↓

Email / Mobile Verification

↓

Create Password

↓

Profile Completion

↓

Account Activated
```

---

Supported authentication methods:

- Email + Password
- Mobile OTP (Future)
- Two-Factor Authentication
- Remember Device

---

Password requirements:

- Minimum 8 characters
- Uppercase letter
- Lowercase letter
- Number
- Special character

Passwords are securely hashed using Argon2id before storage.

---

# 9. Citizen Dashboard

After successful login, users are redirected to a personalized dashboard.

The dashboard provides:

- Welcome Card
- Active Complaints
- Complaint Statistics
- Recent Notifications
- Investigation Updates
- Cyber Safety Alerts
- Quick Actions

Quick Actions include:

- File New Complaint
- Upload Additional Evidence
- Continue Draft
- Contact Support

---

Dashboard Layout

```text
----------------------------------------------------

Navigation

----------------------------------------------------

Welcome

Statistics

Notifications

----------------------------------------------------

Quick Actions

Complaint List

----------------------------------------------------

Safety Tips

----------------------------------------------------
```


---

# 10. Complaint Registration Module

## 10.1 Overview

The Complaint Registration Module is the primary feature of the Citizen Portal. It enables citizens to report cybercrime incidents through an intelligent, guided, and structured workflow.

Rather than presenting users with a long static form, SentinelAI uses a **multi-step complaint wizard** enhanced with AI assistance to improve completeness, accuracy, and consistency.

Objectives include:

- Simplify complaint filing
- Reduce incomplete submissions
- Improve data quality
- Minimize investigator follow-up
- Increase successful case registration

---

## 10.2 Complaint Registration Workflow

```text
Start Complaint

↓

Incident Category

↓

Incident Details

↓

Victim Information

↓

Suspect Information (Optional)

↓

Financial Information

↓

Evidence Upload

↓

AI Review

↓

Citizen Confirmation

↓

Complaint Submission

↓

Complaint ID Generated
```

---

# 11. Multi-Step Complaint Wizard

The complaint wizard divides the reporting process into logical sections.

| Step | Description |
|--------|-------------|
| 1 | Select Incident Type |
| 2 | Enter Incident Details |
| 3 | Victim Information |
| 4 | Suspect Information |
| 5 | Financial Information |
| 6 | Upload Evidence |
| 7 | AI Review |
| 8 | Final Confirmation |
| 9 | Submit Complaint |

Progress indicators help users understand their completion status.

---

# 12. Incident Category Selection

The first step allows citizens to classify the cybercrime.

Supported categories include:

### Financial Fraud

- UPI Fraud
- Credit Card Fraud
- Internet Banking Fraud
- Loan Scam
- Investment Scam
- Cryptocurrency Scam

---

### Identity Crimes

- Identity Theft
- Aadhaar Misuse
- PAN Misuse
- Account Takeover

---

### Social Media Crimes

- Fake Profiles
- Cyber Bullying
- Online Harassment
- Impersonation

---

### Communication Crimes

- Phishing
- Vishing
- Smishing
- Email Fraud

---

### E-Commerce Crimes

- Fake Seller
- Non-delivery
- Counterfeit Products

---

### Other

- Malware
- Ransomware
- Hacking
- Data Breach
- Other Cybercrime

Selecting a category dynamically adapts subsequent form fields.

---

# 13. Incident Details

Citizens provide core information about the incident.

Required fields include:

- Incident Title
- Incident Description
- Date of Incident
- Time of Incident
- Location (if applicable)
- Estimated Financial Loss
- Incident Platform
- Website / Application
- Reference Number (if available)

---

## Character Limits

| Field | Limit |
|--------|---------|
| Title | 150 Characters |
| Description | 5000 Characters |

---

## Validation Rules

- Required field validation
- Date validation
- Duplicate complaint detection
- Invalid URL detection
- Invalid phone number detection

---

# 14. Victim Information

Victim information may be automatically populated from the user's profile.

Editable fields include:

- Full Name
- Mobile Number
- Email Address
- Address
- State
- District
- Preferred Communication Method

Sensitive information is masked where appropriate and encrypted during transmission.

---

# 15. Suspect Information

Providing suspect information is optional but encouraged.

Supported fields include:

- Suspect Name
- Mobile Number
- Email
- UPI ID
- Bank Account
- Wallet ID
- Social Media Profile
- Website
- IP Address
- Device Information

The portal validates formats in real time to reduce entry errors.

---

# 16. Financial Information

If the complaint involves financial fraud, additional information is requested.

Fields include:

- Transaction Amount
- Currency
- Transaction Date
- Transaction ID
- UPI ID
- Bank Name
- IFSC Code
- Account Number (masked after submission)
- Wallet Provider
- Payment Gateway
- Merchant Name

The portal performs format validation and highlights missing mandatory fields.

---

# 17. AI Complaint Assistant

## Overview

The AI Complaint Assistant guides citizens while preparing complaints.

Rather than generating complaints automatically, the assistant helps users produce clear, structured, and complete descriptions.

The assistant reduces ambiguity and improves investigation quality.

---

## Capabilities

- Rewrite poorly written descriptions
- Improve grammar
- Organize events chronologically
- Detect missing information
- Suggest additional details
- Translate between supported languages
- Explain legal terminology
- Answer filing-related questions

---

## Example Workflow

Citizen enters:

> "Money gone after clicking link."

↓

AI suggests:

> "It appears that you clicked a fraudulent link and subsequently experienced an unauthorized financial transaction. Please provide the transaction amount, transaction ID, date, and the platform where the link was received."

The citizen reviews and accepts or edits the suggestion before submission.

---

# 18. AI Completeness Checker

Before submission, the AI evaluates whether sufficient information has been provided.

Checks include:

- Missing dates
- Missing financial details
- Missing evidence
- Missing transaction IDs
- Missing communication records
- Incomplete descriptions

---

## Completeness Score

```text
Complaint

↓

AI Analysis

↓

Information Coverage

↓

Completeness Score

↓

Recommendations
```

Example:

```text
Complaint Completeness

84%

Missing Information

• Bank Name

• Transaction ID

• Screenshot of Payment
```

---

# 19. Fraud Category Prediction

Using NLP and classification models, the AI predicts the most likely fraud category.

Example:

Citizen selects:

```
Other
```

AI predicts:

```
UPI Fraud

Confidence

96%
```

The citizen can accept or reject the suggestion.

---

# 20. Duplicate Complaint Detection

Before creating a new complaint, the system checks for similar existing complaints.

Comparison factors include:

- Incident description
- Transaction ID
- Phone number
- UPI ID
- Email
- Evidence similarity

---

## Possible Outcomes

- No duplicate detected
- Potential duplicate found
- Existing complaint already registered

When duplicates are identified, users may continue or link to an existing complaint if appropriate.

---

# 21. Evidence Upload Module

Citizens can upload supporting digital evidence.

Supported file types include:

### Images

- JPG
- PNG
- JPEG
- TIFF

---

### Documents

- PDF
- DOCX
- TXT

---

### Audio

- MP3
- WAV
- AAC

---

### Video

- MP4
- MOV

---

### Archives

- ZIP

Maximum upload size is configurable by administrators.

---

# 22. Evidence Upload Workflow

```text
Select File

↓

Client Validation

↓

Virus Scan

↓

Secure Upload

↓

Metadata Extraction

↓

OCR / Speech Processing

↓

Evidence Stored

↓

Upload Confirmation
```

Uploads occur over encrypted HTTPS connections.

---

# 23. AI Evidence Analysis

Immediately after upload, the AI performs preliminary analysis.

Examples include:

### Images

- OCR
- QR Code Detection
- Text Extraction
- Metadata Extraction

---

### Documents

- OCR (if scanned)
- Table Detection
- Keyword Extraction

---

### Audio

- Speech-to-Text
- Language Detection
- Keyword Identification

---

### Video

- Key Frame Extraction (Future)
- Speech Processing (Future)

The extracted information is displayed for citizen verification.

---

# 24. OCR Preview

For uploaded images and scanned documents, extracted text is presented before submission.

Example:

```text
Uploaded Screenshot

↓

OCR

↓

Extracted Text

↓

Citizen Verification

↓

Correction (Optional)

↓

Save
```

Allowing corrections improves OCR accuracy and future AI performance.

---

# 25. Automatic Metadata Extraction

The portal extracts metadata where available.

Examples:

- File Name
- File Size
- MIME Type
- Creation Date
- Camera Model
- GPS Coordinates (if present)
- Resolution
- Duration (audio/video)

Metadata is stored alongside evidence for investigative purposes.

---

# 26. Draft Management

Users can save incomplete complaints.

Draft features include:

- Automatic periodic saving
- Manual save
- Resume later
- Edit drafts
- Delete drafts

Drafts remain accessible only to the authenticated user.

---

# 27. Submission Review

Before submission, a review screen summarizes all entered information.

Displayed sections:

- Incident Details
- Victim Information
- Suspect Information
- Financial Details
- Uploaded Evidence
- AI Suggestions
- Completeness Score

Citizens may edit any section before final submission.

---

# 28. Complaint Submission

Upon confirmation:

```text
Validate

↓

Generate Complaint Number

↓

Store Complaint

↓

Store Evidence

↓

Trigger AI Pipeline

↓

Send Notifications

↓

Display Confirmation
```

The complaint is then available in the Police Dashboard for assignment and investigation.

---

# 29. Submission Confirmation

After successful submission, the citizen receives:

- Complaint ID
- Submission Timestamp
- Complaint Summary
- Tracking Link
- Estimated Initial Review Time
- Downloadable Acknowledgement Receipt

Notifications are sent via the user's preferred communication channel.

---

# 30. Complaint Registration Summary

The Complaint Registration Module combines structured forms, AI assistance, and automated validation to create a seamless reporting experience.

### Key Features

- Guided multi-step complaint wizard
- Dynamic forms based on incident type
- AI-assisted complaint writing
- Completeness scoring
- Fraud category prediction
- Duplicate complaint detection
- Secure evidence upload
- OCR preview and correction
- Metadata extraction
- Draft management
- Comprehensive review before submission
- Instant complaint acknowledgement

By integrating AI directly into the reporting workflow, SentinelAI improves complaint quality, reduces investigator workload, and enhances the overall citizen experience without compromising transparency or user control.

---

---

# 31. Case Tracking Dashboard

## 31.1 Overview

Once a complaint has been submitted, citizens can monitor its progress through the **Case Tracking Dashboard**.

The dashboard provides real-time visibility into the investigation while ensuring that confidential investigative information is never exposed.

Its objectives are to:

- Improve transparency
- Reduce unnecessary support calls
- Increase citizen confidence
- Provide timely investigation updates

---

## Dashboard Components

- Complaint Summary
- Current Status
- Timeline
- Assigned Department
- Recent Updates
- Pending Actions
- Evidence History
- Secure Messages
- Download Center

---

## Dashboard Layout

```text
---------------------------------------------------------

Navigation Bar

---------------------------------------------------------

Complaint Summary

Current Status

Timeline

---------------------------------------------------------

Recent Updates

Officer Messages

Citizen Actions

---------------------------------------------------------

Evidence History

Downloads

---------------------------------------------------------
```

---

# 32. Complaint Status Management

Each complaint progresses through predefined investigation stages.

## Standard Workflow

```text
Submitted

↓

Initial Review

↓

Verification

↓

Assigned

↓

Investigation

↓

Evidence Collection

↓

AI Analysis

↓

Resolution

↓

Closed
```

---

## Status Definitions

| Status | Description |
|----------|-------------|
| Draft | Complaint not yet submitted |
| Submitted | Successfully registered |
| Under Review | Preliminary verification in progress |
| Assigned | Officer assigned |
| Investigation | Active investigation |
| Awaiting Citizen Response | Additional information requested |
| Resolved | Investigation completed |
| Closed | Case officially closed |
| Reopened | Investigation resumed |

---

## Status Indicators

Each status includes:

- Timestamp
- Responsible Department
- Estimated Next Step
- Progress Percentage

---

# 33. Investigation Timeline

The timeline presents investigation activities chronologically.

Example

```text
21 Jul

Complaint Submitted

↓

22 Jul

Complaint Verified

↓

23 Jul

Officer Assigned

↓

25 Jul

Evidence Reviewed

↓

28 Jul

Additional Information Requested

↓

30 Jul

Investigation Completed
```

Every timeline event contains:

- Event Title
- Date
- Time
- Description
- Supporting Documents (if available)

---

# 34. Investigation Updates

Citizens receive summarized updates whenever meaningful progress occurs.

Examples:

- Complaint accepted
- Officer assigned
- Evidence reviewed
- Additional documents requested
- Investigation completed
- Case resolved

Sensitive operational details remain hidden to preserve investigative integrity.

---

# 35. Secure Messaging Center

## Overview

The Messaging Center enables secure communication between citizens and authorized investigators.

All conversations remain associated with the complaint record.

---

## Supported Features

- Text Messages
- File Attachments
- Evidence Requests
- Clarification Requests
- Reply History
- Read Receipts

---

## Workflow

```text
Officer Message

↓

Citizen Notification

↓

Citizen Reply

↓

Officer Review

↓

Conversation Stored
```

---

## Security Features

- End-to-end TLS encryption
- Immutable audit logs
- Malware scanning for attachments
- Role-based access control
- Message integrity validation

---

# 36. Additional Information Requests

Investigators may request supplementary information.

Examples include:

- Additional screenshots
- Transaction receipt
- Bank statement
- Identity proof
- Audio recordings
- Device logs

The citizen receives:

- Requested items
- Submission deadline (if applicable)
- Priority level
- Upload link

---

## Submission Workflow

```text
Notification

↓

Citizen Opens Request

↓

Uploads Information

↓

Validation

↓

Evidence Stored

↓

Investigator Notified
```

---

# 37. Notification Center

The Notification Center consolidates all important updates.

---

## Notification Categories

### Complaint Updates

- Complaint submitted
- Complaint assigned
- Investigation progress
- Resolution

---

### Evidence Notifications

- Evidence accepted
- Additional evidence requested
- Upload completed

---

### Security Notifications

- Login detected
- Password changed
- New device login
- Profile updated

---

### System Notifications

- Maintenance
- Service updates
- Cyber safety advisories

---

## Notification Delivery Channels

- In-App
- Email
- SMS (Future)
- Push Notifications (Future)

---

# 38. AI Investigation Assistant

## Overview

The AI Investigation Assistant helps citizens understand investigation procedures without revealing confidential information.

It provides guidance on:

- Complaint status
- Next steps
- Required documentation
- Cyber safety practices
- Frequently asked questions

---

## Example Questions

- What happens after complaint verification?
- Why was additional evidence requested?
- How can I upload more documents?
- What is the expected investigation timeline?
- How can I protect myself from similar fraud?

---

## Limitations

The assistant does **not** disclose:

- Suspect identities
- Internal investigation strategies
- Officer remarks
- Confidential evidence
- Intelligence reports

---

# 39. Download Center

Citizens can download official documents related to their complaint.

Available downloads include:

- Complaint Acknowledgement
- Complaint Summary
- Submitted Evidence List
- Investigation Closure Report (if permitted)
- Resolution Letter

---

## Download Security

- Secure download URLs
- Authorization checks
- Expiring download links
- Watermarked documents (where applicable)

---

# 40. Complaint History

The portal maintains a complete history of citizen complaints.

Displayed information:

- Complaint ID
- Incident Category
- Submission Date
- Current Status
- Resolution Date
- Last Updated

Search and filtering options include:

- Date Range
- Complaint Category
- Status
- Complaint Number

---

# 41. Profile Management

Citizens can manage their account information.

---

## Personal Information

- Name
- Mobile Number
- Email
- Address
- State
- District
- Preferred Language

---

## Communication Preferences

- Email Notifications
- SMS Notifications
- Push Notifications
- Security Alerts

---

## Account Security

- Change Password
- Two-Factor Authentication
- Active Sessions
- Login History
- Trusted Devices

---

# 42. Privacy Controls

Citizens maintain control over personal information.

Available controls:

- Download personal data
- Manage notification preferences
- View consent history
- Review evidence access logs
- Delete saved drafts
- Request account deactivation (subject to legal requirements)

---

# 43. Accessibility

SentinelAI follows **WCAG 2.1 AA** accessibility guidelines.

Features include:

- Keyboard navigation
- Screen reader compatibility
- High-contrast mode
- Adjustable font sizes
- Accessible color palette
- Clear error messages
- Descriptive form labels
- Focus indicators

These features improve usability for individuals with visual, auditory, or motor impairments.

---

# 44. Mobile-First User Experience

The Citizen Portal is designed with a mobile-first approach.

Responsive features include:

- Adaptive layouts
- Touch-friendly controls
- Optimized forms
- Progressive image uploads
- Low-bandwidth mode
- Auto-save on unstable networks

---

## Mobile Navigation

```text
Home

↓

Dashboard

↓

Complaints

↓

Notifications

↓

Profile
```

The interface remains fully functional across smartphones, tablets, and desktop browsers.

---

# 45. Security & Privacy

The Citizen Portal incorporates multiple layers of security.

### Authentication

- JWT
- Two-Factor Authentication
- Session Timeout

---

### Data Protection

- HTTPS/TLS encryption
- Encrypted sensitive fields
- Secure password hashing (Argon2id)

---

### File Security

- Malware scanning
- File type validation
- Size restrictions
- SHA-256 integrity hashing

---

### Monitoring

- Audit logs
- Failed login detection
- Suspicious activity alerts
- Rate limiting

---

# 46. Performance Targets

| Feature | Target |
|----------|---------|
| Dashboard Load | < 2 Seconds |
| Complaint Search | < 1 Second |
| Timeline Retrieval | < 1 Second |
| Notification Delivery | < 5 Seconds |
| Evidence Upload | Depends on File Size |
| AI Complaint Assistant | < 5 Seconds |
| AI Investigation Assistant | < 6 Seconds |

---

# 47. Future Enhancements

The Citizen Portal has been designed for continuous evolution.

### Phase 2

- Voice-based complaint registration
- Regional language speech input
- QR-based evidence sharing
- Live chatbot support

---

### Phase 3

- Mobile application
- Video complaint submission
- Real-time video verification
- AI-generated evidence summaries

---

### Phase 4

- Offline complaint preparation
- Digital identity verification
- Integration with DigiLocker
- Integration with national cybercrime platforms
- Personalized cyber risk dashboard

---

# 48. Citizen Portal Architecture Summary

```text
                    Citizen

                       │

                       ▼

              React Citizen Portal

                       │

                       ▼

                Authentication

                       │

                       ▼

                 FastAPI Gateway

                       │

      ┌────────────┬────────────┬────────────┐

      ▼            ▼            ▼            ▼

 Complaint     Evidence     Notification    AI

  Service       Service       Service     Assistant

      │            │            │            │

      └────────────┼────────────┴────────────┘

                   ▼

           AI Orchestrator

                   ▼

PostgreSQL • ChromaDB • MinIO • NetworkX
```

---

# 49. Citizen Portal Summary

The SentinelAI Citizen Portal provides a secure, intelligent, and user-centric platform for reporting cybercrime and engaging with the investigation process.

### Core Capabilities

- Secure user registration and authentication
- Guided AI-assisted complaint submission
- Multi-format evidence upload
- Automated OCR and metadata extraction
- Real-time case tracking
- Investigation timeline visualization
- Secure citizen–officer messaging
- AI-powered guidance and FAQs
- Downloadable acknowledgements and reports
- Comprehensive profile and privacy controls
- WCAG 2.1 AA accessibility compliance
- Mobile-first responsive design
- Robust security and audit logging

By combining intuitive user experience with explainable AI and secure communication, the Citizen Portal serves as the primary public interface of SentinelAI, fostering trust, transparency, and efficient collaboration between citizens and law enforcement.

---

# End of 06_Citizen_Portal.md

This document defines the complete design and functional specification of the Citizen Portal, including complaint registration, AI-assisted interactions, evidence management, case tracking, secure communication, accessibility, security, and future enhancements. It provides a comprehensive blueprint for implementing a modern, scalable, and citizen-centric cybercrime reporting platform.