import json
from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME
from prompts.templates import ROOT_CAUSE_PROMPT
from models import AnalysisResult

client = OpenAI(api_key=OPENAI_API_KEY)

class RootCauseAnalysisAgent:
    def analyze(self, alert, graph):
        context = graph.get_context(alert.alert_id)
        prompt = ROOT_CAUSE_PROMPT.format(
            alert=alert.json(),
            context=json.dumps(context, ensure_ascii=False)
        )

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        result = json.loads(response.choices[0].message.content)

        return AnalysisResult(
            alert_id=alert.alert_id,
            is_false_positive=result["is_false_positive"],
            confidence=result["confidence"],
            reasoning=result["reasoning"],
            cwe_id=result.get("cwe_id"),
            exploitability=result.get("exploitability")
        )
