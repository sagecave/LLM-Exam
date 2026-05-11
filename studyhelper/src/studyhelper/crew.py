import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from studyhelper.tools.openwebui_knowledge_reader_tool import OpenWebUIKnowledgeReaderTool
from studyhelper.tools.html_writer_tool import HTMLWriterTool
from studyhelper.tools.css_writer_tool import CSSWriterTool
from studyhelper.tools.js_writer_tool import JSWriterTool
from studyhelper.tools.md_writer_tool import MDWriterTool



@CrewBase
class Studyhelper():
    """Study Helper Crew - Generates interactive flashcard study materials"""

    agents: list[BaseAgent]
    tasks: list[Task]

    def _get_ollama_llm(self, model: str) -> LLM:
        return LLM(
            model=model,
            base_url=os.getenv("API_BASE", "http://localhost:11434")
        )

    @agent
    def frontend_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['frontend_developer'],
            tools=[OpenWebUIKnowledgeReaderTool()],
            llm=self._get_ollama_llm(os.getenv("FRONTEND_MODEL")),
            verbose=True
        )

    @agent
    def stylist_designer(self) -> Agent:
        return Agent(
            config=self.agents_config['stylist_designer'],
            tools=[CSSWriterTool()],
            llm=self._get_ollama_llm(os.getenv("STYLIST_MODEL")),
            verbose=True
        )

    @agent
    def backend_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['backend_developer'],
            tools=[JSWriterTool()],
            llm=self._get_ollama_llm(os.getenv("BACKEND_MODEL")),
            verbose=True
        )

    @agent
    def code_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config['code_analyzer'],
            tools=[MDWriterTool()],
            llm=self._get_ollama_llm(os.getenv("CODE_ANALYZER_MODEL")),
            verbose=True
        )

    @task
    def generate_html_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_html_task'],
            agent=self.frontend_developer(),
            output_file='output/index.html'
        )

    @task
    def generate_css_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_css_task'],
            agent=self.stylist_designer(),
            output_file='output/styles.css'
        )

    @task
    def generate_javascript_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_javascript_task'],
            agent=self.backend_developer(),
            output_file='output/app.js'
        )

    @task
    def analyze_code_task(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_code_task'],
            agent=self.code_analyzer(),
            output_file='output/code_analysis.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Study Helper crew for generating flashcard materials"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )

