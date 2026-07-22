# 05_AI_and_ML_Services.md

# SentinelAI AI & Machine Learning Services

**Version:** 2.0

**Project:** SentinelAI – AI-Powered Cybercrime Investigation & Intelligence Platform

---

# Table of Contents

1. AI Vision
2. AI Design Philosophy
3. AI System Objectives
4. Agentic AI Architecture
5. AI Technology Stack
6. AI Service Layer
7. AI Orchestrator
8. AI Agents
9. Shared Memory Architecture
10. AI Request Lifecycle
11. AI Processing Pipeline
12. AI Communication Model
13. AI Service Registry
14. AI Execution Modes
15. Summary

---

# 1. AI Vision

SentinelAI aims to become an intelligent cybercrime investigation assistant rather than simply a prediction engine.

Traditional AI systems execute isolated machine learning models that return predictions without understanding context or collaborating with other components.

SentinelAI instead adopts an **Agentic AI Architecture**, where multiple specialized AI agents cooperate to analyze evidence, retrieve knowledge, detect fraud, reason over relationships, and generate explainable recommendations.

The objective is not merely automation, but **AI-assisted investigation**, where every recommendation is transparent, traceable, and supported by evidence.

---

# 2. AI Design Philosophy

The AI layer is guided by the following principles.

## Explainability First

Every AI decision must include supporting evidence, confidence scores, and reasoning.

No "black-box" predictions are presented to investigators.

---

## Human-in-the-Loop

AI assists investigators.

AI never replaces investigators.

Final decisions remain with authorized officers.

---

## Agent Collaboration

Instead of one large model solving every task,

multiple specialized agents solve individual problems and collaborate.

---

## Modular Design

Every AI capability is implemented as an independent agent.

Agents can be:

- upgraded
- replaced
- retrained

without affecting the remaining system.

---

## Open Source First

Every AI component is selected from open-source technologies.

No proprietary APIs are required.

---

## Offline Capability

The complete AI stack should operate without internet connectivity.

This enables secure deployments within government networks.

---

# 3. AI System Objectives

The AI layer provides the following capabilities.

### Evidence Understanding

- OCR
- Image Analysis
- Audio Transcription
- Document Parsing

---

### Knowledge Discovery

- Semantic Search
- RAG
- Context Retrieval
- Similar Case Discovery

---

### Fraud Intelligence

- Entity Resolution
- Relationship Discovery
- Network Analysis
- Fraud Ring Detection

---

### Decision Support

- Risk Assessment
- AI Recommendations
- Investigation Guidance

---

### Report Generation

- Investigation Summary
- AI Explanation
- Executive Reports

---

# 4. Agentic AI Architecture

Unlike traditional pipelines, SentinelAI organizes its intelligence layer around cooperating AI agents.

```text
                     User Request

                          │

                          ▼

                 AI Orchestrator Agent

                          │

     ┌────────────┬─────────────┬────────────┐

     ▼            ▼             ▼            ▼

 OCR Agent   RAG Agent   Fraud Agent   Report Agent

     │            │             │            │

 Speech Agent Entity Agent Graph Agent Risk Agent

     └────────────┴─────────────┴────────────┘

                 Shared Knowledge Layer

       PostgreSQL • ChromaDB • NetworkX • MinIO
```

The orchestrator determines which agents should participate based on the incoming task.

---

# 5. AI Technology Stack

Every component has been selected to satisfy three requirements:

- Open Source
- Free
- Production Ready

| Component | Technology |
|------------|------------|
| Backend AI | Python |
| Framework | FastAPI |
| LLM Runtime | Ollama |
| Primary LLM | Qwen2.5 Instruct |
| OCR | PaddleOCR |
| Speech-to-Text | Whisper |
| Embeddings | BAAI/bge-small-en-v1.5 |
| Vector Database | ChromaDB |
| Graph Analytics | NetworkX |
| Explainability | SHAP + LIME |
| ML Models | Scikit-Learn, XGBoost, LightGBM |
| Deep Learning | PyTorch |
| NLP | spaCy + Transformers |
| Agent Framework | Custom Lightweight Agent Framework |

Instead of depending on LangGraph, CrewAI, or AutoGen, SentinelAI implements a lightweight orchestration layer tailored to cybercrime investigations. This reduces complexity and avoids unnecessary dependencies while preserving extensibility.

---

# 6. AI Service Layer

The AI subsystem is divided into six logical layers.

```text
Presentation Layer

↓

AI Orchestrator

↓

AI Agents

↓

Shared AI Services

↓

Knowledge Layer

↓

Data Layer
```

---

## Presentation Layer

Receives requests from:

- Citizen Portal
- Police Dashboard
- Admin Dashboard
- REST API

---

## AI Orchestrator

Coordinates all agents.

Handles:

- task planning
- execution
- retries
- response aggregation

---

## AI Agents

Specialized autonomous components.

Each performs one responsibility.

---

## Shared AI Services

Reusable utilities.

Examples

- Embeddings
- Prompt Builder
- Document Parser
- Risk Calculator

---

## Knowledge Layer

Provides contextual information.

Sources

- PostgreSQL
- ChromaDB
- NetworkX
- MinIO

---

## Data Layer

Stores

- evidence
- vectors
- metadata
- relationships
- investigation history

---

# 7. AI Orchestrator

The AI Orchestrator is the central intelligence coordinator.

It performs:

- Task decomposition
- Agent selection
- Workflow planning
- Memory management
- Error handling
- Result aggregation

The orchestrator does **not** perform domain-specific analysis itself. Instead, it delegates work to specialized agents and combines their outputs into a coherent response.

---

## Responsibilities

- Identify user intent.
- Determine required agents.
- Execute agents sequentially or in parallel.
- Resolve dependencies.
- Merge outputs.
- Validate confidence.
- Produce explainable responses.

---

## Example

User

> "Analyze this complaint and identify possible fraud."

Execution

```text
OCR Agent

↓

Entity Agent

↓

Fraud Agent

↓

Graph Agent

↓

Risk Agent

↓

Report Agent
```

The user receives one unified investigation report.

---

# 8. AI Agents

SentinelAI initially includes the following specialized agents.

| Agent | Responsibility |
|---------|---------------|
| OCR Agent | Extract text from images/documents |
| Speech Agent | Convert audio to text |
| Document Agent | Parse PDFs and structured documents |
| Entity Agent | Extract named entities |
| Resolution Agent | Merge duplicate entities |
| Fraud Agent | Detect suspicious patterns |
| Graph Agent | Build investigation graph |
| RAG Agent | Retrieve contextual knowledge |
| Risk Agent | Calculate investigation risk |
| Recommendation Agent | Suggest investigative actions |
| Report Agent | Generate investigation summaries |
| Explainability Agent | Produce human-readable reasoning |

