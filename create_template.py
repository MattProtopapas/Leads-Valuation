"""Create an empty Excel template for lead valuation analysis."""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import config


def create_template() -> None:
    """Create an empty Excel template with sheet structure."""
    wb = Workbook()
    wb.remove(wb.active)

    # Create sheets with headers
    sheets_config = [
        (config.SHEET_INPUT, [
            "Lead ID", "First Name", "Last Name", "Email", "Company",
            "Industry", "Phone", "City", "State", "Country",
            "Annual Revenue", "Employee Count", "Lead Source", "Created Date"
        ]),
        (config.SHEET_VALIDATED, [
            "Lead ID", "First Name", "Last Name", "Email", "Company",
            "Industry", "Phone", "City", "State", "Country",
            "Annual Revenue", "Employee Count", "Lead Source", "Created Date"
        ]),
        (config.SHEET_OPPORTUNITIES, [
            "Opportunity ID", "Lead ID", "Company", "Industry",
            "Annual Revenue", "Employee Count", "Conversion Probability", "Conversion Status"
        ]),
        (config.SHEET_CUSTOMERS, [
            "Customer ID", "Opportunity ID", "Lead ID", "Company", "Industry",
            "Annual Revenue", "CLV Estimated", "Conversion Status"
        ]),
        (config.SHEET_KPI, ["Metric", "Value"]),
    ]

    for sheet_name, headers in sheets_config:
        ws = wb.create_sheet(sheet_name)

        # Style header row
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = alignment

        # Auto-adjust column widths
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

    wb.save(config.RESULTS_EXCEL)
    print(f"[OK] Excel template created: {config.RESULTS_EXCEL}")


if __name__ == "__main__":
    create_template()
