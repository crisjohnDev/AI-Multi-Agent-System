# def decide_agent(task):
#     text = task.description.lower()

#     if "research" in text:
#         return "research"

#     if "analyze" in text:
#         return "analysis"

#     if "create" in text or "write" in text:
#         return "creative"

#     return "research"

# def decide_workflow(task):

#     text = task.description.lower()

#     if "write" in text or "content" in text:
#         return "content"

#     if "analyze" in text:
#         return "analysis"

#     return "simple"

from core.llm import ask_llm
import json
import re

def extract_json(text):
    """
    Extract JSON even if model returns extra text
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group()
    return None


def decide_workflow(task):

    prompt = f"""
Return ONLY JSON.

Valid workflows:
- simple
- analysis
- content

Task:
{task.description}

Output format:
{{"workflow": "content"}}
"""

    response = ask_llm(prompt)

    print("RAW RESPONSE:", response)

    try:
        cleaned = extract_json(response)

        if cleaned:
            data = json.loads(cleaned)
            return data.get("workflow", "simple")

    except Exception as e:
        print("JSON ERROR:", e)

    return "simple"