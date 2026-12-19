#!/bin/bash

echo "Starting Temperature and Humidity Analysis..."

cd "$(dirname "$0")/.."

source venv/bin/activate

python src/main.py

echo "Project execution completed!"
