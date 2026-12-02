from contextlib import asynccontextmanager
from fastapi import FastAPI
from langchain_openai import ChatOpenAI
from app.config.settings import Settings
from app.clients.mcp_client import discover_tools
from app.agents.banking_agent import build_graph
from app.controllers.chat_controller import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = Settings()
    if not settings.openai_api_key.get_secret_value().strip():
        raise RuntimeError('Set OPENAI_API_KEY in .env')
    tools = await discover_tools(settings.mcp_server_url)
    if not tools:
        raise RuntimeError('No MCP tools discovered')
    model = ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key,
                       temperature=0, timeout=30, max_retries=1)
    app.state.graph = build_graph(model, tools)
    yield

app = FastAPI(title='Banking AI Agent', lifespan=lifespan)
app.include_router(router)

@app.get('/health')
async def health():
    return {'status': 'UP'}
