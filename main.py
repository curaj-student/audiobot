from llm import create_plan
from executer import execute

query = input("You: ")

plan = create_plan(query)

execute(plan)