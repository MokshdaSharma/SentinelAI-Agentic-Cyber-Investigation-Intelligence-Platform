# SentinelAI Developer Documentation

# 02_System_Architecture.md

**Document Version:** 1.0  
**Status:** Draft  
**Project:** SentinelAI – AI-Powered Cybercrime Investigation & Intelligence Platform

---

# Table of Contents

1. Introduction
2. Architecture Goals
3. Architectural Principles
4. System Context
5. High-Level System Architecture
6. Layered Architecture
7. Architectural Views
8. Technology Landscape
9. Deployment Philosophy

> This document is intentionally divided into multiple parts.
> **Part 1** establishes the architectural foundation upon which all remaining technical documentation is built.

---

# 1. Introduction

## 1.1 Purpose

This document defines the overall system architecture of SentinelAI. It provides the architectural blueprint that guides software development, infrastructure deployment, AI integration, security implementation, and operational management.

The architecture has been designed to support an enterprise-scale cybercrime investigation platform capable of serving millions of users while maintaining high availability, strong security, explainable artificial intelligence, and cloud-native scalability.

Unlike a traditional Software Design Document (SDD), this document captures the logical, physical, deployment, and operational architecture of the platform, enabling every engineering team to build components that align with a common architectural vision.

---

## 1.2 Scope

The System Architecture document covers:

- Enterprise architecture
- Cloud-native architecture
- Distributed microservices
- AI service orchestration
- Data architecture
- Communication patterns
- Infrastructure architecture
- Security architecture
- Scalability model
- High availability strategy
- Observability architecture
- Deployment architecture
- Design principles
- Technology landscape

Detailed implementation of each subsystem is documented separately in the corresponding architecture documents.

---

## 1.3 Objectives

The primary objectives of the SentinelAI architecture are:

- Build a modular platform
- Support horizontal scalability
- Enable rapid feature development
- Isolate failures
- Simplify maintenance
- Support AI-driven investigations
- Ensure enterprise-grade security
- Provide high availability
- Enable continuous deployment
- Maintain operational transparency

---

# 2. Architecture Goals

The architecture is driven by the following goals.

## AG-01 Scalability

The platform shall support horizontal scaling of all stateless services.

Expected deployment capacity includes:

- 1,000,000+ registered users
- 100,000+ daily active users
- 50,000+ concurrent sessions
- Millions of complaint records
- Petabytes of digital evidence

Scaling must occur without service interruption.

---

## AG-02 Reliability

System failures should be isolated to individual services.

Objectives include:

- No single point of failure
- Automatic recovery
- Graceful degradation
- Retry mechanisms
- Circuit breakers
- Health monitoring

---

## AG-03 Security

Security shall be integrated into every architectural layer.

Key objectives:

- Zero Trust Architecture
- Principle of Least Privilege
- End-to-End Encryption
- RBAC
- Secure APIs
- Immutable Audit Logs
- Secret Management
- Secure AI Pipelines

---

## AG-04 Performance

Target performance metrics:

| Operation | Target |
|------------|---------|
| Login | <1 s |
| Dashboard Load | <2 s |
| Complaint Submission | <1 s |
| AI First Token | <2 s |
| OCR Analysis | <5 s |
| Graph Query | <3 s |

---

## AG-05 Maintainability

The architecture should:

- Promote loose coupling
- Encourage high cohesion
- Enable independent deployments
- Support versioned APIs
- Simplify testing
- Reduce technical debt

---

## AG-06 Extensibility

New capabilities should be integrated with minimal modification to existing services.

Examples:

- New AI models
- Additional complaint categories
- New investigation modules
- Future mobile applications
- Third-party integrations

---

# 3. Architectural Principles

The SentinelAI architecture follows several guiding principles.

---

## AP-01 Domain-Driven Design (DDD)

Business capabilities are modeled as independent domains.

Examples:

- Complaint Domain
- Investigation Domain
- Evidence Domain
- Intelligence Domain
- Administration Domain
- Authentication Domain

Each domain owns:

- Business logic
- Database models
- APIs
- Validation rules
- Events

---

## AP-02 Microservices First

Every major business capability is implemented as an independent microservice.

Benefits include:

- Independent deployment
- Independent scaling
- Technology flexibility
- Fault isolation
- Faster development

---

## AP-03 API-First Design

Every service exposes documented REST APIs before implementation begins.

Characteristics:

- OpenAPI Specification
- Versioned APIs
- Consistent error handling
- Standardized response models
- Authentication by default

---

## AP-04 Event-Driven Architecture

Long-running operations communicate asynchronously through events.

Examples:

- Complaint Submitted
- Evidence Uploaded
- OCR Completed
- AI Summary Generated
- Investigation Assigned
- Notification Sent

Kafka acts as the primary event bus.

---

## AP-05 Stateless Services

Business services do not maintain session state.

Advantages:

- Horizontal scaling
- Simpler deployments
- High availability
- Reduced memory usage

Session data is maintained using JWT and Redis where appropriate.

---

## AP-06 AI as a Service

Artificial Intelligence components remain isolated from core business services.

Dedicated AI services include:

