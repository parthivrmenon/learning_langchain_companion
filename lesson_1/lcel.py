from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model

# Load environment variables from .env file
_ = load_dotenv()

# Initialize the model
model = init_chat_model(model="openai:gpt-4o")

template = ChatPromptTemplate.from_messages(
    [("system", "You are a helpful assistant."), ("human", "Question: {Question}")]
)

chatbot = template | model

response = chatbot.invoke("What is the capital of France?")
print(response.content)


for chunk in chatbot.stream("What is the capital of France?"):
    print(chunk.text, end="|", flush=True)
# reset
print()

# Batch call - processes multiple inputs in parallel
responses = chatbot.batch(
    ["What is the capital of France?", "Which continent is France in?"]
)
for response in responses:
    print(response.content)