Each agent is stateless and communicates through the orchestrator.

---

# 9. Shared Memory Architecture

Agents exchange information through a shared memory layer rather than direct communication.

```text
AI Orchestrator

        │

        ▼

Shared Memory

        │

────────┼────────────

│

├── PostgreSQL

├── ChromaDB

├── NetworkX

└── MinIO
```

This design simplifies coordination, avoids circular dependencies, and ensures all agents operate on a consistent view of the investigation.

---

# 10. AI Request Lifecycle

Every AI request follows a standardized lifecycle.

```text
Receive Request

↓

Understand Intent

↓

Select Agents

↓

Load Context

↓

Execute Agents

↓

Validate Outputs

↓

Aggregate Results

↓

Generate Explanation

↓

Return Response
```

Each stage records logs, metrics, execution time, and confidence scores for observability and debugging.

---

# 11. AI Processing Pipeline

The general AI workflow is:

```text
Input

↓

Validation

↓

Context Retrieval

↓

Agent Planning

↓

Knowledge Loading

↓

Agent Execution

↓

Reasoning

↓

Confidence Estimation

↓

Explainability

↓

Response
```

This modular pipeline allows new agents to be added without redesigning the overall architecture.

---

# 12. AI Communication Model

Agents never invoke one another directly.

Instead, all communication is mediated by the AI Orchestrator.

Benefits include:

- Loose coupling
- Centralized logging
- Simplified error handling
- Easier testing
- Deterministic workflows

Execution modes:

- Sequential (dependent tasks)
- Parallel (independent tasks)
- Conditional (based on intermediate results)

---

# 13. AI Service Registry

The orchestrator maintains a registry of available agents and their capabilities.

Example:

| Agent | Inputs | Outputs |
|--------|--------|---------|
| OCR Agent | Image | Text |
| Entity Agent | Text | Entities |
| Fraud Agent | Entities | Fraud Indicators |
| Graph Agent | Relationships | Investigation Graph |
| Report Agent | Analysis Results | Investigation Report |

This registry enables dynamic task planning and future extensibility.

---

# 14. AI Execution Modes

The orchestrator supports multiple execution strategies.

### Sequential

Used when tasks depend on previous outputs.

Example:

OCR → Entity Extraction → Fraud Detection

---

### Parallel

Used when tasks are independent.

Example:

- OCR
- Audio Transcription
- Metadata Extraction

executed simultaneously.

---

### Conditional

Agents are executed only if prerequisites are met.

Example:

Run the Graph Agent only if sufficient entities and relationships have been extracted.

---

# 15. Summary

The SentinelAI AI architecture is built around a lightweight, extensible **Agentic AI framework**.

Key characteristics include:

- AI Orchestrator coordinating specialized agents.
- Stateless, modular agent design.
- Shared memory through PostgreSQL, ChromaDB, NetworkX, and MinIO.
- Open-source AI stack running entirely offline.
- Human-in-the-loop decision support.
- Explainability as a first-class design principle.

This architecture provides a robust foundation for advanced cybercrime investigation while remaining lightweight, maintainable, and completely free to build and deploy.

---

---

# 16. AI Agent Ecosystem

## Overview

SentinelAI is built around specialized AI agents, each designed to solve a single problem exceptionally well. Instead of one monolithic AI model attempting to perform every task, each agent has a clearly defined responsibility, inputs, outputs, tools, and decision boundaries.

Every agent follows the same lifecycle:

```text
Receive Task

↓

Load Context

↓

Reason

↓

Use Required Tools

↓

Generate Result

↓

Validate

↓

Store Output

↓

Return Response
```

Each agent is stateless and relies on the AI Orchestrator for workflow management.

---

# 17. OCR Agent

## Purpose

The OCR Agent extracts machine-readable text from uploaded evidence, including images, scanned documents, and screenshots.

---

## Primary Responsibilities

- Image preprocessing
- Optical Character Recognition
- Multi-language detection
- Confidence estimation
- Structured text extraction
- Coordinate extraction (bounding boxes)

---

## Input

- PNG
- JPG
- JPEG
- PDF
- TIFF
- Screenshots

---

## Output

```json
{
    "text": "...",
    "language": "English",
    "confidence": 97.2,
    "bounding_boxes": []
}
```

---

## Internal Pipeline

```text
Image

↓

Resize

↓

Denoise

↓

Deskew

↓

Contrast Enhancement

↓

PaddleOCR

↓

Post Processing

↓

Structured Output
```

---

## Technologies

- PaddleOCR
- OpenCV
- NumPy

---

## Stored Results

PostgreSQL

- OCR metadata

ChromaDB

- embeddings

MinIO

- original image

---

# 18. Speech Agent

## Purpose

Converts audio recordings into searchable text.

Supported formats

- MP3
- WAV
- AAC
- M4A

---

## Pipeline

```text
Audio

↓

Noise Reduction

↓

Voice Activity Detection

↓

Whisper

↓

Speaker Segmentation

↓

Transcript

↓

Embedding
```

---

## Output

```json
{
  "transcript":"...",
  "language":"English",
  "confidence":95.8
}
```

---

## Technologies

- Whisper
- FFmpeg
- PyTorch

---

## Additional Features

Future support

- Speaker Identification
- Emotion Detection
- Keyword Detection

---

# 19. Document Agent

## Purpose

Processes uploaded documents.

Supported

- PDF
- DOCX
- TXT
- HTML
- CSV

---

## Responsibilities

- Structure detection
- Metadata extraction
- Section identification
- Table extraction
- Image extraction

---

## Pipeline

```text
Document

↓

Parser

↓

Section Splitter

↓

Metadata

↓

OCR (if needed)

↓

Chunks

↓

Embedding
```

---

## Technologies

- PyMuPDF
- pdfplumber
- python-docx

---

# 20. Entity Extraction Agent

## Purpose

Extracts cybercrime-relevant entities from text.

---

## Supported Entity Types

### Personal

- Person Name
- Phone Number
- Email
- Address

---

### Financial

- UPI ID
- Bank Account
- IFSC
- Credit Card

---

### Digital

- IP Address
- URL
- Domain
- Device ID
- IMEI
- MAC Address

---

### Investigation

- Complaint Number
- Transaction ID
- FIR Number

---

## Pipeline

```text
Text

↓

Cleaning

↓

NER

↓

Regex

↓

Validation

↓

Normalization

↓

Entities
```

