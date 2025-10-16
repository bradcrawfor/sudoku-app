#!/bin/bash
set -e

echo "Installing CDK dependencies..."
pip install -r requirements.txt

echo "Bootstrapping CDK (if needed)..."
cdk bootstrap

echo "Deploying Sudoku application..."
cdk deploy --require-approval never

echo "Deployment complete!"
