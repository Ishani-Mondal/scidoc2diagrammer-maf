import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://docexpresearch-api.azure-api.net/gpt4-docexpresearch",
    api_key="acb0aac95da54559be250d96f270a297"
)


def call_llm(prompt, model="gpt-4o"):

    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return resp.choices[0].message.content