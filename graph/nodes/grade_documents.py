from typing import Any, Dict

from graph.chains.retreiver_grader import retriever_grader
from graph.state import GraphState

def grade_documents(state: GraphState) -> Dict[str, Any]:
    question=state['question']
    documents=state['documents']

    filtered_documents=[]
    web_search=False
    for document in documents:
        score=retriever_grader.invoke(
            {"question": question, "document": document.page_content}
        )
        if score.binary_score.lower() =='yes':
            filtered_documents.append(document)
        else:
            web_search=True
            continue
    return {"documents":  filtered_documents, "question": question, "web_search": web_search}




