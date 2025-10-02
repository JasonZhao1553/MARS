"""
Agent 2: Experiment Designer
Google Cloud Function implementation for designing experiments based on hypotheses.
"""

import json
import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import functions_framework
from google.cloud import logging as cloud_logging


# Initialize Google Cloud Logging
client = cloud_logging.Client()
client.setup_logging()

app = FastAPI(title="Agent 2: Experiment Designer", version="1.0.0")


# Data Models
class CoreAssumption(BaseModel):
    """Model for core assumptions in a hypothesis."""
    assumption_id: str
    description: str
    confidence_level: float = Field(ge=0.0, le=1.0)
    dependencies: List[str] = []


class Hypothesis(BaseModel):
    """Model for incoming hypothesis from Agent 1."""
    hypothesis_id: str
    statement: str
    core_assumptions: List[CoreAssumption]
    domain: str
    priority: str = Field(default="medium")
    metadata: Dict[str, Any] = {}


class KeyPremise(BaseModel):
    """Model for extracted key premises that need testing."""
    premise_id: str
    description: str
    testable_statement: str
    source_assumption_id: Optional[str] = None
    complexity_score: float = Field(ge=0.0, le=1.0)
    required_data_types: List[str] = []


class ValidationStep(BaseModel):
    """Model for individual validation steps in experiment protocol."""
    step_id: str
    step_type: str  # e.g., "data_collection", "analysis", "validation"
    description: str
    required_resources: List[str] = []
    estimated_duration: str
    dependencies: List[str] = []
    success_criteria: str


class FeasibilityAssessment(BaseModel):
    """Model for feasibility assessment of the experiment."""
    overall_feasibility: float = Field(ge=0.0, le=1.0)
    resource_availability: float = Field(ge=0.0, le=1.0)
    technical_complexity: float = Field(ge=0.0, le=1.0)
    time_estimate: str
    risk_factors: List[str] = []
    recommendations: List[str] = []


class ExperimentProtocol(BaseModel):
    """Model for the complete experiment protocol."""
    protocol_id: str
    linked_hypothesis_id: str
    validation_steps: List[ValidationStep]
    feasibility_assessment: FeasibilityAssessment
    key_premises: List[KeyPremise]
    created_at: datetime
    estimated_completion_time: str
    required_tools: List[str] = []
    required_data: List[str] = []


class ProtocolResponse(BaseModel):
    """Response model for protocol generation."""
    success: bool
    protocol: Optional[ExperimentProtocol] = None
    message: str
    errors: List[str] = []


