from agent.editor_agent import editor_agent
from crewai.task import Task

editor_task =Task(
        description=(
        "Review and improve the blog article created "
        "by the Blog Writer Agent about {topic}.\n\n"

        "Your responsibilities are:\n"
        "1. Correct grammar and spelling mistakes.\n"
        "2. Improve sentence structure.\n"
        "3. Improve readability and clarity.\n"
        "4. Remove unnecessary repeated information.\n"
        "5. Check heading and paragraph organization.\n"
        "6. Maintain a consistent writing style.\n"
        "7. Improve the introduction and conclusion.\n"
        "8. Preserve the original meaning and important facts.\n"
        "9. Ensure the article is ready for publishing.\n\n"

        "Do not add unsupported facts or statistics. "
        "Do not change the original meaning. "
        "Return only the complete edited blog article "
        "in Markdown format."
    ),

    expected_output=(
        "A complete, polished and publication-ready "
        "blog article in Markdown format.\n\n"
        "The final article must contain:\n"
        "1. Blog title\n"
        "2. Introduction\n"
        "3. Well-organized headings\n"
        "4. Clear and informative paragraphs\n"
        "5. Conclusion.\n\n"
        "The content must be grammatically correct, "
        "readable, professional, and engaging."
    ),
    agent=editor_agent
)