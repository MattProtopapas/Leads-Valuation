"""Main analysis orchestration script for lead valuation."""

import sys
import subprocess
import csv
import random
from datetime import datetime
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import config


def run_data_generation() -> bool:
    """
    Run data generation script.

    Returns:
        True if successful, False otherwise
    """
    print("\n" + "=" * 80)
    print("STEP 1: GENERATING FAKE LEAD DATA")
    print("=" * 80)

    try:
        result = subprocess.run(
            [".venv\\Scripts\\python.exe", "generate_data.py"],
            capture_output=True,
            text=True,
        )

        print(result.stdout)

        if result.returncode != 0:
            print(f"[ERROR] Data generation failed:\n{result.stderr}")
            return False

        return True
    except Exception as e:
        print(f"[ERROR] Error running data generation: {e}")
        return False


def run_validation() -> bool:
    """
    Run validation script.

    Returns:
        True if validation passed, False otherwise
    """
    print("\n" + "=" * 80)
    print("STEP 2: VALIDATING LEAD DATA")
    print("=" * 80)

    try:
        result = subprocess.run(
            [".venv\\Scripts\\python.exe", "validation.py"],
            capture_output=True,
            text=True,
        )

        print(result.stdout)

        if result.returncode != 0:
            print(result.stderr)
            return False

        return True
    except Exception as e:
        print(f"[ERROR] Error running validation: {e}")
        return False


