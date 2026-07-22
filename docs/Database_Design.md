# 04_Database_Design.md

# SentinelAI Database Design

**Version:** 2.0  
**Project:** SentinelAI – AI-Powered Cybercrime Investigation & Intelligence Platform

---

# Table of Contents

1. Database Philosophy
2. Design Goals
3. Persistence Architecture
4. Polyglot Storage Strategy
5. Database Technology Selection
6. High-Level Data Architecture
7. Domain-Based Database Design
8. Data Ownership
9. Entity Relationship Overview
10. Database Naming Standards
11. Data Types & Conventions
12. Primary Key Strategy
13. Foreign Key Strategy
14. Soft Delete Strategy
15. Audit Strategy
16. Versioning Strategy
17. Multi-Tenancy Considerations
18. Data Lifecycle
19. Storage Architecture
20. Summary

---
# 1. Database Philosophy

The SentinelAI database is designed around four core principles:

- Simplicity
- Reliability
- Scalability
- Cost Efficiency

Unlike enterprise deployments that rely on numerous specialized databases (Neo4j, Elasticsearch, Kafka Streams, MongoDB, etc.), SentinelAI adopts a **hybrid open-source architecture** that minimizes operational complexity while preserving enterprise-grade capabilities.

The database layer is optimized to:

- operate entirely on open-source software,
- run efficiently on consumer hardware,
- support future horizontal scaling,
- maintain ACID guarantees for transactional data,
- enable AI-driven analytics and graph intelligence,
- and remain portable across cloud providers.

The architecture follows the principle:

> **Use the simplest technology capable of solving the problem effectively.**

---

# 2. Design Goals

The database design aims to satisfy the following objectives.

## Functional Goals

- Store structured complaint data
- Manage user accounts and RBAC
- Store investigation workflows
- Store evidence metadata
- Support semantic AI search
- Support fraud network analysis
- Enable audit logging
- Enable reporting

---

## Non-Functional Goals

- High reliability
- Fast query execution
- Minimal infrastructure cost
- Easy backup
- Easy migration
- Strong consistency
- Horizontal scalability
- Secure storage

---

# 3. Persistence Architecture

SentinelAI uses a **hybrid persistence architecture**, where each storage technology is selected based on its strengths.

Rather than forcing every workload into a single database, the platform separates concerns into four specialized storage layers.

```text
                    SentinelAI

                           │

      ┌────────────────────┼─────────────────────┐

      │                    │                     │

 PostgreSQL          ChromaDB              MinIO

      │                    │                     │

Structured Data      Embeddings          Binary Files

      │

      ▼

NetworkX (Generated Dynamically)
```

Unlike traditional graph databases, fraud intelligence graphs are generated dynamically from relational data using **NetworkX**, eliminating the need for an additional graph database while retaining advanced graph analytics capabilities.

---

# 4. Polyglot Storage Strategy

The platform employs **polyglot persistence**, where different storage technologies are responsible for different classes of data.

| Storage Engine | Responsibility |
|---------------|----------------|
| PostgreSQL | Primary transactional database |
| ChromaDB | Vector embeddings for semantic search |
| MinIO | Object storage for files |
| NetworkX | In-memory graph analytics generated from PostgreSQL |

This architecture significantly reduces deployment complexity while maintaining high performance for each workload.

---

# 5. Database Technology Selection

## PostgreSQL

PostgreSQL serves as the **system of record**.

Responsibilities include:

- Users
- Roles
- Complaints
- Investigations
- Evidence Metadata
- Notifications
- AI Results
- Reports
- Audit Logs
- Entity Relationships

Reasons for selection:

- ACID compliance
- Mature ecosystem
- Full-text search
- JSONB support
- Excellent indexing
- Open source
- Wide community support

---

## ChromaDB

ChromaDB stores semantic vector embeddings used by Retrieval-Augmented Generation (RAG) and intelligent search.

Stored objects include:

- Complaint embeddings
- Investigation summaries
- OCR text embeddings
- Knowledge base embeddings
- AI-generated reports

Advantages:

- Open source
- Lightweight
- Persistent storage
- Fast similarity search
- Easy Python integration

---

## MinIO

MinIO provides S3-compatible object storage.

Objects stored include:

- Images
- Videos
- PDFs
- Audio
- Screenshots
- Documents
- Generated reports

Benefits:

- Self-hosted
- Open source
- High performance
- S3 API compatibility
- Zero licensing cost

---

## NetworkX

Instead of maintaining a dedicated graph database, SentinelAI constructs fraud investigation graphs dynamically using **NetworkX**.

Graphs are generated from relational data stored in PostgreSQL.

Supported analyses include:

- Fraud ring detection
- Shortest path analysis
- Community detection
- Centrality measures
- Connected components
- Relationship visualization

This approach eliminates the operational overhead of a graph database while supporting sophisticated investigative workflows.

---

# 6. High-Level Data Architecture

The data architecture is organized into logical domains, each representing a core business capability.

```text
                     Users

                        │

                        ▼

                 Authentication

                        │

                        ▼

                  Complaint Module

          ┌─────────────┼──────────────┐

          ▼             ▼              ▼

      Evidence     Investigation   Notifications

          │             │

          ▼             ▼

      AI Processing   Reporting

             │

             ▼

      Audit & Analytics
```

Each domain owns its data while maintaining referential integrity through well-defined relationships.

---

# 7. Domain-Based Database Design

The database is divided into the following domains:

## Identity Domain

Responsible for:

- Users
- Roles
- Permissions
- Sessions
- Authentication Tokens

---

## Complaint Domain

Responsible for:

- Complaint Registration
- Complaint Categories
- Complaint Status
- Assignments
- Timelines

---

## Evidence Domain

Responsible for:

- File Metadata
- OCR Results
- Evidence Classification
- Hash Values
- Storage References

---

## Investigation Domain

Responsible for:

- Case Assignments
- Officer Notes
- Investigation Actions
- Recommendations

---

## AI Domain

Responsible for:

- AI Predictions
- Model Metadata
- Confidence Scores
- Explainability Results
- Embeddings

---

## Reporting Domain

Responsible for:

- Reports
- Exports
- Dashboard Metrics
- Analytics

---

## Audit Domain

Responsible for:

- User Activities
- System Events
- Configuration Changes
- Security Logs

---

# 8. Data Ownership

Every business domain owns its data.

This reduces coupling between modules and simplifies future microservice decomposition.