# Core Logic Classes
class HypothesisDecomposer:
    """Handles decomposition of hypotheses into testable premises."""
    
    def __init__(self):
        self.premise_extractors = {
            "causal": self._extract_causal_premises,
            "correlational": self._extract_correlational_premises,
            "descriptive": self._extract_descriptive_premises,
            "predictive": self._extract_predictive_premises
        }
    
    def decompose_hypothesis(self, hypothesis: Hypothesis) -> List[KeyPremise]:
        """
        Break down hypothesis statement and core assumptions into key premises.
        
        Args:
            hypothesis: The hypothesis object from Agent 1
            
        Returns:
            List of key premises that need to be tested
        """
        premises = []
        
        # Extract premises from main statement
        statement_premises = self._extract_from_statement(hypothesis.statement)
        premises.extend(statement_premises)
        
        # Extract premises from core assumptions
        for assumption in hypothesis.core_assumptions:
            assumption_premises = self._extract_from_assumption(assumption)
            premises.extend(assumption_premises)
        
        # Deduplicate and prioritize premises
        premises = self._deduplicate_premises(premises)
        premises = self._prioritize_premises(premises, hypothesis)
        
        return premises
    
    def _extract_from_statement(self, statement: str) -> List[KeyPremise]:
        """Extract testable premises from the main hypothesis statement."""
        premises = []
        
        # Simple keyword-based extraction (can be enhanced with NLP)
        causal_keywords = ["causes", "leads to", "results in", "affects", "influences"]
        correlation_keywords = ["correlates with", "associated with", "related to"]
        
        premise_id = str(uuid.uuid4())
        
        if any(keyword in statement.lower() for keyword in causal_keywords):
            premises.append(KeyPremise(
                premise_id=premise_id,
                description=f"Causal relationship in: {statement}",
                testable_statement=statement,
                complexity_score=0.7,
                required_data_types=["experimental", "longitudinal"]
            ))
        elif any(keyword in statement.lower() for keyword in correlation_keywords):
            premises.append(KeyPremise(
                premise_id=premise_id,
                description=f"Correlational relationship in: {statement}",
                testable_statement=statement,
                complexity_score=0.5,
                required_data_types=["observational", "cross_sectional"]
            ))
        else:
            premises.append(KeyPremise(
                premise_id=premise_id,
                description=f"General premise: {statement}",
                testable_statement=statement,
                complexity_score=0.6,
                required_data_types=["observational"]
            ))
        
        return premises
    
    def _extract_from_assumption(self, assumption: CoreAssumption) -> List[KeyPremise]:
        """Extract testable premises from core assumptions."""
        return [KeyPremise(
            premise_id=str(uuid.uuid4()),
            description=f"Assumption validation: {assumption.description}",
            testable_statement=assumption.description,
            source_assumption_id=assumption.assumption_id,
            complexity_score=min(1.0 - assumption.confidence_level + 0.3, 1.0),
            required_data_types=["validation", "observational"]
        )]
    
    def _extract_causal_premises(self, text: str) -> List[KeyPremise]:
        """Extract causal premises from text."""
        # Implementation for causal premise extraction
        pass
    
    def _extract_correlational_premises(self, text: str) -> List[KeyPremise]:
        """Extract correlational premises from text."""
        # Implementation for correlational premise extraction
        pass
    
    def _extract_descriptive_premises(self, text: str) -> List[KeyPremise]:
        """Extract descriptive premises from text."""
        # Implementation for descriptive premise extraction
        pass
    
    def _extract_predictive_premises(self, text: str) -> List[KeyPremise]:
        """Extract predictive premises from text."""
        # Implementation for predictive premise extraction
        pass
    
    def _deduplicate_premises(self, premises: List[KeyPremise]) -> List[KeyPremise]:
        """Remove duplicate premises based on similarity."""
        # Simple deduplication - can be enhanced with semantic similarity
        seen_statements = set()
        unique_premises = []
        
        for premise in premises:
            if premise.testable_statement not in seen_statements:
                seen_statements.add(premise.testable_statement)
                unique_premises.append(premise)
        
        return unique_premises
    
    def _prioritize_premises(self, premises: List[KeyPremise], hypothesis: Hypothesis) -> List[KeyPremise]:
        """Prioritize premises based on complexity and importance."""
        # Sort by complexity score (higher complexity = higher priority for validation)
        return sorted(premises, key=lambda p: p.complexity_score, reverse=True)


