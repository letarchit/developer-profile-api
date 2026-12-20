import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing")

client = Groq(api_key=api_key)


def generate_response(prompt: str) -> str:
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b", messages=[{"role": "user", "content": prompt}]
    )
    print(completion.model_dump_json(indent=2))
    return completion.choices[0].message.content or ""


if __name__ == "__main__":
    result = generate_response("Explain what is llm in 2 sentances")
    print(result)
