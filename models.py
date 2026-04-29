from pydantic import BaseModel
from typing import List, Optional

class Alert(BaseModel):
    alert_id: str
    tool: str
    rule_id: str
    severity: str
    file_path: str
    line_number: int
    message: str
    code_snippet: str
    commit_hash: Optional[str] = None

class AnalysisResult(BaseModel):
    alert_id: str
    is_false_positive: bool
    confidence: float
    reasoning: str
    cwe_id: Optional[str] = None
    exploitability: Optional[str] = None

class EvidencePackage(BaseModel):
    alert_id: str
    summary: str
    reproduction_steps: List[str]
    remediation: str
    suggested_patch: Optional[str] = None
