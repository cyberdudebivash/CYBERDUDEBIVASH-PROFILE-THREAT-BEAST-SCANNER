def generate_badge(domain, score):
    color = "#00ff00" if score >= 80 else "#ffaa00" if score >= 50 else "#ff0000"
    return f"""
    <svg width="260" height="70">
      <rect width="260" height="70" rx="12" fill="#0a0a0a"/>
      <text x="15" y="30" fill="#00f0ff">Threat Score</text>
      <text x="15" y="55" fill="{color}" font-size="32">{score}/100</text>
      <text x="150" y="55" fill="#888">{domain}</text>
    </svg>
    """
