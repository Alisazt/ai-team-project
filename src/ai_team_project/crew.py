from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
import os

# Настройка LLM для OpenRouter (правильный формат для LiteLLM)
def get_openrouter_llm():
    return LLM(
        model="openrouter/mistralai/mistral-7b-instruct:free",  # правильный формат: openrouter/провайдер/модель
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY")  # используем OPENROUTER_API_KEY
    )

@CrewBase
class AiTeamProjectCrew():
    """AI Team Project crew with OpenRouter"""
    
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # Определяем всех агентов с OpenRouter LLM
    @agent
    def translator_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['translator_agent'],
            llm=get_openrouter_llm(),
            memory=False,  # отключаем память для стабильности
            verbose=True,
        )
    
    @agent 
    def team_lead_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['team_lead_agent'],
            llm=get_openrouter_llm(),
            memory=False,
            verbose=True,
        )
        
    @agent
    def prompt_master_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['prompt_master_agent'],
            llm=get_openrouter_llm(),
            memory=False,
            verbose=True,
        )
        
    @agent
    def designer_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['designer_agent'],
            llm=get_openrouter_llm(),
            memory=False,
            verbose=True,
        )
        
    @agent
    def frontend_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['frontend_agent'],
            llm=get_openrouter_llm(),
            memory=False,
            verbose=True,
        )
        
    @agent
    def backend_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['backend_agent'],
            llm=get_openrouter_llm(),
            memory=False,
            verbose=True,
        )
        
    @agent
    def tester_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['tester_agent'],
            llm=get_openrouter_llm(),
            memory=False,
            verbose=True,
        )
        
    @agent
    def planner_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['planner_agent'],
            llm=get_openrouter_llm(),
            memory=False,
            verbose=True,
        )

    # Определяем все задачи
    @task
    def analyze_user_request_task(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_user_request'],
        )
        
    @task
    def plan_project_development_task(self) -> Task:
        return Task(
            config=self.tasks_config['plan_project_development'],
        )
        
    @task
    def design_interface_task(self) -> Task:
        return Task(
            config=self.tasks_config['design_interface'],
        )
        
    @task
    def implement_frontend_task(self) -> Task:
        return Task(
            config=self.tasks_config['implement_frontend'],
        )
        
    @task
    def implement_backend_task(self) -> Task:
        return Task(
            config=self.tasks_config['implement_backend'],
        )
        
    @task
    def test_application_task(self) -> Task:
        return Task(
            config=self.tasks_config['test_application'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the AI Team Project crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=False,  # отключаем память для стабильности
        )