# Environment Setup Guide

This guide walks you through setting up the lead valuation analysis system on your machine.

## Prerequisites

- **Python 3.8 or higher** installed on your system
- **pip** (Python package manager - comes with Python)
- **git** (for version control)

### Verify Prerequisites

```powershell
# Check Python version
python --version

# Check pip version
pip --version
```

If either command fails, install [Python from python.org](https://www.python.org/downloads/)

## Option 1: Fresh Installation (No .venv folder)

Use this if you're cloning the repository for the first time or the `.venv` folder is missing.

### Step 1: Create Virtual Environment

```powershell
# Navigate to project directory
cd C:\Users\[username]\Documents\GitHub\leads-valuation

# Create virtual environment
python -m venv .venv
```

**What this does:**
- Creates a `.venv` folder with isolated Python environment
- Separates project dependencies from system Python
- Allows multiple projects with different package versions

### Step 2: Activate Virtual Environment (Optional)

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# You should see (.venv) in your prompt:
# (.venv) PS C:\Users\[username]\Documents\GitHub\leads-valuation>
```

**Note:** This is optional. All scripts can be run without activation by using the full path.

### Step 3: Install Dependencies

```powershell
# Install all packages from requirements.txt
.\.venv\Scripts\pip.exe install -r requirements.txt
```

**What this does:**
- Reads `requirements.txt` with exact package versions
- Downloads and installs 12 packages
- Ensures reproducible environment across machines

### Step 4: Verify Installation

```powershell
# List all installed packages
.\.venv\Scripts\pip.exe list

# You should see:
# Package           Version
# --------------- -------
# Faker             40.28.1
# pydantic          2.13.4
# openpyxl          3.1.5
# email-validator   2.3.0
# (and others...)
```

### Step 5: Run the System

```powershell
# Run the complete pipeline
.\.venv\Scripts\python.exe analysis.py

# Expected output:
# [OK] Generated 100 fake leads...
# [OK] Read 100 leads from CSV...
# [OK] Saved 100 validated leads...
# [OK] PIPELINE COMPLETED SUCCESSFULLY
```

## Option 2: Already Have .venv Folder

If the `.venv` folder already exists (like in this repository):

```powershell
# Navigate to project directory
cd C:\Users\[username]\Documents\GitHub\leads-valuation

# Verify packages are installed
.\.venv\Scripts\pip.exe list

# Run the system
.\.venv\Scripts\python.exe analysis.py
```

## Option 3: Recreate Virtual Environment (Update/Reset)

Use this if dependencies are broken or you want a fresh environment:

```powershell
# Remove old environment
rmdir .venv -Recurse -Force

# Create new environment
python -m venv .venv

# Install dependencies
.\.venv\Scripts\pip.exe install -r requirements.txt

# Verify
.\.venv\Scripts\pip.exe list
```

## Troubleshooting

### Error: "python: The term 'python' is not recognized"

**Solution:** Python not in PATH
```powershell
# Use full path to Python executable
C:\Users\[username]\AppData\Local\Programs\Python\Python312\python.exe --version

# OR add Python to PATH and restart terminal
```

### Error: "ExecutionPolicy: cannot be loaded because running scripts is disabled"

**Solution:** Allow PowerShell scripts
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

This is a **one-time** step. After this, you can always run `.venv\Scripts\Activate.ps1`

### Error: "No module named 'faker'" or similar

**Solution:** Reinstall dependencies
```powershell
.\.venv\Scripts\pip.exe install -r requirements.txt --force-reinstall
```

### Error: "Permission denied: lead_valuation_analysis.xlsx"

**Solution:** Excel file is open
- Close the file in Excel/Excel Online
- Re-run the analysis: `.\.venv\Scripts\python.exe analysis.py`

### Error: "ModuleNotFoundError"

**Solution:** Ensure virtual environment is being used
```powershell
# Use full path to python executable (not just 'python')
.\.venv\Scripts\python.exe your_script.py
```

### Different results each time I run?

**This is normal!** The system uses random conversion rates and CLV calculations.
- For reproducible results, set `SEED=42` in `config.py`
- For different results, change the SEED value

## Working with Dependencies

### Install a New Package

```powershell
# Install a specific package
.\.venv\Scripts\pip.exe install package_name

# Update requirements.txt to include the new package
.\.venv\Scripts\pip.exe freeze > requirements.txt
```

### Upgrade a Package

```powershell
# Upgrade a specific package
.\.venv\Scripts\pip.exe install --upgrade package_name

# Update requirements.txt
.\.venv\Scripts\pip.exe freeze > requirements.txt
```

### View Installed Packages

```powershell
# List all packages
.\.venv\Scripts\pip.exe list

# Show specific package details
.\.venv\Scripts\pip.exe show faker
```

## Using the System

### Quick Start

```powershell
# Run complete pipeline (3 steps)
.\.venv\Scripts\python.exe analysis.py
```

### Run Individual Steps

```powershell
# Step 1: Generate synthetic lead data
.\.venv\Scripts\python.exe generate_data.py

# Step 2: Validate the data
.\.venv\Scripts\python.exe validation.py

# Step 3: Analyze and create Excel report
# (Included in analysis.py but can be extended)
```

### Create Excel Template

```powershell
# Create empty Excel template with sheet structure
.\.venv\Scripts\python.exe create_template.py
```

## With Activated Virtual Environment

If you prefer to activate the virtual environment:

```powershell
# Activate once at start of session
.\.venv\Scripts\Activate.ps1

# Then run scripts without path prefix
python analysis.py
python generate_data.py
python validation.py

# Deactivate when done (optional)
deactivate
```

## Environment Variables

Optional: Set `PYTHONUNBUFFERED` for real-time output

```powershell
# Windows PowerShell
$env:PYTHONUNBUFFERED=1
.\.venv\Scripts\python.exe analysis.py

# This ensures print output appears immediately instead of buffering
```

## Files After Setup

After successfully installing dependencies, your project folder will contain:

```
leads-valuation/
├── .venv/                          # Virtual environment (created)
│   ├── Scripts/
│   │   ├── python.exe              # Python interpreter
│   │   ├── pip.exe                 # Package manager
│   │   └── Activate.ps1            # Activation script
│   └── Lib/site-packages/          # Installed packages
├── requirements.txt                # Package list
├── analysis.py                     # Main script
├── config.py                       # Configuration
├── models.py                       # Validation models
├── generate_data.py               # Data generator
├── validation.py                  # Data validator
├── create_template.py             # Excel template
├── README.md                       # User guide
├── IMPLEMENTATION.md              # Technical details
└── DELIVERY_SUMMARY.md            # Project overview
```

## Next Steps

1. ✅ Verify environment is working: `.\.venv\Scripts\python.exe analysis.py`
2. 📊 Check results: Open `lead_valuation_analysis.xlsx` in Excel
3. ⚙️ Customize settings: Edit `config.py` to change conversion rates/CLV
4. 📖 Read documentation: See [README.md](README.md) for detailed usage
5. 🔧 Extend functionality: Modify scripts to add industry-specific logic

## Getting Help

- **README.md** - Complete user documentation
- **IMPLEMENTATION.md** - Technical implementation details
- **config.py** - Inline comments on all settings
- **Source code** - Detailed docstrings in all functions

## Summary

You now have a fully functioning lead valuation analysis system! 

- 5 Python scripts ready to use
- All dependencies installed and pinned to specific versions
- Complete documentation and examples
- Ready to generate, validate, and analyze leads

**Start here:** `.\.venv\Scripts\python.exe analysis.py`