class ProtocolGenerator:
    """Generates experiment protocols from key premises."""
    
    def generate_protocol(self, hypothesis: Hypothesis, premises: List[KeyPremise]) -> ExperimentProtocol:
        """
        Generate a complete experiment protocol from premises.
        
        Args:
            hypothesis: Original hypothesis
            premises: List of key premises to test
            
        Returns:
            Complete experiment protocol
        """
        protocol_id = str(uuid.uuid4())
        
        # Generate validation steps for each premise
        validation_steps = []
        required_tools = set()
        required_data = set()
        
        for i, premise in enumerate(premises):
            steps = self._generate_validation_steps_for_premise(premise, i)
            validation_steps.extend(steps)
            
            # Collect required resources
            required_tools.update(premise.required_data_types)
            required_data.update([f"data_for_{premise.premise_id}"])
        
        # Generate feasibility assessment
        feasibility = self._assess_feasibility(premises, validation_steps)
        
        # Estimate completion time
        estimated_time = self._estimate_completion_time(validation_steps)
        
        return ExperimentProtocol(
            protocol_id=protocol_id,
            linked_hypothesis_id=hypothesis.hypothesis_id,
            validation_steps=validation_steps,
            feasibility_assessment=feasibility,
            key_premises=premises,
            created_at=datetime.now(),
            estimated_completion_time=estimated_time,
            required_tools=list(required_tools),
            required_data=list(required_data)
        )
    
    def _generate_validation_steps_for_premise(self, premise: KeyPremise, index: int) -> List[ValidationStep]:
        """Generate validation steps for a specific premise."""
        steps = []
        
        # Data collection step
        steps.append(ValidationStep(
            step_id=f"collect_{premise.premise_id}",
            step_type="data_collection",
            description=f"Collect data to test: {premise.description}",
            required_resources=premise.required_data_types,
            estimated_duration="2-5 days",
            dependencies=[],
            success_criteria=f"Sufficient data collected for premise {index + 1}"
        ))
        
        # Analysis step
        steps.append(ValidationStep(
            step_id=f"analyze_{premise.premise_id}",
            step_type="analysis",
            description=f"Analyze data for premise: {premise.description}",
            required_resources=["statistical_tools", "analysis_framework"],
            estimated_duration="1-3 days",
            dependencies=[f"collect_{premise.premise_id}"],
            success_criteria=f"Statistical analysis completed for premise {index + 1}"
        ))
        
        # Validation step
        steps.append(ValidationStep(
            step_id=f"validate_{premise.premise_id}",
            step_type="validation",
            description=f"Validate results for premise: {premise.description}",
            required_resources=["validation_framework"],
            estimated_duration="1-2 days",
            dependencies=[f"analyze_{premise.premise_id}"],
            success_criteria=f"Premise {index + 1} validated or refuted with confidence"
        ))
        
        return steps
    
    def _assess_feasibility(self, premises: List[KeyPremise], steps: List[ValidationStep]) -> FeasibilityAssessment:
        """Assess the feasibility of the experiment protocol."""
        # Calculate overall complexity
        avg_complexity = sum(p.complexity_score for p in premises) / len(premises) if premises else 0
        
        # Assess resource requirements
        total_resources = sum(len(step.required_resources) for step in steps)
        resource_score = max(0, 1 - (total_resources / 20))  # Normalize to 0-1
        
        # Calculate feasibility scores
        overall_feasibility = (resource_score + (1 - avg_complexity)) / 2
        
        risk_factors = []
        recommendations = []
        
        if avg_complexity > 0.7:
            risk_factors.append("High complexity premises may require specialized expertise")
            recommendations.append("Consider breaking down complex premises into smaller components")
        
        if total_resources > 15:
            risk_factors.append("High resource requirements may impact timeline")
            recommendations.append("Prioritize most critical validation steps")
        
        return FeasibilityAssessment(
            overall_feasibility=overall_feasibility,
            resource_availability=resource_score,
            technical_complexity=avg_complexity,
            time_estimate=f"{len(steps) * 2}-{len(steps) * 4} days",
            risk_factors=risk_factors,
            recommendations=recommendations
        )
    
    def _estimate_completion_time(self, steps: List[ValidationStep]) -> str:
        """Estimate total completion time for the protocol."""
        # Simple estimation based on number of steps
        min_days = len(steps) * 1
        max_days = len(steps) * 3
        return f"{min_days}-{max_days} days"


# Collaboration Interface Functions
async def confirm_protocol_with_hypothesizer(protocol_json: Dict[str, Any]) -> Dict[str, Any]:
    """
    Placeholder function to communicate drafted protocol back to Agent 1.
    
    Args:
        protocol_json: The experiment protocol as JSON
        
    Returns:
        Response from Agent 1 (confirmation, modifications, etc.)
    """
    # TODO: Implement actual communication with Agent 1
    # This could be via HTTP request, message queue, or shared database
    
    print(f"Sending protocol to Agent 1 (Hypothesizer): {protocol_json['protocol_id']}")
    
    # Simulate response for now
    return {
        "status": "received",
        "protocol_id": protocol_json["protocol_id"],
        "feedback": "Protocol looks good, proceed with feasibility check",
        "modifications": []
    }


