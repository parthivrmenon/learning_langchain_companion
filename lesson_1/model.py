from dotenv import load_dotenv
from langchain.chat_models import init_chat_model


# Load environment variables from .env file
_ = load_dotenv()

# Initialize the model
model = init_chat_model(model="openai:gpt-4o", temperature=0.0, max_tokens=1000)

# Synchronous call - waits for complete response before continuing
response = model.invoke("Hi")
print(response.content)
