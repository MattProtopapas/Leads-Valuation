"""Configuration settings for lead valuation analysis."""

# Funnel conversion rates
LEAD_TO_OPPORTUNITY_CONVERSION = 0.30  # 30% of leads convert to opportunities
OPPORTUNITY_TO_CUSTOMER_CONVERSION = 0.20  # 20% of opportunities convert to customers

# Data generation settings
NUM_LEADS = 100  # Number of fake leads to generate
SEED = 42  # Random seed for reproducibility

# File paths
DATA_DIR = "data"
INPUT_CSV = f"{DATA_DIR}/leads_input.csv"
VALIDATED_CSV = f"{DATA_DIR}/leads_validated.csv"
RESULTS_EXCEL = "lead_valuation_analysis.xlsx"

# Average customer lifetime value
AVERAGE_CLV = 5000  # in currency units

# Excel sheet names
SHEET_INPUT = "Input Leads"
SHEET_VALIDATED = "Validated Leads"
SHEET_OPPORTUNITIES = "Opportunities"
SHEET_CUSTOMERS = "Customers"
SHEET_KPI = "KPI Summary"