async def check_build_feasibility(requirements_list: List[str]) -> Dict[str, Any]:
    """
    Placeholder function to send requirements to Agent 3 for practical feasibility check.
    
    Args:
        requirements_list: List of required data and tools
        
    Returns:
        Feasibility assessment from Agent 3
    """
    # TODO: Implement actual communication with Agent 3
    # This could be via HTTP request, message queue, or shared database
    
    print(f"Sending requirements to Agent 3 (Builder): {requirements_list}")
    
    # Simulate response for now
    return {
        "status": "assessed",
        "overall_feasibility": 0.8,
        "available_resources": requirements_list[:len(requirements_list)//2],  # Simulate partial availability
        "missing_resources": requirements_list[len(requirements_list)//2:],
        "alternative_suggestions": ["Use existing dataset X instead of collecting new data"],
        "estimated_setup_time": "3-5 days"
    }


# Initialize components
decomposer = HypothesisDecomposer()
protocol_generator = ProtocolGenerator()


# API Endpoints
@app.post("/design_experiment", response_model=ProtocolResponse)
async def design_experiment(hypothesis: Hypothesis) -> ProtocolResponse:
    """
    Main API endpoint to design experiments based on hypothesis from Agent 1.
    
    Args:
        hypothesis: Hypothesis JSON from Agent 1
        
    Returns:
        Experiment protocol with validation steps and feasibility assessment
    """
    try:
        # Step 1: Decompose hypothesis into key premises
        print(f"Decomposing hypothesis: {hypothesis.hypothesis_id}")
        key_premises = decomposer.decompose_hypothesis(hypothesis)
        
        if not key_premises:
            return ProtocolResponse(
                success=False,
                message="No testable premises could be extracted from hypothesis",
                errors=["Hypothesis decomposition failed"]
            )
        
        # Step 2: Generate experiment protocol
        print(f"Generating protocol for {len(key_premises)} premises")
        protocol = protocol_generator.generate_protocol(hypothesis, key_premises)
        
        # Step 3: Communicate with Agent 1 for confirmation
        protocol_dict = protocol.model_dump()
        agent1_response = await confirm_protocol_with_hypothesizer(protocol_dict)
        
        # Step 4: Check feasibility with Agent 3
        requirements = protocol.required_tools + protocol.required_data
        agent3_response = await check_build_feasibility(requirements)
        
        # Step 5: Update feasibility assessment based on Agent 3 feedback
        if agent3_response.get("overall_feasibility", 0) < protocol.feasibility_assessment.overall_feasibility:
            protocol.feasibility_assessment.overall_feasibility = agent3_response["overall_feasibility"]
            protocol.feasibility_assessment.recommendations.extend(
                agent3_response.get("alternative_suggestions", [])
            )
        
        return ProtocolResponse(
            success=True,
            protocol=protocol,
            message=f"Experiment protocol generated successfully with {len(key_premises)} validation premises",
            errors=[]
        )
        
    except Exception as e:
        print(f"Error designing experiment: {str(e)}")
        return ProtocolResponse(
            success=False,
            message="Failed to design experiment protocol",
            errors=[str(e)]
        )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Agent 2: Experiment Designer"}


@app.get("/")
async def root():
    """Root endpoint with service information."""
    return {
        "service": "Agent 2: Experiment Designer",
        "version": "1.0.0",
        "description": "Designs experiments based on hypotheses from Agent 1",
        "endpoints": {
            "POST /design_experiment": "Main endpoint for experiment design",
            "GET /health": "Health check",
            "GET /": "Service information"
        }
    }


# Google Cloud Functions entry point
@functions_framework.http
def main(request):
    """
    Google Cloud Functions entry point.
    """
    import uvicorn
    from fastapi import Request
    
    # For Cloud Functions, we need to handle the request differently
    if request.method == "POST" and request.path == "/design_experiment":
        # Extract JSON from request
        hypothesis_data = request.get_json()
        hypothesis = Hypothesis(**hypothesis_data)
        
        # Process the request
        import asyncio
        result = asyncio.run(design_experiment(hypothesis))
        
        return result.model_dump()
    
    elif request.method == "GET" and request.path == "/health":
        return {"status": "healthy", "service": "Agent 2: Experiment Designer"}
    
    else:
        return {"error": "Unsupported endpoint"}


if __name__ == "__main__":
    # For local development
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)