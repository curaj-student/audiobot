from llm import (
    OpenApplicationAction,
    TypeTextAction,
    PressKeyAction,
    HotkeyAction,
    WaitAction,
)
from tools import *


def execute(plan):

    for step in plan.actions:

        if isinstance(step, OpenApplicationAction):
            open_application(step.application)

        elif isinstance(step, TypeTextAction):
            type_text(step.text)

        elif isinstance(step, PressKeyAction):
            press_key(step.key)

        elif isinstance(step, HotkeyAction):
            hotkey(step.keys)

        elif isinstance(step, WaitAction):
            wait(step.seconds)

# from tools import *


# def execute(plan):

#     for step in plan.actions:

#         tool = step.tool

#         if tool == "open_application":
#             open_application(step.application)

#         elif tool == "type_text":
#             type_text(step.text)

#         elif tool == "press_key":
#             press_key(step.key)

#         elif tool == "hotkey":
#             hotkey(step.keys)

#         elif tool == "wait":
#             wait(step.seconds)