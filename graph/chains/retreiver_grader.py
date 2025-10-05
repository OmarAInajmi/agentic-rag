from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel , Field
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
llm=ChatOpenAI(temperature=0)

class GradeDocument(BaseModel):
    """ Binary score for relevance check on retreived documnets"""
    binary_score:str =Field(description="Documents are relevant to the question , 'yes' or 'no'.")

structure_llm_grader=llm.with_structured_output(GradeDocument)

system="""you are a grader assessing relevance of a retrieved document to a user question.\n 
If the question contains keyword(s) or semantic meaning related to the question grade it as relevant or not.\n 
Give a binary score 'yes' or 'no ' to indicate whether document is relevant to the question  
"""

grader_prompt=ChatPromptTemplate(
    [('system', system),
     ('human',"retrieved doument:\n\n {document} \\n User question: {question}")


    ]
)

retriever_grader=grader_prompt | structure_llm_grader

