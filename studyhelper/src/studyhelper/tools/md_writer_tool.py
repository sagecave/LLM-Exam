import os
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class MDWriterInput(BaseModel):
    """Input schema for MDWriterTool."""
    md_content: str = Field(..., description="The complete Markdown content to write to file")


class MDWriterTool(BaseTool):
    name: str = "Markdown Writer"
    description: str = "Write Markdown content to the output/code_analysis.md file. Use this to save code analysis reports and documentation."
    args_schema: Type[BaseModel] = MDWriterInput

    def _run(self, md_content: str) -> str:
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
        output_dir = os.path.join(project_root, "output")

        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "code_analysis.md")

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(md_content)
            return f"Markdown successfully written to {file_path}"
        except Exception as e:
            return f"Error writing Markdown file: {str(e)}"
