from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(
    model = "llama3.2"
)

template = """
You are an expert in answaring quections aboute a pizza restaurent

Here are some relavant reviews: {reviews}

Here is the quection to answer: {question}

"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    question = input("Ask your Question(q to quit): ")
    if question == "q":
        break
    reuslt = chain.invoke({"reviews": [], "question": question})
    print(reuslt)

reuslt = chain.invoke({"reviews": [], "question": "What is the best pizza place in town?"})
print(reuslt)