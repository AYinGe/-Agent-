import requests
from config import SONARQUBE_URL, SONARQUBE_TOKEN
from models import Alert

class SonarClient:
    def fetch_alerts(self, project_key: str):
        url = f"{SONARQUBE_URL}/api/issues/search?componentKeys={project_key}"
        response = requests.get(url, auth=(SONARQUBE_TOKEN, ""))
        issues = response.json().get("issues", [])

        alerts = []
        for issue in issues:
            alerts.append(Alert(
                alert_id=issue["key"],
                tool="SonarQube",
                rule_id=issue["rule"],
                severity=issue["severity"],
                file_path=issue["component"],
                line_number=issue.get("line", 0),
                message=issue["message"],
                code_snippet=""
            ))
        return alerts
