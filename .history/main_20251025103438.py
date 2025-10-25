from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriver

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
    print("\n\n-------------------------------------------")
    question = input("Ask your Question(q to quit): ")
    print("\n\n")
    if question == "q":
        break

    reviews = retriver.invoke(question)
    reuslt = chain.invoke({"reviews": reviews, "question": question})

    reuslt = chain.invoke({"reviews": [], "question": question})
    print(reuslt)