from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = (
    "Give exactly 5 healthy Indian breakfast ideas. "
    "Healthy means high in protein or fibre, low in added sugar, and not deep-fried. "
    "Format: a numbered list, one line each, no introduction or closing text."
)

reply = llm.invoke(prompt)
print(reply.content)