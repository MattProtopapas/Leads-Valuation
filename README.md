# Lead Valuation Analysis System

A Python-based system for evaluating incoming leads based on customer lifetime value (CLV) and potential conversion through a sales funnel. The system generates synthetic lead data, validates it using Pydantic, and produces Excel-based analysis with KPI summaries.

## Project Overview

This project implements a complete pipeline for lead evaluation:

1. **Data Generation** - Produces synthetic lead data using Faker
2. **Data Validation** - Validates leads using Pydantic models with strict business rules
3. **Funnel Analysis** - Simulates lead progression through:
   - Lead → Opportunity (configurable conversion rate)
   - Opportunity → Customer (configurable conversion rate)
4. **Analysis & Reporting** - Generates Excel workbook with results and KPIs

## Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Virtual Environment

**Option 1: Create from scratch**
```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Install all dependencies
pip install -r requirements.txt
```

**Option 2: Using the project structure (environment already created)**

If the `.venv` directory already exists, simply activate and verify:
```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Verify packages are installed
pip list
```

### Run the System

```powershell
# Using direct path (recommended - no activation needed)
.venv\Scripts\python.exe analysis.py

# Or with activated virtual environment
.venv\Scripts\Activate.ps1
python analysis.py
```

### Python Environment Instructions

This project's virtual environment is located at `.venv/`. 

**Always invoke the interpreter directly:**
- Run a script: `.venv\Scripts\python.exe script.py`
- Install packages: `.venv\Scripts\pip.exe install <package>`

This ensures consistency regardless of whether the venv is activated.

## Project Structure

```
leads-valuation/
├── Python Scripts
│   ├── config.py                      # Configuration settings (conversion rates, file paths)
│   ├── models.py                      # Pydantic validation models
│   ├── generate_data.py              # Generate synthetic lead data using Faker
│   ├── validation.py                 # Validate data against Pydantic models
│   ├── analysis.py                   # Main orchestration script
│   └── create_template.py            # Create empty Excel template
├── Configuration
│   ├── requirements.txt              # Python package dependencies
│   ├── .gitignore                    # Git ignore rules
│   └── config.py                     # Project configuration (conversion rates, CLV)
├── Documentation
│   ├── README.md                     # This file
│   ├── IMPLEMENTATION.md             # Technical implementation details
│   └── DELIVERY_SUMMARY.md           # Project delivery summary
├── Generated Output
│   ├── lead_valuation_analysis.xlsx  # Output Excel file with results
│   └── data/
│       ├── leads_input.csv          # Raw generated lead data
│       └── leads_validated.csv      # Validated lead data
├── .venv/                           # Python virtual environment (packages installed)
└── .claude/                         # Claude Code configuration (if using Claude)
```

## Configuration

Edit `config.py` to customize:

### Conversion Rates
```python
LEAD_TO_OPPORTUNITY_CONVERSION = 0.30  # 30% of leads become opportunities
OPPORTUNITY_TO_CUSTOMER_CONVERSION = 0.20  # 20% of opportunities become customers
```

### Data Generation
```python
NUM_LEADS = 100  # Number of fake leads to generate
SEED = 42  # Random seed for reproducibility
```

### Customer Lifetime Value
```python
AVERAGE_CLV = 5000  # Average CLV in currency units
```

### Output Files
```python
INPUT_CSV = "data/leads_input.csv"
VALIDATED_CSV = "data/leads_validated.csv"
RESULTS_EXCEL = "lead_valuation_analysis.xlsx"
```

## Data Models

### Lead Model (Pydantic)
The `Lead` model validates the following fields:

- **lead_id** (int): Unique identifier for the lead
- **first_name** (str): Lead's first name
- **last_name** (str): Lead's last name
- **email** (EmailStr): Valid email address
- **company** (str): Company name
- **industry** (str): Industry sector
- **phone** (str): Phone number (min 10 characters)
- **city** (str): City name
- **state** (str): US state code (2 uppercase letters)
- **country** (str): Country name
- **annual_revenue** (float): Company annual revenue (must be > 0)
- **employee_count** (int): Number of employees (must be > 0)
- **lead_source** (str): Source where lead came from
- **created_date** (datetime): Date lead was created

Validation rules:
- All required fields must be present
- Email must be valid
- State code must be 2 letters (auto-converted to uppercase)
- Revenue and employee count must be positive
- Lead source cannot be empty

## Scripts Usage

### 1. Generate Synthetic Lead Data

```bash
.venv\Scripts\python.exe generate_data.py
```

**What it does:**
- Creates synthetic leads using Faker library
- Generates diverse lead data including names, companies, contact info, and industry data
- Outputs to `data/leads_input.csv`
- Generates 100 leads by default (configurable in `config.py`)

