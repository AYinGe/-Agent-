from models import EvidencePackage

class EvidenceAgent:
    def generate(self, alert, analysis):
        if analysis.is_false_positive:
            return EvidencePackage(
                alert_id=alert.alert_id,
                summary="False positive detected",
                reproduction_steps=[],
                remediation="Add suppression annotation or scanner ignore rule",
                suggested_patch=f"// sonarignore: {alert.rule_id}"
            )
        else:
            return EvidencePackage(
                alert_id=alert.alert_id,
                summary=f"Real vulnerability detected: {analysis.cwe_id}",
                reproduction_steps=[
                    "Review vulnerable code path",
                    "Validate exploit input",
                    "Patch insecure logic"
                ],
                remediation="Apply secure coding fix based on CWE guidance",
                suggested_patch=None
            )
