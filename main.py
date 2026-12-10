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
results = []


# 5. Execute AI Generated Test Scenarios
for scenario in ai_scenarios:

    print("\n--------------------------------")
    print("Test Case:", scenario["id"])
    print("Test Name:", scenario["name"])
    print("--------------------------------")

    test_data = scenario["test_data"]
    result = {
        "id": scenario["id"],
        "name": scenario["name"],
        "status": "ERROR",
        "error": ""}

    try:
        create_repair_order(test_data)

        result["status"] = "COMPLETED"
        print("Execution Completed:", scenario["id"])

    except Exception as e:
        result["status"] = "ERROR"
        result["error"] = str(e)

        print("Execution Failed:", scenario["id"])
        print("Error:", e)
    results.append(result)

print("\n========== EXECUTION RESULTS ==========")

for result in results:
    print(result)

# 6. Analyze Results
agent.analyze_results(json.dumps(results, indent=2))
generate_report(
    results,
    {},
    "AI analysis will be added here."
)

print("\n========== AGENT FINISHED ==========")
