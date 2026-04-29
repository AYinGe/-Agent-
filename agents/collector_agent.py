from integrations.sonar_client import SonarClient
from integrations.github_client import GitHubClient
from graph_store import SecurityKnowledgeGraph

class CollectorAgent:
    def __init__(self):
        self.sonar = SonarClient()
        self.github = GitHubClient()
        self.graph = SecurityKnowledgeGraph()

    def collect(self, project_key: str):
        alerts = self.sonar.fetch_alerts(project_key)
        for alert in alerts:
            alert.code_snippet = self.github.get_code_snippet(
                alert.file_path,
                alert.line_number
            )
            self.graph.add_alert(alert)
        return alerts, self.graph