**Output:**
```
Generating fake lead data...
✓ Generated 100 fake leads and saved to data/leads_input.csv
Input data ready for validation at: data/leads_input.csv
```

### 2. Validate Lead Data

```bash
.venv\Scripts\python.exe validation.py
```

**What it does:**
- Reads CSV file generated by `generate_data.py`
- Validates each lead against Pydantic models
- Reports validation results with detailed error messages
- Saves valid leads to `data/leads_validated.csv`
- Returns exit code 0 on success, 1 on failure

**Output:**
```
Reading leads from data/leads_input.csv...
✓ Read 100 leads from CSV

Validating leads against Pydantic models...
================================================================================
VALIDATION REPORT
================================================================================
Total Leads:          100
Valid Leads:          100
Invalid Leads:        0
Validation Success:   ✓ YES
================================================================================

✓ Saved 100 validated leads to data/leads_validated.csv
✓ All validations passed! Ready for analysis.
```

### 3. Run Complete Analysis Pipeline

```bash
.venv\Scripts\python.exe analysis.py
```

**What it does:**
- Orchestrates the entire pipeline
- Calls `generate_data.py` → `validation.py` → Analysis
- Reads validated leads from CSV
- Creates Excel workbook with multiple sheets
- Calculates KPIs based on funnel conversion rates
- Saves results to `lead_valuation_analysis.xlsx`

**Pipeline flow:**
```
STEP 1: Generate Data
  ↓
STEP 2: Validate Data
  ↓
STEP 3: Run Analysis & Create Excel Report
  ↓
Output: lead_valuation_analysis.xlsx
```

**Exit Codes:**
- `0`: Pipeline completed successfully
- `1`: Pipeline failed at any step

### 4. Create Excel Template

```bash
.venv\Scripts\python.exe create_template.py
```

**What it does:**
- Creates an empty Excel template with proper sheet structure
- Sets up headers for all analysis sheets
- Formats headers with professional styling
- Useful for understanding the expected output format

## Excel Output Format

The analysis creates a workbook with 5 sheets:

### Sheet 1: Input Leads
Raw lead data generated by `generate_data.py`
- All 14 lead fields included
- Original data before any processing

### Sheet 2: Validated Leads
Lead data that passed Pydantic validation
- Same structure as Input Leads
- Only includes valid records
- Ready for analysis

### Sheet 3: Opportunities
Leads converted to opportunities based on funnel
- Contains: Opportunity ID, Lead ID, Company, Industry, Revenue, Employee Count
- Conversion Status: Whether lead converted to opportunity
- **TODO**: Implementation required for opportunity generation logic

### Sheet 4: Customers
Opportunities converted to customers based on funnel
- Contains: Customer ID, Opportunity ID, Lead ID, Company, Industry
- CLV Estimated: Customer lifetime value
- **TODO**: Implementation required for customer generation logic and CLV calculation

### Sheet 5: KPI Summary
Key performance indicators and metrics
- Total Leads processed
- Conversion rates (lead → opportunity, opportunity → customer)
- Total Opportunities generated
- Total Customers acquired
- Value Per Lead (Total CLV ÷ Total Leads)
- Value Per Opportunity (Total CLV ÷ Total Opportunities)
- Total CLV across all customers
- Analysis timestamp

## Validation Rules Detail

