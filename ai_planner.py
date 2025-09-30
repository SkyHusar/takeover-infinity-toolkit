import os
import json
from openai import OpenAI
from config import Config

class AIPlanner:
    def __init__(self, api_key=None):
        """
        Initializes the AIPlanner with an OpenAI API key.
        """
        if api_key is None:
            api_key = Config.OPENAI_API_KEY
        self.client = OpenAI(api_key=api_key)
        self.available_tools = self._get_available_tools()

    def _get_available_tools(self):
        """
        Scans the modules directory to get a list of available tool names.
        """
        tools = []
        if os.path.exists(Config.MODULE_DIR):
            for filename in os.listdir(Config.MODULE_DIR):
                if filename.endswith('.py'):
                    tools.append(filename[:-3])
        return sorted(tools)

    def generate_plan(self, target_description):
        """
        Generates a simulated attack plan using an AI model.

        The AI is prompted to create a sequence of steps using the available tools,
        and to return the plan in a structured JSON format.
        """
        if not self.available_tools:
            return {"error": "No tools available to generate a plan."}

        tools_list_str = ", ".join(self.available_tools)

        prompt = f"""
        You are an AI assistant for a simulated hacking toolkit. Your task is to create a plausible, step-by-step attack plan for a given target.

        The user wants to simulate an attack on: "{target_description}".

        You must use ONLY the following available tools: {tools_list_str}.

        Your response must be a JSON object containing a single key "plan", which is an array of steps. Each step in the array should be an object with two keys:
        1. "tool_name": The name of the tool to use for this step (must be from the provided list).
        2. "narrative": A short, one-sentence description of what this step accomplishes in the simulated attack.

        Example response format:
        {{
          "plan": [
            {{
              "tool_name": "CredentialHarvest",
              "narrative": "First, we will attempt to harvest credentials from the target's login page."
            }},
            {{
              "tool_name": "APIMaster",
              "narrative": "Next, we will use the harvested credentials to probe for vulnerable API endpoints."
            }}
          ]
        }}

        Now, generate the plan for the target: "{target_description}".
        """

        try:
            completion = self.client.chat.completions.create(
                model=Config.AI_MODEL,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )
            response_content = completion.choices[0].message.content
            plan = json.loads(response_content)
            return self._validate_plan(plan)
        except Exception as e:
            return {"error": f"Failed to generate or parse AI response: {str(e)}"}

    def _validate_plan(self, plan):
        """
        Validates the generated plan to ensure it follows the correct format and uses valid tools.
        """
        if "plan" not in plan or not isinstance(plan["plan"], list):
            return {"error": "Invalid plan format: 'plan' key is missing or not a list."}

        for step in plan["plan"]:
            if "tool_name" not in step or "narrative" not in step:
                return {"error": "Invalid step format: 'tool_name' or 'narrative' is missing."}
            if step["tool_name"] not in self.available_tools:
                return {"error": f"Invalid tool specified in the plan: {step['tool_name']}"}

        return plan