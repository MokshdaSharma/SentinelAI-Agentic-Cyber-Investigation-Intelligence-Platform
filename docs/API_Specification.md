# 1. API Overview

## 1.1 Introduction

The SentinelAI backend exposes a comprehensive RESTful API that serves as the communication layer between frontend applications, AI services, and backend infrastructure.

The API provides secure access to all platform capabilities including:

- Authentication
- Complaint Management
- Investigation Management
- Evidence Processing
- AI Services
- Graph Intelligence
- Report Generation
- Notifications
- Administrative Operations

The APIs are designed using REST principles while maintaining consistency, scalability, and security.

---

# 2. API Design Principles

SentinelAI APIs follow these principles:

- RESTful architecture
- Stateless communication
- Predictable resource naming
- JSON request/response format
- Consistent HTTP methods
- Secure authentication
- Versioned endpoints
- Comprehensive validation
- Standardized error responses
- Idempotent operations where applicable

---

# 3. Technology Stack

Backend Framework

- FastAPI

Validation

- Pydantic v2

Authentication

- JWT

Authorization

- RBAC

ORM

- SQLAlchemy 2.x

Migration

- Alembic

Documentation

- OpenAPI 3.1
- Swagger UI
- ReDoc

Serialization

- JSON

Background Tasks

- Celery

File Storage

- MinIO

Database

- PostgreSQL

AI Services

- AI Orchestrator

---

# 4. API Architecture

```text
Frontend

↓

API Gateway

↓

Authentication Middleware

↓

Authorization Middleware

↓

FastAPI Routers

↓

Service Layer

↓

Repository Layer

↓

Database

↓

AI Orchestrator

↓

Shared Knowledge Layer
```

The API layer contains no business logic. All processing is delegated to dedicated services.

---

# 5. Base URL

Development

```
http://localhost:8000/api/v1
```

Production

```
https://api.sentinelai.gov/api/v1
```

---

# 6. Authentication

Authentication uses JWT Access Tokens.

Workflow

```text
Login

↓

Validate Credentials

↓

Generate JWT

↓

Return Token

↓

Authenticated Requests
```

Headers

```
Authorization: Bearer <token>
```

---

# 7. Authorization

Every endpoint validates permissions using RBAC.

Example roles:

- Citizen
- Investigator
- Supervisor
- Analyst
- Administrator

Permission checks occur before executing business logic.

---

# 8. API Versioning

SentinelAI uses URL-based versioning.

Example

```
/api/v1/
/api/v2/
```

Major breaking changes result in a new API version.

Older versions remain supported during migration periods.

---

# 9. HTTP Methods

| Method | Purpose |
|----------|---------|
| GET | Retrieve Resource |
| POST | Create Resource |
| PUT | Replace Resource |
| PATCH | Partial Update |
| DELETE | Soft Delete |

---

# 10. Standard Request Format

Example

```json
{
  "title": "UPI Fraud",
  "description": "Fraudulent transaction",
  "category": "Financial Fraud"
}
```

---

# 11. Standard Response Format

Successful response

```json
{
  "success": true,
  "message": "Complaint created successfully",
  "data": {},
  "timestamp": "2026-07-21T14:10:00Z"
}
```

---

Error response

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid complaint category"
  }
}
```

---

# 12. HTTP Status Codes

| Code | Meaning |
|--------|----------|
|200|OK|
|201|Created|
|202|Accepted|
|204|No Content|
|400|Bad Request|
|401|Unauthorized|
|403|Forbidden|
|404|Not Found|
|409|Conflict|
|422|Validation Error|
|429|Too Many Requests|
|500|Internal Server Error|

---

# 13. Error Handling

Every error includes:

- Error Code
- Message
- Timestamp
- Request ID
- Trace ID (Internal)

Example

```json
{
    "success":false,
    "error":{
        "code":"INVALID_TOKEN",
        "message":"Authentication token expired"
    }
}
```

---

# 14. Pagination

Large collections support pagination.

Parameters

```
?page=1

&page_size=25
```

Response

```json
{
  "page":1,
  "page_size":25,
  "total_pages":12,
  "total_records":287
}
```

---

# 15. Filtering & Sorting

Supported query parameters

```
?status=OPEN

?priority=HIGH

?risk=CRITICAL

