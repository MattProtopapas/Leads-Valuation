"""Generate fake lead data using Faker and save to CSV."""

import csv
import os
from datetime import datetime, timedelta
from faker import Faker
import config

fake = Faker()
Faker.seed(config.SEED)

# Lead sources
LEAD_SOURCES = [
    "Website",
    "LinkedIn",
    "Trade Show",
    "Referral",
    "Cold Email",
    "Content Marketing",
    "Google Ads",
    "Industry Publication",
]

# Industries
INDUSTRIES = [
    "Technology",
    "Finance",
    "Healthcare",
    "Manufacturing",
    "Retail",
    "Education",
    "Real Estate",
    "Energy",
    "Telecommunications",
    "Consulting",
]


def generate_leads(num_leads: int = config.NUM_LEADS) -> list[dict]:
    """
    Generate fake lead data.

    Args:
        num_leads: Number of leads to generate

    Returns:
        List of dictionaries containing lead data
    """
    leads = []
    base_date = datetime.now() - timedelta(days=180)

    for i in range(1, num_leads + 1):
        lead_date = base_date + timedelta(
            days=fake.random_int(min=0, max=180)
        )

        lead = {
            "lead_id": i,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.email(),
            "company": fake.company(),
            "industry": fake.random_element(INDUSTRIES),
            "phone": fake.phone_number(),
            "city": fake.city(),
            "state": fake.state_abbr(),
            "country": "United States",
            "annual_revenue": round(fake.random_int(min=100000, max=100000000), -3),
            "employee_count": fake.random_int(min=1, max=50000),
            "lead_source": fake.random_element(LEAD_SOURCES),
            "created_date": lead_date.strftime("%Y-%m-%d"),
        }
        leads.append(lead)

    return leads


def save_to_csv(leads: list[dict], filepath: str) -> None:
    """
    Save leads to CSV file.

    Args:
        leads: List of lead dictionaries
        filepath: Path to output CSV file
    """
    # Create data directory if it doesn't exist
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    if not leads:
        print("No leads to save.")
        return

    fieldnames = leads[0].keys()

    with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(leads)

    print(f"[OK] Generated {len(leads)} fake leads and saved to {filepath}")


def main():
    """Generate and save fake lead data."""
    print("Generating fake lead data...")
    leads = generate_leads()
    save_to_csv(leads, config.INPUT_CSV)
    print(f"Input data ready for validation at: {config.INPUT_CSV}")


if __name__ == "__main__":
    main()
