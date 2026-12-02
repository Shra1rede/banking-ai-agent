from langchain_core.messages import HumanMessage, AIMessage
from app.schemas.chat import ChatResponse

async def chat(graph, message: str) -> ChatResponse:
    result = await graph.ainvoke({'messages': [HumanMessage(content=message)]},
                                 config={'recursion_limit': 20})
    messages = result['messages']
    final = messages[-1].content
    if isinstance(final, list):
        final = '\n'.join(block if isinstance(block, str) else block.get('text', '')
                          for block in final if isinstance(block, (str, dict)))
    names = [call['name'] for msg in messages if isinstance(msg, AIMessage)
             for call in msg.tool_calls]
    return ChatResponse(answer=final, tools_used=names)
