def ai_risk_score(findings):
    score = 100
    for f in findings:
        if f["severity"] == "critical":
            score -= 40
        elif f["severity"] == "high":
            score -= 25
        elif f["severity"] == "medium":
            score -= 15
    return max(score, 0)

def ai_remediation(findings):
    fixes = []
    for f in findings:
        fixes.append(f"Mitigate: {f['description']}")
    return fixes
