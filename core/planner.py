from core.llm import ask_llm
import json
import re

def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group()
    return None


def generate_plan(task):

    prompt = f"""
You are an AI planning engine.

Convert the task into a structured execution plan.

TASK:
{task.description}

Return ONLY valid JSON:

{{
  "workflow": "analysis",
  "steps": ["research", "analysis", "creative"],
  "priority": "normal",
  "reasoning": "why this plan is chosen"
}}
"""

    response = ask_llm(prompt)

    print("RAW PLAN RESPONSE:", response)

    try:
        cleaned = extract_json(response)

        if cleaned:
            return json.loads(cleaned)

    except Exception as e:
        print("PLAN ERROR:", e)

    # fallback safe plan
    return {
        "workflow": "simple",
        "steps": ["research"],
        "priority": "normal",
        "reasoning": "fallback plan"
    }