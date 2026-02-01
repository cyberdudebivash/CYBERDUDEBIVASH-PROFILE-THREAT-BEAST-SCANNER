import json
import os
from datetime import datetime

REPORT_DIR = "reports"

def generate_report(scan_id: str, data: dict) -> str:
    if not os.path.exists(REPORT_DIR):
        os.makedirs(REPORT_DIR)

    report = {
        "scan_id": scan_id,
        "generated_at": datetime.utcnow().isoformat(),
        "data": data
    }

    path = os.path.join(REPORT_DIR, f"{scan_id}.json")
    with open(path, "w") as f:
        json.dump(report, f, indent=2)

    return path
