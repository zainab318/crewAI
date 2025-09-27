from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.llm import LLM
from typing import List
import os
from dotenv import load_dotenv

# Import custom tools
from .tools.nasa_api_tool import nasa_api_tool
from .tools.space_news_tool import space_news_tool
from .tools.orbital_calculator_tool import orbital_calculator_tool

# Load environment variables from .env file
load_dotenv()
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class MyCrew():
    """MyCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def space_data_analyst(self) -> Agent:
        # Configure Gemini LLM for this agent
        llm = LLM(
            model="gemini/gemini-2.0-flash-001",
            api_key=os.getenv("GEMINI_API_KEY", "AIzaSyBG02M3rzh7rkk7oj4BQPOh3yqTQYw1mvg")
        )
        return Agent(
            config=self.agents_config['space_data_analyst'], # type: ignore[index]
            verbose=True,
            llm=llm,
            tools=[nasa_api_tool, orbital_calculator_tool]
        )

    @agent
    def mission_specialist(self) -> Agent:
        # Configure Gemini LLM for this agent
        llm = LLM(
            model="gemini/gemini-2.0-flash-001",
            api_key=os.getenv("GEMINI_API_KEY", "AIzaSyBG02M3rzh7rkk7oj4BQPOh3yqTQYw1mvg")
        )
        return Agent(
            config=self.agents_config['mission_specialist'], # type: ignore[index]
            verbose=True,
            llm=llm,
            tools=[space_news_tool, nasa_api_tool]
        )

    @agent
    def astrophysics_researcher(self) -> Agent:
        # Configure Gemini LLM for this agent
        llm = LLM(
            model="gemini/gemini-2.0-flash-001",
            api_key=os.getenv("GEMINI_API_KEY", "AIzaSyBG02M3rzh7rkk7oj4BQPOh3yqTQYw1mvg")
        )
        return Agent(
            config=self.agents_config['astrophysics_researcher'], # type: ignore[index]
            verbose=True,
            llm=llm,
            tools=[nasa_api_tool, space_news_tool]
        )

    @agent
    def reporting_analyst(self) -> Agent:
        # Configure Gemini LLM for this agent
        llm = LLM(
            model="gemini/gemini-2.0-flash-001",
            api_key=os.getenv("GEMINI_API_KEY", "AIzaSyBG02M3rzh7rkk7oj4BQPOh3yqTQYw1mvg")
        )
        return Agent(
            config=self.agents_config['reporting_analyst'], # type: ignore[index]
            verbose=True,
            llm=llm,
            tools=[space_news_tool, orbital_calculator_tool]
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def space_data_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['space_data_analysis_task'], # type: ignore[index]
        )

    @task
    def mission_research_task(self) -> Task:
        return Task(
            config=self.tasks_config['mission_research_task'], # type: ignore[index]
        )

    @task
    def astrophysics_discovery_task(self) -> Task:
        return Task(
            config=self.tasks_config['astrophysics_discovery_task'], # type: ignore[index]
        )

    @task
    def comprehensive_reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['comprehensive_reporting_task'], # type: ignore[index]
            output_file='space_exploration_report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the MyCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        # Configure Gemini LLM using environment variables
        llm = LLM(
            model="gemini/gemini-2.0-flash-001",
            api_key=os.getenv("GEMINI_API_KEY", "AIzaSyBG02M3rzh7rkk7oj4BQPOh3yqTQYw1mvg")
        )

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            llm=llm,  # Use Gemini LLM
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