- OCR
- LLM
- RAG
- Voice Analysis
- Counterfeit Detection
- Recommendation Engine
- Entity Resolution

This separation allows independent model updates without affecting business logic.

---

## AP-07 Explainability by Design

Every AI recommendation must include:

- Confidence Score
- Supporting Evidence
- Source References
- Reasoning Summary

Investigators always retain final decision-making authority.

---

## AP-08 Security by Design

Security is integrated throughout the architecture.

Every service enforces:

- Authentication
- Authorization
- Input Validation
- Audit Logging
- Encryption
- Rate Limiting

---

# 4. System Context

SentinelAI operates within a broader cybercrime investigation ecosystem.

```text
                    +----------------------+
                    |      Citizens        |
                    +----------+-----------+
                               |
                               v
                     +----------------------+
                     |  Citizen Web Portal  |
                     +----------+-----------+
                                |
                                v
                  +-----------------------------+
                  |      API Gateway / NGINX    |
                  +--------------+--------------+
                                 |
        -------------------------------------------------------
        |            |             |             |            |
        v            v             v             v            v
 Authentication  Complaint   Investigation  AI Services  Admin
    Service       Service       Service                   Service
        |            |             |             |
        +------------+-------------+-------------+
                       |
                       v
             Shared Infrastructure Layer
                       |
        -----------------------------------------
        |        |        |        |            |
        v        v        v        v            v
 PostgreSQL  Neo4j    Redis   MinIO     Kafka/Event Bus
```

---

## External Actors

The architecture interacts with:

- Citizens
- Police Officers
- Senior Officers
- Intelligence Analysts
- Administrators
- AI Engineers
- DevOps Engineers

Future integrations may include:

- Banking APIs
- CERT-In
- Telecom Providers
- Government Identity Services
- Digital Forensics Platforms

---

# 5. High-Level System Architecture

SentinelAI is organized into six major architectural layers.

```text
+-------------------------------------------------------------+
|                    Presentation Layer                       |
+-------------------------------------------------------------+
|                     API Gateway Layer                       |
+-------------------------------------------------------------+
|                  Business Services Layer                    |
+-------------------------------------------------------------+
|                    AI Intelligence Layer                    |
+-------------------------------------------------------------+
|                    Data Services Layer                      |
+-------------------------------------------------------------+
|              Infrastructure & Platform Layer                |
+-------------------------------------------------------------+
```

Each layer is independently deployable and communicates through well-defined interfaces.

---

# 6. Layered Architecture

## 6.1 Presentation Layer

Provides all user-facing interfaces.

Includes:

- Citizen Portal
- Police Dashboard
- Administration Portal

Responsibilities:

- User interaction
- Form validation
- State management
- Authentication
- Responsive UI

Technology:

- React
- TypeScript
- Tailwind CSS
- React Query
- Redux Toolkit

---

## 6.2 API Gateway Layer

Acts as the unified entry point.

Responsibilities:

- Routing
- Authentication
- Rate Limiting
- Load Balancing
- SSL Termination
- Request Validation
- Logging

Technology:

- NGINX
- FastAPI Gateway

---

## 6.3 Business Services Layer

Contains domain-specific microservices.

Examples:

- Authentication Service
- Complaint Service
- Investigation Service
- Evidence Service
- Notification Service
- Administration Service

Responsibilities:

- Business rules
- Validation
- Workflow orchestration
- Event publishing

---

## 6.4 AI Intelligence Layer

Dedicated AI services responsible for advanced analysis.

Components:

- RAG Engine
- LLM Service
- OCR Engine
- Voice Analysis
- Counterfeit Detection
- Recommendation Engine
- Entity Resolution
- Graph Analytics

Responsibilities:

- Inference
- Document processing
- Relationship discovery
- Explainability

---

## 6.5 Data Layer

Persistent storage services.

Includes:

- PostgreSQL
- Neo4j
- Redis
- MinIO

Responsibilities:

- Transaction storage
- Relationship storage
- Caching
- Object storage

---

## 6.6 Infrastructure Layer

Provides operational capabilities.

Components:

- Docker
- Kubernetes
- Kafka
- Celery
- Prometheus
- Grafana
- Loki
- Jaeger

Responsibilities:

- Deployment
- Scaling
- Monitoring
- Logging
- Scheduling
- Messaging

---

# 7. Architectural Views

SentinelAI is documented using multiple architectural viewpoints.

## Logical View

Defines business capabilities and service interactions.

---

## Development View

Defines source code organization, repositories, modules, and package structure.

---

## Process View

Illustrates runtime communication between services, asynchronous workflows, and event processing.

---

## Physical View

Defines infrastructure deployment, networking, storage, and compute resources.

---

## Security View

Captures authentication, authorization, encryption, secrets management, and audit mechanisms.

---

## Operational View

Defines monitoring, logging, alerting, backups, disaster recovery, and maintenance.

---

# 8. Technology Landscape

| Layer | Primary Technologies |
|--------|----------------------|
| Frontend | React, TypeScript, Tailwind CSS |
| Backend | FastAPI, SQLAlchemy, Pydantic |
| AI | PyTorch, Transformers, LangChain, Whisper, OpenCV |
| Databases | PostgreSQL, Neo4j, Redis, MinIO |
| Messaging | Kafka, Celery |
| Deployment | Docker, Kubernetes, Helm |
| Monitoring | Prometheus, Grafana, Loki, Jaeger |
| CI/CD | GitHub Actions, SonarQube, Trivy, MLflow |

