
from app.models.openai_client import call_openai
from app.models.bedrock_client import call_bedrock

def get_model_output(provider, label, prompt):
    if provider == "openai":
        return call_openai(prompt)
    elif provider == "bedrock":
        return call_bedrock(prompt)
    else:
        raise ValueError("Unsupported model provider")
