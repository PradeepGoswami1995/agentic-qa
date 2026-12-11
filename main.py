
import json

from order_automation import create_repair_order
from base_agent import BaseAgent
from report_generator import generate_report


# 1. Create Agent
agent = BaseAgent("AI QA Agent")

print("\n========== AI QA AGENT ==========\n")


# 2. Understand Requirement
requirement = "Create and validate repair orders"

agent.understand_requirement(requirement)


# 3. Create Test Plan
agent.create_test_plan(requirement)


# 4. Generate AI Test Scenarios
ai_scenarios = agent.generate_test_scenarios(requirement)

print("\nTotal AI Scenarios:", len(ai_scenarios))


# 5. Initialize Execution Results
results = []


# 6. Execute AI Generated Test Scenarios
for scenario in ai_scenarios:

    print("\n--------------------------------")
    print("Test Case:", scenario["id"])
    print("Test Name:", scenario["name"])
    print("--------------------------------")

    test_data = scenario["test_data"]

    # Initialize Result
    result = {
        "id": scenario["id"],
        "name": scenario["name"],
        "status": "ERROR",
        "message": "",
        "evidence": "",
        "error": ""
    }

    try:

        # Execute Playwright Automation
        automation_result = create_repair_order(test_data)

        # Capture Automation Result
        result["status"] = automation_result["status"]
        result["message"] = automation_result["message"]
        result["evidence"] = automation_result["evidence"]
        result["error"] = automation_result["error"]

        print("Execution Status:", result["status"])

    except Exception as e:

        result["status"] = "ERROR"
        result["error"] = str(e)

        print("Execution Failed:", scenario["id"])
        print("Error:", e)

    # Store Result
    results.append(result)


# 7. Display Execution Results
print("\n========== EXECUTION RESULTS ==========")

for result in results:
    print(json.dumps(result, indent=4))


# 8. Analyze Results
agent.analyze_results(
    json.dumps(results, indent=2)
)


# 9. Generate HTML Report
generate_report(
    results,
    {},
    "AI analysis will be added here."
)


print("\n========== AGENT FINISHED ==========")