---

## Technologies

- spaCy
- Transformers
- Regex Engine

---

## Output

```json
{
 "entities":[]
}
```

---

# 21. Entity Resolution Agent

## Purpose

Different documents often refer to the same entity differently.

The Entity Resolution Agent determines whether multiple extracted entities refer to the same real-world object.

---

## Matching Criteria

- Phone Number
- Email
- UPI
- Bank Account
- Device Fingerprint
- Address Similarity
- Name Similarity

---

## Example

```text
+91-9876543210

9876543210

09876543210
```

↓

One entity.

---

## Pipeline

```text
Entities

↓

Normalize

↓

Similarity

↓

Merge

↓

Relationship Update
```

---

## Technologies

- RapidFuzz
- Sentence Transformers
- Custom Matching Rules

---

# 22. Fraud Detection Agent

## Purpose

Detects suspicious fraud patterns.

---

## Responsibilities

- Fraud Pattern Detection
- Scam Classification
- Duplicate Complaint Detection
- Suspicious Transactions
- Fraud Ring Identification

---

## Models

- XGBoost
- LightGBM
- Random Forest

---

## Features

- Complaint Frequency
- Device Sharing
- Transaction Count
- Historical Risk
- Community Membership

---

## Output

```json
{
 "fraud_probability":0.93,
 "confidence":95.1
}
```

---

# 23. Graph Intelligence Agent

## Purpose

Builds investigation graphs.

---

## Responsibilities

- Create Nodes
- Create Relationships
- Compute Metrics
- Community Detection
- Fraud Rings

---

## Pipeline

```text
Entities

↓

Relationships

↓

NetworkX

↓

Graph Algorithms

↓

Visualization
```

---

## Algorithms

- PageRank
- Shortest Path
- Connected Components
- Betweenness
- Degree Centrality

---

## Output

Graph

+

Risk Metrics

---

# 24. Risk Assessment Agent

## Purpose

Assigns an overall investigation risk score.

---

## Inputs

- Fraud Probability
- Complaint History
- Relationship Density
- AI Confidence
- Financial Indicators

---

## Risk Levels

| Score | Level |
|---------|--------|
| 0-25 | Low |
| 26-50 | Moderate |
| 51-75 | High |
| 76-100 | Critical |

---

## Formula

```text
Risk

=

Fraud

+

History

+

Graph

+

Financial

+

AI Confidence
```

Weights are configurable through system settings.

---

# 25. RAG Agent

## Purpose

Retrieves contextual knowledge for AI reasoning.

---

## Sources

- ChromaDB
- PostgreSQL
- Knowledge Base
- Previous Complaints
- Investigation Notes
- Cybercrime SOPs

---

## Pipeline

```text
Query

↓

Embedding

↓

Vector Search

↓

Ranking

↓

Context Builder
```

---

## Output

Context Package

---

# 26. Recommendation Agent

## Purpose

Generates investigation recommendations.

---

Examples

- Freeze Account
- Contact Bank
- Link Complaint
- Request Additional Evidence
- Escalate Case

---

## Inputs

- Fraud Score
- Graph
- Similar Cases
- Knowledge Base
- Investigation History

---

## Output

```json
{
 "recommendations":[]
}
```

---

# 27. Report Generation Agent

## Purpose

Produces structured investigation reports.

---

Supported Reports

- Investigation Summary
- AI Analysis
- Risk Assessment
- Executive Summary
- Evidence Summary

---

## Pipeline

```text
Context

↓

LLM

↓

Template

↓

Validation

↓

PDF
```

---

## Technologies

- Ollama
- ReportLab

---

# 28. Explainability Agent

## Purpose

Makes every AI decision understandable.

---

Every AI output must answer

- Why?
- How?
- Based on what evidence?
- Confidence?
- Supporting relationships?

---

## Example

```text
Recommendation

Freeze Account

Reason

Linked to

5 complaints

Confidence

96%

Supporting Evidence

Transaction History

Shared Device

Shared UPI
```

---

## Explainability Components

- SHAP
- LIME
- Rule Engine

---

# 29. Agent Collaboration Framework

Agents rarely work alone.

Example

Complaint Analysis

```text
OCR

↓

Entity Extraction

↓

Entity Resolution

↓

Fraud Detection

↓

Graph Analysis

↓

Risk Assessment

↓

Recommendation

↓

Report Generation
```

---

Evidence Upload

```text
OCR

↓

Embedding

↓

RAG Update
```

---

Voice Recording

```text
Speech

↓

Entity Extraction

↓

Graph Update
```

---

# 30. Agent State Management

Agents are **stateless**.

All state is stored externally.

Storage

- PostgreSQL
- ChromaDB
- MinIO

The orchestrator supplies required context.

Advantages

- Horizontal Scaling
- Fault Tolerance
- Easier Testing

---

# 31. Agent Communication Protocol

Agents never communicate directly.

```text
Agent

↓

AI Orchestrator

↓

Next Agent
```

Benefits

- Centralized logging
- Error recovery
- Retry handling
- Monitoring

---

# 32. Tool Access

Agents use tools rather than implementing every capability internally.

| Tool | Used By |
|--------|---------|
| PostgreSQL | All Agents |
| ChromaDB | RAG Agent |
| NetworkX | Graph Agent |
| MinIO | OCR, Document |
| Ollama | Recommendation, Report |
| PaddleOCR | OCR Agent |
| Whisper | Speech Agent |

---

# 33. Error Recovery

Each agent follows a standard recovery strategy.

```text
Failure

↓

Retry

↓

Fallback

↓

Notify Orchestrator

↓

Continue Workflow
```

Examples

OCR failure

↓

Try lower resolution

Speech failure

↓

Retry with CPU

LLM timeout

↓

Use smaller model

---

# 34. Agent Performance Targets

| Agent | Target |
|---------|---------|
| OCR | <5 sec/image |
| Speech | <15 sec/min audio |
| Entity Extraction | <2 sec |
| Fraud Detection | <3 sec |
| Graph Analysis | <5 sec |
| RAG Retrieval | <1 sec |
| Recommendation | <5 sec |
| Report Generation | <10 sec |

---

# 35. AI Agent Summary

The SentinelAI agent ecosystem consists of autonomous, modular, and explainable AI components coordinated by the AI Orchestrator.

### Key Characteristics

- Single-responsibility agents
- Stateless execution
- Tool-based architecture
- Explainable outputs
- Shared memory model
- Modular replacement of models
- Offline execution
- Fully open-source technology stack

This design ensures that new AI capabilities can be added by introducing additional agents without modifying the existing orchestration framework, making SentinelAI extensible, maintainable, and suitable for long-term evolution.

