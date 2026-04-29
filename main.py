from agents.collector_agent import CollectorAgent
from agents.analysis_agent import RootCauseAnalysisAgent
from agents.evidence_agent import EvidenceAgent
from agents.feedback_agent import FeedbackOptimizationAgent
from integrations.github_client import GitHubClient

def run_pipeline(project_key: str):
    collector = CollectorAgent()
    analyzer = RootCauseAnalysisAgent()
    evidence_agent = EvidenceAgent()
    feedback_agent = FeedbackOptimizationAgent()
    github = GitHubClient()

    alerts, graph = collector.collect(project_key)

    for alert in alerts:
        analysis = analyzer.analyze(alert, graph)
        evidence = evidence_agent.generate(alert, analysis)

        print("=" * 80)
        print(f"Alert: {alert.alert_id}")
        print(f"False Positive: {analysis.is_false_positive}")
        print(f"Confidence: {analysis.confidence}")
        print(f"Reasoning: {analysis.reasoning}")
        print(f"Evidence Summary: {evidence.summary}")

        if analysis.is_false_positive:
            pr_result = github.create_ignore_pr(
                alert.file_path,
                alert.line_number
            )
            print(pr_result)

        feedback_agent.record_feedback(
            alert.alert_id,
            human_decision="pending",
            model_decision=analysis.is_false_positive
        )

    print("\nOptimization Report:")
    print(feedback_agent.optimize_rules())

if __name__ == "__main__":
    run_pipeline("your_project_key")
