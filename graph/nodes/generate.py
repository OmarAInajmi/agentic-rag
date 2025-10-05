from typing import Any, Dict

from graph.chains.generation import generation_chain
from graph.state import GraphState


def generate(state: GraphState) -> Dict[str, Any]:
    print("---GENERATE---")

    # Extract inputs from state
    question = state["question"]
    documents = state["documents"]

    # Pass question + documents into the generation chain
    generation = generation_chain.invoke({
        "context": documents,
        "question": question
    })

    # Return updated state
    return {
        "documents": documents,
        "question": question,
        "generation": generation
    }