| Domain | Owner |
|----------|---------|
| Users | Identity Service |
| Complaints | Complaint Service |
| Evidence | Evidence Service |
| Investigation | Investigation Service |
| AI | AI Service |
| Reports | Reporting Service |
| Audit | Audit Service |

Each service has write access only to its own entities, while read access to other domains is controlled through service APIs.

---

# 9. Entity Relationship Overview

The high-level relationship model is illustrated below.

```text
User
 │
 ├──────────────┐
 │              │
 ▼              ▼
Complaint     Notification
 │
 ├──────────────┐
 │              │
 ▼              ▼
Evidence   Investigation
 │              │
 └──────┬───────┘
        ▼
     AI Result
        │
        ▼
      Report
```

This model forms the foundation for the detailed relational schema described in subsequent sections.

---

# 10. Database Naming Standards

To ensure consistency across the schema, the following naming conventions are adopted:

| Component | Convention |
|-----------|------------|
| Tables | snake_case (plural) |
| Columns | snake_case |
| Primary Keys | id |
| Foreign Keys | <entity>_id |
| Indexes | idx_<table>_<column> |
| Unique Constraints | uq_<table>_<column> |
| Foreign Keys | fk_<table>_<column> |
| Check Constraints | chk_<table>_<column> |

Examples:

- users
- complaints
- evidence_files
- investigation_notes

---

# 11. Data Types & Conventions

Standardized data types improve consistency and portability.

| Data | PostgreSQL Type |
|------|-----------------|
| Identifier | UUID |
| Name | VARCHAR(150) |
| Email | VARCHAR(255) |
| Phone | VARCHAR(20) |
| Description | TEXT |
| Status | VARCHAR(50) |
| Timestamp | TIMESTAMPTZ |
| JSON Data | JSONB |
| Boolean | BOOLEAN |
| Confidence Score | DECIMAL(5,2) |

UUIDs are used as primary keys across all tables to ensure uniqueness and simplify future distributed deployments.

---

# 12. Primary Key Strategy

All major entities use UUID Version 4 as their primary key.

Advantages include:

- Globally unique identifiers
- No collision during distributed operations
- Easier data merging
- Better support for offline data synchronization

Example:

```text
550e8400-e29b-41d4-a716-446655440000
```

---

# 13. Foreign Key Strategy

Foreign keys enforce referential integrity between related entities.

Rules:

- Every child record references a valid parent.
- Cascading deletes are avoided for critical business data.
- Updates use ON UPDATE CASCADE where appropriate.
- Deletes use soft deletion rather than physical removal.

---

# 14. Soft Delete Strategy

Business records are never permanently removed.

Each table includes:

- is_deleted
- deleted_at
- deleted_by

Deleted records remain available for:

- audits
- investigations
- legal compliance
- recovery

---

# 15. Audit Strategy

Every business entity includes audit fields:

- created_at
- created_by
- updated_at
- updated_by

Critical operations are additionally recorded in a dedicated **audit_logs** table for forensic analysis.

---

# 16. Versioning Strategy

Certain entities maintain historical versions to preserve change history.

Version-controlled entities include:

- Complaints
- Investigation Reports
- AI Recommendations
- Evidence Metadata

Each version stores:

- version_number
- modified_by
- modified_at
- change_summary

---

# 17. Multi-Tenancy Considerations

Although SentinelAI is initially deployed as a single-tenant application, the schema is designed to support future multi-tenancy.

A `tenant_id` column can be introduced across business tables with minimal schema changes, enabling logical isolation of organizational data.

---

# 18. Data Lifecycle

The lifecycle of business data follows the sequence:

```text
Create
   │
   ▼
Active
   │
   ▼
Updated
   │
   ▼
Archived
   │
   ▼
Soft Deleted
```

Retention policies ensure compliance with legal and operational requirements while preventing unnecessary data growth.

---

# 19. Storage Architecture

```text
                 Frontend

                    │

                    ▼

                 FastAPI

                    │

      ┌─────────────┼─────────────┐

      ▼             ▼             ▼

 PostgreSQL     ChromaDB       MinIO

      │

      ▼

 NetworkX Analytics
```

This layered architecture ensures that each storage component is utilized for workloads it handles most efficiently.

---

# 20. Summary

The SentinelAI database architecture balances **performance, simplicity, scalability, and cost-efficiency** by combining PostgreSQL, ChromaDB, MinIO, and NetworkX into a cohesive persistence layer.

Key characteristics include:

- PostgreSQL as the primary transactional database.
- ChromaDB for semantic vector search.
- MinIO for object storage.
- NetworkX for dynamic fraud graph analytics.
- UUID-based identifiers.
- Soft deletion and comprehensive auditing.
- Future-ready schema supporting multi-tenancy and horizontal scaling.

This foundation enables advanced AI capabilities while remaining lightweight, fully open-source, and deployable at zero infrastructure cost.

---

---

# 21. PostgreSQL Architecture

## 21.1 Overview

PostgreSQL serves as the **primary transactional database** of SentinelAI and acts as the **Single Source of Truth (SSOT)** for all structured business data.

Every core module persists its data in PostgreSQL, while specialized storage engines (ChromaDB and MinIO) maintain only derived or auxiliary information.

PostgreSQL is responsible for:

- User Management
- Authentication
- Complaints
- Evidence Metadata
- Investigation Workflow
- Notifications
- AI Results Metadata
- Reports
- Audit Logs
- Entity Relationships
- System Configuration

---

## 21.2 Database Characteristics

| Property | Value |
|-----------|-------|
| Database Engine | PostgreSQL 16+ |
| Encoding | UTF-8 |
| Timezone | UTC |
| UUID Support | UUID v4 |
| JSON Support | JSONB |
| Full Text Search | Enabled |
| Transactions | ACID |
| Isolation Level | Read Committed |

---

# 22. Database Schema Organization

Instead of placing every table in the **public** schema, SentinelAI organizes tables into logical PostgreSQL schemas.

```text
sentinel_ai

├── auth
├── complaint
├── evidence
├── investigation
├── ai
├── notification
├── reporting
├── audit
├── config
└── public
```

Advantages:

- Better organization
- Easier permissions
- Easier maintenance
- Future microservice migration
- Reduced naming conflicts

---

# 23. Core Entity Overview

The platform consists of the following primary entities.

```text
User

Role

Permission

Complaint

Complaint Category

Complaint Status

Evidence

Evidence Type

Investigation

Investigation Note

AI Result

Entity

Relationship

Notification

Report

Audit Log

System Configuration
```

---

# 24. Entity Relationship Diagram (High Level)

