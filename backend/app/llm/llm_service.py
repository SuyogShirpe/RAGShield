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

def resolve_model_name(model: str | None = None) -> str:
    selected_model = model or default_model
    if not selected_model:
        raise RuntimeError("LLM_MODEL is not configured and no model was provided")
    return selected_model


def call_llm(messages, model: str | None = None, temperature = 0.2) -> str:

    response = client.chat.completions.create(
        model = resolve_model_name(model),
        messages = messages,
        temperature = temperature,
        max_tokens = 2000
    )

    answer = response.choices[0].message.content
    if answer is None:
        raise RuntimeError("LLM returned an empty response")
    return answer
