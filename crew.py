from research_agent import research_agent
from editor_agent import editor_agent
from writer_agent import writer_agent
from editor_task import editor_task
from writer_task import writer_task
from research_task import research_task
from crewai import Crew

crew1=Crew(
    agents=[research_agent,writer_agent,editor_agent],
    tasks=[research_task,writer_task,editor_task],
    verbose=True
)
