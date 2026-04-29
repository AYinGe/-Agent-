ROOT_CAUSE_PROMPT = '''
你是一名高级应用安全专家。
请基于以下静态扫描告警、代码片段、AST/CFG上下文判断：
1. 是否为误报
2. 是否存在真实漏洞利用路径
3. 对应CWE类别
4. 修复建议

告警信息:
{alert}

上下文:
{context}

请返回JSON格式:
{{
    "is_false_positive": bool,
    "confidence": float,
    "reasoning": str,
    "cwe_id": str,
    "exploitability": str
}}
'''
