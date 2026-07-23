from enum import Enum
from typing import List, Union, Literal

import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from pydantic import BaseModel

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
)

DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")


# -----------------------------
# Tool Definitions
# -----------------------------

class Tool(str, Enum):
    OPEN_APPLICATION = "open_application"
    TYPE_TEXT = "type_text"
    PRESS_KEY = "press_key"
    HOTKEY = "hotkey"
    WAIT = "wait"


class OpenApplicationAction(BaseModel):
    tool: Literal["open_application"]
    application: str


class TypeTextAction(BaseModel):
    tool: Literal["type_text"]
    text: str


class PressKeyAction(BaseModel):
    tool: Literal["press_key"]
    key: str


class HotkeyAction(BaseModel):
    tool: Literal["hotkey"]
    keys: List[str]


class WaitAction(BaseModel):
    tool: Literal["wait"]
    seconds: float


# ==========================================================
# Union of all actions
# ==========================================================

Action = Union[
    OpenApplicationAction,
    TypeTextAction,
    PressKeyAction,
    HotkeyAction,
    WaitAction,
]


class ExecutionPlan(BaseModel):
    actions: List[Action]


SYSTEM_PROMPT = """
You are an AI Desktop Agent Planner.

Your job is to convert a user's request into a sequence of desktop actions.

Available tools:

- open_application(application)
- type_text(text)
- press_key(key)
- hotkey(keys)
- wait(seconds)

Rules:
- Only use the available tools.
- Break complex requests into multiple actions.
- Do not skip required intermediate steps.
- Think like a desktop automation agent.
- For Windows applications, return the executable name (e.g. notepad.exe, calc.exe, mspaint.exe, explorer.exe)
"""


def create_plan(user_prompt: str) -> ExecutionPlan:

    completion = client.beta.chat.completions.parse(
        model=DEPLOYMENT,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        response_format=ExecutionPlan,
    )
    outputllm = completion.choices[0].message.parsed
    print("LLM Output:", outputllm)
    return outputllm