from langchain_core.output_parsers import (
    CommaSeparatedListOutputParser,
    JsonOutputParser,
)

parser = CommaSeparatedListOutputParser()
items = parser.invoke("apple,banana,orange")
print(items)

json_parser = JsonOutputParser()
json_items = json_parser.invoke('{"name": "John", "age": 30, "city": "New York"}')
print(json_items)
