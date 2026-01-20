from crewai import Task
from .tools import yt_tool
from .agents import blog_researcher, blog_writer


##Research Tasks
research_task = Task(
    description=(
        "Identify the video {topic}"
        "Get detailed information about the shorts from the youtube channel"
    ),
    expected_output="A comprehensive 3 paragraphs long report based on the {topic} of the video or shorts content ",
    tools=[yt_tool],
    agent=blog_researcher
)

writing_task = Task(
    description=(
        "get the info from the youtube channel on the topic {topic}."
    ),
    expected_output="Summarise the info from the youtube channel shorts or video on the topic {topic} and create the content for the blog",
    tools=[yt_tool],
    agent=blog_writer,
    async_execution=False,
    output_file='new-blog.md'
)