---

# 9. Deployment Philosophy

SentinelAI follows a cloud-native deployment strategy.

Core principles include:

- Containerized services
- Immutable infrastructure
- Infrastructure as Code (IaC)
- Declarative Kubernetes manifests
- Continuous Integration and Continuous Deployment (CI/CD)
- Blue-Green and Rolling deployments
- Auto-scaling based on demand
- Self-healing workloads
- Centralized observability
- Automated backup and disaster recovery

The deployment architecture is designed to support development, staging, and production environments while ensuring consistent behavior across all stages of the software lifecycle.

---
# 10. Microservices Architecture

## 10.1 Overview

SentinelAI follows a **Domain-Driven Microservices Architecture**, where each core business capability is implemented as an independently deployable service. Services own their data, business rules, APIs, and events, enabling independent development, deployment, and scaling.

Each microservice is designed to be:

- Loosely coupled
- Highly cohesive
- Independently scalable
- Fault tolerant
- API-driven
- Event-aware
- Stateless (where applicable)

The microservices communicate primarily through REST APIs for synchronous operations and Apache Kafka for asynchronous event-driven workflows.

---

## 10.2 Architectural Goals

The microservices architecture is designed to achieve the following objectives:

- Independent deployment of business domains
- Horizontal scalability
- Fault isolation
- Clear ownership of business logic
- Simplified testing
- Technology flexibility
- Event-driven communication
- High availability
- Resilience against partial failures

---

# 11. Service Catalog

The SentinelAI platform consists of the following logical services.

| Service | Responsibility |
|----------|----------------|
| API Gateway | External entry point |
| Authentication Service | Identity & Access Management |
| User Service | User profile management |
| Complaint Service | Complaint lifecycle |
| Evidence Service | Digital evidence management |
| Investigation Service | Investigation workflows |
| Notification Service | Email, SMS, in-app notifications |
| AI Orchestrator | AI workflow management |
| OCR Service | Document text extraction |
| Speech Analysis Service | Audio transcription & analysis |
| Counterfeit Detection Service | Product authenticity analysis |
| Entity Resolution Service | Entity extraction & correlation |
| Knowledge Graph Service | Graph analytics |
| Recommendation Engine | AI investigation suggestions |
| Reporting Service | PDF & analytics reports |
| Admin Service | System administration |
| Audit Service | Audit logging |
| Search Service | Unified search |

---

# 12. Microservice Responsibilities

## 12.1 API Gateway

### Purpose

Acts as the single entry point for all client requests.

### Responsibilities

- Authentication
- Authorization
- SSL termination
- Load balancing
- Request routing
- API versioning
- Rate limiting
- Logging
- Request validation

### Does Not

- Execute business logic
- Access databases
- Perform AI inference

---

## 12.2 Authentication Service

Responsible for identity management.

### Responsibilities

- Login
- Registration
- JWT generation
- Password reset
- OTP verification
- Session validation
- Token refresh
- Role assignment

### Database

PostgreSQL

### Events Published

- UserRegistered
- UserLoggedIn
- PasswordChanged

---

## 12.3 User Service

Maintains user information.

Responsibilities:

- User profile
- Address
- Contact information
- Preferences
- Avatar
- Language settings

Owns:

- User Profile Table

---

## 12.4 Complaint Service

Core business service responsible for complaint management.

Responsibilities

- Complaint creation
- Complaint validation
- Status updates
- Complaint assignment
- Complaint history
- Complaint search

Events

- ComplaintSubmitted
- ComplaintUpdated
- ComplaintAssigned
- ComplaintClosed

---

## 12.5 Evidence Service

Responsible for digital evidence.

Capabilities

- Upload
- Metadata extraction
- Virus scanning
- Storage
- Versioning
- Hash generation
- Secure retrieval

Storage

MinIO

Metadata

PostgreSQL

Events

- EvidenceUploaded
- EvidenceDeleted
- EvidenceProcessed

---

## 12.6 Investigation Service

Responsible for investigation lifecycle.

Capabilities

- Assign officers
- Investigation notes
- Status transitions
- Evidence requests
- Timeline
- Officer collaboration

Events

- InvestigationStarted
- InvestigationCompleted
- InvestigationEscalated

---

## 12.7 Notification Service

Supports

- Email
- SMS
- In-App notifications
- Push notifications (future)

Consumes events from Kafka.

---

## 12.8 AI Orchestrator

Coordinates AI workflows.

Responsibilities

- Select AI models
- Trigger OCR
- Trigger LLM
- Trigger Voice Analysis
- Trigger Graph Analytics
- Aggregate responses
- Store AI outputs

This service never performs inference itself.

---

## 12.9 OCR Service

Processes

- Images
- PDFs
- Screenshots
- Receipts

Outputs

- Extracted text
- Bounding boxes
- Confidence scores

---

## 12.10 Speech Analysis Service

Processes

- Voice recordings
- Phone calls

