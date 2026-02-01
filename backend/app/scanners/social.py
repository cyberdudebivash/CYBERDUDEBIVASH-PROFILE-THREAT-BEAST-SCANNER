def scan_social_profile(url: str):
    findings = []

    if "linkedin" in url:
        findings.append({
            "category": "OSINT",
            "severity": "medium",
            "description": "Public email exposure risk"
        })

    if "github" in url:
        findings.append({
            "category": "Code Exposure",
            "severity": "high",
            "description": "Possible leaked secrets in repositories"
        })

    return findings
