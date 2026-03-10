import random
tasks=["search weather", "do maths", "summarize text"]

for task in tasks:
    print(f"\nAgent received task: {task}")
    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful agent."},
            {"role": "user", "content": f"Please {task}"}]
        )
    print(f"Agent response for {task}: {response.choices[0].message.content}")
    