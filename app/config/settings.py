from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    openai_api_key: SecretStr
    openai_model: str = 'gpt-4.1-mini'
    mcp_server_url: str = 'http://127.0.0.1:8001/mcp'
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')