---


---

# 36. Retrieval-Augmented Generation (RAG) Overview

## 36.1 Purpose

Large Language Models (LLMs) are powerful reasoning engines but suffer from two significant limitations:

- Limited knowledge of organization-specific data.
- Hallucinations when information is unavailable or ambiguous.

To overcome these limitations, SentinelAI adopts a **Retrieval-Augmented Generation (RAG)** architecture.

Instead of relying solely on the LLM's internal knowledge, relevant information is first retrieved from trusted sources and then supplied to the LLM as contextual evidence.

This enables the AI to produce:

- Accurate responses
- Explainable recommendations
- Evidence-backed reasoning
- Domain-specific intelligence

---

## 36.2 Design Goals

The RAG subsystem aims to:

- Ground responses using trusted investigation data.
- Reduce hallucinations.
- Support semantic search.
- Enable explainable AI.
- Maintain offline capability.
- Operate entirely on open-source technologies.

---

# 37. RAG Architecture

```text
                   User Query

                        │

                        ▼

              AI Orchestrator Agent

                        │

                        ▼

                RAG Retrieval Agent

                        │

        ┌───────────────┼────────────────┐

        ▼               ▼                ▼

 PostgreSQL       ChromaDB         NetworkX

        ▼               ▼                ▼

 Structured      Semantic       Relationship

   Data          Retrieval        Context

        └───────────────┬────────────────┘

                        ▼

                Context Builder

                        ▼

                 Prompt Generator

                        ▼

                 Ollama (Qwen2.5)

                        ▼

              Explainability Agent

                        ▼

                 Final Response
```

---

# 38. Knowledge Base Architecture

SentinelAI maintains a structured knowledge base that combines operational data with domain knowledge.

The knowledge base consists of two categories:

## Dynamic Knowledge

Generated during system operation.

Includes:

- Complaints
- Evidence
- Investigation Notes
- OCR Results
- AI Reports
- Fraud Relationships

---

## Static Knowledge

Loaded by administrators.

Includes:

- Cybercrime Laws
- IPC / IT Act References
- RBI Guidelines
- CERT-In Advisories
- Police SOPs
- Investigation Manuals
- Frequently Asked Questions

---

# 39. Knowledge Sources

The RAG system retrieves context from multiple repositories.

| Source | Storage |
|---------|----------|
| Complaint Records | PostgreSQL |
| Investigation Notes | PostgreSQL |
| OCR Text | PostgreSQL + ChromaDB |
| Evidence Metadata | PostgreSQL |
| Fraud Graph | NetworkX |
| Knowledge Base | ChromaDB |
| Legal Documents | ChromaDB |
| SOP Documents | ChromaDB |
| AI Reports | PostgreSQL |

Each source contributes different contextual information.

---

# 40. ChromaDB Collections

To improve retrieval quality, documents are organized into logical collections.

```text
knowledge_base

laws

guidelines

complaints

evidence

investigations

reports

faq

training_material
```

Each collection maintains its own metadata and embedding index.

---

# 41. Embedding Pipeline

Every searchable document is transformed into a dense vector representation.

Pipeline

```text
Document

↓

Cleaning

↓

Chunking

↓

Embedding Model

↓

Vector

↓

ChromaDB
```

---

## Recommended Embedding Model

```
BAAI/bge-small-en-v1.5
```

Reasons

- Open source
- Fast
- High retrieval accuracy
- CPU friendly
- Small memory footprint

---

# 42. Document Chunking Strategy

Large documents are divided into smaller semantic units before embedding.

Chunk size

- 500–800 tokens

Overlap

- 100–150 tokens

Advantages

- Better retrieval precision
- Lower embedding cost
- Reduced context fragmentation

---

## Chunk Metadata

Each chunk stores:

- Document ID
- Chunk ID
- Source
- Language
- Timestamp
- Section
- Keywords

---

# 43. Hybrid Retrieval Architecture

SentinelAI combines multiple retrieval techniques.

```text
User Query

↓

Semantic Search

+

Keyword Search

+

Graph Search

+

Structured Database Lookup

↓

Ranking

↓

Merged Context
```

This approach improves retrieval quality compared to semantic search alone.

---

## 43.1 Semantic Retrieval

Uses ChromaDB similarity search.

Best for:

- Similar complaints
- Investigation notes
- Evidence summaries

---

## 43.2 Keyword Retrieval

Uses PostgreSQL Full Text Search.

Best for:

- Complaint numbers
- UPI IDs
- Phone numbers
- FIR references
- Transaction IDs

---

## 43.3 Graph Retrieval

Uses NetworkX.

Retrieves:

- Connected suspects
- Fraud rings
- Shared devices
- Shared accounts

---

## 43.4 Structured Lookup

Queries PostgreSQL directly.

Best for:

- User information
- Complaint status
- Investigation timeline
- Audit records

---

# 44. Context Builder

The Context Builder merges results from all retrieval sources into a single coherent context package.

```text
Semantic Results

↓

Keyword Results

↓

Graph Results

↓

Structured Results

↓

Deduplication

↓

Ranking

↓

Context Assembly
```

---

## Context Prioritization

Priority order:

1. Current Investigation
2. Similar Complaints
3. Evidence
4. Fraud Relationships
5. Legal Guidelines
6. Historical Cases

---

# 45. Prompt Engineering Framework

Rather than sending raw data to the LLM, SentinelAI constructs structured prompts.

Prompt components include:

- System Instructions
- User Query
- Investigation Context
- Retrieved Evidence
- Graph Relationships
- Legal References
- Response Format

---

## Prompt Structure

```text
System Role

↓

Investigation Objective

↓

Retrieved Context

↓

Evidence

↓

Relationships

↓

User Question

↓

Output Instructions
```

---

## Prompt Principles

- Concise
- Deterministic
- Grounded
- Explainable
- Citation-oriented

---

# 46. Local LLM Integration

SentinelAI uses **Ollama** to host local language models.

Recommended model:

```
Qwen2.5-7B-Instruct
```

Alternative models:

- Llama 3.2
- Mistral
- Gemma 3
- Phi-4 (where supported)

Selection depends on hardware availability and performance requirements.

---

## Why Ollama?

- Offline execution
- Easy deployment
- REST API interface
- Multiple model support
- GPU/CPU compatibility

---

# 47. Guardrails

To ensure safe and reliable responses, SentinelAI employs multiple guardrails.

### Retrieval Guardrail

Reject responses when insufficient supporting context is available.

---

### Confidence Guardrail

