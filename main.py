from llm import get_text
from tools import write_notepad

user_input = input("What should I write?\n> ")

text = get_text(user_input)

print("LLM generated:\n")
print(text)

write_notepad(text)