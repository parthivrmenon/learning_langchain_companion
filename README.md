# Learning LangChain Companion

This repository contains the code for the Learning Langchain for Absolute Beginners book. 
You can find the book here: https://parthivrmenon.gumroad.com/l/learning_langchain_for_absolute_beginners


# Quick Start
## Installing dependencies
If you are on MAC or Linux, you can run the following command to install the dependencies and activate the virtual environment:
```bash
python -m pip install -r requirements.txt
python -m venv venv
source venv/bin/activate
```

If you are on Windows, you can run the following command to install the dependencies:
```bash
python -m pip install -r requirements.txt
python -m venv venv
venv\Scripts\activate
```

## Setting up OpenAI API Key
You will need to set up an OpenAI API key to run the examples. You can use an .env file to store the API key and then use the load_dotenv function from the python-dotenv package to load it.

```bash
# .env
OPENAI_API_KEY=your_api_key_here
```

```python
from dotenv import load_dotenv

# Load environment variables from .env file
_ = load_dotenv()
```





