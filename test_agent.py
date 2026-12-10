from order_automation import create_repair_order
from base_agent import BaseAgent

agent = BaseAgent("AI QA Agent")

requirement = "Create a Repair Order with valid customer details."

agent.understand_requirement(requirement)
agent.create_test_plan(requirement)
ai_scenarios = agent.generate_test_scenarios(requirement)

print("\nTotal AI Scenarios:", len(ai_scenarios))

# Execute first positive AI-generated scenario

positive_scenario = next(
    (s for s in ai_scenarios if s.get("type") == "positive"),
    None
)

if positive_scenario:

    print("\nExecuting AI Generated Scenario:")
    print("Test Case:", positive_scenario["id"])
    print("Test Name:", positive_scenario["name"])

    try:
        create_repair_order(positive_scenario["test_data"])
        print("Execution Completed:", positive_scenario["id"])

    except Exception as e:
        print("Execution Failed:", positive_scenario["id"])
        print("Error:", e)

else:
    print("No positive scenario found!")
