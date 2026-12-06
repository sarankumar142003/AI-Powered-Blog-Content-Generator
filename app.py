
import streamlit as st
from crew import crew1
from dotenv import load_dotenv

load_dotenv()


def main(topic: str):
    result = crew1.kickoff(inputs={"topic": topic})
    print(result)
    return result


# Streamlit application

st.set_page_config(
    page_title="AI-Powered-Blog-Content-Generator",
    page_icon="✍️",
    layout="wide"
)

st.title("✍️ AI-Powered-Blog-Content-Generator")

st.write(
    "Generate professional blog articles "
    "using CrewAI and Groq."
)

st.divider()

topic = st.text_input(
    "Enter your blog topic"
)

if st.button("Generate Blog", type="primary"):

    if topic.strip():

        try:
            with st.spinner("AI agents are writing your blog..."):

                result = main(topic)

            st.success("Blog generated successfully!")

            st.subheader("Generated Blog")

            st.markdown(str(result))

            st.download_button(
                label="Download Blog",
                data=str(result),
                file_name="AI_Blog.md",
                mime="text/markdown"
            )

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a blog topic.")

st.divider()

st.caption("Powered by Python | CrewAI | Groq | Streamlit")


if __name__ == "__main__":
    pass
