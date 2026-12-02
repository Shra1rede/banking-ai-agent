# Banking AI Agent
Read-only fictional demo. Python 3.12 recommended. Start banking-api on 8002 and banking-mcp-server on 8001 first.

## Windows PowerShell
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
Set OPENAI_API_KEY in .env using your own OpenAI API key (API billing is separate from ChatGPT). Then:
```powershell
python -m uvicorn app.main:app --port 8000 --reload
python -m pytest
```
Open http://127.0.0.1:8000/docs and POST /api/v1/chat with {"message":"What is the outstanding balance of loan 501 and can I repay early?"}.

Startup discovers MCP tools and compiles a LangGraph agent/tool loop. Requests have independent message state; no conversation persistence. Tool definitions are refreshed on restart. Health checks only local app readiness, not downstream health. No authentication: local fictional demo only; do not expose to public networks or use real customer data. Tool names in the response indicate attempted calls, not necessarily successful calls. Dependency ranges are not a tested lockfile.
