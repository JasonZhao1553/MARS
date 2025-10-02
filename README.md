# Agent 2: Experiment Designer

A Google Cloud Function implementation for designing experiments based on hypotheses from Agent 1. This service decomposes hypotheses into testable premises and generates comprehensive experiment protocols.

## Features

- **Hypothesis Decomposition**: Breaks down complex hypotheses into testable key premises
- **Protocol Generation**: Creates detailed experiment protocols with validation steps
- **Feasibility Assessment**: Evaluates resource requirements and technical complexity
- **Multi-Agent Collaboration**: Interfaces with Agent 1 (Hypothesizer) and Agent 3 (Builder)
- **Google Cloud Integration**: Deployable as Cloud Functions with FastAPI

## Architecture

### Core Components

1. **HypothesisDecomposer**: Extracts testable premises from hypothesis statements and assumptions
2. **ProtocolGenerator**: Creates experiment protocols with validation steps and feasibility assessments
3. **Collaboration Interfaces**: Placeholder functions for inter-agent communication

### Data Models

- `Hypothesis`: Input model for hypotheses from Agent 1
- `KeyPremise`: Extracted testable premises
- `ExperimentProtocol`: Complete experiment protocol output
- `ValidationStep`: Individual steps in the experiment
- `FeasibilityAssessment`: Resource and complexity evaluation

## API Endpoints

### POST /design_experiment

Main endpoint that accepts hypothesis JSON and returns experiment protocol.

**Request Body:**
```json
{
  "hypothesis_id": "hyp_001",
  "statement": "Increased social media usage leads to decreased sleep quality in teenagers",
  "core_assumptions": [
    {
      "assumption_id": "assump_001",
      "description": "Social media usage can be accurately measured",
      "confidence_level": 0.8,
      "dependencies": []
    }
  ],
  "domain": "psychology",
  "priority": "high"
}
```

**Response:**
```json
{
  "success": true,
  "protocol": {
    "protocol_id": "proto_123",
    "linked_hypothesis_id": "hyp_001",
    "validation_steps": [...],
    "feasibility_assessment": {...},
    "key_premises": [...],
    "estimated_completion_time": "6-12 days"
  },
  "message": "Experiment protocol generated successfully"
}
```

### GET /health
Health check endpoint.

### GET /
Service information and available endpoints.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run locally:
```bash
python main.py
```

The service will be available at `http://localhost:8000`

## Deployment to Google Cloud

### Prerequisites

- Google Cloud SDK installed and configured
- Active Google Cloud project
- Cloud Functions API enabled

### Deploy using script

```bash
./deploy.sh
```

### Manual deployment

```bash
gcloud functions deploy agent2-experiment-designer \
    --runtime=python311 \
    --trigger-http \
    --allow-unauthenticated \
    --entry-point=main \
    --memory=512MB \
    --timeout=300s \
    --region=us-central1 \
    --source=.
```

## Testing

Run the test example:

```bash
python test_example.py
```

This will test the local API and demonstrate the experiment design process.

## Collaboration Interfaces

### Agent 1 Communication
- `confirm_protocol_with_hypothesizer(protocol_json)`: Sends drafted protocol back to Agent 1 for confirmation

### Agent 3 Communication  
- `check_build_feasibility(requirements_list)`: Sends resource requirements to Agent 3 for practical feasibility assessment

## Example Usage

```python
import requests

hypothesis = {
    "hypothesis_id": "test_001",
    "statement": "Regular exercise improves cognitive performance",
    "core_assumptions": [
        {
            "assumption_id": "assump_001",
            "description": "Cognitive performance can be measured objectively",
            "confidence_level": 0.9,
            "dependencies": []
        }
    ],
    "domain": "neuroscience",
    "priority": "medium"
}

response = requests.post(
    "http://localhost:8000/design_experiment",
    json=hypothesis
)

protocol = response.json()
print(f"Generated protocol: {protocol['protocol']['protocol_id']}")
```

## Configuration

Environment variables:
- `GOOGLE_CLOUD_PROJECT`: Your Google Cloud project ID
- `FUNCTION_REGION`: Deployment region (default: us-central1)

## Development

The codebase is structured for easy extension:

1. **Add new premise extractors** in `HypothesisDecomposer`
2. **Enhance protocol generation** in `ProtocolGenerator`  
3. **Implement real collaboration** by replacing placeholder functions
4. **Add validation logic** for different experiment types

## Dependencies

- FastAPI: Web framework and API
- Pydantic: Data validation and serialization
- Google Cloud Functions Framework: Cloud deployment
- Google Cloud Logging: Structured logging

## License

This project is part of a multi-agent system for automated research and experimentation.