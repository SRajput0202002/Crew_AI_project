from crewai import Crew, Process
from src.agents import blog_researcher, blog_writer
from src.tasks import research_task, writing_task
import os



crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    memory=True,
    cache=True,
    max_rpm=100,
    share_crew=True
)


##wstart the task execution process with enhanced way
result = crew.kickoff(inputs={'topic':'AI ML INFO'})
print(result)