?sort=-created_at
```

Multiple filters may be combined.

---

# 16. Rate Limiting

Default limits

Citizen APIs

```
100 requests/minute
```

Police APIs

```
500 requests/minute
```

AI APIs

```
30 requests/minute
```

Rate limit responses include remaining quota information.

---


---

# 17. API Module Overview

The SentinelAI backend exposes modular REST APIs organized by business domain.

Each module corresponds to a dedicated FastAPI router and service layer.

```text
/api/v1

├── auth
├── users
├── complaints
├── investigations
├── evidence
├── ai
├── graph
├── entities
├── reports
├── notifications
├── analytics
├── admin
├── health
└── config
```

Each module follows consistent endpoint naming, authentication, validation, and response structures.

---

# 18. Authentication APIs

Base Route

```
/api/v1/auth
```

---

## Login

```
POST /login
```

Purpose

Authenticate users and issue JWT tokens.

Request

```json
{
    "email":"john@example.com",
    "password":"********"
}
```

Response

```json
{
    "access_token":"jwt_token",
    "refresh_token":"refresh_token",
    "expires_in":3600
}
```

---

## Refresh Token

```
POST /refresh
```

Generates a new access token.

---

## Logout

```
POST /logout
```

Invalidates the current session.

---

## Forgot Password

```
POST /forgot-password
```

Sends password reset instructions.

---

## Reset Password

```
POST /reset-password
```

Updates the user's password after verification.

---

## Change Password

```
PATCH /change-password
```

Requires authentication.

---

## Verify Two-Factor Authentication

```
POST /verify-2fa
```

---

## Current User

```
GET /me
```

Returns authenticated user information.

---

# 19. User Management APIs

Base Route

```
/api/v1/users
```

---

## List Users

```
GET /
```

Supports filtering and pagination.

---

## Get User

```
GET /{user_id}
```

---

## Create User

```
POST /
```

Administrator only.

---

## Update User

```
PATCH /{user_id}
```

---

## Disable User

```
PATCH /{user_id}/disable
```

---

## Enable User

```
PATCH /{user_id}/enable
```

---

## Delete User

```
DELETE /{user_id}
```

Soft delete only.

---

# 20. Complaint APIs

Base Route

```
/api/v1/complaints
```

---

## Create Complaint

```
POST /
```

Registers a new complaint.

---

## List Complaints

```
GET /
```

Supports filters:

- Status
- Category
- Date
- Risk
- District

---

## Complaint Details

```
GET /{complaint_id}
```

---

## Update Complaint

```
PATCH /{complaint_id}
```

---

## Delete Complaint

```
DELETE /{complaint_id}
```

Soft delete.

---

## Complaint Timeline

```
GET /{complaint_id}/timeline
```

---

## Complaint History

```
GET /{complaint_id}/history
```

---

## Link Complaints

```
POST /link
```

Associates multiple complaints into a common investigation.

---

## Search Complaints

```
GET /search
```

Supports:

- Keyword
- Semantic Search
- Hybrid Search

---

# 21. Investigation APIs

Base Route

```
/api/v1/investigations
```

---

## Create Investigation

```
POST /
```

---

## Investigation Details

```
GET /{investigation_id}
```

---

## Assign Officer

```
PATCH /{investigation_id}/assign
```

---

## Update Status

```
PATCH /{investigation_id}/status
```

---

## Add Investigation Note

```
POST /{investigation_id}/notes
```

---

## Get Notes

```
GET /{investigation_id}/notes
```

---

## Add Task

```
POST /{investigation_id}/tasks
```

---

## Update Task

```
PATCH /tasks/{task_id}
```

---

## Close Investigation

```
POST /{investigation_id}/close
```

Requires supervisor approval.

---

# 22. Evidence APIs

Base Route

```
/api/v1/evidence
```

---

## Upload Evidence

```
POST /upload
```

Supports multipart file uploads.

---

## Evidence Details

```
GET /{evidence_id}
```

---

## Download Evidence

```
GET /{evidence_id}/download
```

---

## Delete Evidence

```
DELETE /{evidence_id}
```

Soft delete.

---

## OCR Result

```
GET /{evidence_id}/ocr
```

---

## Metadata

```
GET /{evidence_id}/metadata
```

---

## Evidence Hash

```
GET /{evidence_id}/hash
```

---

## Verify Integrity

```
POST /{evidence_id}/verify
```

Confirms evidence integrity using stored hashes.

---

# 23. Entity Intelligence APIs

Base Route

```
/api/v1/entities
```

---

## Extract Entities

```
POST /extract
```

Runs AI-based entity extraction.

---

## List Entities

```
GET /
```

---

## Entity Details

```
GET /{entity_id}
```

---

## Merge Entities

```
POST /merge
```

Performs supervised entity resolution.

---

## Linked Complaints

```
GET /{entity_id}/complaints
```

---

## Connected Evidence

```
GET /{entity_id}/evidence
```

---

## Connected Graph

```
GET /{entity_id}/graph
```

Returns graph neighborhood for the selected entity.

---

# 24. Graph Intelligence APIs

Base Route

```
/api/v1/graph
```

---

## Investigation Graph

```
GET /investigation/{investigation_id}
```

---

## Entity Graph

```
GET /entity/{entity_id}
```

---

## Fraud Ring Detection

```
GET /fraud-rings
```

---

## Shortest Path

```
GET /shortest-path
```

Parameters:

- source
- target

---

## Community Detection

```
GET /communities
```

---

## Centrality Metrics

```
GET /centrality
```

Returns PageRank, Degree, Betweenness, and Closeness scores.

---

## Graph Export

```
GET /export
```

Supported formats:

- JSON
- GraphML
- CSV

---

# 25. AI Service APIs

Base Route

```
/api/v1/ai
```

These endpoints communicate with the AI Orchestrator rather than directly invoking individual AI agents.

---

## Case Summary

```
POST /case-summary
```

Generates an AI summary of an investigation.

---

## AI Chat

```
POST /chat
```

Supports contextual conversations with citations.

---

## Similar Cases

```
POST /similar-cases
```

Uses hybrid retrieval.

---

## Risk Assessment

```
POST /risk-score
```

---

## Recommendations

```
POST /recommendations
```

Returns explainable investigative recommendations.

---

## Fraud Classification

```
POST /fraud-classification
```

---

## Evidence Analysis

```
POST /analyze-evidence
```

Automatically routes the request to the appropriate AI agents (OCR, Speech, Document, etc.).

---

## Explain Prediction

```
POST /explain
```

Returns explainability artifacts (e.g., feature importance, reasoning, supporting evidence).

---

# 26. Report APIs

Base Route

```
/api/v1/reports
```

---

## Generate Report

```
POST /generate
```

---

## Report Status

```
GET /{report_id}
```

---

## Download Report

```
GET /{report_id}/download
```

---

## List Reports

```
GET /
```

---

## Delete Report

```
DELETE /{report_id}
```

Soft delete according to retention policies.

---

# 27. Notification APIs

Base Route

```
/api/v1/notifications
```

---

## List Notifications

```
GET /
```

---

## Mark as Read

```
PATCH /{notification_id}/read
```

---

## Mark All Read

```
PATCH /read-all
```

---

## Delete Notification

```
DELETE /{notification_id}
```

---

## Notification Preferences

```
PATCH /preferences
```

Updates delivery channels and notification categories.

---

---

# 28. Analytics APIs

Base Route

```
/api/v1/analytics
```

The Analytics module provides operational insights for investigators, supervisors, and administrators.

---

## Dashboard Overview

```
GET /dashboard
```

Returns:

- Total Complaints
- Active Investigations
- Closed Cases
- High Risk Cases
- Pending Reviews
- Department Statistics

---

## Complaint Analytics

```
GET /complaints
```

Supported Metrics

- Daily Complaints
- Monthly Trends
- Complaint Categories
- Financial Loss Distribution
- Geographic Distribution

---

## Investigation Analytics

```
GET /investigations
```

Returns

- Investigation Duration
- Cases per Officer
- SLA Compliance
- Resolution Rate
- Escalation Statistics

---

## AI Analytics

```
GET /ai
```

Returns

- AI Requests
- Average Response Time
- Recommendation Acceptance Rate
- Fraud Detection Accuracy
- AI Confidence Distribution
- Model Usage Statistics

---

## Evidence Analytics

```
GET /evidence
```

Returns

- Uploaded Files
- OCR Success Rate
- Speech Processing Statistics
- File Type Distribution
- Storage Consumption

---

## Graph Analytics

```
GET /graph
```

Returns

- Total Entities
- Total Relationships
- Fraud Rings
- Largest Connected Components
- Highest Risk Communities

---

# 29. Administration APIs

Base Route

```
/api/v1/admin
```

Administrator access only.

---

## User Administration

### List Users

```
GET /users
```

---

### Create User

```
POST /users
```

---

### Update User

```
PATCH /users/{user_id}
```

---

### Disable User

```
PATCH /users/{user_id}/disable
```

---

### Enable User

```
PATCH /users/{user_id}/enable
```

---

### Assign Role

```
PATCH /users/{user_id}/roles
```

---

## Role Management

### List Roles

```
GET /roles
```

---

### Create Role

```
POST /roles
```

---

### Update Role

```
PATCH /roles/{role_id}
```

---

### Delete Role

```
DELETE /roles/{role_id}
```

Soft delete.

---

## Permission Management

### List Permissions

```
GET /permissions
```

---

### Assign Permissions

```
PATCH /roles/{role_id}/permissions
```

---

## Audit Logs

### Retrieve Audit Logs

```
GET /audit
```

Supports filters

- User
- Date
- Resource
- Action
- IP Address

---

### Audit Details

```
GET /audit/{audit_id}
```

---

## System Statistics

```
GET /statistics
```

Returns

- CPU Usage
- Memory Usage
- Storage
- Active Users
- AI Queue Status

---

# 30. Health & Monitoring APIs

Base Route

```
/api/v1/health
```

Health endpoints support monitoring, orchestration, and deployment validation.

---

## Basic Health

```
GET /
```

Response

```json
{
  "status":"healthy"
}
```

---

## Readiness Check

```
GET /ready
```

Verifies

- PostgreSQL
- Redis
- MinIO
- ChromaDB
- AI Orchestrator

---

## Liveness Check

```
GET /live
```

Confirms application responsiveness.

---

## Dependency Status

```
GET /dependencies
```

Displays the operational status of connected services.

---

## AI Health

```
GET /ai
```

Reports

- Loaded Models
- GPU Availability
- Ollama Status
- Queue Length
- Active Agents

---

# 31. Configuration APIs

Base Route

```
/api/v1/config
```

Configuration changes require administrator privileges.

---

## System Configuration

```
GET /
```

---

## Update Configuration

```
PATCH /
```

---

## AI Configuration

```
GET /ai
```

---

## Update AI Settings

```
PATCH /ai
```

Examples

- Model Selection
- Temperature
- Context Length
- Embedding Model
- Confidence Threshold

---

## Notification Configuration

```
PATCH /notifications
```

---

## Security Configuration

```
PATCH /security
```

---

## Backup Configuration

```
PATCH /backup
```

---

# 32. WebSocket APIs

SentinelAI uses WebSockets for real-time communication.

Base Route

```
/ws
```

---

## Complaint Updates

```
/ws/complaints
```

Streams

- Status Updates
- New Evidence
- Officer Assignment

---

## Investigation Events

```
/ws/investigations
```

Streams

- Timeline Events
- Investigation Notes
- Task Updates

---

## Notifications

```
/ws/notifications
```

Streams

- Alerts
- AI Notifications
- Messages
- System Announcements

---

## AI Assistant

```
/ws/ai/chat
```

Provides streaming responses for conversational AI interactions.

---

## Authentication

All WebSocket connections require JWT authentication during the handshake.

---

# 33. Background Job APIs

Long-running operations are executed asynchronously using Celery.

Base Route

```
/api/v1/jobs
```

---

## Job Status

```
GET /{job_id}
```

---

## Cancel Job

```
DELETE /{job_id}
```

---

## Retry Job

```
POST /{job_id}/retry
```

---

## List Jobs

```
GET /
```

Supported Filters

- Status
- Queue
- Created Date
- Worker

---

## Background Tasks

Examples include

- OCR Processing
- Speech Transcription
- Entity Extraction
- Report Generation
- Bulk Imports
- Backup Jobs
- AI Recommendations

---

# 34. API Security Best Practices

Every API endpoint follows secure development practices.

---

## Authentication

- JWT Access Tokens
- Refresh Tokens
- Token Expiration
- Token Revocation

---

## Authorization

- Role-Based Access Control
- Permission Validation
- Resource Ownership Verification

---

## Input Validation

- Pydantic Validation
- File Type Validation
- Payload Size Limits
- Strict Type Checking

---

## Transport Security

- HTTPS Only
- TLS 1.3
- Secure Cookies (where applicable)

---

## Abuse Prevention

- Rate Limiting
- Request Throttling
- IP Monitoring
- Brute Force Protection

---

## Data Protection

- Parameterized Queries
- Output Encoding
- Sensitive Data Masking
- Secure File Storage

---

## Auditability

Every sensitive operation records

- User ID
- Timestamp
- IP Address
- Action
- Target Resource
- Result

---

# 35. OpenAPI Documentation

FastAPI automatically generates interactive API documentation.

---

## Swagger UI

```
/docs
```

Provides

- Endpoint Explorer
- Request Builder
- Authentication Support
- Live Testing

---

## ReDoc

```
/redoc
```

Provides

- Structured API Documentation
- Schema Navigation
- Request/Response Examples

---

## OpenAPI Specification

```
/openapi.json
```

Used for

- SDK Generation
- Client Libraries
- API Testing
- Third-Party Integrations

---

# 36. API Lifecycle & Version Management

API evolution follows semantic versioning principles.

---

## Version Strategy

```
v1