Require minimum retrieval confidence before generating recommendations.

---

### Evidence Guardrail

Every investigative recommendation must reference retrieved evidence.

---

### Domain Guardrail

Restrict responses to cybercrime-related topics unless explicitly authorized.

---

### Output Validation

Ensure generated responses conform to predefined schemas.

---

# 48. Hallucination Prevention

Hallucination mitigation is achieved through:

- Retrieval grounding
- Context validation
- Confidence thresholds
- Citation requirements
- Structured prompting
- Limited generation scope

If confidence is too low, the AI should respond with uncertainty rather than inventing information.

Example:

> "Insufficient evidence is available to make a reliable recommendation."

---

# 49. AI Chat Assistant

The AI Chat Assistant enables investigators to interact naturally with the platform.

Example queries:

- Show similar complaints.
- Identify connected suspects.
- Explain this fraud pattern.
- Summarize the investigation.
- Recommend next investigative steps.
- Generate a case report.

The assistant relies entirely on the RAG pipeline and does not answer from model memory alone.

---

# 50. Citation & Source Attribution

Every generated response includes supporting references.

Example

```text
Recommendation

Freeze Account

Supporting Sources

Complaint #CMP-1023

OCR Evidence

Transaction Record

Investigation Note

RBI Guideline Section 4.2
```

This improves transparency and investigator trust.

---

# 51. Multi-Turn Conversation Memory

The AI maintains conversational context across multiple interactions.

Memory includes:

- Current complaint ID
- Active investigation
- Retrieved evidence
- Previous questions
- Recent recommendations

Conversation memory is stored separately from the LLM and managed by the AI Orchestrator.

This allows:

- Follow-up questions
- Context preservation
- Efficient retrieval

---

# 52. Query Optimization

Several techniques improve RAG efficiency.

## Embedding Cache

Previously embedded documents are never recomputed.

---

## Query Cache

Frequently repeated user queries are cached.

---

## Parallel Retrieval

Semantic, keyword, graph, and structured retrieval execute concurrently.

---

## Result Deduplication

Duplicate context fragments are removed before prompt generation.

---

## Adaptive Top-K

The number of retrieved documents is dynamically adjusted based on query complexity.

---

# 53. RAG Performance Targets

| Component | Target |
|-----------|---------|
| Embedding Generation | < 300 ms |
| Semantic Search | < 500 ms |
| PostgreSQL Lookup | < 200 ms |
| Graph Retrieval | < 500 ms |
| Context Assembly | < 300 ms |
| Prompt Construction | < 100 ms |
| LLM Response | < 5 s |
| End-to-End RAG | < 7 s |

These targets assume local deployment on consumer-grade hardware with optional GPU acceleration.

---

# 54. RAG Monitoring

Operational metrics include:

### Retrieval Metrics

- Recall@K
- Precision@K
- Average Similarity Score
- Retrieval Latency

---

### LLM Metrics

- Response Time
- Token Usage
- Hallucination Rate
- Citation Coverage

---

### User Metrics

- User Satisfaction
- Recommendation Acceptance
- Query Success Rate
- Follow-up Question Rate

These metrics support continuous improvement of retrieval quality and AI performance.

---

# 55. LLM & RAG Summary

The SentinelAI RAG architecture provides a robust foundation for evidence-backed AI reasoning.

Key characteristics include:

- Hybrid retrieval combining semantic, keyword, graph, and structured search.
- Local LLM execution with Ollama.
- ChromaDB-powered semantic retrieval.
- NetworkX-enhanced contextual reasoning.
- Structured prompt engineering.
- Strong guardrails against hallucinations.
- Mandatory citation and explainability.
- Multi-turn conversational memory.
- Fully offline, open-source deployment.

By grounding every response in trusted investigation data, the RAG subsystem enables investigators to interact naturally with SentinelAI while maintaining transparency, accuracy, and accountability.

---

---

# 56. AI Lifecycle Overview

## 56.1 Purpose

Developing an AI model is only the beginning of an intelligent system. To ensure long-term reliability, scalability, and maintainability, SentinelAI incorporates a complete **Machine Learning Operations (MLOps)** lifecycle.

The MLOps framework manages the entire journey of AI assets:

- Data Collection
- Dataset Versioning
- Model Training
- Model Evaluation
- Model Deployment
- Model Monitoring
- Drift Detection
- Continuous Learning
- Retirement

This enables every AI model to evolve systematically while maintaining reproducibility, auditability, and operational stability.

---

# 57. AI Model Registry

## Purpose

The Model Registry acts as the central catalog for all AI models deployed within SentinelAI.

It stores:

- Model Metadata
- Version Information
- Training Dataset Version
- Performance Metrics
- Deployment Status
- Approval Status
- Supported Tasks

---

## Registry Architecture

```text
                    Model Registry

                          │

     ┌──────────────┬──────────────┬──────────────┐

     ▼              ▼              ▼

 OCR Models    NLP Models    Fraud Models

     ▼              ▼              ▼

 Speech      Recommendation   Risk Models

                ▼

            LLM Models
```

---

## Stored Metadata

Example

```json
{
  "model_name": "FraudDetector",
  "version": "2.1.0",
  "framework": "XGBoost",
  "dataset_version": "v5.3",
  "accuracy": 0.963,
  "created_at": "2026-07-21",
  "status": "Production"
}
```

---

# 58. Dataset Management

## Dataset Categories

SentinelAI utilizes several datasets.

### Complaint Dataset

- Complaint descriptions
- Categories
- Labels

---

### Evidence Dataset

- Images
- Audio
- Documents
- Videos

---

### Entity Dataset

- Persons
- Accounts
- Devices
- Relationships

---

### Fraud Dataset

- Historical fraud cases
- Confirmed scams
- Investigation outcomes

---

### Knowledge Dataset

- Cyber laws
- SOPs
- CERT advisories
- RBI guidelines

---

## Dataset Storage

| Dataset | Storage |
|----------|----------|
| Structured Data | PostgreSQL |
| Documents | MinIO |
| Embeddings | ChromaDB |
| Images | MinIO |
| Audio | MinIO |

---

# 59. Dataset Versioning

Every training dataset is version-controlled.

Example

```text
Complaint Dataset

v1

↓

v2

↓

v3

↓

v4
```

Each version records:

- Creation Date
- Source
- Sample Count
- Label Distribution
- Validation Status
- Responsible Contributor

This ensures experiments remain reproducible.

---

# 60. Data Preparation Pipeline

Before training, raw data undergoes preprocessing.

```text
Raw Data

↓

Validation

↓

Cleaning

↓

Normalization

↓

Deduplication

↓

Feature Engineering

↓

Training Dataset
```

