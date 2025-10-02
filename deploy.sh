#!/bin/bash

# Deployment script for Agent 2: Experiment Designer
# This script deploys the function to Google Cloud Functions

set -e

# Configuration
FUNCTION_NAME="agent2-experiment-designer"
REGION="us-central1"
RUNTIME="python311"
ENTRY_POINT="main"
MEMORY="512MB"
TIMEOUT="300s"

# Check if gcloud is installed and authenticated
if ! command -v gcloud &> /dev/null; then
    echo "Error: gcloud CLI is not installed. Please install it first."
    exit 1
fi

# Check if user is authenticated
if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | grep -q .; then
    echo "Error: No active gcloud authentication found. Please run 'gcloud auth login' first."
    exit 1
fi

# Get current project
PROJECT_ID=$(gcloud config get-value project)
if [ -z "$PROJECT_ID" ]; then
    echo "Error: No default project set. Please run 'gcloud config set project YOUR_PROJECT_ID' first."
    exit 1
fi

echo "Deploying Agent 2: Experiment Designer to project: $PROJECT_ID"
echo "Function name: $FUNCTION_NAME"
echo "Region: $REGION"

# Deploy the function
gcloud functions deploy $FUNCTION_NAME \
    --runtime=$RUNTIME \
    --trigger-http \
    --allow-unauthenticated \
    --entry-point=$ENTRY_POINT \
    --memory=$MEMORY \
    --timeout=$TIMEOUT \
    --region=$REGION \
    --source=. \
    --quiet

# Get the function URL
FUNCTION_URL=$(gcloud functions describe $FUNCTION_NAME --region=$REGION --format="value(httpsTrigger.url)")

echo ""
echo "✅ Deployment successful!"
echo "Function URL: $FUNCTION_URL"
echo ""
echo "Test the function with:"
echo "curl -X POST $FUNCTION_URL/design_experiment \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"hypothesis_id\": \"test-123\", \"statement\": \"Test hypothesis\", \"core_assumptions\": [], \"domain\": \"test\"}'"