```text
                Role
                 │
                 │
                 ▼
              Users
                 │
        ┌────────┴────────┐
        │                 │
        ▼                 ▼
 Complaints         Notifications
        │
        │
 ┌──────┴────────────┐
 │                   │
 ▼                   ▼
Evidence       Investigation
 │                   │
 │                   ▼
 │              Investigation Notes
 │
 ▼
AI Results
 │
 ▼
Reports

```

---

# 25. Normalization Strategy

The relational schema follows the **Third Normal Form (3NF)**.

Goals:

- Eliminate redundancy
- Preserve integrity
- Reduce update anomalies
- Improve consistency

Certain dashboard queries may use **materialized views** for denormalized read optimization.

---

# 26. Common Table Standards

Every business table follows the same conventions.

Mandatory columns:

| Column | Type |
|----------|------|
| id | UUID |
| created_at | TIMESTAMPTZ |
| updated_at | TIMESTAMPTZ |
| created_by | UUID |
| updated_by | UUID |
| is_deleted | BOOLEAN |
| deleted_at | TIMESTAMPTZ |

This ensures consistent auditing across the platform.

---

# 27. Authentication Schema

Schema:

```text
auth
```

Tables:

```text
roles

permissions

role_permissions

users

user_sessions

refresh_tokens

login_history
```

---

# 28. Users Table

Stores all registered platform users.

## users

| Column | Type | Constraint |
|----------|------|-----------|
| id | UUID | PK |
| role_id | UUID | FK |
| first_name | VARCHAR(100) | NOT NULL |
| last_name | VARCHAR(100) | NOT NULL |
| email | VARCHAR(255) | UNIQUE |
| phone | VARCHAR(20) | UNIQUE |
| password_hash | TEXT | NOT NULL |
| profile_image | TEXT | NULL |
| department | VARCHAR(100) | NULL |
| designation | VARCHAR(100) | NULL |
| status | VARCHAR(20) | Active/Inactive |
| last_login | TIMESTAMPTZ | NULL |
| created_at | TIMESTAMPTZ | |
| updated_at | TIMESTAMPTZ | |
| is_deleted | BOOLEAN | |

Indexes

```text
email

phone

role_id

status
```

---

# 29. Roles Table

## roles

| Column | Type |
|----------|------|
| id | UUID |
| role_name | VARCHAR(100) |
| description | TEXT |

Examples

- Citizen
- Investigation Officer
- Senior Officer
- Intelligence Analyst
- Administrator

---

# 30. Permissions Table

Stores fine-grained permissions.

Examples

```text
complaint.create

complaint.read

complaint.update

complaint.delete

investigation.assign

report.export

dashboard.view

admin.manage
```

---

# 31. Role Permission Mapping

Many-to-many table.

```text
role_permissions

role_id

permission_id
```

---

# 32. User Sessions

Tracks active logins.

| Column |
|----------|
| session_id |
| user_id |
| refresh_token |
| device |
| browser |
| ip_address |
| login_time |
| expiry_time |

---

# 33. Complaint Schema

Schema

```text
complaint
```

Tables

```text
complaints

complaint_categories

complaint_status_history

complaint_assignments

complaint_comments
```

---

# 34. Complaints Table

Core business entity.

| Column | Type |
|----------|------|
| id | UUID |
| complaint_number | VARCHAR(30) |
| citizen_id | UUID |
| category_id | UUID |
| title | VARCHAR(250) |
| description | TEXT |
| priority | VARCHAR(30) |
| status | VARCHAR(30) |
| incident_date | TIMESTAMP |
| incident_location | TEXT |
| assigned_officer | UUID |
| risk_score | DECIMAL(5,2) |
| created_at | TIMESTAMPTZ |

---

Indexes

```text
complaint_number

status

priority

category_id

assigned_officer

created_at
```

---

# 35. Complaint Categories

Reference table.

Examples

```text
Online Fraud

UPI Scam

Investment Scam

Identity Theft

Social Media Crime

Phishing

Credit Card Fraud

Cyber Bullying

Ransomware

Other
```

---

# 36. Complaint Status History

Tracks every status transition.

```text
Draft

Submitted

Validated

Assigned

Investigation

Resolved

Closed
```

Columns

```text
id

complaint_id

old_status

new_status

changed_by

changed_at

remarks
```

---

# 37. Complaint Assignments

Stores assignment history.

```text
complaint_id

officer_id

assigned_by

assigned_at

remarks
```

Multiple assignments are preserved.

---

# 38. Complaint Comments

Internal discussion.

Columns

```text
id

complaint_id

user_id

comment

visibility

created_at
```

Visibility

- Public

- Internal

---

# 39. Evidence Schema

Schema

```text
evidence
```

Tables

```text
evidence_files

evidence_types

ocr_results

evidence_hashes
```

---

# 40. Evidence Files

Stores metadata only.

Actual files reside in MinIO.

| Column | Type |
|----------|------|
| id | UUID |
| complaint_id | UUID |
| uploaded_by | UUID |
| evidence_type | VARCHAR(50) |
| object_path | TEXT |
| original_filename | TEXT |
| mime_type | VARCHAR(100) |
| file_size | BIGINT |
| sha256_hash | CHAR(64) |
| upload_time | TIMESTAMPTZ |
| processing_status | VARCHAR(30) |

---

Indexes

```text
complaint_id

sha256_hash

processing_status
```

---

# 41. OCR Results

Stores extracted text.

| Column |
|----------|
| id |
| evidence_id |
| language |
| extracted_text |
| confidence |
| processing_time |
| model_version |

The extracted text is later embedded into ChromaDB for semantic search.

---

# 42. Evidence Hashes

Supports duplicate detection.

```text
hash

algorithm

created_at
```

Algorithms

- SHA256

- MD5 (optional)

---

# 43. Investigation Schema

Tables

```text
investigations

investigation_notes

recommendations
```

---

# 44. Investigations

Stores investigation metadata.

| Column |
|----------|
| id |
| complaint_id |
| lead_officer |
| status |
| opened_at |
| closed_at |
| resolution |
| confidence |

---

# 45. Investigation Notes

Every investigator note.

```text
note

author

visibility

created_at
```

Supports chronological investigation timelines.

---

# 46. Recommendations

Stores AI-assisted recommendations.

Columns

```text
recommendation

confidence

accepted

accepted_by

created_at
```

---

# 47. AI Schema

Tables

```text
ai_results

entity_relationships

embeddings_metadata

model_registry
```

---

# 48. AI Results