Outputs

- Transcript
- Speaker segments
- Scam probability
- Confidence

---

## 12.11 Counterfeit Detection Service

Processes

- Product images
- Packaging
- Receipts
- Logos

Outputs

- Counterfeit probability
- Packaging analysis
- OCR
- Similar products

---

## 12.12 Entity Resolution Service

Extracts

- Phone numbers
- Email addresses
- Bank accounts
- IFSC
- UPI IDs
- URLs
- IP addresses
- Person names

Publishes

EntityDetected

---

## 12.13 Knowledge Graph Service

Maintains

Neo4j graph database.

Responsibilities

- Relationship creation
- Network analysis
- Graph search
- Path discovery
- Community detection

---

## 12.14 Recommendation Engine

Generates

- Investigation recommendations
- Similar cases
- Related entities
- Risk scores
- Fraud patterns

---

## 12.15 Reporting Service

Generates

- Investigation reports
- Citizen receipts
- Evidence summaries
- Analytics reports

Formats

- PDF
- CSV
- JSON

---

## 12.16 Audit Service

Captures

- Authentication
- API access
- Status updates
- AI actions
- User activity

Stores immutable audit logs.

---

# 13. Service Communication

## 13.1 Communication Types

SentinelAI uses two communication models.

### Synchronous

Protocol

REST

Used for

- Login
- Complaint retrieval
- User profile
- Search
- Dashboard

---

### Asynchronous

Protocol

Kafka Events

Used for

- OCR processing
- Notifications
- AI inference
- Report generation
- Entity extraction
- Analytics

---

# 14. Internal API Flow

Citizen submits complaint.

```text
Citizen Portal
      │
      ▼
API Gateway
      │
      ▼
Complaint Service
      │
      ├────────────► PostgreSQL
      │
      ├────────────► Kafka
      │
      ▼
AI Orchestrator
      │
      ├────► OCR
      ├────► Entity Extraction
      ├────► Graph Analysis
      ├────► Recommendation Engine
      │
      ▼
Investigation Service
```

---

# 15. Service Dependencies

```text
Authentication
        │
        ▼
User Service

Complaint Service
        │
        ▼
Evidence Service
        │
        ▼
AI Orchestrator
        │
 ┌──────┼─────────┐
 ▼      ▼         ▼
OCR   Speech   Counterfeit
 │       │         │
 └───────┼─────────┘
         ▼
Entity Resolution
         ▼
Knowledge Graph
         ▼
Recommendation Engine
         ▼
Investigation Service
```

Dependencies are kept minimal to reduce cascading failures.

---

# 16. Service Discovery

Service discovery is handled within Kubernetes using native DNS.

Example:

```
http://complaint-service
http://ocr-service
http://graph-service
http://notification-service
```

External clients never access internal services directly.

---

# 17. Request Routing

```text
Internet
    │
NGINX Ingress
    │
API Gateway
    │
───────────────
│     │      │
▼     ▼      ▼
Auth Complaint AI
│     │      │
▼     ▼      ▼
Database Kafka MinIO
```

Routing decisions are based on:

- URL path
- API version
- Authentication
- User role

---

# 18. Event-Driven Architecture

Long-running processes execute asynchronously.

Advantages

- Loose coupling
- Better scalability
- Retry capability
- Independent consumers
- Improved resilience

Example workflow

```text
Complaint Submitted
        │
        ▼
Kafka Topic
        │
────────┼─────────────
│       │            │
▼       ▼            ▼
OCR   Notification AI Workflow
│                     │
▼                     ▼
Entity Resolution  Recommendation
│                     │
▼                     ▼
Knowledge Graph Investigation
```

---

# 19. Kafka Topics

| Topic | Producer | Consumers |
|---------|----------|-----------|
| complaint.created | Complaint Service | AI, Notifications |
| complaint.updated | Complaint Service | Investigation |
| evidence.uploaded | Evidence Service | OCR, AI |
| entity.detected | Entity Service | Graph |
| investigation.started | Investigation | Analytics |
| notification.send | Multiple | Notification Service |
| ai.completed | AI Services | Investigation |

All topics support replay for recovery.

---

# 20. Celery Workers

Celery executes CPU-intensive and background jobs.

Workers include:

- OCR Worker
- PDF Worker
- Email Worker
- Speech Worker
- Counterfeit Worker
- Thumbnail Worker
- Graph Worker

Each worker processes jobs independently and supports automatic retries.

---

# 21. Workflow Orchestration

The AI Orchestrator coordinates long-running workflows.

Example sequence:

```text
Evidence Uploaded
        │
AI Orchestrator
        │
────────┼───────────
│        │          │
OCR   Speech AI   Counterfeit
│        │          │
─────────┼──────────
          ▼
Entity Resolution
          ▼
Knowledge Graph
          ▼
Recommendation Engine
          ▼
Investigation Service
```

The orchestrator tracks workflow state, retries failed tasks, and aggregates outputs for investigators.

---

# 22. Failure Recovery Strategy

To ensure resilience, SentinelAI employs the following strategies:

- Automatic retries for transient failures
- Circuit breakers to isolate failing services
- Dead Letter Queues (DLQs) for unprocessable Kafka messages
- Idempotent consumers to prevent duplicate processing
- Health checks and readiness probes for Kubernetes
- Graceful degradation when AI services are unavailable
- Persistent queues to avoid message loss
- Horizontal Pod Autoscaling (HPA) for traffic spikes
- Centralized logging and tracing for rapid diagnosis

---
# 23. Data Architecture

## 23.1 Overview

SentinelAI adopts a **polyglot persistence architecture**, where multiple specialized data stores are used based on workload characteristics rather than relying on a single database technology.

This approach ensures:

- High performance
- Scalability
- Flexibility
- Fault isolation
- Optimized storage
- Efficient querying
- Better operational management

Each service owns its data and interacts only through well-defined APIs or events, preventing tight coupling and ensuring domain independence.

---

## 23.2 Data Storage Strategy

| Data Type | Storage Technology | Purpose |
|------------|-------------------|----------|
| Users | PostgreSQL | Identity Management |
| Complaints | PostgreSQL | Transactional Data |
| Investigation Notes | PostgreSQL | Operational Data |
| Audit Logs | PostgreSQL | Compliance |
| Digital Evidence | MinIO | Object Storage |
| Images | MinIO | Binary Storage |
| Videos | MinIO | Binary Storage |
| Audio | MinIO | Binary Storage |
| OCR Results | PostgreSQL | Structured Metadata |
| AI Responses | PostgreSQL | AI Outputs |
| Entity Relationships | Neo4j | Graph Analytics |
| Investigation Graph | Neo4j | Criminal Networks |
| Cache | Redis | High-Speed Access |
| Sessions | Redis | Authentication |
| Background Tasks | Redis | Celery Broker |
| Search Index (Future) | Elasticsearch/OpenSearch | Full Text Search |

---

## 23.3 Database Ownership

Each microservice exclusively owns its database schema.

```text
Authentication Service
        │
        ▼
 PostgreSQL

Complaint Service
        │
        ▼
 PostgreSQL

Evidence Service
        │
        ▼
 MinIO + PostgreSQL

Knowledge Graph
        │
        ▼
 Neo4j

Notification Service
        │
        ▼
 PostgreSQL

Recommendation Engine
        │
        ▼
 PostgreSQL

Cache Layer
        │
        ▼
 Redis
```

No service directly modifies another service's data.

---

# 24. Database Interaction Patterns

## 24.1 Command Pattern

Write operations follow synchronous REST communication.

Example:

```text
Citizen

↓

Complaint API

↓

Complaint Service

↓

PostgreSQL
```

---

## 24.2 Query Pattern

Read operations may retrieve information from:

- PostgreSQL
- Redis
- Neo4j

depending on data type.

---

## 24.3 Event Pattern

Data synchronization occurs through Kafka.

Example:

```text
Complaint Created

↓

Kafka

↓

Graph Service

↓

Neo4j Updated
```

This avoids distributed transactions.

---

## 24.4 Read Optimization

Frequently accessed data is cached.

Examples:

- Dashboard statistics
- User profile
- Complaint counts
- AI recommendations
- Frequently viewed complaints

Redis significantly reduces database load.

---

# 25. Transaction Management

SentinelAI follows the **Database per Service** pattern.

Distributed transactions are intentionally avoided.

Instead, consistency is achieved through:

- Event-driven updates
- Idempotent processing
- Retry mechanisms
- Event replay
- Compensating actions

---

## Example

Complaint submission:

Step 1

Store complaint.

Step 2

Publish Kafka event.

Step 3

AI processing starts.

Step 4

Notification generated.

Each operation is independent.

---

# 26. Caching Strategy

Redis provides high-speed caching.

## Cached Objects

- User Profile
- Complaint Summary
- Dashboard Metrics
- JWT Blacklist
- Session Metadata
- Frequently Used AI Results
- Graph Statistics

---

## Cache Policies

| Data | TTL |
|------|-----|
| User Profile | 30 minutes |
| Dashboard | 5 minutes |
| Complaint Summary | 15 minutes |
| AI Summary | 60 minutes |
| Search Results | 10 minutes |

---

## Cache Invalidation

Occurs when:

- Complaint updated
- Profile modified
- Investigation completed
- AI response regenerated

---

# 27. Storage Architecture

## 27.1 Object Storage

Digital evidence is stored in MinIO.

Supported formats:

- Images
- Videos
- Audio
- PDF
- ZIP
- CSV
- Office Documents

Metadata remains in PostgreSQL.

---

## 27.2 Object Naming

Objects use UUIDs.

Example:

```
evidence/

2026/

07/

complaint-4c91/

efcb6a18-image.jpg
```

Benefits:

- No filename collisions
- Easier backup
- Secure URLs

---

## 27.3 Evidence Metadata

Stored separately.

Includes:

- Original filename
- MIME type
- SHA256 hash
- Upload timestamp
- Owner
- Complaint ID
- Virus scan status
- OCR status
- AI processing status

---

# 28. AI Architecture

## 28.1 Overview

Artificial Intelligence is implemented as an independent service layer.

