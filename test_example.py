"""
Test example for Agent 2: Experiment Designer
This script demonstrates how to use the experiment designer API.
"""

import json
import requests
from datetime import datetime
from typing import Dict, Any


def create_test_hypothesis() -> Dict[str, Any]:
    """Create a test hypothesis for demonstration."""
    return {
        "hypothesis_id": "hyp_001",
        "statement": "Increased social media usage leads to decreased sleep quality in teenagers",
        "core_assumptions": [
            {
                "assumption_id": "assump_001",
                "description": "Social media usage can be accurately measured through screen time data",
                "confidence_level": 0.8,
                "dependencies": []
            },
            {
                "assumption_id": "assump_002", 
                "description": "Sleep quality can be objectively measured using sleep tracking devices",
                "confidence_level": 0.9,
                "dependencies": []
            },
            {
                "assumption_id": "assump_003",
                "description": "The relationship is causal rather than merely correlational",
                "confidence_level": 0.6,
                "dependencies": ["assump_001", "assump_002"]
            }
        ],
        "domain": "psychology",
        "priority": "high",
        "metadata": {
            "source": "literature_review",
            "created_by": "agent_1",
            "created_at": datetime.now().isoformat()
        }
    }


def test_local_api():
    """Test the API running locally."""
    # Start the server first: python main.py
    url = "http://localhost:8000/design_experiment"
    
    hypothesis = create_test_hypothesis()
    
    try:
        response = requests.post(url, json=hypothesis)
        response.raise_for_status()
        
        result = response.json()
        print("✅ Local API test successful!")
        print(f"Protocol ID: {result['protocol']['protocol_id']}")
        print(f"Number of validation steps: {len(result['protocol']['validation_steps'])}")
        print(f"Feasibility score: {result['protocol']['feasibility_assessment']['overall_feasibility']}")
        
        return result
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to local server. Make sure to run: python main.py")
    except Exception as e:
        print(f"❌ Error testing local API: {e}")


def test_cloud_function(function_url: str):
    """Test the deployed Cloud Function."""
    url = f"{function_url}/design_experiment"
    
    hypothesis = create_test_hypothesis()
    
    try:
        response = requests.post(url, json=hypothesis)
        response.raise_for_status()
        
        result = response.json()
        print("✅ Cloud Function test successful!")
        print(f"Protocol ID: {result['protocol']['protocol_id']}")
        print(f"Number of validation steps: {len(result['protocol']['validation_steps'])}")
        print(f"Feasibility score: {result['protocol']['feasibility_assessment']['overall_feasibility']}")
        
        return result
        
    except Exception as e:
        print(f"❌ Error testing Cloud Function: {e}")


def print_protocol_summary(protocol_data: Dict[str, Any]):
    """Print a summary of the generated protocol."""
    protocol = protocol_data['protocol']
    
    print("\n" + "="*50)
    print("EXPERIMENT PROTOCOL SUMMARY")
    print("="*50)
    print(f"Protocol ID: {protocol['protocol_id']}")
    print(f"Linked Hypothesis: {protocol['linked_hypothesis_id']}")
    print(f"Created: {protocol['created_at']}")
    print(f"Estimated Completion: {protocol['estimated_completion_time']}")
    
    print(f"\nKey Premises ({len(protocol['key_premises'])}):")
    for i, premise in enumerate(protocol['key_premises'], 1):
        print(f"  {i}. {premise['description']}")
        print(f"     Complexity: {premise['complexity_score']:.2f}")
    
    print(f"\nValidation Steps ({len(protocol['validation_steps'])}):")
    for i, step in enumerate(protocol['validation_steps'], 1):
        print(f"  {i}. [{step['step_type']}] {step['description']}")
        print(f"     Duration: {step['estimated_duration']}")
    
    feasibility = protocol['feasibility_assessment']
    print(f"\nFeasibility Assessment:")
    print(f"  Overall Feasibility: {feasibility['overall_feasibility']:.2f}")
    print(f"  Resource Availability: {feasibility['resource_availability']:.2f}")
    print(f"  Technical Complexity: {feasibility['technical_complexity']:.2f}")
    print(f"  Time Estimate: {feasibility['time_estimate']}")
    
    if feasibility['risk_factors']:
        print(f"\nRisk Factors:")
        for risk in feasibility['risk_factors']:
            print(f"  - {risk}")
    
    if feasibility['recommendations']:
        print(f"\nRecommendations:")
        for rec in feasibility['recommendations']:
            print(f"  - {rec}")


if __name__ == "__main__":
    print("Testing Agent 2: Experiment Designer")
    print("=" * 40)
    
    # Test local API
    print("\n1. Testing local API...")
    result = test_local_api()
    
    if result:
        print_protocol_summary(result)
    
    # Uncomment to test Cloud Function (replace with actual URL)
    # print("\n2. Testing Cloud Function...")
    # test_cloud_function("https://your-region-your-project.cloudfunctions.net/agent2-experiment-designer")