Stores inference metadata.

| Column |
|----------|
| id |
| complaint_id |
| model_name |
| model_version |
| prediction |
| confidence |
| explanation |
| inference_time |

Raw vectors are stored in ChromaDB rather than PostgreSQL.

---

# 49. Entity Relationships

One of the most important tables.

Instead of Neo4j, all discovered entities are stored relationally.

Columns

| Column |
|----------|
| id |
| source_entity |
| source_type |
| target_entity |
| target_type |
| relationship |
| confidence |
| discovered_by |
| complaint_id |

Example

| Source | Relationship | Target |
|---------|--------------|--------|
| Phone | Owns | UPI |
| UPI | Linked To | Bank Account |
| Email | Registered With | Social Media |
| Device | Used By | Citizen |

NetworkX reads this table and builds the fraud graph dynamically.

---

# 50. Notification Schema

Tables

```text
notifications

notification_templates
```

Notifications

```text
id

user_id

title

message

channel

status

read_at
```

Channels

- Email

- SMS

- In-App

---

# 51. Reporting Schema

Tables

```text
reports

report_exports
```

Reports

```text
report_name

generated_by

generated_at

download_link
```

---

# 52. Audit Schema

One of the largest tables.

```text
audit_logs
```

Columns

```text
id

user_id

action

entity

entity_id

old_value

new_value

ip_address

user_agent

timestamp
```

Old/New values use JSONB.

---

# 53. Configuration Schema

Stores system configuration.

Examples

```text
AI Models

SMTP

JWT

Storage

OCR Settings

Thresholds

Dashboard Settings
```

---

# 54. Database Relationships Summary

```text
Role
 │
 ▼
Users
 │
 ▼
Complaints
 │
 ├──────────────┐
 ▼              ▼
Evidence   Investigation
 │              │
 ▼              ▼
OCR       Investigation Notes
 │
 ▼
AI Results
 │
 ▼
Reports

Users
 │
 ▼
Audit Logs

Users
 │
 ▼
Notifications
```

---


---

# 55. Primary Key Strategy

## 55.1 Overview

Every business entity in SentinelAI uses a **UUID Version 4** as its primary key.

This approach offers several advantages over sequential integer IDs:

- Globally unique identifiers
- No collisions during distributed operations
- Easier data synchronization
- Safer external exposure
- Simplified data migration
- Better support for future microservices

Example:

```text
550e8400-e29b-41d4-a716-446655440000
```

Primary keys are generated by PostgreSQL using the `gen_random_uuid()` function provided by the `pgcrypto` extension.

---

# 56. Foreign Key Strategy

Foreign keys maintain referential integrity between related entities.

## Principles

- Every child row references a valid parent.
- Cascading deletes are avoided for business-critical data.
- Updates cascade only when safe.
- Soft deletion is preferred over physical deletion.

### Example Relationships

```text
Users
   │
   ├── Complaints
   ├── Notifications
   ├── Reports
   └── Audit Logs

Complaints
   │
   ├── Evidence
   ├── Investigation
   ├── AI Results
   └── Comments
```

---

# 57. Constraint Strategy

Every table should enforce data integrity through constraints.

## Primary Keys

```text
PRIMARY KEY
```

---

## Foreign Keys

```text
FOREIGN KEY
```

---

## Unique Constraints

Examples:

```text
email

phone

complaint_number

sha256_hash
```

---

## Check Constraints

Examples

Priority

```text
LOW

MEDIUM

HIGH

CRITICAL
```

Status

```text
OPEN

ASSIGNED

IN_PROGRESS

RESOLVED

CLOSED
```

Confidence Score

```text
0

<= score <=100
```

---

## NOT NULL

Mandatory fields always use

```text
NOT NULL
```

---

# 58. Indexing Strategy

Proper indexing is essential for maintaining fast query performance.

Indexes are created based on query frequency rather than every column.

---

## Single Column Indexes

Frequently queried columns

```text
email

phone

complaint_number

status

category_id

assigned_officer

created_at

upload_time
```

---

## Composite Indexes

Frequently combined filters.

Examples

```text
(status, priority)

(category_id, status)

(assigned_officer, status)

(citizen_id, created_at)

(complaint_id, upload_time)
```

---

## Partial Indexes

Useful for filtering active records.

Example

```sql
WHERE is_deleted = FALSE
```

Benefits

- Smaller index size
- Faster lookups
- Reduced storage

---

## Unique Indexes

Applied to

- Email
- Phone
- Complaint Number
- SHA256 Hash

---

# 59. Full-Text Search

Instead of Elasticsearch, SentinelAI uses PostgreSQL's built-in **Full-Text Search (FTS)**.

Advantages

- Zero additional infrastructure
- Fast
- Transactional
- Open source
- Integrated with PostgreSQL

---

## Searchable Fields

Complaint

- Title
- Description

Evidence

- OCR Text

Investigation

- Notes

Reports

- Summary

AI

- Recommendation

---

## Search Pipeline

```text
Complaint

↓

Text Normalization

↓

tsvector

↓

GIN Index

↓

Fast Search
```

---

## Search Indexes

GIN indexes are created on searchable columns.

Benefits

- Millisecond searches
- Ranking
- Phrase matching
- Language support

---

# 60. JSONB Usage

Certain data structures vary significantly in shape and are unsuitable for rigid relational schemas.

Examples

AI explanations

```json
{
  "model":"Qwen2.5",
  "confidence":96.5,
  "reasoning":[]
}
```

---

OCR Metadata

```json
{
  "pages":3,
  "language":"English",
  "rotation":2
}
```

---

Audit Changes

```json
{
 "old":{},
 "new":{}
}
```

---

Benefits

- Flexible schema
- Indexable
- Queryable
- Efficient storage

---

# 61. Materialized Views

Dashboards should not repeatedly execute expensive aggregation queries.

Instead, SentinelAI uses Materialized Views.

---

Examples

Daily Complaint Statistics

Officer Performance

Category Distribution

Fraud Trends

Monthly Analytics

---

Workflow

```text
Tables

↓

Aggregation

↓

Materialized View

↓

Dashboard
```

---

Refresh Strategy

```text
Hourly

Daily

Manual Refresh
```

depending on business requirements.

---

# 62. Database Views

Views simplify frequently used joins.

Examples

## Active Complaints

```text
vw_active_complaints
```

---

## Officer Dashboard

```text
vw_officer_dashboard
```

---

## Investigation Summary

```text
vw_investigation_summary
```

---

## Evidence Overview

