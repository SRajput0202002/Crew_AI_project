from crewai import Agent
from .tools import yt_tool
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
import os

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
MODEL_NAME='gpt-4o-mini'

llm = ChatOpenAI(
    model=MODEL_NAME,   
    temperature=0,
    api_key=OPENAI_API_KEY
)





##senior blog content researcher 

blog_researcher = Agent(
    role= 'Blog Researcher from Youtube Videos or shorts',
    goal= 'get the relevant shorts or video content for the topic {topic} from the youtube shorts or video',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding videos in AI Data Science, Machine Learning and GEN AI and providing suggestions."
    ),
    tools=[yt_tool],
    llm=llm,
    allow_delegation=True
)

## Blog writer Agent with YT Tool

blog_writer = Agent(
    role= 'Writer',
    goal= 'Narrate compelling tech stories about the shorts or videos {topic} from YT channel',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner"
    ),
    tools=[yt_tool],
    llm=llm,
    allow_delegation=False
)