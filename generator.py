import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


def generate_answer(query, context):

    prompt = f"""
You are a helpful assistant.

Answer the user's question using only the provided context.

Context:
{context}

Question:
{query}

Answer:
"""

    api_key = os.getenv("CLOUDFLARE_API_KEY")
    account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
    model = os.getenv("CLOUDFLARE_MODEL")

    if not api_key:
        raise ValueError(
            "CLOUDFLARE_API_KEY is not set."
        )

    if not account_id:
        raise ValueError(
            "CLOUDFLARE_ACCOUNT_ID is not set."
        )

    if not model:
        raise ValueError(
            "CLOUDFLARE_MODEL is not set."
        )

    client = OpenAI(
        api_key=api_key,
        base_url=(
            f"https://api.cloudflare.com/client/v4/"
            f"accounts/{account_id}/ai/v1"
        ),
        timeout=30.0
    )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content