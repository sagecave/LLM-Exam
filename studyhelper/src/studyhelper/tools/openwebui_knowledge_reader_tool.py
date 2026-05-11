import os
import requests
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class KnowledgeReaderInput(BaseModel):
    """Input schema for OpenWebUIKnowledgeReaderTool."""
    subject: str = Field(..., description="The subject/topic to query knowledge about (e.g., 'RAG', '4T', 'LLM')")


class OpenWebUIKnowledgeReaderTool(BaseTool):
    name: str = "Knowledge Reader"
    description: str = "Query the OpenWebUI knowledge base for information about a specific subject using RAG. Returns relevant content from documents stored in the OpenWebUI workspace knowledge."
    args_schema: Type[BaseModel] = KnowledgeReaderInput

    def _run(self, subject: str) -> str:
        openwebui_url = os.getenv("OPENWEBUI_URL", "http://localhost:3000")
        api_key = os.getenv("OPENWEBUI_API_KEY")
        collection_id = os.getenv("OPENWEBUI_KNOWLEDGE_COLLECTION", "bfc26c38-8376-4eb4-b716-71b5ef574d68")

        if not api_key:
            return "Error: OPENWEBUI_API_KEY not configured in environment variables"

        try:
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }

            # Query the OpenWebUI RAG API
            rag_query_url = f"{openwebui_url}/api/rag/query"
            payload = {
                "collection_name": collection_id,
                "query": f"About {subject}: ",
                "k": 12  # Retrieve top relevant documents
            }

            response = requests.post(rag_query_url, json=payload, headers=headers, timeout=30)

            if response.status_code == 200:
                data = response.json()
                if data.get("documents"):
                    content = "\n\n".join(data.get("documents", []))
                    return f"Knowledge Content for {subject}:\n\n{content}"
                else:
                    return f"No knowledge found for subject: {subject}"
            else:
                return f"Error querying OpenWebUI RAG: {response.status_code} - {response.text}"

        except requests.exceptions.ConnectionError:
            return f"Error: Could not connect to OpenWebUI at {openwebui_url}. Make sure it's running."
        except Exception as e:
            return f"Error querying knowledge base: {str(e)}"
