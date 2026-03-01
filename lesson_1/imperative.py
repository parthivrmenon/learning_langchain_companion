from dotenv import load_dotenv
from langchain_core.runnables import chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model

# Load environment variables from .env file
_ = load_dotenv()

# Initialize the model
model = init_chat_model(model="openai:gpt-4o")

template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("system", "Enclose all your responses with three backticks (` `` `)."),
        ("human", "Question: {Question}"),
    ]
)


@chain
def chatbot(question):
    prompt = template.invoke(question)
    return model.invoke(prompt)


response = chatbot.invoke("What is the capital of France?")
print(response.content)

response = chatbot.stream("What is the capital of France?")
for chunk in response:
    print(chunk.content, end="|")
