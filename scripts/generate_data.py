import csv
import random
from datetime import datetime, timedelta
import os

random.seed(42)  # Ensures reproducible data

VENDOR_PREFIXES = [
    "Apex", "CloudNova", "SecureGrid", "DataPulse", "Vanguard", "Nexus", "Stratos",
    "Cipher", "OmniTech", "BluePeak", "CoreLogic", "Aegis", "Vertex", "Horizon",
    "Sentinel", "Quantum", "BrightPath", "IronClad", "SilverLine", "TrueNorth"
]
VENDOR_SUFFIXES = ["Systems", "Cloud", "Analytics", "Solutions", "Security", "Labs", "Software", "Hosting"]
CATEGORIES = ["Cloud Infrastructure", "SaaS Productivity", "Payment Processing", "HR & Payroll", "AI & Analytics", "Managed IT"]
DATA_TYPES = ["PII", "Financial/PCI", "PHI", "Confidential IP", "Public/Internal Only"]
CRITICALITY = ["Critical", "High", "Medium", "Low"]
FRAMEWORKS = ["SOC 2 Type II", "ISO 27001", "PCI-DSS", "HIPAA", "None"]

def generate_vendors(num_vendors=50):
    vendors = []
    used_names = set()

    for i in range(1, num_vendors + 1):
        # Generate unique vendor name
        while True:
            name = f"{random.choice(VENDOR_PREFIXES)} {random.choice(VENDOR_SUFFIXES)}"
            if name not in used_names:
                used_names.add(name)
                break

        category = random.choice(CATEGORIES)
        data_handled = random.choice(DATA_TYPES)
        crit = random.choices(CRITICALITY, weights=[0.2, 0.35, 0.3, 0.15])[0]
        annual_spend = random.randint(15, 500) * 1000  # $15k to $500k
        cert = random.choices(FRAMEWORKS, weights=[0.35, 0.25, 0.15, 0.1, 0.15])[0]

        # NIST CSF 2.0 Control Maturity Scores (1 = Ad-hoc/Weak, 5 = Optimized/Strong)
        # Vendors with certifications tend to have higher baseline control scores
        base = 3 if cert != "None" else 1
        govern_score = min(5, max(1, random.randint(base, 5)))
        protect_score = min(5, max(1, random.randint(base, 5)))
        detect_score = min(5, max(1, random.randint(base, 5)))
        respond_recover_score = min(5, max(1, random.randint(base, 5)))

        mfa_enforced = random.choices(["Yes", "No"], weights=[0.8, 0.2])[0]
        encryption_at_rest = random.choices(["Yes", "No"], weights=[0.85, 0.15])[0]
        prior_breaches_24m = random.choices([0, 1, 2], weights=[0.78, 0.17, 0.05])[0]
        open_audit_findings = random.randint(0, 8) if cert == "None" else random.randint(0, 3)

        days_ago = random.randint(10, 420)
        last_assessment = (datetime(2026, 12, 16) - timedelta(days=days_ago)).strftime("%Y-%m-%d")

        vendors.append({
            "vendor_id": f"VND-{i:03d}",
            "vendor_name": name,
            "service_category": category,
            "business_criticality": crit,
            "data_classification": data_handled,
            "annual_spend_usd": annual_spend,
            "compliance_certification": cert,
            "nist_govern_score": govern_score,
            "nist_protect_score": protect_score,
            "nist_detect_score": detect_score,
            "nist_respond_recover_score": respond_recover_score,
            "mfa_enforced": mfa_enforced,
            "encryption_at_rest": encryption_at_rest,
            "prior_breaches_24m": prior_breaches_24m,
            "open_audit_findings": open_audit_findings,
            "last_assessment_date": last_assessment
        })

    return vendors


if __name__ == "__main__":
    vendor_data = generate_vendors(50)
    
    # Automatically finds the main project 'data' folder regardless of where you run the terminal
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    output_path = os.path.join(data_dir, "raw_vendors.csv")

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=vendor_data[0].keys())
        writer.writeheader()
        writer.writerows(vendor_data)

    print(f"Success! Generated {len(vendor_data)} vendor records in '{output_path}'.")