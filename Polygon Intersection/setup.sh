#!/bin/bash

echo "Setting up virtual environment..."

# Create venv if not exists
if [ ! -d "venv" ]; then
  python3 -m venv venv
  echo "Virtual environment created."
else
  echo "Virtual environment already exists."
fi

# Activate venv
source venv/bin/activate

echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "Setup complete."
echo "To activate the virtual environment, run: source venv/bin/activate"
echo "Ensure you have Redis running on port 6379 and celery worker running"
echo "To run the server, uvicorn main:app --reload"