```text
Evidence

↓

AI Orchestrator

↓

OCR

↓

Entity Extraction

↓

Knowledge Graph

↓

LLM

↓

Recommendation Engine
```

The orchestrator coordinates all AI pipelines.

---

## 28.2 OCR Pipeline

```text
Document

↓

Preprocessing

↓

OCR Engine

↓

Text Cleanup

↓

Entity Detection

↓

Database
```

Capabilities

- Receipts
- Screenshots
- PDFs
- Bank statements
- Identity documents

---

## 28.3 Speech Pipeline

```text
Audio

↓

Noise Reduction

↓

Speech-to-Text

↓

Speaker Separation

↓

Keyword Detection

↓

Scam Detection

↓

Transcript Storage
```

---

## 28.4 Entity Resolution

Extracts entities including:

- Phone Numbers
- Email Addresses
- URLs
- UPI IDs
- IFSC Codes
- Account Numbers
- Person Names
- Organization Names
- Locations

Entities are normalized before storage.

---

## 28.5 Knowledge Graph

```text
Phone

↓

Complaint

↓

Suspect

↓

Bank Account

↓

Merchant

↓

UPI

↓

Citizen
```

Neo4j maintains relationships between entities.

Supports:

- Shortest Path
- Community Detection
- Centrality Analysis
- Connected Components

---

## 28.6 Retrieval-Augmented Generation (RAG)

The RAG system provides explainable AI.

Workflow:

```text
Investigator Query

↓

Embedding

↓

Vector Search

↓

Retrieved Context

↓

LLM

↓

Grounded Response
```

Advantages:

- Reduced hallucinations
- Explainable recommendations
- Evidence-backed responses

---

## 28.7 Recommendation Engine

Generates:

- Investigation priorities
- Similar complaints
- Related entities
- Risk scores
- Officer recommendations
- Next investigative actions

Outputs include confidence scores.

---

# 29. Data Flow Architecture

## Complaint Submission

```text
Citizen

↓

Complaint Portal

↓

API Gateway

↓

Complaint Service

↓

PostgreSQL

↓

Kafka Event

↓

AI Orchestrator

↓

OCR

↓

Graph

↓

Recommendation

↓

Investigation Dashboard
```

---

## Investigation Flow

```text
Officer Opens Case

↓

Retrieve Complaint

↓

Retrieve Evidence

↓

Graph Analysis

↓

AI Summary

↓

Recommendation Engine

↓

Officer Decision
```

---

## Notification Flow

```text
Complaint Updated

↓

Kafka

↓

Notification Service

↓

Email

↓

SMS

↓

In-App Notification
```

---

# 30. Sequence Diagrams

## Complaint Registration

```text
Citizen

│

Complaint Portal

│

API Gateway

│

Complaint Service

│

Database

│

Kafka

│

AI Services

│

Notification Service
```

Execution sequence

1. Citizen submits complaint.

2. Complaint validated.

3. Complaint stored.

4. Event published.

5. AI workflow starts.

6. Notification sent.

---

# 31. State Transition Models

## Complaint State Machine

```text
Draft

↓

Submitted

↓

Validated

↓

Assigned

↓

Investigation

↓

Evidence Requested

↓

Evidence Received

↓

Resolved

↓

Closed
```

---

## Evidence State

```text
Uploaded

↓

Virus Scan

↓

OCR

↓

AI Analysis

↓

Verified

↓

Archived
```

---

## AI Workflow

```text
Pending

↓

Queued

↓

Running

↓

Completed

↓

Stored

↓

Available
```

---

# 32. Scalability Architecture

SentinelAI supports horizontal scaling through Kubernetes.

Scalable components include:

- API Gateway
- FastAPI Services
- AI Workers
- Kafka Consumers
- Celery Workers
- OCR Workers
- Graph Workers

Stateless services enable unlimited horizontal expansion.

---

## Auto Scaling

Horizontal Pod Autoscaler (HPA) monitors:

- CPU
- Memory
- Request Rate
- Queue Length

Scaling occurs automatically.

---

# 33. High Availability

The architecture eliminates single points of failure.

Strategies include:

- Multiple API replicas
- Database replication
- Redis Sentinel
- Kafka replication
- Multiple MinIO nodes
- Kubernetes self-healing
- Health probes
- Rolling deployments

---

# 34. Multi-Environment Architecture

Three primary environments are maintained.

| Environment | Purpose |
|-------------|---------|
| Development | Feature implementation |
| Staging | Pre-production validation |
| Production | Live operations |

Each environment maintains:

- Separate databases
- Independent Kubernetes namespaces
- Dedicated secrets
- Independent monitoring
- Isolated storage

---

# 35. Architecture Decision Records (ADRs)

Major architectural decisions include:

| ADR | Decision | Rationale |
|------|----------|-----------|
| ADR-001 | Microservices | Independent deployment and scalability |
| ADR-002 | FastAPI | High-performance async backend |
| ADR-003 | React + TypeScript | Maintainable frontend architecture |
| ADR-004 | PostgreSQL | ACID-compliant transactional storage |
| ADR-005 | Neo4j | Efficient relationship analysis |
| ADR-006 | MinIO | Scalable object storage |
| ADR-007 | Kafka | Reliable event streaming |
| ADR-008 | Redis | High-performance caching |
| ADR-009 | Kubernetes | Container orchestration |
| ADR-010 | AI as Independent Services | Model isolation and independent deployment |

