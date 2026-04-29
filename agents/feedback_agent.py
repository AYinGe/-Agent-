class FeedbackOptimizationAgent:
    def __init__(self):
        self.feedback_db = []

    def record_feedback(self, alert_id, human_decision, model_decision):
        self.feedback_db.append({
            "alert_id": alert_id,
            "human": human_decision,
            "model": model_decision
        })

    def optimize_rules(self):
        mismatch_cases = [x for x in self.feedback_db if x["human"] != x["model"]]
        return {
            "total_cases": len(self.feedback_db),
            "mismatch_cases": len(mismatch_cases),
            "optimization_suggestions": "Update prompt patterns and suppression heuristics"
        }
