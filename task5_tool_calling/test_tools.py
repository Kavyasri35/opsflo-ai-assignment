import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "system",
            "content": """
            You are an AI assistant for an equipment maintenance system.

            This system has the following equipment:

            EQ101 - Motor - Running
            EQ102 - Temperature Sensor - Needs Inspection

            Answer questions only using this equipment information.
            """
        },
        {
            "role": "user",
            "content": "What is the status of EQ101 Motor?"
        }
    ]
)

print("\nAI Response:")
print(response.message.content)