```text
vw_evidence_overview
```

---

Benefits

- Simpler queries
- Reduced duplication
- Security abstraction

---

# 63. Partitioning Strategy

As data grows, large tables become slower.

The following tables should support partitioning.

| Table | Partition |
|----------|-------------|
| complaints | Year |
| audit_logs | Month |
| notifications | Month |
| evidence_files | Year |

---

Example

```text
complaints

├──2026

├──2027

├──2028
```

Advantages

- Faster scans
- Easier archival
- Smaller indexes

---

# 64. Query Optimization

## General Rules

Always

- Use indexes
- Avoid SELECT *
- Paginate results
- Filter before joins
- Limit returned columns

---

## Pagination

Preferred

```text
LIMIT

OFFSET
```

Future enhancement

Cursor Pagination

---

## Batch Queries

Instead of

100 individual queries

Use

1 batch query

---

## Avoid

Nested loops on large tables.

Repeated joins.

Unused indexes.

---

# 65. Transactions

Business operations execute inside PostgreSQL transactions.

Example

Complaint Registration

```text
Insert Complaint

↓

Insert Timeline

↓

Insert Audit

↓

Commit
```

Failure

↓

Rollback

---

Characteristics

- Atomic
- Consistent
- Isolated
- Durable

---

# 66. Stored Procedures

Business logic primarily resides in FastAPI.

Stored procedures are reserved for

- Bulk processing
- Scheduled maintenance
- Reporting
- Cleanup
- Statistics generation

Advantages

- Faster execution
- Reduced network traffic

---

# 67. Database Triggers

Triggers automate repetitive operations.

Examples

After Insert

Complaint

↓

Create Audit Record

---

Evidence Upload

↓

Generate SHA256

---

Complaint Closed

↓

Update Statistics

---

Benefits

- Automation
- Consistency
- Reduced application code

---

# 68. Row-Level Security (RLS)

Although the application enforces RBAC, PostgreSQL Row-Level Security provides an additional layer of protection.

Example

Citizen

Can only access

Own complaints

Officer

Can access

Assigned investigations

Administrator

Can access

Everything

---

Future implementation

```sql
CREATE POLICY
```

per table.

---

# 69. Soft Delete Architecture

Instead of deleting records

```sql
DELETE
```

SentinelAI performs

```sql
UPDATE

is_deleted = TRUE
```

Additional fields

```text
deleted_at

deleted_by
```

Advantages

- Recovery
- Auditing
- Legal compliance

---

# 70. Archival Strategy

Inactive records are archived periodically.

Lifecycle

```text
Active

↓

Inactive

↓

Archive

↓

Cold Storage
```

Examples

Completed investigations

Older notifications

Expired sessions

Archived reports

---

# 71. Backup Strategy

Three levels of backup are maintained.

---

Level 1

Database Dump

Daily

---

Level 2

Incremental WAL Backup

Continuous

---

Level 3

Monthly Snapshot

Archive

---

Suggested Tools

- pg_dump
- pg_restore
- pg_basebackup

---

# 72. Disaster Recovery

Recovery Objectives

| Metric | Target |
|---------|---------|
| RPO | <15 minutes |
| RTO | <1 hour |

Recovery Process

```text
Restore Backup

↓

Replay WAL

↓

Integrity Check

↓

Application Validation

↓

Resume Service
```

---

# 73. Performance Monitoring

Database metrics should be continuously monitored.

Metrics

Connections

Query Time

Slow Queries

Deadlocks

Cache Hit Ratio

Index Usage

Transactions/sec

Storage Growth

---

Recommended Tools

- pgAdmin
- PostgreSQL Statistics Views
- Grafana
- Prometheus

---

# 74. Database Migration Strategy

Schema evolution is managed using **Alembic**.

Migration Workflow

```text
Model Change

↓

Generate Migration

↓

Review

↓

Test

↓

Deploy

↓

Verify
```

Migration Rules

- One logical change per migration
- Never edit applied migrations
- Always provide downgrade scripts
- Test on staging before production

---

# 75. Data Integrity Rules

To ensure long-term consistency, SentinelAI enforces the following rules:

### Identity

- Email must be unique.
- Phone numbers must be unique.

### Complaints

- Complaint numbers are immutable.
- A complaint cannot exist without a citizen.
- Every complaint must have a valid status.

### Evidence

- Every evidence file belongs to one complaint.
- Duplicate files are detected using SHA-256 hashes.
- Evidence metadata remains even if the object is archived.

### Investigation

- An investigation cannot exist without a complaint.
- Status transitions follow defined workflows.

### AI

- Every AI inference records the model version and confidence score.
- Embeddings stored in ChromaDB reference the PostgreSQL record ID.

### Audit

- Audit records are append-only.
- Audit entries cannot be modified or deleted.

---

# 76. Scalability Roadmap

The current database architecture is optimized for free deployment while remaining future-ready.

### Phase 1 (Current)

- PostgreSQL
- ChromaDB
- MinIO
- NetworkX

### Phase 2

- Read Replicas
- Redis Cache
- Background Workers (Celery)

### Phase 3

- PostgreSQL Partitioning
- PgBouncer Connection Pooling
- Horizontal Scaling

### Phase 4

- Optional migration to distributed databases if required
- Optional graph database integration (only if graph workloads become dominant)

---

---

# 77. Graph Intelligence Overview

## 77.1 Purpose

One of the primary objectives of SentinelAI is to uncover hidden relationships between entities involved in cybercrime investigations.

Rather than relying solely on relational queries, the platform constructs an **investigation graph** from structured data stored in PostgreSQL. This graph enables investigators to identify fraud rings, discover indirect relationships, prioritize suspects, and visualize complex interaction networks.

Unlike traditional graph database solutions, SentinelAI uses **NetworkX** to generate graphs dynamically from relational data, eliminating the need for a separate graph database while retaining advanced graph analytics capabilities.

---

## 77.2 Objectives

The graph intelligence layer enables:

- Fraud ring detection
- Multi-hop relationship discovery
- Entity linkage analysis
- Network visualization
- Risk scoring
- Community detection
- Suspicious transaction tracing
- Explainable AI recommendations

---

# 78. Dynamic Graph Architecture

## Overview

The graph is not permanently stored.

Instead, it is generated whenever analysis is requested.

```text
PostgreSQL

│

├── Users

├── Complaints

├── Evidence

├── Entity Relationships

├── Investigations

└── AI Results

        │

        ▼

Data Loader

        │

        ▼

NetworkX Graph

        │

        ▼

Graph Algorithms

        │

        ▼

Visualization / AI / Reports
```

