from .agente_regras import AgentRulesBased
class NeuroSymbolicAgent:
    """Extração de fatos -> validação -> inferência pelo motor simbólico."""
    def extract_facts(self, case):
        raw = case.get("description", "").lower()
        return {"relevance": any(x in raw for x in ["relevante", "impacto social", "problema importante"]),
                "methodology": any(x in raw for x in ["método adequado", "metodologia clara", "método misto"]),
                "feasible": any(x in raw for x in ["cronograma viável", "orçamento compatível"]),
                "missing_documents": any(x in raw for x in ["documento faltante", "sem orçamento", "sem cronograma"]),
                "ethics_issue": any(x in raw for x in ["sem aprovação ética", "risco ético", "consentimento ausente"])}
    def analyze(self, case):
        structured = self.extract_facts(case)
        result = AgentRulesBased().analyze({"id": case["id"], "facts": structured})
        result.update({"extracted_facts": structured,
                       "pipeline": ["extração estruturada", "validação de esquema", "inferência por regras"]})
        return result
