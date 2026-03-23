# Enterprise System Modernization Engine (AI for Legacy Code)

A high-performance, AI-driven transformation suite designed to migrate legacy mission-critical systems (COBOL) to modern, cloud-native microservices (FastAPI).

## 🚀 Key Features

- **Multi-Language Baseline**: Support for COBOL parsing and IR extraction.
- **Microservice Synthesizer**: Rules-based decomposition into FastAPI services.
- **Industry Ontologies**: Domain-specific enrichment for Banking and Insurance.
- **Autonomous Agent Swarm**: Self-verifying transformation cycles with Parser, Mapper, and Verifier agents.
- **Architect Dashboard**: A premium, interactive web interface for visual orchestration.
- **Compliance Auditing**: Comprehensive logging with integrity hashes for all transformation steps.

## 📁 Project Architecture

```text
├── agents/             # Autonomous agent swarm logic
├── cli/                # Unified Command Line Interface
├── layers/             # Core transformation engines (Semantic, Reconstruction, Generation)
├── orchestration/      # Pipeline DAG and workflow management
├── shared/             # Audit, Ontology, and Graph Store utilities
├── ui/                 # Architect Dashboard (Web Frontend & Backend)
└── examples/           # Sample legacy source files
```

## 🛠️ Getting Started

### 1. Prerequisites
- Python 3.9+
- Virtual Environment (`venv`)

### 2. Installation
```powershell
# Create & Activate Virtual Environment
python -m venv venv
.\venv\Scripts\activate

# Install Dependencies
pip install -r requirements.txt
```

### 3. Usage

#### Interactive Dashboard (Recommended)
```powershell
# Start the Backend
python ui/backend.py

# Launch UI
# Open ui/index.html in your browser.
```

#### Unified CLI
```powershell
# Run Full Orchestration
python cli/main.py orchestrate examples/sample.cbl
```

## 🛡️ License
Proprietary | AI Modernization Series