Advantages

- No synchronization issues
- Single source of truth
- Zero graph database maintenance
- Lightweight deployment
- Easy backup
- Fully open-source

---

# 79. Graph Components

The graph consists of:

## Nodes

Represent entities.

## Edges

Represent relationships.

Each edge includes:

- relationship type
- confidence
- source
- timestamp

---

# 80. Node Types

The graph supports multiple node categories.

## Person

Examples

- Citizen
- Suspect
- Witness
- Investigation Officer

Attributes

```text
id

name

phone

email

risk_score
```

---

## Financial

Examples

- Bank Account
- UPI ID
- Credit Card
- Wallet

---

## Device

Examples

- Mobile
- Laptop
- IMEI
- MAC Address
- Browser Fingerprint

---

## Communication

Examples

- Phone Number
- Email
- Social Media Account
- Telegram
- WhatsApp

---

## Location

Examples

- City
- State
- GPS Coordinate
- IP Address

---

## Digital Evidence

Examples

- Image
- Video
- Audio
- PDF
- Screenshot

---

## Investigation

Examples

- Complaint
- Case
- Report

---

# 81. Relationship Types

Relationships describe interactions between entities.

Examples

| Relationship | Meaning |
|--------------|----------|
| OWNS | Person owns account |
| USED_BY | Device used by person |
| REGISTERED_WITH | Email registered with service |
| TRANSFERRED_TO | Money transfer |
| CONTACTED | Phone communication |
| LOGGED_IN_FROM | Login source |
| UPLOADED | Uploaded evidence |
| ASSOCIATED_WITH | Generic relationship |
| REPORTED_IN | Appears in complaint |
| LOCATED_AT | Geographic relationship |

---

# 82. Graph Construction Pipeline

The graph is generated through a multi-stage pipeline.

```text
PostgreSQL

↓

Complaint Records

↓

Evidence Metadata

↓

OCR Results

↓

Entity Extraction

↓

Relationship Resolution

↓

NetworkX Graph

↓

Analytics

↓

Visualization
```

---

# 83. Entity Extraction Pipeline

Entities are extracted from structured and unstructured sources.

Sources

- Complaint descriptions
- OCR text
- Investigation notes
- Uploaded documents
- Audio transcripts
- AI-generated summaries

Pipeline

```text
Document

↓

Preprocessing

↓

Named Entity Recognition

↓

Normalization

↓

Deduplication

↓

Entity Resolution

↓

Relationship Discovery

↓

PostgreSQL
```

---

## Extracted Entity Types

- Person
- Phone Number
- Email
- UPI ID
- Bank Account
- IP Address
- URL
- Domain
- Device ID
- Social Media Handle
- Cryptocurrency Wallet
- Aadhaar/PAN (if legally permissible and properly protected)
- Transaction ID

---

# 84. Entity Normalization

Different representations of the same entity are standardized.

Examples

```text
+91-9876543210

9876543210

09876543210
```

↓

Normalized

```text
9876543210
```

---

Email

```text
USER@gmail.com

user@gmail.com
```

↓

```text
user@gmail.com
```

---

Benefits

- Eliminates duplicates
- Improves matching accuracy
- Reduces graph complexity

---

# 85. Entity Resolution

Entity resolution determines whether multiple observations refer to the same real-world entity.

Matching signals include:

- Exact identifiers
- Phone numbers
- Email addresses
- UPI IDs
- Bank accounts
- Device fingerprints
- OCR similarity
- Name similarity
- Address similarity

Similarity scores determine whether entities are merged or remain separate.

---

# 86. Graph Generation Algorithm

The graph generation process consists of the following stages.

```text
Load Entities

↓

Load Relationships

↓

Create Nodes

↓

Create Edges

↓

Attach Attributes

↓

Calculate Metrics

↓

Return Graph
```

The graph exists only in memory during analysis.

---

# 87. Fraud Ring Detection

Fraud rings consist of groups of entities exhibiting unusually dense connections.

Typical indicators include:

- Shared phone numbers
- Shared devices
- Shared bank accounts
- Repeated transactions
- Shared IP addresses
- Multiple complaints linked to the same entity

Pipeline

```text
Network Graph

↓

Connected Components

↓

Community Detection

↓

Risk Evaluation

↓

Fraud Ring
```

---

# 88. Community Detection

Communities represent groups of highly connected entities.

Supported algorithms include:

- Louvain Method
- Label Propagation
- Girvan-Newman
- Greedy Modularity

Outputs

- Community ID
- Member Count
- Internal Connectivity
- Community Risk Score

---

# 89. Centrality Analysis

Centrality identifies influential entities within the investigation graph.

Metrics

### Degree Centrality

Measures the number of direct connections.

---

### Betweenness Centrality

Measures how often a node lies on shortest paths.

Useful for identifying intermediaries.

---

### Closeness Centrality

Measures how quickly a node can reach others.

---

### Eigenvector Centrality

Measures influence based on connections to other influential nodes.

---

### PageRank

Ranks entities according to network importance.

Useful for identifying major suspects.

---

# 90. Shortest Path Investigation

Investigators often need to determine how two entities are connected.

Example

```text
Citizen

↓

Phone

↓

UPI

↓

Bank Account

↓

Suspect
```

The shortest path algorithm reconstructs these relationships automatically.

Supported algorithms

- Dijkstra
- Breadth-First Search
- A*

---

# 91. Risk Scoring Model

Every node receives a dynamic risk score.

Factors

| Factor | Weight |
|----------|---------|
| Complaint Frequency | 25% |
| Financial Connections | 20% |
| Device Sharing | 15% |
| Community Membership | 15% |
| Previous Investigations | 15% |
| AI Confidence | 10% |

Example

```text
Risk Score

0–25

Low

26–50

Moderate

51–75

High

76–100

Critical
```

The score is recalculated whenever new evidence is added.

---

# 92. Explainable Graph Intelligence

Every graph-based recommendation includes an explanation.

Example

```text
Recommendation

Investigate Phone Number 9876543210

Reason

Appears in

6 complaints

Connected to

3 UPI IDs

Shares

2 devices

PageRank

0.82

Risk Score

91
```

This improves investigator trust and supports explainable AI.

---

# 93. Graph Visualization

SentinelAI uses **PyVis** to generate interactive investigation graphs.

Features

- Zoom
- Pan
- Search
- Node filtering
- Edge filtering
- Community coloring
- Dynamic layouts
- Physics simulation
- Export to HTML