### Email Validation
- Must be valid email format (uses Pydantic's `EmailStr`)
- Example: `john.doe@company.com`

### State Code Validation
- Must be exactly 2 characters
- Automatically converted to uppercase
- Examples: `CA`, `NY`, `TX`

### Revenue Validation
- Must be positive number (> 0)
- Recommended: Round to nearest thousand for realism
- Example: `1,000,000`

### Employee Count Validation
- Must be positive integer (> 0)
- Example: `250`

### Phone Number Validation
- Minimum 10 characters
- Faker generates realistic US phone numbers
- Example: `+1-202-555-0143`

## Workflow Example

```bash
# 1. Generate synthetic data
.venv\Scripts\python.exe generate_data.py

# 2. Validate the generated data
.venv\Scripts\python.exe validation.py

# 3. Run full analysis (includes steps 1-2)
.venv\Scripts\python.exe analysis.py

# 4. Review results in lead_valuation_analysis.xlsx
```

## Virtual Environment Setup

The project uses a Python virtual environment located at `.venv/`. 

### Recreate Virtual Environment from Scratch

If you don't have the `.venv` folder or need to recreate it:

```powershell
# 1. Create new virtual environment
python -m venv .venv

# 2. Activate it (optional, but can be helpful for verification)
.\.venv\Scripts\Activate.ps1

# 3. Upgrade pip to latest version
.\.venv\Scripts\python.exe -m pip install --upgrade pip

# 4. Install all dependencies from requirements.txt
.\.venv\Scripts\pip.exe install -r requirements.txt
```

**Troubleshooting:**
- If you get an execution policy error, run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Verify installation: `.\.venv\Scripts\pip.exe list`

### Activate Virtual Environment (optional, scripts invoke directly)
```powershell
.\.venv\Scripts\Activate.ps1
```

### Direct Execution (recommended)
All scripts are invoked directly without activation:
```bash
.venv\Scripts\python.exe script_name.py
```

This ensures consistency regardless of virtual environment activation state.

## Dependencies

All dependencies are specified in `requirements.txt` and installed in `.venv/`:

| Package | Version | Purpose |
|---------|---------|---------|
| faker | 40.28.1 | Generate synthetic data |
| pydantic | 2.13.4 | Data validation |
| openpyxl | 3.1.5 | Excel workbook creation |
| email-validator | 2.3.0 | Email validation support |
| python | 3.8+ | Runtime environment |

### Install Dependencies

Install all required packages from `requirements.txt`:
```bash
.venv\Scripts\pip.exe install -r requirements.txt
```

Install a single new package:
```bash
.venv\Scripts\pip.exe install <package_name>
```

### Update requirements.txt

After installing a new package, regenerate `requirements.txt`:
```bash
.venv\Scripts\pip.exe freeze > requirements.txt
```

## Git Configuration

The `.gitignore` file excludes:
- Virtual environment files (`.venv/`)
- Generated data and output files
- Python cache files (`__pycache__/`, `*.pyc`)
- IDE files (`.vscode/`, `.idea/`)

This ensures:
- Virtual environment is not version controlled
- Dependencies are managed via `pip` (not committed)
- Only source code is tracked
- Generated data/results can be regenerated

## Extending the Analysis

### Add New Lead Fields

1. Update `generate_data.py` to include new field in `generate_leads()` function
2. Update Pydantic `Lead` model in `models.py` with new field and validation rules
3. Update CSV column mapping in `validation.py`
4. Update Excel sheet creation in `analysis.py`

### Modify Conversion Rates

Edit `config.py`:
```python
LEAD_TO_OPPORTUNITY_CONVERSION = 0.25  # 25% instead of 30%
OPPORTUNITY_TO_CUSTOMER_CONVERSION = 0.15  # 15% instead of 20%
```

### Customize CLV Calculation

Edit `config.py`:
```python
AVERAGE_CLV = 7500  # Adjust based on business logic
```

Implement CLV logic in `analysis.py` in the `_create_customers_sheet()` function.

## Troubleshooting

### "CSV file not found" error
- Ensure `generate_data.py` was run first
- Check that `data/` directory was created
- Verify `data/leads_input.csv` exists

### Validation errors on specific records
- Check error messages in validation report
- Common issues: Invalid email format, missing fields, negative numbers
- Review source data in `data/leads_input.csv`

### Excel file locked/cannot save
- Close Excel file if open
- Check file permissions
- Ensure `lead_valuation_analysis.xlsx` is not locked by another process

### Python not found error
- Verify virtual environment was created: `.venv\Scripts\python.exe --version`
- Install Python 3.8+ if needed
- Check Windows PATH configuration

## Implementation Notes

The analysis scripts provide the complete structure and scaffolding for:

1. **Data Generation** - ✓ Complete
   - Faker-based synthetic data generation
   - CSV export

2. **Data Validation** - ✓ Complete
   - Pydantic models with comprehensive rules
   - Detailed validation reporting
   - CSV output of valid records

3. **Funnel Analysis** - ⚠️ Template Structure
   - Sheet creation and styling: ✓
   - Opportunity generation logic: TODO
   - Customer conversion logic: TODO
   - CLV calculation: TODO

4. **KPI Calculation** - ⚠️ Placeholder Values
   - Metric sheet structure: ✓
   - Actual calculation formulas: TODO
   - Value Per Lead: Need to implement
   - Value Per Opportunity: Need to implement
   - Total CLV: Need to implement

## Future Enhancements

- Implement random conversion probability based on lead characteristics
- Add scoring model for lead quality
- Include industry-specific conversion rate variations
- Add data visualization (charts) to Excel output
- Implement segment analysis by industry/geography
- Add email campaigns tracking
- Create interactive dashboard using Power BI or Tableau
- Export to database for historical tracking

> **Disclaimer** — This software is provided for educational and demonstration purposes only. See the full [Disclaimer & EULA](./DISCLAIMER.md) for details.
