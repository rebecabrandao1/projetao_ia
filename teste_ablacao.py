"""Experimento solicitado: remove um agente por vez e mede acurácia."""
from main import load_cases, run_case

if __name__ == "__main__":
    agents = {"regras", "bayes", "llm", "neuro"}
    cases = load_cases()
    for removed in [None, *sorted(agents)]:
        enabled = agents - ({removed} if removed else set())
        results = [run_case(case, enabled) for case in cases]
        accuracy = sum(r["decision"] == r["expected"] for r in results) / len(results)
        print(f"removido={removed or 'nenhum'} acuracia={accuracy:.2%}")
