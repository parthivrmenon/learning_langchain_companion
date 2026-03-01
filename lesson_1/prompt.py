from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model

# Load environment variables from .env file
_ = load_dotenv()

# Initialize the model
model = init_chat_model(model="openai:gpt-4o")

template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant. You job is to answer the user's question.",
        ),
        ("system", "Enclose all your responses with three backticks (` `` `)."),
        ("human", "Question: {Question}"),
    ]
)

prompt = template.invoke({"Question": "What is the capital of France?"})
response = model.invoke(prompt)
print(response.content)