Visualization Workflow

```text
NetworkX Graph

↓

PyVis

↓

Interactive HTML

↓

Frontend Dashboard
```

---

# 94. Integration with AI & RAG

Graph intelligence enhances Retrieval-Augmented Generation (RAG) by providing contextual relationships that complement semantic search.

Workflow

```text
User Query

↓

ChromaDB

↓

Relevant Documents

↓

Graph Context

↓

Merged Context

↓

LLM

↓

Grounded Response
```

Example

A search for a suspect retrieves:

- Complaint history
- Related evidence
- Connected entities
- Fraud community
- Investigation timeline

This richer context improves the quality and explainability of AI-generated responses.

---

# 95. Performance Optimization

Although graphs are generated dynamically, performance remains efficient through several optimizations.

## Selective Loading

Only entities relevant to the requested investigation are loaded into memory.

---

## Cached Graph Metrics

Frequently used metrics (e.g., risk scores, PageRank) can be cached and refreshed after significant data changes.

---

## Efficient Queries

Entity and relationship data are retrieved using indexed PostgreSQL queries to minimize loading time.

---

## Incremental Updates

When possible, only modified portions of the graph are recalculated instead of rebuilding the entire graph.

---

# 96. Security Considerations

Graph data may expose sensitive relationships and must be protected.

Measures include:

- RBAC enforcement before graph generation
- Row-level filtering based on user permissions
- Audit logging of graph queries
- Encryption of sensitive identifiers at rest
- Masking of personally identifiable information where appropriate

Only authorized investigators can access relationship visualizations.

---

# 97. Future Graph Evolution

The current architecture is designed to scale without major redesign.

### Current (v2.0)

- PostgreSQL
- NetworkX
- PyVis

### Future Enhancements

- Real-time graph updates
- Streaming relationship analysis
- Temporal graph analytics
- Geospatial graph overlays
- Knowledge graph enrichment
- Optional migration to Neo4j or Apache AGE if graph workloads become very large

Because the graph construction logic is abstracted from storage, migrating to a dedicated graph database in the future would require minimal changes to application logic.

---

# 98. Graph Intelligence Summary

The SentinelAI graph intelligence layer transforms relational investigation data into a rich analytical network without requiring a dedicated graph database.

Key characteristics include:

- Dynamic graph construction from PostgreSQL
- NetworkX-based analytics
- Entity extraction and resolution
- Fraud ring detection
- Community analysis
- Centrality metrics
- Explainable recommendations
- Interactive visualization with PyVis
- Seamless integration with AI and RAG
- Zero-cost, open-source deployment

This approach delivers sophisticated investigative capabilities while remaining lightweight, maintainable, and fully aligned with the project's goal of being **100% free to build and deploy**.

---


---

# 99. ChromaDB Architecture

## 99.1 Overview

SentinelAI uses **ChromaDB** as its vector database to enable semantic search and Retrieval-Augmented Generation (RAG).

Unlike PostgreSQL, which stores structured transactional data, ChromaDB stores **high-dimensional vector embeddings** generated from textual information.

This separation allows the system to perform similarity searches efficiently while keeping PostgreSQL as the authoritative source of business data.

---

## 99.2 Responsibilities

ChromaDB stores embeddings for:

- Complaint descriptions
- OCR extracted text
- Investigation notes
- AI-generated summaries
- Knowledge base articles
- Frequently Asked Questions (FAQs)
- Cybercrime laws and guidelines
- Standard Operating Procedures (SOPs)

---

## 99.3 Architecture

```text
Complaint

Evidence

OCR

Notes

Knowledge Base

        │

        ▼

Embedding Model

        │

        ▼

Vector

        │

        ▼

ChromaDB
```

---

## 99.4 Collections

Each data category is stored in a separate collection.

| Collection | Purpose |
|------------|----------|
| complaints | Complaint embeddings |
| evidence | OCR embeddings |
| investigations | Investigation notes |
| reports | AI-generated reports |
| knowledge_base | Cybercrime knowledge |
| policies | Legal documents |
| faq | Frequently asked questions |

---

## 99.5 Metadata

Each vector stores metadata.

Example

```json
{
  "document_id":"UUID",
  "complaint_id":"UUID",
  "source":"OCR",
  "created_at":"2026-07-21",
  "language":"English",
  "model":"bge-small-en-v1.5"
}
```

---

## 99.6 Retrieval Workflow

```text
User Query

↓

Embedding Model

↓

Query Vector

↓

ChromaDB

↓

Top K Matches

↓

PostgreSQL Lookup

↓

LLM

↓

Response
```

---

## 99.7 Embedding Strategy

Recommended embedding model

```
BAAI/bge-small-en-v1.5
```

Reasons

- Free
- Lightweight
- High accuracy
- Fast inference
- Runs locally
- Supports CPU inference

---

# 100. MinIO Object Storage

## 100.1 Overview

MinIO is the centralized object storage system for SentinelAI.

Large binary files are never stored inside PostgreSQL.

Instead

PostgreSQL stores only

- metadata
- file hashes
- object paths

while MinIO stores the actual files.

---

## 100.2 Stored Objects

- Images
- Videos
- Audio
- PDFs
- Office Documents
- ZIP Files
- Generated Reports
- Evidence Archives

---

## 100.3 Bucket Design

```text
sentinelai-evidence

sentinelai-reports

sentinelai-temp

sentinelai-backups

sentinelai-exports
```

---

## 100.4 Upload Workflow

```text
Frontend

↓

FastAPI

↓

Validation

↓

Virus Scan

↓

SHA256

↓

MinIO

↓

PostgreSQL Metadata
```

---

## 100.5 Metadata Stored in PostgreSQL

- Object Path
- Bucket
- MIME Type
- SHA256
- Upload Time
- Size
- Uploader
- Processing Status

---

## 100.6 Advantages

- S3 Compatible
- High Performance
- Free
- Self Hosted
- Docker Support
- Horizontal Scalability

---

# 101. Data Synchronization Strategy

SentinelAI maintains synchronization across PostgreSQL, ChromaDB, and MinIO.

## PostgreSQL

Stores

Business metadata

↓

References

↓

Object Paths

↓

Vector IDs

---

## ChromaDB

Stores

Vectors only

↓

Never stores business logic

---

## MinIO

Stores

Files only

↓

Never stores metadata

---

## Synchronization Flow

```text
Upload

↓

MinIO

↓

Metadata

↓

PostgreSQL

↓

Embedding

↓

ChromaDB
```