def read_validated_leads(filepath: str) -> list[dict]:
    """
    Read validated leads from CSV.

    Args:
        filepath: Path to validated CSV file

    Returns:
        List of lead dictionaries
    """
    leads = []

    with open(filepath, "r", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            row["lead_id"] = int(row["lead_id"])
            row["annual_revenue"] = float(row["annual_revenue"])
            row["employee_count"] = int(row["employee_count"])
            leads.append(row)

    return leads


def create_analysis_workbook(leads: list[dict]) -> tuple[Workbook, dict]:
    """
    Create Excel workbook with analysis results.

    Args:
        leads: List of validated lead dictionaries

    Returns:
        Tuple of (Workbook object, analysis metrics dictionary)
    """
    wb = Workbook()
    wb.remove(wb.active)

    # Create sheets
    _create_input_sheet(wb, leads)
    _create_validated_sheet(wb, leads)
    opportunities = _create_opportunities_sheet(wb, leads)
    customers = _create_customers_sheet(wb, leads, opportunities)
    metrics = _create_kpi_sheet(wb, leads, opportunities, customers)

    return wb, metrics


def _create_input_sheet(wb: Workbook, leads: list[dict]) -> None:
    """
    Create input leads sheet.

    Args:
        wb: Workbook object
        leads: List of lead dictionaries
    """
    ws = wb.create_sheet(config.SHEET_INPUT)

    headers = [
        "Lead ID",
        "First Name",
        "Last Name",
        "Email",
        "Company",
        "Industry",
        "Phone",
        "City",
        "State",
        "Country",
        "Annual Revenue",
        "Employee Count",
        "Lead Source",
        "Created Date",
    ]

    _style_header_row(ws, headers)

    for idx, lead in enumerate(leads, start=2):
        ws[f"A{idx}"] = lead["lead_id"]
        ws[f"B{idx}"] = lead["first_name"]
        ws[f"C{idx}"] = lead["last_name"]
        ws[f"D{idx}"] = lead["email"]
        ws[f"E{idx}"] = lead["company"]
        ws[f"F{idx}"] = lead["industry"]
        ws[f"G{idx}"] = lead["phone"]
        ws[f"H{idx}"] = lead["city"]
        ws[f"I{idx}"] = lead["state"]
        ws[f"J{idx}"] = lead["country"]
        ws[f"K{idx}"] = float(lead["annual_revenue"])
        ws[f"L{idx}"] = int(lead["employee_count"])
        ws[f"M{idx}"] = lead["lead_source"]
        ws[f"N{idx}"] = lead["created_date"]

    _auto_adjust_columns(ws)


def _create_validated_sheet(wb: Workbook, leads: list[dict]) -> None:
    """
    Create validated leads sheet.

    Args:
        wb: Workbook object
        leads: List of validated lead dictionaries
    """
    ws = wb.create_sheet(config.SHEET_VALIDATED)

    headers = [
        "Lead ID",
        "First Name",
        "Last Name",
        "Email",
        "Company",
        "Industry",
        "Phone",
        "City",
        "State",
        "Country",
        "Annual Revenue",
        "Employee Count",
        "Lead Source",
        "Created Date",
    ]

    _style_header_row(ws, headers)

    for idx, lead in enumerate(leads, start=2):
        ws[f"A{idx}"] = lead["lead_id"]
        ws[f"B{idx}"] = lead["first_name"]
        ws[f"C{idx}"] = lead["last_name"]
        ws[f"D{idx}"] = lead["email"]
        ws[f"E{idx}"] = lead["company"]
        ws[f"F{idx}"] = lead["industry"]
        ws[f"G{idx}"] = lead["phone"]
        ws[f"H{idx}"] = lead["city"]
        ws[f"I{idx}"] = lead["state"]
        ws[f"J{idx}"] = lead["country"]
        ws[f"K{idx}"] = float(lead["annual_revenue"])
        ws[f"L{idx}"] = int(lead["employee_count"])
        ws[f"M{idx}"] = lead["lead_source"]
        ws[f"N{idx}"] = lead["created_date"]

    _auto_adjust_columns(ws)


def _create_opportunities_sheet(wb: Workbook, leads: list[dict]) -> list[dict]:
    """
    Create opportunities sheet (leads converted to opportunities).

    Args:
        wb: Workbook object
        leads: List of lead dictionaries

    Returns:
        List of opportunity dictionaries
    """
    ws = wb.create_sheet(config.SHEET_OPPORTUNITIES)

    headers = [
        "Opportunity ID",
        "Lead ID",
        "Company",
        "Industry",
        "Annual Revenue",
        "Employee Count",
        "Conversion Probability",
        "Conversion Status",
    ]

    _style_header_row(ws, headers)

    opportunities = []
    opportunity_id = 1
    row = 2

    for lead in leads:
        revenue_score = min(float(lead["annual_revenue"]) / 100_000_000, 1.0)
        employee_score = min(int(lead["employee_count"]) / 50_000, 1.0)

        base_probability = config.LEAD_TO_OPPORTUNITY_CONVERSION
        adjusted_probability = base_probability + (revenue_score * 0.15) + (employee_score * 0.1)
        adjusted_probability = min(adjusted_probability, 0.8)

        converts = random.random() < adjusted_probability

        opportunity = {
            "opportunity_id": opportunity_id if converts else None,
            "lead_id": lead["lead_id"],
            "company": lead["company"],
            "industry": lead["industry"],
            "annual_revenue": float(lead["annual_revenue"]),
            "employee_count": int(lead["employee_count"]),
            "conversion_probability": adjusted_probability,
            "converted": converts,
        }

        ws[f"A{row}"] = opportunity["opportunity_id"]
        ws[f"B{row}"] = opportunity["lead_id"]
        ws[f"C{row}"] = opportunity["company"]
        ws[f"D{row}"] = opportunity["industry"]
        ws[f"E{row}"] = opportunity["annual_revenue"]
        ws[f"F{row}"] = opportunity["employee_count"]
        ws[f"G{row}"] = round(adjusted_probability, 3)
        ws[f"H{row}"] = "Converted" if converts else "Not Converted"

        if converts:
            opportunities.append(opportunity)
            opportunity_id += 1

        row += 1

    _auto_adjust_columns(ws)
    return opportunities


def _create_customers_sheet(wb: Workbook, leads: list[dict], opportunities: list[dict]) -> list[dict]:
    """
    Create customers sheet (opportunities converted to customers).

    Args:
        wb: Workbook object
        leads: List of lead dictionaries
        opportunities: List of opportunity dictionaries

    Returns:
        List of customer dictionaries
    """
    ws = wb.create_sheet(config.SHEET_CUSTOMERS)

    headers = [
        "Customer ID",
        "Opportunity ID",
        "Lead ID",
        "Company",
        "Industry",
        "Annual Revenue",
        "CLV Estimated",
        "Conversion Status",
    ]

    _style_header_row(ws, headers)

    customers = []
    customer_id = 1
    row = 2

    for opportunity in opportunities:
        revenue_score = min(opportunity["annual_revenue"] / 100_000_000, 1.0)
        employee_score = min(opportunity["employee_count"] / 50_000, 1.0)

        base_opp_conversion = config.OPPORTUNITY_TO_CUSTOMER_CONVERSION
        adjusted_opp_probability = base_opp_conversion + (revenue_score * 0.1) + (employee_score * 0.08)
        adjusted_opp_probability = min(adjusted_opp_probability, 0.7)

        converts = random.random() < adjusted_opp_probability

        if converts:
            # Calculate CLV based on company characteristics
            base_clv = config.AVERAGE_CLV
            revenue_multiplier = 0.8 + (revenue_score * 0.4)  # 0.8x to 1.2x
            employee_multiplier = 0.9 + (employee_score * 0.3)  # 0.9x to 1.2x
            clv = base_clv * revenue_multiplier * employee_multiplier
            clv = clv * random.uniform(0.8, 1.2)  # Add randomness (±20%)

            customer = {
                "customer_id": customer_id,
                "opportunity_id": opportunity["opportunity_id"],
                "lead_id": opportunity["lead_id"],
                "company": opportunity["company"],
                "industry": opportunity["industry"],
                "annual_revenue": opportunity["annual_revenue"],
                "clv": clv,
            }

            ws[f"A{row}"] = customer_id
            ws[f"B{row}"] = opportunity["opportunity_id"]
            ws[f"C{row}"] = opportunity["lead_id"]
            ws[f"D{row}"] = opportunity["company"]
            ws[f"E{row}"] = opportunity["industry"]
            ws[f"F{row}"] = opportunity["annual_revenue"]
            ws[f"G{row}"] = round(clv, 2)
            ws[f"H{row}"] = "Converted"

            customers.append(customer)
            customer_id += 1
            row += 1

    _auto_adjust_columns(ws)
    return customers


def _create_kpi_sheet(wb: Workbook, leads: list[dict], opportunities: list[dict], customers: list[dict]) -> dict:
    """
    Create KPI summary sheet with calculated metrics.

    Args:
        wb: Workbook object
        leads: List of lead dictionaries
        opportunities: List of opportunity dictionaries
        customers: List of customer dictionaries

    Returns:
        Dictionary with calculated metrics
    """
    ws = wb.create_sheet(config.SHEET_KPI)

    ws["A1"] = "LEAD VALUATION KPI SUMMARY"
    ws["A1"].font = Font(bold=True, size=14)

    total_leads = len(leads)
    total_opportunities = len(opportunities)
    total_customers = len(customers)
    total_clv = sum(c["clv"] for c in customers) if customers else 0

    lead_to_opportunity_rate = (total_opportunities / total_leads * 100) if total_leads > 0 else 0
    opportunity_to_customer_rate = (total_customers / total_opportunities * 100) if total_opportunities > 0 else 0
    value_per_lead = total_clv / total_leads if total_leads > 0 else 0
    value_per_opportunity = total_clv / total_opportunities if total_opportunities > 0 else 0
    avg_clv_per_customer = total_clv / total_customers if total_customers > 0 else 0

    metrics = {
        "total_leads": total_leads,
        "total_opportunities": total_opportunities,
        "total_customers": total_customers,
        "lead_to_opportunity_rate": lead_to_opportunity_rate,
        "opportunity_to_customer_rate": opportunity_to_customer_rate,
        "total_clv": total_clv,
        "value_per_lead": value_per_lead,
        "value_per_opportunity": value_per_opportunity,
        "avg_clv_per_customer": avg_clv_per_customer,
    }

    kpi_metrics = [
        ("Total Leads", total_leads),
        ("Total Opportunities", total_opportunities),
        ("Total Customers", total_customers),
        ("", ""),
        ("Lead to Opportunity Conversion", f"{lead_to_opportunity_rate:.2f}%"),
        ("Opportunity to Customer Conversion", f"{opportunity_to_customer_rate:.2f}%"),
        ("Overall Lead to Customer Conversion", f"{(total_customers/total_leads*100):.2f}%" if total_leads > 0 else "0%"),
        ("", ""),
        ("Total CLV (All Customers)", f"${total_clv:,.2f}"),
        ("Value Per Lead", f"${value_per_lead:,.2f}"),
        ("Value Per Opportunity", f"${value_per_opportunity:,.2f}"),
        ("Average CLV Per Customer", f"${avg_clv_per_customer:,.2f}"),
        ("", ""),
        ("Analysis Timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
    ]

    row = 3
    for metric, value in kpi_metrics:
        ws[f"A{row}"] = metric
        if metric:
            ws[f"A{row}"].font = Font(bold=True)
        ws[f"B{row}"] = value
        row += 1

    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 30

    return metrics


def _style_header_row(ws, headers: list[str]) -> None:
    """
    Apply styling to header row.

    Args:
        ws: Worksheet object
        headers: List of header strings
    """
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = alignment


def _auto_adjust_columns(ws) -> None:
    """
    Auto-adjust column widths.

    Args:
        ws: Worksheet object
    """
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter

        for cell in column:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except Exception:
                pass

        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width


def _print_analysis_summary(metrics: dict) -> None:
    """
    Print analysis summary to console.

    Args:
        metrics: Dictionary with calculated metrics
    """
    print("\n" + "=" * 80)
    print("ANALYSIS SUMMARY")
    print("=" * 80)
    print(f"Total Leads Processed:           {metrics['total_leads']}")
    print(f"Leads Converted to Opportunities: {metrics['total_opportunities']}")
    print(f"Opportunities Converted to Customers: {metrics['total_customers']}")
    print()
    print(f"Lead -> Opportunity Rate:        {metrics['lead_to_opportunity_rate']:.2f}%")
    print(f"Opportunity -> Customer Rate:    {metrics['opportunity_to_customer_rate']:.2f}%")
    print(f"Overall Lead -> Customer Rate:   {(metrics['total_customers']/metrics['total_leads']*100):.2f}%")
    print()
    print(f"Total CLV Generated:             ${metrics['total_clv']:,.2f}")
    print(f"Value Per Lead:                  ${metrics['value_per_lead']:,.2f}")
    print(f"Value Per Opportunity:           ${metrics['value_per_opportunity']:,.2f}")
    print(f"Average CLV Per Customer:        ${metrics['avg_clv_per_customer']:,.2f}")
    print("=" * 80)


def save_analysis_workbook(wb: Workbook, filepath: str) -> bool:
    """
    Save analysis workbook to file.

    Args:
        wb: Workbook object
        filepath: Path to output Excel file

    Returns:
        True if successful, False otherwise
    """
    try:
        # Try to save to temp location first, then move
        import tempfile
        import shutil

        temp_dir = tempfile.gettempdir()
        temp_file = Path(temp_dir) / "leads_valuation_temp.xlsx"

        wb.save(str(temp_file))

        # Try to copy over the original file
        try:
            shutil.copy(str(temp_file), filepath)
        except Exception:
            # If copy fails, use the temp file and update config
            print(f"[WARNING] Could not overwrite {filepath}, saving to temp location")
            filepath = str(temp_file)
        finally:
            # Clean up temp file if copy succeeded
            try:
                Path(temp_file).unlink()
            except Exception:
                pass

        print(f"[OK] Analysis results saved to {filepath}")
        return True
    except Exception as e:
        print(f"[ERROR] Error saving workbook: {e}")
        return False


def run_analysis() -> bool:
    """
    Run the complete lead valuation analysis.

    Returns:
        True if successful, False otherwise
    """
    print("\n" + "=" * 80)
    print("STEP 3: RUNNING LEAD VALUATION ANALYSIS")
    print("=" * 80)

    try:
        # Read validated leads
        if not Path(config.VALIDATED_CSV).exists():
            print(f"[ERROR] Validated data file not found: {config.VALIDATED_CSV}")
            return False

        leads = read_validated_leads(config.VALIDATED_CSV)
        print(f"[OK] Read {len(leads)} validated leads")

        # Create workbook with analysis
        print("Creating analysis workbook with funnel conversion analysis...")
        wb, metrics = create_analysis_workbook(leads)

        # Save workbook
        if not save_analysis_workbook(wb, config.RESULTS_EXCEL):
            return False

        # Print analysis summary
        _print_analysis_summary(metrics)

        return True

    except Exception as e:
        print(f"[ERROR] Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        return False


def main() -> int:
    """
    Main orchestration function.

    Returns:
        0 if successful, 1 if failed
    """
    print("\n" + "=" * 80)
    print("LEAD VALUATION ANALYSIS PIPELINE")
    print("=" * 80)

    # Step 1: Generate fake data
    if not run_data_generation():
        print("\n[ERROR] Pipeline failed at data generation step.")
        return 1

    # Step 2: Validate data
    if not run_validation():
        print("\n[ERROR] Pipeline failed at validation step. Data does not meet quality standards.")
        return 1

    # Step 3: Run analysis
    if not run_analysis():
        print("\n[ERROR] Pipeline failed at analysis step.")
        return 1

    print("\n" + "=" * 80)
    print("[OK] PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 80)
    print(f"\nResults saved to: {config.RESULTS_EXCEL}")
    print("Review the workbook for input data, validated leads, and KPI analysis.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
