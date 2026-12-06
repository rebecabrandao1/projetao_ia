"""Orquestrador dos quatro agentes e executor dos experimentos."""
import argparse, json
from pathlib import Path
from agentes.agente_regras import AgentRulesBased
from agentes.agente_bayseano import BayesianAgent
from agentes.agente_llm import LLMProtocolAgent
from agentes.agente_neuro import NeuroSymbolicAgent
BASE = Path(__file__).parent / "base_dados" / "dados_sinteticos.json"
def load_cases(): return json.loads(BASE.read_text(encoding="utf-8"))
def run_case(case, enabled=None):
    enabled = enabled or {"regras", "bayes", "llm", "neuro"}; results = {}
    if "regras" in enabled: results["regras"] = AgentRulesBased().analyze(case)
    if "bayes" in enabled: results["bayes"] = BayesianAgent().analyze(case)
    if "llm" in enabled: results["llm"] = LLMProtocolAgent().analyze(case)
    if "neuro" in enabled: results["neuro"] = NeuroSymbolicAgent().analyze(case)
    votes = [r["label"] for r in results.values()]; counts = {x: votes.count(x) for x in set(votes)}
    decision = max(counts, key=counts.get) if counts else "indeterminado"
    return {"case_id": case["id"], "agents": results, "decision": decision,
            "votes": counts, "conflict": len(counts) > 1, "expected": case["expected_label"]}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--case"); ap.add_argument("--ablation", action="store_true"); args = ap.parse_args()
    cases = load_cases()
    if args.ablation:
        all_agents = {"regras", "bayes", "llm", "neuro"}
        for removed in [None, *sorted(all_agents)]:
            out = [run_case(c, all_agents - ({removed} if removed else set())) for c in cases]
            acc = sum(x["decision"] == x["expected"] for x in out) / len(out)
            print(f"removido={removed or 'nenhum'} acuracia={acc:.2%}")
        return
    selected = next((c for c in cases if c["id"] == args.case), cases[0])
    print(json.dumps(run_case(selected), ensure_ascii=False, indent=2))
if __name__ == "__main__": main()
