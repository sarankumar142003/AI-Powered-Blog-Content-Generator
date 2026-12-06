from agent.writer_agent import writer_agent
from crewai.task import Task

writer_task=Task(
        description=(
        "Write a complete and engaging blog article "
        "about the topic: {topic}.\n\n"

        "Use the research report provided by the "
        "Research Agent.\n\n"

        "Your responsibilities are:\n"
        "1. Create an attractive blog title.\n"
        "2. Write an engaging introduction.\n"
        "3. Organize content using proper headings.\n"
        "4. Explain important concepts in detail.\n"
        "5. Include relevant examples.\n"
        "6. Explain benefits and challenges.\n"
        "7. Write a meaningful conclusion.\n"
        "8. Maintain simple and professional English.\n"
        "9. Avoid unnecessary repetition.\n\n"

        # "Target word count: {word_count} words.\n"
        # "Writing style: {style}.\n\n"

        "Do not invent facts or statistics. "
        "Use only the provided research information "
        "and clearly established general knowledge."
    ),

    expected_output=(
        "A complete and well-structured blog article "
        "in Markdown format containing:\n"
        "1. Attractive title\n"
        "2. Introduction\n"
        "3. Main content with headings\n"
        "4. Relevant examples\n"
        "5. Benefits and challenges\n"
        "6. Conclusion.\n\n"
        "The article must be engaging, informative, "
        "grammatically correct, and easy to understand."
    ),
    agent=writer_agent

)