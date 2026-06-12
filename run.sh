#!/bin/bash
cd "$(dirname "$0")"

# Optional: set up a virtual environment if you prefer isolating dependencies
# python3 -m venv venv
# source venv/bin/activate

# Install requirements (if not already installed globally)
pip3 install -r requirements.txt -q

# Run the script
python3 main.py

# Git operations
git add .
git commit -m "Auto-update: $(date)"
# git push origin main  # Uncomment this when you add a remote to the git repo
