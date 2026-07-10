"""Validate lead data using Pydantic models."""

import csv
import os
import sys
from datetime import datetime
from pydantic import ValidationError
import config
from models import Lead, LeadBatch


def read_leads_from_csv(filepath: str) -> list[dict]:
    """
    Read leads from CSV file.

    Args:
        filepath: Path to CSV file

    Returns:
        List of lead dictionaries
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"CSV file not found: {filepath}")

    leads = []
    with open(filepath, "r", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Convert numeric fields
            row["lead_id"] = int(row["lead_id"])
            row["annual_revenue"] = float(row["annual_revenue"])
            row["employee_count"] = int(row["employee_count"])
            row["created_date"] = datetime.strptime(row["created_date"], "%Y-%m-%d")

            leads.append(row)

    return leads


def validate_leads(leads: list[dict]) -> tuple[bool, list[Lead], list[str]]:
    """
    Validate leads against Pydantic models.

    Args:
        leads: List of lead dictionaries from CSV

    Returns:
        Tuple of (is_valid, validated_leads, error_messages)
    """
    validated_leads = []
    error_messages = []

    for idx, lead_data in enumerate(leads, 1):
        try:
            lead = Lead(**lead_data)
            validated_leads.append(lead)
        except ValidationError as e:
            error_msg = f"Row {idx}: {lead_data.get('lead_id', 'Unknown ID')} - {e.error_count()} validation error(s)"
            for error in e.errors():
                field = ".".join(str(x) for x in error["loc"])
                error_msg += f" | {field}: {error['msg']}"
            error_messages.append(error_msg)

    is_valid = len(error_messages) == 0
    return is_valid, validated_leads, error_messages


def save_validated_to_csv(leads: list[Lead], filepath: str) -> None:
    """
    Save validated leads to CSV file.

    Args:
        leads: List of validated Lead objects
        filepath: Path to output CSV file
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    if not leads:
        print("No validated leads to save.")
        return

    fieldnames = [
        "lead_id",
        "first_name",
        "last_name",
        "email",
        "company",
        "industry",
        "phone",
        "city",
        "state",
        "country",
        "annual_revenue",
        "employee_count",
        "lead_source",
        "created_date",
    ]

    with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for lead in leads:
            writer.writerow({
                "lead_id": lead.lead_id,
                "first_name": lead.first_name,
                "last_name": lead.last_name,
                "email": lead.email,
                "company": lead.company,
                "industry": lead.industry,
                "phone": lead.phone,
                "city": lead.city,
                "state": lead.state,
                "country": lead.country,
                "annual_revenue": lead.annual_revenue,
                "employee_count": lead.employee_count,
                "lead_source": lead.lead_source,
                "created_date": lead.created_date.strftime("%Y-%m-%d"),
            })

    print(f"[OK] Saved {len(leads)} validated leads to {filepath}")


def print_validation_report(
    is_valid: bool, validated_count: int, total_count: int, errors: list[str]
) -> None:
    """
    Print validation report to console.

    Args:
        is_valid: Whether validation passed
        validated_count: Number of successfully validated leads
        total_count: Total number of leads
        errors: List of validation error messages
    """
    print("\n" + "=" * 80)
    print("VALIDATION REPORT")
    print("=" * 80)
    print(f"Total Leads:          {total_count}")
    print(f"Valid Leads:          {validated_count}")
    print(f"Invalid Leads:        {total_count - validated_count}")
    print(f"Validation Success:   {'YES' if is_valid else 'NO'}")
    print("=" * 80)

    if errors:
        print("\nVALIDATION ERRORS:")
        print("-" * 80)
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")
        print("-" * 80)


def main():
    """Validate lead data from CSV."""
    print(f"Reading leads from {config.INPUT_CSV}...")

    try:
        leads = read_leads_from_csv(config.INPUT_CSV)
        print(f"[OK] Read {len(leads)} leads from CSV")
    except FileNotFoundError as e:
        print(f"[ERROR] Error: {e}")
        sys.exit(1)

    print("\nValidating leads against Pydantic models...")
    is_valid, validated_leads, errors = validate_leads(leads)

    print_validation_report(is_valid, len(validated_leads), len(leads), errors)

    if is_valid:
        save_validated_to_csv(validated_leads, config.VALIDATED_CSV)
        print("\n[OK] All validations passed! Ready for analysis.")
        return 0
    else:
        print("\n[ERROR] Validation failed. Please fix the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
