from langchain_mcp_adapters.client import MultiServerMCPClient

async def discover_tools(url: str):
    client = MultiServerMCPClient({
        'banking': {'url': url, 'transport': 'streamable_http'}
    })
    return await client.get_tools()
