
from google import genai
import os
import json


class BaseAgent:

    def __init__(self, name):
        self.name = name

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API Key not found!")

        self.client = genai.Client(api_key=api_key)

        self.model = "gemini-3.5-flash-lite"

        print(f"{self.name} initialized successfully!")

    def ask_ai(self, prompt):

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text

    def understand_requirement(self, requirement):

        print("\nAgent is understanding the requirement...")

        prompt = f"""
        You are an expert Software QA Engineer.

        Understand the following software requirement.

        Requirement:
        {requirement}

        Explain:
        1. What does this requirement mean?
        2. What functionality needs testing?
        3. What are the important validation points?

        Use simple English.
        """

        result = self.ask_ai(prompt)

        print("\nAI Requirement Analysis:")
        print(result)

        return result

    def create_test_plan(self, requirement):

        print("\nAgent is creating test plan...")

        prompt = f"""
        You are an expert QA Test Planner.

        Create a test plan for this requirement:

        {requirement}

        Include:
        1. Positive test scenarios
        2. Negative test scenarios
        3. Important edge cases

        Explain in simple English.
        """

        result = self.ask_ai(prompt)

        print("\nAI Generated Test Plan:")
        print(result)

        return result

    def analyze_results(self, results):

        print("\nAgent is analyzing test results...")

        prompt = f"""
        You are an expert QA Analyst.

        Analyze the following test execution results:

        {results}

        Explain:
        1. What happened during execution?
        2. Which issues or failures are reported?
        3. What should be investigated next?

        Do not assume a test passed unless the evidence confirms it.
        """

        result = self.ask_ai(prompt)

        print("\nAI Result Analysis:")
        print(result)

        return result
    
    def generate_test_scenarios(self, requirement):

        print("\nAI is generating executable test scenarios...")

        prompt = f"""
        You are an expert QA Automation Engineer.

        Generate 5 test scenarios for this requirement:

        {requirement}

        Return ONLY valid JSON.
        Do not use markdown or code fences.

        Use this exact structure:

        {{
            "scenarios": [
                {{
                    "id": "TC001",
                    "name": "Valid repair order",
                    "type": "positive",
                    "test_data": {{
                        "email": "lavy@yopmail.com",
                        "phone": "9599899387",
                        "first_name": "Lavy",
                        "last_name": "Test",
                        "product": "Clothing",
                        "category": "Coat",
                        "style": "C0GFB",
                        "signature": true
                    }},
                    "expected_result": "Order should be created successfully"
                }}
            ]
        }}

        Rules:
        1. Use only these test_data fields:
           email, phone, first_name, last_name,
           product, category, style, signature.

        2. Generate positive and negative scenarios.
        3. For negative scenarios, change only the field
           being tested.
        4. Use empty string for blank field tests.
        5. Use true or false for signature.
        6. Do not invent unsupported application features.
        7. Return valid JSON only.
        """

        response = self.ask_ai(prompt)

        try:
            data = json.loads(response)
            scenarios = data["scenarios"]

            print("\nAI Generated Scenarios:")
            print(json.dumps(scenarios, indent=4))

            return scenarios

        except (json.JSONDecodeError, KeyError, TypeError) as e:
            print("AI scenario format error:", e)
            return []
    
def generate_execution_suggestions(self, results):

    prompt = f"""
    You are an expert QA analyst.

    Analyze these actual test execution results:
    {json.dumps(results, indent=2)}

    For each scenario, provide one short practical suggestion.

    Rules:
    - Use only the provided execution evidence.
    - Do not assume a test passed just because execution completed.
    - If there is an error, suggest what to investigate.
    - Do not invent application features.

    Return ONLY valid JSON in this format:

    {{
        "suggestions": [
            {{
                "id": "TC001",
                "suggestion": "Your suggestion here"
            }}
        ]
    }}
    """

    response = self.ask_ai(prompt)

    try:
        data = json.loads(response)

        return {
            item["id"]: item["suggestion"]
            for item in data["suggestions"]
        }

    except (json.JSONDecodeError, KeyError, TypeError):
        return {
            result["id"]: "AI suggestion could not be generated."
            for result in results
        }