---

## Cleaning Steps

- Missing value handling
- Duplicate removal
- Invalid record filtering
- Text normalization
- OCR correction
- Audio quality validation

---

# 61. Feature Engineering

Different AI models require different feature representations.

---

## Fraud Detection

Features include:

- Complaint frequency
- Device reuse
- Shared IPs
- Transaction count
- Historical fraud score
- Time between complaints

---

## NLP

Features

- Embeddings
- Named entities
- TF-IDF (where appropriate)
- Keywords
- Document length

---

## Graph Intelligence

Features

- Degree Centrality
- Betweenness
- PageRank
- Community Size
- Shortest Path Length

---

# 62. Model Training Pipeline

Training follows a standardized pipeline.

```text
Dataset

↓

Validation

↓

Feature Engineering

↓

Training

↓

Evaluation

↓

Explainability

↓

Approval

↓

Registry
```

---

## Supported Frameworks

- Scikit-learn
- XGBoost
- LightGBM
- PyTorch

---

# 63. Hyperparameter Optimization

Hyperparameters are optimized using automated search techniques.

Supported methods:

- Grid Search
- Random Search
- Bayesian Optimization (Optuna)

Example parameters:

- Learning Rate
- Max Depth
- Number of Trees
- Batch Size
- Epochs

---

# 64. Model Evaluation

Each model undergoes rigorous evaluation before deployment.

### Classification Metrics

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- PR-AUC

---

### Regression Metrics

- RMSE
- MAE
- R²

---

### Retrieval Metrics

- Recall@K
- Precision@K
- MRR
- NDCG

---

### OCR Metrics

- Character Error Rate (CER)
- Word Error Rate (WER)

---

### Speech Metrics

- Word Error Rate (WER)
- Sentence Accuracy

---

# 65. Benchmarking

Every new model is compared against the current production model.

```text
Candidate Model

↓

Evaluation

↓

Comparison

↓

Production Model

↓

Decision
```

Possible outcomes:

- Promote
- Reject
- Retrain

---

# 66. Model Validation

Validation includes multiple stages.

### Functional Validation

Does the model produce valid outputs?

---

### Performance Validation

Does it meet latency requirements?

---

### Explainability Validation

Can predictions be explained?

---

### Security Validation

Is the model resistant to malformed inputs?

---

### Ethical Validation

Does the model exhibit unacceptable bias?

---

# 67. Experiment Tracking

Every training experiment is recorded.

Tracked information:

- Dataset Version
- Model Version
- Hyperparameters
- Metrics
- Training Duration
- Hardware Used
- Notes

Future enhancement:

MLflow integration for comprehensive experiment management.

---

# 68. Model Versioning

Models follow Semantic Versioning.

```text
Major.Minor.Patch

2.1.4
```

Examples

Major

Architecture changes

Minor

Improved training

Patch

Bug fixes

Multiple versions can coexist for testing and rollback.

---

# 69. Model Deployment Strategy

Deployment lifecycle

```text
Development

↓

Validation

↓

Staging

↓

Production
```

Deployment methods

- Docker Containers
- FastAPI Inference Services
- Ollama Model Serving

---

# 70. Continuous Learning

SentinelAI supports periodic model improvement.

Sources

- Newly resolved investigations
- Officer feedback
- Corrected OCR
- Verified fraud cases
- Updated knowledge base

Continuous learning occurs offline after human review to prevent accidental reinforcement of incorrect patterns.

---

# 71. Feedback Loop

Human feedback is integrated into model improvement.

```text
Prediction

↓

Officer Review

↓

Accept / Reject

↓

Feedback Database

↓

Retraining Dataset
```

This human-in-the-loop process ensures AI recommendations evolve with operational experience.

---

# 72. Drift Detection

Models are monitored for performance degradation.

Types of drift:

### Data Drift

Changes in input data distribution.

---

### Concept Drift

Relationships between inputs and outputs change over time.

---

### Performance Drift

Accuracy decreases compared to historical baselines.

---

## Monitoring Indicators

- Accuracy trend
- Confidence trend
- Prediction distribution
- Feature distribution
- Error rate

---

# 73. Explainable AI (XAI)

Explainability is a mandatory requirement.

SentinelAI combines:

- SHAP
- LIME
- Rule-based explanations
- Graph-based evidence
- Source citations

---

## SHAP

Used for global and local feature importance.

Example

```text
Fraud Score

92%

Top Contributors

+ Shared Device

+ Multiple Complaints

+ High Transaction Volume
```

---

## LIME

Explains individual predictions by approximating local decision boundaries.

Useful for:

- Investigator review
- Model debugging
- Transparency

---

# 74. AI Monitoring

Operational metrics are continuously monitored.

### Model Metrics

- Accuracy
- Precision
- Recall
- Latency
- Throughput

---

### System Metrics

- CPU Usage
- GPU Usage
- Memory
- Queue Length
- Agent Failures

---

### Business Metrics

- Fraud Detection Rate
- Investigation Completion Time
- Recommendation Acceptance
- False Positive Rate

---

# 75. Alerting Strategy

Alerts are generated for:

- High model latency
- Drift detection
- Repeated inference failures
- Low confidence predictions
- Resource exhaustion
- Queue backlog

Alerts are integrated into the monitoring dashboard for operational visibility.

---

# 76. Responsible AI

SentinelAI adheres to responsible AI principles.

### Fairness

Avoid biased recommendations.

---

### Transparency

Every recommendation includes supporting evidence.

---

### Accountability

Investigators remain responsible for final decisions.

---

### Privacy

Sensitive data is protected throughout the AI pipeline.

---

### Human Oversight

AI assists—not replaces—investigators.

---

# 77. AI Governance

Governance ensures AI systems remain compliant and trustworthy.

Policies include:

- Model approval workflow
- Dataset approval
- Version control
- Audit logging
- Access control
- Change management

Every production model must be reviewed before deployment.

---

# 78. Security for AI Models

AI services are protected against common threats.

Measures include:

- Input validation
- Prompt injection mitigation
- Rate limiting
- Adversarial input detection
- Model access control
- Secure model storage
- Signed model artifacts

Only authorized services may invoke production models.

---

# 79. AI Lifecycle Summary

The complete AI lifecycle within SentinelAI can be summarized as follows:

```text
Data Collection

↓

Dataset Versioning

↓

Data Preparation

↓

Feature Engineering

↓

Model Training

↓

Evaluation

↓

Explainability

↓

Approval

↓

Model Registry

↓

Deployment

↓

Monitoring

↓

Feedback

↓

Retraining
```

