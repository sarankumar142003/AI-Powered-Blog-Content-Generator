from agent.research_agent import research_agent
from crewai.task import Task

research_task=Task(
     description=(
        "Research and analyze the given blog topic: {topic}.\n\n"

        "Your responsibilities are:\n"

        "1. Understand the topic clearly.\n"
        "2. Identify important concepts and key points.\n"
        "3. Explain the topic in simple English.\n"
        "4. Identify benefits and challenges.\n"
        "5. Provide relevant real-world examples.\n"
        "6. Identify useful information for blog writing.\n"
        "7. Organize all findings into structured research notes.\n\n"

        "Use your existing knowledge only. "
        "Do not claim to have searched the internet. "
        "Do not invent statistics, facts, or sources."
    ),

    expected_output=(
        "A well-organized research report containing:\n"
        "1. Topic overview\n"
        "2. Important concepts\n"
        "3. Key points\n"
        "4. Benefits and challenges\n"
        "5. Relevant examples\n"
        "6. Important information for blog writing.\n\n"
        "The report must be clear, informative, "
        "and written in simple English."
    ),
   agent=research_agent 
)