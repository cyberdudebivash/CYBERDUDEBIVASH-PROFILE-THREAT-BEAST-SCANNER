import requests

def scan_website_url(url: str):
    findings = []

    try:
        r = requests.get(url, timeout=5)
        if r.status_code != 200:
            findings.append({
                "category": "Availability",
                "severity": "low",
                "description": "Non-200 HTTP response"
            })
    except:
        findings.append({
            "category": "Connectivity",
            "severity": "high",
            "description": "Website unreachable"
        })

    return findings