---

# 36. Architectural Trade-offs

The architecture intentionally favors:

- Modularity over simplicity
- Scalability over minimal infrastructure
- Event-driven consistency over distributed transactions
- Explainability over opaque AI
- Service isolation over shared databases

These trade-offs increase operational complexity but provide long-term maintainability, resilience, and extensibility for an enterprise-scale cybercrime investigation platform.

---
# 37. Security Architecture

## 37.1 Overview

Security is a foundational architectural concern in SentinelAI and is incorporated into every layer of the platform rather than being treated as an independent subsystem. The platform adopts a **Defense-in-Depth** strategy combined with **Zero Trust Architecture**, ensuring that every request, service, user, and workload is continuously authenticated, authorized, monitored, and audited.

The security architecture protects against both external cyber threats and insider misuse while maintaining compliance with enterprise security standards.

Primary security objectives include:

- Protect citizen data
- Secure digital evidence
- Prevent unauthorized investigations
- Maintain data integrity
- Ensure confidentiality
- Provide complete auditability
- Support forensic investigations
- Enable regulatory compliance

---

# 38. Identity & Access Management (IAM)

## 38.1 Authentication Architecture

Authentication is centralized through the Authentication Service.

Supported authentication methods:

- Email + Password
- Mobile OTP
- JWT Access Token
- JWT Refresh Token

Future Support:

- Aadhaar eKYC
- OAuth 2.0
- SAML
- Government Identity Provider
- Multi-Factor Authentication (MFA)

Authentication Flow:

```text
User

↓

API Gateway

↓

Authentication Service

↓

PostgreSQL

↓

JWT Access Token

↓

Authorized Requests
```

---

## 38.2 Authorization

Authorization follows Role-Based Access Control (RBAC).

Roles include:

- Citizen
- Investigation Officer
- Senior Officer
- Intelligence Analyst
- Administrator

Every API endpoint defines:

- Required role
- Required permissions
- Resource ownership
- Access scope

Example:

```
Citizen
    ↓
Own Complaints Only

Officer
    ↓
Assigned Complaints

Senior Officer
    ↓
Department Complaints

Administrator
    ↓
System-wide Access
```

---

## 38.3 Permission Model

Permissions are grouped by domain.

Example:

Complaint

- complaint.create
- complaint.read
- complaint.update
- complaint.assign
- complaint.close

Evidence

- evidence.upload
- evidence.view
- evidence.verify
- evidence.delete

Administration

- user.manage
- role.manage
- audit.view
- config.manage

AI

- ai.generate
- ai.review
- ai.override

---

# 39. Zero Trust Architecture

SentinelAI adopts a **Never Trust, Always Verify** model.

Core principles:

- Authenticate every request
- Authorize every action
- Encrypt all communications
- Continuously validate identity
- Assume breach
- Minimize privilege
- Monitor continuously

Every service authenticates every incoming request, even from internal services.

---

## Service Authentication

Microservices authenticate using:

- Mutual TLS (mTLS)
- Service Tokens
- Kubernetes Service Accounts

No service is implicitly trusted.

---

# 40. API Security

## 40.1 API Gateway Security

The API Gateway provides:

- JWT Validation
- Rate Limiting
- IP Filtering
- Request Validation
- Response Compression
- CORS Enforcement
- Security Headers

---

## 40.2 Request Validation

Every API validates:

- JSON schema
- Input size
- File size
- File type
- MIME type
- User permissions

---

## 40.3 Rate Limiting

Example policy:

| Endpoint | Limit |
|------------|---------|
| Login | 5/minute |
| Complaint Submission | 20/hour |
| AI Chat | 60/minute |
| Evidence Upload | 100/day |

---

## 40.4 Secure Headers

Responses include:

- HSTS
- X-Frame-Options
- X-Content-Type-Options
- CSP
- Referrer Policy

---

# 41. Data Security

## 41.1 Encryption

### Data in Transit

TLS 1.3

Applied to:

- Browser
- APIs
- Microservices
- Databases

---

### Data at Rest

Encrypted:

- PostgreSQL
- Neo4j
- Redis
- MinIO

Algorithm:

AES-256

---

## 41.2 Password Storage

Passwords are never stored in plaintext.

Algorithm:

Argon2id

Alternative:

bcrypt

---

## 41.3 Secret Management

Secrets are never committed to source code.

Stored using:

- Kubernetes Secrets
- External Secret Manager
- Environment Variables

Examples:

- JWT Secret
- Database Password
- API Keys
- SMTP Credentials
- AI Model Tokens

---

# 42. Network Architecture

```text
Internet

↓

Cloud Load Balancer

↓

NGINX Ingress

↓

API Gateway

↓

Microservices

↓

Databases
```

---

## Network Segmentation

Three security zones:

### Public Zone

Contains:

- Load Balancer
- NGINX

---

### Application Zone

Contains:

- FastAPI Services
- AI Services
- Workers

---

### Data Zone

Contains:

- PostgreSQL
- Neo4j
- Redis
- MinIO

