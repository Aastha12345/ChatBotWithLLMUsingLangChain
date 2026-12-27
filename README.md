# Create with specific python version
python3.13 -m venv .venv
source .venv/bin/activate
python --version

# Create environment
python3 -m venv langagent

# Activate
source langagent/bin/activate

# Check Python
python --version

# Install dependencies
python -m pip install -r requirements.txt

# pip check
pip check

# pip pin the requirements
python -m pip freeze > requirements-lock.txt

# Deactivate
deactivate

# Common Git Commands

# Verify the user
git config user.name
git config user.email

# Set for the current repository only
git config user.name "Your Name"
git config user.email "your-email@example.com"

# Remember this rule
Execution	Relative imports
python path/to/file.py	Generally don't work
python -m package.module	Work

python -m src.workflows.sequential