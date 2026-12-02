import asyncio
from langchain_core.messages import AIMessage
from app.services.chat_service import chat

class FakeGraph:
    async def ainvoke(self, state, config):
        return {'messages': [*state['messages'], AIMessage(content='Demo answer')]}

def test_chat():
    result = asyncio.run(chat(FakeGraph(), 'Hello'))
    assert result.answer == 'Demo answer'
    assert result.tools_used == []
