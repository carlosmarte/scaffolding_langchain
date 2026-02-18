"""Graph-based veggie picker using LangGraph.

Loads vegetables from data.json, randomly picks one, and asks the user
for feedback. Repeats until the user likes one or all options are exhausted.
"""

import json
import random
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, StateGraph
from langchain_community.document_loaders import JSONLoader


# ── state ────────────────────────────────────────────────────────────────

class State(TypedDict):
    veggies: list[str]
    current: str
    liked: bool


# ── nodes ────────────────────────────────────────────────────────────────

def pick(state: State) -> dict:
    choice = random.choice(state["veggies"])
    remaining = [v for v in state["veggies"] if v != choice]
    return {"current": choice, "veggies": remaining}


def ask(state: State) -> dict:
    answer = input(f"  How about {state['current']}? (yes/no): ").strip().lower()
    return {"liked": answer.startswith("y")}


# ── routing ──────────────────────────────────────────────────────────────

def route(state: State) -> str:
    if state["liked"]:
        return END
    if not state["veggies"]:
        return END
    return "pick"


# ── graph ────────────────────────────────────────────────────────────────

builder = StateGraph(State)
builder.add_node("pick", pick)
builder.add_node("ask", ask)

builder.set_entry_point("pick")
builder.add_edge("pick", "ask")
builder.add_conditional_edges("ask", route)

graph = builder.compile()


# ── loader ───────────────────────────────────────────────────────────────

def load_veggie_names() -> list[str]:
    loader = JSONLoader(
        file_path=str(Path(__file__).parent / "data.json"),
        jq_schema='.foods[] | select(.category == "vegetable")',
        text_content=False,
    )
    return [json.loads(doc.page_content)["name"] for doc in loader.load()]


# ── main ─────────────────────────────────────────────────────────────────

def main():
    veggies = load_veggie_names()
    print(f"Loaded {len(veggies)} vegetables. Let's find your favorite!\n")

    result = graph.invoke({"veggies": veggies, "current": "", "liked": False})

    if result["liked"]:
        print(f"\n  You picked: {result['current']}")
    else:
        print("\n  Ran out of vegetables to suggest!")


if __name__ == "__main__":
    main()