---

# 102. Backup Strategy

SentinelAI follows the **3-2-1 Backup Principle**.

- 3 copies of data
- 2 different storage media
- 1 offsite backup

---

## PostgreSQL

Tool

```
pg_dump
```

Frequency

Daily

---

## ChromaDB

Persistent directory backup

Daily

---

## MinIO

Bucket replication

Nightly

---

## Configuration

Git repository

+

encrypted backup

---

# 103. Disaster Recovery

Recovery process

```text
Restore PostgreSQL

↓

Restore MinIO

↓

Restore ChromaDB

↓

Rebuild Graph

↓

Restart Services
```

---

## Recovery Objectives

| Metric | Target |
|---------|---------|
| RPO | < 15 minutes |
| RTO | < 60 minutes |

---

# 104. Data Retention Policy

Different data categories have different retention periods.

| Data | Retention |
|--------|-----------|
| Complaints | Permanent |
| Evidence | Permanent (unless legally deleted) |
| Investigation Notes | Permanent |
| Reports | 7 Years |
| Audit Logs | 7 Years |
| Login History | 1 Year |
| Sessions | Until Expiry |
| Cache | Configurable TTL |

These policies can be adjusted to meet organizational or legal requirements.

---

# 105. Data Archival

Older records are archived to reduce operational database size.

Lifecycle

```text
Active

↓

Completed

↓

Archived

↓

Cold Storage
```

Archiving applies to

- Closed complaints
- Historical reports
- Expired sessions
- Old notifications

---

# 106. Database Security

## Authentication

- Strong passwords
- JWT Authentication
- Role-Based Access Control (RBAC)

---

## Authorization

Application-level authorization is enforced by FastAPI.

Future enhancement

- PostgreSQL Row-Level Security

---

## Encryption

### Data in Transit

TLS

---

### Data at Rest

- PostgreSQL disk encryption
- MinIO server-side encryption
- Encrypted backups

---

## Password Storage

Passwords are never stored directly.

Recommended algorithm

```
Argon2id
```

---

# 107. Sensitive Data Protection

Certain fields require additional protection.

Examples

- Aadhaar Number (if stored)
- PAN Number
- Bank Account Number
- UPI ID
- Mobile Number
- Email Address

Recommended measures

- Encryption where required
- Data masking in logs
- Access restrictions
- Audit trails for sensitive access

---

# 108. Audit & Compliance

Every important operation generates an audit event.

Tracked actions include:

- Login
- Logout
- Complaint Creation
- Complaint Updates
- Evidence Upload
- Investigation Changes
- AI Recommendation Generation
- Report Export
- Role Changes
- Configuration Updates

Audit records include:

- User
- Timestamp
- IP Address
- Action
- Resource
- Previous Value
- New Value

Audit records are immutable.

---

# 109. Capacity Planning

The database is designed to support growth without major redesign.

Estimated capacities

| Component | Initial Capacity |
|-----------|------------------|
| Users | 100,000+ |
| Complaints | 5 Million+ |
| Evidence Metadata | 20 Million+ |
| Audit Records | 100 Million+ |
| Vector Embeddings | 10 Million+ |
| Object Storage | Limited by disk capacity |

These figures assume proper indexing, partitioning, and routine maintenance.

---

# 110. Monitoring & Maintenance

Routine maintenance tasks include:

### PostgreSQL

- VACUUM
- ANALYZE
- REINDEX (when required)
- Backup verification
- Slow query analysis

---

### ChromaDB

- Collection optimization
- Embedding consistency checks
- Orphan vector cleanup

---

### MinIO

- Bucket health monitoring
- Object integrity verification
- Storage utilization tracking

---

### Monitoring Metrics

- Database connections
- Query latency
- Index usage
- Disk utilization
- Backup status
- Failed authentication attempts
- Storage growth
- Vector search latency

Recommended tools

- pgAdmin
- Prometheus
- Grafana

---

# 111. Database Maintenance Schedule

| Task | Frequency |
|------|-----------|
| Full PostgreSQL Backup | Daily |
| Incremental WAL Backup | Continuous |
| ChromaDB Backup | Daily |
| MinIO Backup | Daily |
| VACUUM ANALYZE | Weekly |
| REINDEX (if required) | Monthly |
| Storage Cleanup | Monthly |
| Backup Restore Test | Quarterly |
| Security Audit | Quarterly |
| Capacity Review | Quarterly |

---

# 112. Cost Optimization Strategy

SentinelAI is intentionally designed to be deployable at **zero infrastructure cost** for development and demonstration purposes.

### Development Environment

- PostgreSQL Community Edition
- ChromaDB
- MinIO
- Docker Compose
- Ollama
- NetworkX

All components are open source and run locally.

### Optional Free Cloud Deployment

- Frontend: Vercel
- Backend: Render (Free Tier) or Railway (if free credits are available)
- PostgreSQL: Neon Free Tier
- MinIO: Self-hosted on the backend server or local VPS
- ChromaDB: Local persistent volume
- Ollama: Local machine or GPU-enabled workstation

This architecture avoids dependency on proprietary cloud services while remaining portable to enterprise infrastructure if needed.

---

# 113. Database Architecture Summary

The SentinelAI persistence layer combines relational storage, vector search, object storage, and graph analytics into a cohesive, cost-effective architecture.

```text
                     React Frontend
                           │
                           ▼
                     FastAPI Backend
                           │
     ┌───────────────┬───────────────┬───────────────┐
     ▼               ▼               ▼               ▼
 PostgreSQL      ChromaDB         MinIO         NetworkX
 (Business)      (Vectors)        (Files)       (Analytics)
```

### Key Characteristics

- **PostgreSQL**: Primary transactional database and system of record.
- **ChromaDB**: Semantic vector storage for RAG and AI search.
- **MinIO**: S3-compatible object storage for evidence and reports.
- **NetworkX**: Dynamic graph analytics built from PostgreSQL data.
- **Docker Compose**: Simple local deployment with zero licensing costs.
- **Open-source AI stack**: Ollama, PaddleOCR, Whisper, and Sentence Transformers.

This architecture provides enterprise-inspired capabilities while remaining lightweight, maintainable, and fully free to build, making it ideal for academic projects, hackathons, and portfolio demonstrations.

---

# End of 04_Database_Design.md

This completes the **Database Design** document. It defines the complete persistence architecture, relational schema, graph intelligence model, vector storage strategy, object storage, security, backup policies, and operational practices for SentinelAI, providing a comprehensive blueprint for implementation.