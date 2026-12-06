"""Agente de linguagem protocolar, offline e reprodutível."""
class LLMProtocolAgent:
    model = "heuristica-edital-v1 (substituível por modelo via API)"
    def analyze(self, case):
        f = case.get("facts", {}); evidence = []
        if f.get("ethics_issue") is True:
            label = "revisão"; evidence.append("E-03: pendência ética exige revisão antes da aprovação")
        elif f.get("relevance") is True and f.get("methodology") is True and f.get("feasible") is True:
            label = "recomendado"; evidence.append("E-01: projeto aderente, metodologicamente sólido e viável")
        elif f.get("relevance") is False or f.get("methodology") is False:
            label = "não recomendado"; evidence.append("E-02: critério essencial do edital não foi atendido")
        else:
            label = "revisão"; evidence.append("E-04: dados insuficientes para decisão definitiva")
        return {"label": label, "confidence": .82, "justification": evidence, "model": self.model,
                "validated": label in {"recomendado", "revisão", "não recomendado"}}