This lifecycle ensures every AI component is reproducible, observable, explainable, and continuously improved.

---

# 80. AI & MLOps Summary

The SentinelAI MLOps framework provides a comprehensive foundation for managing AI systems in production.

### Key Characteristics

- End-to-end AI lifecycle management
- Centralized model registry
- Dataset versioning
- Automated training pipeline
- Robust evaluation and benchmarking
- Semantic model versioning
- Continuous learning with human oversight
- Drift detection and monitoring
- Built-in explainability
- Responsible AI and governance
- Secure deployment and operations

By combining disciplined MLOps practices with an agentic AI architecture, SentinelAI delivers AI services that are not only intelligent but also transparent, maintainable, and trustworthy for cybercrime investigations.

---

---

# 81. Production AI Architecture

## 81.1 Overview

The SentinelAI AI platform is designed as a collection of independent AI services coordinated by the **AI Orchestrator**. Every AI capability is encapsulated within its own service, enabling independent deployment, scaling, monitoring, and updates.

The architecture emphasizes:

- Modularity
- Fault isolation
- Horizontal scalability
- Offline operation
- Explainability
- Low operational cost

---

## 81.2 Production Architecture

```text
                   React Frontend

                          │

                          ▼

                    FastAPI Backend

                          │

                          ▼

                 AI Orchestrator Agent

      ┌────────────┬────────────┬────────────┐

      ▼            ▼            ▼            ▼

 OCR Agent   Entity Agent   RAG Agent   Fraud Agent

      ▼            ▼            ▼            ▼

 Graph Agent  Risk Agent  Report Agent Explainability

      └────────────┬────────────┬────────────┘

                   ▼

          Shared Knowledge Layer

 PostgreSQL • ChromaDB • NetworkX • MinIO

                   ▼

          Ollama (Local LLM Runtime)
```

Each AI agent operates as an independent module while sharing a unified knowledge layer.

---

# 82. AI Deployment Strategy

## Development Environment

All services run locally using Docker Compose.

```text
Docker Compose

↓

FastAPI

↓

PostgreSQL

↓

MinIO

↓

ChromaDB

↓

Ollama
```

Suitable for:

- Development
- Testing
- Academic projects
- Demonstrations

---

## Production Environment

Each component can be deployed independently.

```text
Reverse Proxy

↓

FastAPI

↓

AI Services

↓

Database Layer

↓

Object Storage
```

Future deployments may distribute AI agents across multiple hosts without architectural changes.

---

# 83. Docker Container Architecture

Every major component runs inside an isolated container.

```text
frontend

backend

postgres

chromadb

minio

ollama

redis

worker

monitoring
```

Benefits:

- Isolation
- Easy deployment
- Reproducibility
- Simplified upgrades

---

# 84. AI Inference Architecture

Inference follows a request-driven execution model.

```text
API Request

↓

AI Orchestrator

↓

Task Planning

↓

Agent Execution

↓

Context Retrieval

↓

LLM Reasoning

↓

Validation

↓

Response
```

Only the required agents are invoked, minimizing latency and resource consumption.

---

# 85. CPU & GPU Optimization

SentinelAI supports heterogeneous hardware configurations.

## CPU Workloads

Ideal for:

- OCR preprocessing
- Entity extraction
- PostgreSQL queries
- ChromaDB retrieval
- Graph analytics

---

## GPU Workloads

Accelerates:

- Whisper
- PaddleOCR
- Ollama LLM inference
- PyTorch models

---

## Hardware Scaling

| Environment | Recommended Configuration |
|--------------|--------------------------|
| Development | 16 GB RAM, 8-core CPU |
| Small Production | 32 GB RAM + RTX 3060 |
| Medium Deployment | 64 GB RAM + RTX 4090 |
| Enterprise | Multi-GPU Server |

The system automatically falls back to CPU inference when GPU resources are unavailable.

---

# 86. AI Agent Scaling

Each agent can scale independently.

Example

```text
AI Orchestrator

↓

OCR Agent (3 Instances)

↓

RAG Agent (2 Instances)

↓

Fraud Agent (1 Instance)

↓

Report Agent (2 Instances)
```

This avoids over-provisioning and allows computational resources to be allocated according to workload characteristics.

---

# 87. Task Queue Architecture

Long-running AI tasks are processed asynchronously.

Examples

- Large PDF processing
- Audio transcription
- Batch OCR
- Report generation
- Bulk embedding creation

Architecture

```text
FastAPI

↓

Celery Queue

↓

Worker

↓

AI Agent

↓

Database
```

Redis acts as the message broker.

---

# 88. Caching Strategy

Caching improves response time and reduces repeated computation.

## Cached Items

- Embeddings
- Prompt templates
- Retrieved contexts
- Similarity search results
- Investigation summaries
- Graph metrics
- AI recommendations

---

## Cache Layers

```text
Application Cache

↓

Redis

↓

Persistent Storage
```

Cache invalidation occurs automatically after data updates.

---

# 89. AI Service Discovery

The AI Orchestrator maintains a dynamic registry of available agents.

Example

| Agent | Status | Version |
|---------|---------|---------|
| OCR Agent | Healthy | 1.2 |
| Speech Agent | Healthy | 1.0 |
| Fraud Agent | Healthy | 2.1 |
| Graph Agent | Healthy | 1.5 |
| Report Agent | Healthy | 1.3 |

Before assigning work, the orchestrator verifies:

- Health status
- Availability
- Version compatibility

---

# 90. Fault Tolerance

AI failures should not interrupt the investigation workflow.

Recovery strategy

```text
Failure

↓

Retry

↓

Fallback Model

↓

Partial Result

↓

Notify User
```

Examples

- OCR failure → Retry with alternate preprocessing
- Whisper timeout → Retry on CPU
- LLM unavailable → Use rule-based recommendations
- ChromaDB unavailable → Keyword search fallback

This graceful degradation ensures continuous system operation.

---

# 91. AI Security Architecture

Every AI component follows secure-by-design principles.

### Authentication

- JWT-based service authentication
- Internal service tokens

---

### Authorization

- Role-Based Access Control (RBAC)
- Agent permission validation

---

### Communication Security

- TLS encryption
- Signed API requests

---

### Model Security

- Signed model artifacts
- Read-only production models
- Secure model registry

---

### Prompt Security

Mitigations include:

- Prompt injection detection
- Context sanitization
- Instruction filtering
- Input validation

---

# 92. Offline Deployment

One of SentinelAI's primary design goals is complete offline capability.

The following components operate without internet access:

- FastAPI
- PostgreSQL
- MinIO
- ChromaDB
- NetworkX
- Ollama
- PaddleOCR
- Whisper

Benefits:

- Government deployment readiness
- Improved privacy
- Reduced operational cost
- Independence from external APIs

---

# 93. Disaster Recovery for AI Services

Recovery process

```text
Restore Containers

↓

Restore PostgreSQL

↓

Restore ChromaDB

↓

Restore MinIO

↓

Restore Model Registry

↓

Restart AI Services

↓

Health Verification
```

Recovery objectives

| Metric | Target |
|---------|---------|
| AI Service RTO | < 30 Minutes |
| AI Service RPO | < 15 Minutes |

---

# 94. Cost Optimization Strategy

SentinelAI minimizes operational costs through open-source technologies.

## Open-Source Stack

- Ollama
- ChromaDB
- PostgreSQL
- MinIO
- NetworkX
- PaddleOCR
- Whisper
- FastAPI

No proprietary AI APIs are required.

---

## Resource Optimization

- On-demand agent execution
- Embedding reuse
- Prompt caching
- Hybrid retrieval
- CPU fallback
- Lightweight models for routine tasks

These measures reduce infrastructure costs while maintaining acceptable performance.

---

# 95. AI Observability

Comprehensive observability is built into the platform.

Metrics include:

### Agent Metrics

- Requests processed
- Success rate
- Failure rate
- Average latency

---

### LLM Metrics

- Token usage
- Inference time
- Context size
- Prompt length

---

### Retrieval Metrics

- Recall@K
- Precision@K
- Retrieval latency

---

### Infrastructure Metrics

- CPU utilization
- GPU utilization
- Memory usage
- Queue length
- Disk utilization

Prometheus and Grafana are recommended for visualization and alerting.

---

# 96. Future AI Roadmap

The agentic architecture is designed to support future enhancements without major redesign.

### Phase 1 (Current)

- OCR Agent
- Speech Agent
- Entity Agent
- Fraud Agent
- Graph Agent
- RAG Agent
- Report Agent
- Explainability Agent

---

### Phase 2

- Vision-Language Models (VLMs)
- Automatic Evidence Captioning
- Multilingual Investigation Assistant
- AI Timeline Reconstruction
- Geospatial Intelligence

---

### Phase 3

- Federated Learning
- Cross-agency Intelligence Sharing
- Predictive Fraud Forecasting
- Autonomous Investigation Planning
- Real-time Threat Detection

---

### Phase 4

- Multi-Agent Negotiation
- Adaptive Workflow Planning
- Continual Learning Agents
- Digital Twin Investigations
- Reinforcement Learning for Investigation Optimization

---

# 97. End-to-End AI Workflow

The following diagram illustrates a complete investigation workflow.

```text
Citizen Complaint

↓

Evidence Upload

↓

OCR Agent

↓

Speech Agent (if audio)

↓

Document Agent

↓

Entity Extraction Agent

↓

Entity Resolution Agent

↓

Graph Intelligence Agent

↓

Fraud Detection Agent

↓

Risk Assessment Agent

↓

RAG Retrieval Agent

↓

Recommendation Agent

↓

Explainability Agent

↓

Report Generation Agent

↓

Police Dashboard
```

Every stage contributes structured outputs that are preserved for auditability and future analysis.

---

# 98. AI Architecture Summary

The SentinelAI AI subsystem combines classical machine learning, graph analytics, retrieval-augmented generation, and large language models within a unified agentic framework.

### Core Architectural Principles

- Agent-based modular intelligence
- AI Orchestrator for workflow coordination
- Stateless, independently deployable agents
- Shared knowledge layer (PostgreSQL, ChromaDB, NetworkX, MinIO)
- Retrieval-Augmented Generation with hybrid retrieval
- Explainability-first design
- Human-in-the-loop decision support
- Secure-by-design implementation
- Offline-first deployment
- Fully open-source technology stack

---

# 99. Complete Agentic AI Architecture

```text
                                Users
                                   │
                                   ▼
                        React Web Application
                                   │
                                   ▼
                           FastAPI REST API
                                   │
                                   ▼
                        AI Orchestrator Agent
                                   │
      ┌───────────────┬──────────────┬───────────────┬──────────────┐
      ▼               ▼              ▼               ▼
 OCR Agent      Speech Agent   Document Agent   RAG Agent
      │               │              │               │
      ├───────────────┼──────────────┴───────────────┤
      ▼               ▼                              ▼
 Entity Agent   Entity Resolution Agent      Knowledge Retrieval
      │               │                              │
      └───────────────┼──────────────┬───────────────┘
                      ▼              ▼
              Graph Intelligence   Fraud Detection
                      │              │
                      └──────┬───────┘
                             ▼
                    Risk Assessment Agent
                             │
                             ▼
                  Recommendation Agent
                             │
                             ▼
                  Explainability Agent
                             │
                             ▼
                  Report Generation Agent
                             │
                             ▼
                    Police Investigation Portal

────────────────────────────────────────────────────────────

Shared Knowledge Layer

• PostgreSQL (Transactional Data)
• ChromaDB (Vector Memory)
• NetworkX (Relationship Intelligence)
• MinIO (Evidence Storage)
• Ollama (Local LLM Runtime)
```

---

# 100. Final AI Architecture Conclusion

SentinelAI adopts a modern **Agentic AI** architecture that combines specialized intelligent agents, hybrid retrieval, graph intelligence, explainable AI, and local large language models into a cohesive cybercrime investigation platform.

Unlike traditional monolithic AI systems, SentinelAI enables agents to collaborate through an orchestrated workflow while sharing a unified knowledge layer. This approach improves modularity, scalability, fault tolerance, and maintainability, allowing individual agents to evolve independently as new technologies emerge.

By relying exclusively on open-source technologies—including FastAPI, PostgreSQL, ChromaDB, NetworkX, MinIO, Ollama, PaddleOCR, Whisper, and PyTorch—the platform remains cost-effective, privacy-preserving, and suitable for offline deployment within secure environments.

The result is an extensible AI ecosystem capable of supporting investigators with evidence-backed recommendations, transparent reasoning, and intelligent automation while ensuring that critical investigative decisions remain under human oversight.

---

# End of 05_AI_and_ML_Services.md

This document defines the complete AI architecture for SentinelAI, including its agentic design, specialized AI agents, Retrieval-Augmented Generation pipeline, MLOps lifecycle, deployment architecture, security, observability, and future roadmap. It serves as the implementation blueprint for building a production-ready, explainable, and scalable AI-powered cybercrime investigation platform.