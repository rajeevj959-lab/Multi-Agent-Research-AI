import streamlit as st
from pipeline import run_research_pipeline


# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Multi-Agent AI Research System",
    page_icon="🔎",
    layout="wide"
)


# ---------------------------------------------------------
# Title
# ---------------------------------------------------------
st.title("🔎 Multi-Agent AI Research System")
st.write(
    "Enter a research topic and let the multi-agent system "
    "search, scrape, write, and review the research."
)


# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Research Settings")

    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Impact of AI on healthcare"
    )

    run_button = st.button(
        "🚀 Run Research",
        use_container_width=True
    )


# ---------------------------------------------------------
# Helper function
# ---------------------------------------------------------
def get_content(value):
    """
    Extract content if LangChain returns an AIMessage.
    Otherwise convert the value to string.
    """
    if hasattr(value, "content"):
        return value.content

    return str(value)


# ---------------------------------------------------------
# Run Pipeline
# ---------------------------------------------------------
if run_button:

    if not topic.strip():
        st.warning("⚠️ Please enter a research topic first.")

    else:

        # Show progress
        with st.status(
            "🔄 Running Multi-Agent Research System...",
            expanded=True
        ):

            st.write("🔍 Search Agent is working...")
            state = run_research_pipeline(topic.strip())

            st.write("📚 Reader Agent completed.")
            st.write("✍️ Writer Chain completed.")
            st.write("🧐 Critic Chain completed.")

        st.success("✅ Research completed successfully!")


        # -------------------------------------------------
        # Results
        # -------------------------------------------------

        st.subheader(f"📊 Research Results: {topic}")

        tab1, tab2, tab3, tab4 = st.tabs(
            [
                "📄 Final Report",
                "🧐 Critic Feedback",
                "🔍 Search Results",
                "📚 Scraped Content"
            ]
        )


        # -------------------------------------------------
        # Final Report
        # -------------------------------------------------
        with tab1:

            report = get_content(
                state.get("report", "")
            )

            if report:
                st.markdown(report)

                st.download_button(
                    label="⬇️ Download Report",
                    data=report,
                    file_name="research_report.md",
                    mime="text/markdown"
                )

            else:
                st.info("No report was generated.")


        # -------------------------------------------------
        # Critic Feedback
        # -------------------------------------------------
        with tab2:

            feedback = get_content(
                state.get("feedback", "")
            )

            if feedback:
                st.markdown(feedback)

            else:
                st.info("No critic feedback available.")


        # -------------------------------------------------
        # Search Results
        # -------------------------------------------------
        with tab3:

            search_results = state.get(
                "search_results",
                ""
            )

            if search_results:
                st.write(search_results)

            else:
                st.info("No search results available.")


        # -------------------------------------------------
        # Scraped Content
        # -------------------------------------------------
        with tab4:

            scraped_content = state.get(
                "scraped_content",
                ""
            )

            if scraped_content:
                st.write(scraped_content)

            else:
                st.info("No scraped content available.")