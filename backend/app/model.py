from pydantic import BaseModel
from typing import List

class ScanRequest(BaseModel):
    url: str
    scan_type: str = "all"

class Finding(BaseModel):
    category: str
    severity: str
    description: str

class ScanResult(BaseModel):
    score: int
    findings: List[Finding]
    remediation: List[str]
