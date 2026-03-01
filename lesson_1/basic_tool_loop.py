from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.tools import tool
import json

# Load environment variables from .env file
_ = load_dotenv()


@tool
def get_weather(location: str) -> str:
    """Get the weather at a location."""
    return f"It's sunny in {location}."


model = init_chat_model(model="openai:gpt-4o")
model_with_tools = model.bind_tools([get_weather])

# Step 1: Model generates tool calls
messages = [{"role": "user", "content": "What's the weather in Boston?"}]
response_with_tool_calls = model_with_tools.invoke(messages)

# Add the assistant's response (containing tool_calls) to the conversation
# This is required because tool messages must always follow a message with tool_calls
# so that the model can piece together the conversation history
messages.append(response_with_tool_calls)

# Step 2: Execute tools and collect results
for tool_call in response_with_tool_calls.tool_calls:
    tool_result = get_weather.invoke(tool_call)
    messages.append(tool_result)

# Step 3: Generate final response
final_response = model_with_tools.invoke(messages)
print(final_response.content)
