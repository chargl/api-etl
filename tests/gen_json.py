import json
import random
from datetime import datetime, timedelta


def gen(num_records, reused_emails=None, reuse_rate=0.01):
    first_names = [
        "John", "Jane", "Alice", "Bob", "Charlie",
        "David", "Emma", "Frank", "Grace", "Henry"
    ]

    last_names = [
        "Doe", "Smith", "Johnson", "Brown", "Wilson",
        "Taylor", "Anderson", "Thomas", "Martin", "White"
    ]

    companies = [
        "Acme", "Globex", "Initech", "Umbrella", "Wayne Enterprises",
        "Stark Industries", "Hooli", "Soylent", "Cyberdyne", "Wonka Industries"
    ]

    domains = [
        "example.com", "test.com", "demo.org", "sample.net"
    ]

    base_time = datetime(2026, 5, 1, 10, 0, 0)

    crm_numbers = random.sample(range(1, num_records * 2), num_records)

    records = []

    reused_emails = reused_emails or []

    for i in range(num_records):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        company = random.choice(companies)
        domain = random.choice(domains)

        crm_number = crm_numbers[i]

        email = (
            f"{first_name.lower()}."
            f"{last_name.lower()}{crm_number}@{domain}"
        )

        # 🔁 inject cross-dataset reuse
        if reused_emails and random.random() < reuse_rate:
            email = random.choice(reused_emails)

        created_at = (
            base_time + timedelta(
                seconds=random.randint(0, 30 * 24 * 60 * 60)
            )
        ).strftime("%Y-%m-%dT%H:%M:%SZ")

        records.append({
            "external_id": f"CRM-{crm_number:05d}",
            "email": email,
            "first_name": first_name,
            "last_name": last_name,
            "company": company,
            "created_at": created_at,
        })

    return records


# -------------------
# Dataset 1
# -------------------
records1 = gen(10000)

with open("test_10k.json", "w", encoding="utf-8") as f:
    json.dump(records1, f, indent=2)

# extract emails from dataset 1
emails_from_1 = [r["email"] for r in records1]


# -------------------
# Dataset 2 (reuses some emails from dataset 1)
# -------------------
records2 = gen(
    50000,
    reused_emails=emails_from_1,
    reuse_rate=0.02  # 2% overlap with dataset 1
)

with open("test_50k.json", "w", encoding="utf-8") as f:
    json.dump(records2, f, indent=2)


emails_from_2 = [r["email"] for r in records2]
records3 = gen(
    500000,
    reused_emails=emails_from_2,
    reuse_rate=0.005  # 0.5% overlap with dataset 2
)
with open("test_500k.json", "w", encoding="utf-8") as f:
    json.dump(records3, f, indent=2)