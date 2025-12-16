from openai import OpenAI
from azure.identity import AzureCliCredential, get_bearer_token_provider

credential = AzureCliCredential(process_timeout=60)
token_provider = get_bearer_token_provider(credential, "https://ai.azure.com/.default")

client = OpenAI(
    api_key=token_provider,
    base_url="https://<FOUNDRYNAME>.services.ai.azure.com/api/projects/<PROJECTNAME>/applications/<AGENTNAME>/protocols/openai",
    default_query={"api-version": "2025-11-15-preview"},
)

resp = client.responses.create(
    input="What public holidays does a German citizen get?",
)
print(resp.output_text)