class BayesianAgent:
    """Modelo ingênuo, documentado por prior e razões de verossimilhança."""
    priors = {"recomendado": .35, "revisão": .45, "não recomendado": .20}
    def analyze(self, case):
        f = case.get("facts", {}); p = dict(self.priors); evidence = []
        weights = {"recomendado": [(f.get("relevance") is True, 2), (f.get("methodology") is True, 2), (f.get("feasible") is True, 1)],
                   "revisão": [(f.get("missing_documents") is True, 2), (f.get("ethics_issue") is True, 2)],
                   "não recomendado": [(f.get("relevance") is False, 3), (f.get("methodology") is False, 3)]}
        for label, items in weights.items():
            for present, likelihood in items:
                if present: p[label] *= likelihood; evidence.append(f"{label}: evidência x{likelihood}")
        total = sum(p.values()); posterior = {k: round(v / total, 4) for k, v in p.items()}
        label = max(posterior, key=posterior.get)
        return {"label": label, "confidence": posterior[label], "posterior": posterior, "evidence": evidence}