Stable Production
```

↓

```
v2

Breaking Changes
```

↓

```
v3

Future Expansion
```

---

## Deprecation Policy

Each deprecated endpoint follows a structured lifecycle.

```text
Announced

↓

Deprecated

↓

Maintenance Mode

↓

Removal
```

Clients are notified well in advance of breaking changes.

---

## Backward Compatibility

Whenever possible:

- Existing endpoints remain functional.
- New fields are additive.
- Deprecated fields remain available during the transition period.
- Breaking changes are introduced only in new major versions.

---

# 37. API Performance Guidelines

Target performance metrics

| Metric | Target |
|---------|---------|
| Authentication | < 300 ms |
| Standard CRUD | < 500 ms |
| Search Requests | < 1 s |
| Graph Queries | < 2 s |
| AI Chat Response | < 6 s |
| File Upload Initialization | < 1 s |
| Report Generation | < 10 s |
| Health Checks | < 100 ms |

Performance is continuously monitored and optimized through caching, database indexing, asynchronous processing, and efficient query planning.

---

# 38. API Endpoint Summary

| Module | Base Route |
|---------|------------|
| Authentication | `/api/v1/auth` |
| Users | `/api/v1/users` |
| Complaints | `/api/v1/complaints` |
| Investigations | `/api/v1/investigations` |
| Evidence | `/api/v1/evidence` |
| Entities | `/api/v1/entities` |
| Graph Intelligence | `/api/v1/graph` |
| AI Services | `/api/v1/ai` |
| Reports | `/api/v1/reports` |
| Notifications | `/api/v1/notifications` |
| Analytics | `/api/v1/analytics` |
| Administration | `/api/v1/admin` |
| Configuration | `/api/v1/config` |
| Health | `/api/v1/health` |
| Background Jobs | `/api/v1/jobs` |
| WebSockets | `/ws/*` |

---

# 39. API Architecture Summary

```text
                 React / External Clients

                           │

                           ▼

                    API Gateway (FastAPI)

                           │

        ┌──────────────────┼──────────────────┐

        ▼                  ▼                  ▼

 Authentication     Authorization      Rate Limiting

                           │

                           ▼

                     FastAPI Routers

                           │

        ┌────────────┬────────────┬────────────┐

        ▼            ▼            ▼            ▼

 Complaint     Investigation   Evidence      AI APIs

  Service         Service        Service

                           │

                           ▼

                    AI Orchestrator

                           │

        ┌────────────┬────────────┬────────────┐

        ▼            ▼            ▼            ▼

   OCR Agent   Graph Agent   RAG Agent   Fraud Agent

                           │

                           ▼

 PostgreSQL • ChromaDB • NetworkX • MinIO • Redis

                           │

                           ▼

                    Celery Background Jobs
```

---

# 40. API Specification Summary

The SentinelAI API Specification defines a secure, scalable, and consistent interface for all platform components. Built on FastAPI and OpenAPI standards, the API layer exposes comprehensive functionality for citizen services, police investigations, AI orchestration, graph intelligence, reporting, analytics, and administration.

### Core Features

- RESTful resource-oriented design
- JWT authentication with RBAC authorization
- OpenAPI 3.1 compliant documentation
- Standardized request and response formats
- Comprehensive error handling and validation
- AI Orchestrator integration
- Hybrid search and graph intelligence endpoints
- Asynchronous background job processing
- Real-time WebSocket communication
- Health monitoring and operational APIs
- Versioned API lifecycle management
- Enterprise-grade security and audit logging

This specification serves as the implementation blueprint for all backend interfaces, ensuring interoperability between the Citizen Portal, Police Dashboard, AI services, and supporting infrastructure while maintaining high standards of security, performance, and maintainability.

---

# End of 09_API_Specification.md

This document provides the complete API contract for SentinelAI, covering REST endpoints, WebSocket communication, administration, monitoring, AI integration, security, governance, and operational best practices. Together with the architecture, database, AI, and portal documentation, it forms the foundation for backend implementation and client integration.