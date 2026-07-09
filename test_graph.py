from src.graphs.sms_graph import graph

state = {
    "product": "Card Collections",
    "persona": "Salaried Professional",
    "tone": "Soft Reminder",
    "campaign": "Payment Due Today",
    "objective": "Increase payment rate",
    "reference_sms": ""
}

result = graph.invoke(state)

print(result["generated_sms"])