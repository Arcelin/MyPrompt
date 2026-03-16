from openai import OpenAI
import os

client = OpenAI(
    api_key="YOUR_GROK_API_KEY",
    base_url="https://api.x.ai/v1"
)

def generate_questions(requirement):
    response = client.chat.completions.create(
        model="grok-beta",
        messages=[
            {"role": "system", "content": "Generate 5 intelligent clarification questions."},
            {"role": "user", "content": requirement}
        ]
    )

    return response.choices[0].message.content