import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
default_model = os.getenv("LLM_MODEL")

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key= api_key,
)

def call_llm(messages, model=None, temperature = 0.2):

    response = client.chat.completions.create(
        model = default_model,
        messages = messages,
        temperature = temperature,
        max_tokens = 2000
    )

    return response.choices[0].message.content
