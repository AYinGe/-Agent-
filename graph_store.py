import networkx as nx
from models import Alert

class SecurityKnowledgeGraph:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_alert(self, alert: Alert):
        self.graph.add_node(alert.alert_id, type="alert", data=alert.dict())
        self.graph.add_node(alert.rule_id, type="rule")
        self.graph.add_edge(alert.alert_id, alert.rule_id, relation="triggered_by")
        self.graph.add_node(alert.file_path, type="file")
        self.graph.add_edge(alert.alert_id, alert.file_path, relation="located_in")

    def get_context(self, alert_id: str):
        neighbors = list(self.graph.neighbors(alert_id))
        return {n: self.graph.nodes[n] for n in neighbors}
