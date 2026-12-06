class AgentRulesBased:
    """Avalia critérios do edital com rastro auditável."""
    def analyze(self, case):
        f = case.get("facts", {}); trace, score = [], 0
        def rule(name, condition, points):
            nonlocal score
            if condition: trace.append(name); score += points
        rule("R1: problema relevante => +2", f.get("relevance") is True, 2)
        rule("R2: metodologia adequada => +2", f.get("methodology") is True, 2)
        rule("R3: cronograma e orçamento coerentes => +1", f.get("feasible") is True, 1)
        rule("R4: documentação incompleta => -2", f.get("missing_documents") is True, -2)
        rule("R5: questão ética não resolvida => -3", f.get("ethics_issue") is True, -3)
        label = "recomendado" if score >= 4 else "revisão" if score >= 1 else "não recomendado"
        return {"label": label, "confidence": min(1, .5 + abs(score) / 10), "trace": trace, "score": score}
