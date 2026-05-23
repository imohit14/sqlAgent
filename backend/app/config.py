import os
from dotenv import load_dotenv

load_dotenv()


# =========================
# DB CONFIG 
# =========================
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "azure")


def get_llm(temperature=0):
    provider = os.getenv("LLM_PROVIDER", "").strip().lower()

    # =========================
    # Azure OpenAI
    # =========================
    if provider == "azure":
        from langchain_openai import AzureChatOpenAI

        return AzureChatOpenAI(
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            api_version=os.getenv("OPENAI_API_VERSION"),
            deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
            temperature=temperature,
        )

    # =========================
    # AWS Bedrock 
    # =========================
    elif provider == "bedrock":
        from langchain_aws import ChatBedrockConverse

        return ChatBedrockConverse(
            model_id=os.getenv("BEDROCK_MODEL"),
            region_name=os.getenv("AWS_REGION"),
            temperature=temperature,
        )

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")