No direct public access.

---

## Internal Communication

Uses:

- Kubernetes Networking
- mTLS
- Private DNS
- Service Accounts

---

# 43. Infrastructure Security

Infrastructure security follows Kubernetes best practices.

Measures include:

- Non-root containers
- Read-only filesystems
- Pod Security Standards
- Network Policies
- Resource Limits
- Admission Controllers

---

## Container Security

Every container is:

- Scanned
- Signed
- Versioned
- Immutable

Tools:

- Trivy
- SonarQube
- GitHub Actions

---

## Image Policy

Only approved images:

- Official Python
- Official PostgreSQL
- Official Redis
- Official Neo4j

No untrusted container images.

---

# 44. Observability Architecture

SentinelAI provides complete observability through three pillars:

- Metrics
- Logs
- Traces

---

## Metrics

Collected using:

Prometheus

Metrics include:

- CPU
- Memory
- Requests/sec
- AI latency
- Kafka lag
- Queue length

---

## Visualization

Grafana dashboards include:

- API Dashboard
- AI Dashboard
- Database Dashboard
- Infrastructure Dashboard
- Security Dashboard

---

## Logging

Centralized using:

Loki

Logs include:

- API Logs
- Authentication
- Investigation
- AI
- Kubernetes
- Audit

---

## Distributed Tracing

Jaeger tracks requests across services.

Example:

```text
Citizen Request

↓

Gateway

↓

Complaint Service

↓

Kafka

↓

OCR

↓

Entity Service

↓

Graph

↓

Recommendation

↓

Response
```

Each request has a unique Trace ID.

---

# 45. Monitoring Strategy

Monitoring categories:

Application

- Errors
- Latency
- Throughput

Infrastructure

- CPU
- Memory
- Storage

Database

- Slow Queries
- Connections
- Replication

AI

- Model latency
- GPU utilization
- Queue size
- Accuracy

Security

- Failed logins
- Permission violations
- Suspicious activity

---

# 46. Disaster Recovery

Objectives:

| Metric | Target |
|---------|---------|
| RTO | <2 hours |
| RPO | <15 minutes |

---

## Backup Strategy

PostgreSQL

- Daily Full
- Hourly Incremental

Neo4j

- Daily Backup

MinIO

- Object Replication

Redis

- Snapshot

Kubernetes

- Configuration Backup

---

## Recovery Strategy

Recovery order:

1. Kubernetes Cluster
2. Databases
3. Object Storage
4. Kafka
5. Backend Services
6. AI Services
7. Frontend

---

# 47. Business Continuity

SentinelAI is designed to continue operating during partial failures.

Examples:

AI unavailable

↓

Complaint registration continues.

Notification service unavailable

↓

Messages queued.

OCR unavailable

↓

Evidence stored.

Graph unavailable

↓

Investigation continues.

Graceful degradation prevents total service outages.

---

# 48. Performance Optimization

Optimization strategies include:

Application

- Async APIs
- Connection Pooling
- Batch Processing

Database

- Indexing
- Query Optimization
- Read Replicas

Caching

- Redis
- HTTP Cache
- Browser Cache

AI

- Model Quantization
- GPU Scheduling
- Request Batching

Infrastructure

- Horizontal Scaling
- Autoscaling
- Load Balancing

---

# 49. Future Architectural Evolution

Future releases are expected to introduce:

## Multi-Tenant Architecture

Support for multiple organizations with isolated data and configurable deployments.

---

## Service Mesh

Adoption of Istio or Linkerd for:

- Traffic Management
- mTLS Enforcement
- Advanced Routing
- Observability
- Policy Enforcement

---

## Event Sourcing

Critical domains such as complaint management and investigation workflows may transition to Event Sourcing and CQRS to improve scalability, auditability, and historical replay.

---

## AI Enhancements

Planned capabilities include:

- Agentic AI Investigators
- Autonomous Investigation Workflows
- Multi-Agent Collaboration
- Federated Learning
- Continuous Model Retraining
- Real-Time Threat Intelligence
- Generative Investigation Reports
- Explainable Decision Graphs

---

## Geographic Expansion

Future deployments may support:

- State-level instances
- National deployments
- Cross-agency collaboration
- International cybercrime intelligence exchange

---

# 50. Architecture Summary

The SentinelAI architecture is designed around modern enterprise engineering principles:

- Cloud-native deployment
- Domain-driven microservices
- Event-driven communication
- Polyglot persistence
- AI as independent services
- Zero Trust security
- Kubernetes orchestration
- Complete observability
- Horizontal scalability
- Explainable AI
- High availability
- Enterprise-grade resilience

This architecture enables SentinelAI to evolve from a cybercrime reporting platform into a comprehensive AI-powered cybercrime intelligence ecosystem capable of supporting large-scale investigative operations while maintaining security, performance, and maintainability.

---

# End of 02_System_Architecture.md

This concludes the **System Architecture** document. It establishes the architectural foundation for all subsequent documentation, including backend implementation, database design, AI services, frontend applications, deployment, security, and operational procedures. All remaining documents in the SentinelAI Developer Documentation repository should align with the principles, patterns, and architectural decisions defined here.