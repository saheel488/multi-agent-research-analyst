import streamlit as st
import time

from io import BytesIO
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet

from graph.workflow import workflow


# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="Multi-Agent Research Analyst",
    page_icon="🤖",
    layout="wide"
)


# -----------------------------------
# PDF GENERATOR
# -----------------------------------
def create_pdf(report_text, topic):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    today = datetime.now().strftime("%d-%m-%Y")

    elements = []

    elements.append(
        Paragraph(
            "MULTI-AGENT RESEARCH ANALYST",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 12))

    elements.append(
        Paragraph(
            f"<b>Topic:</b> {topic}",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Date:</b> {today}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "EXECUTIVE REPORT",
            styles["Heading1"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            report_text.replace("\n", "<br/>"),
            styles["BodyText"]
        )
    )

    doc.build(elements)

    buffer.seek(0)

    return buffer


# -----------------------------------
# SIDEBAR
# -----------------------------------
with st.sidebar:

    st.header("🤖 AI Agents")

    st.success("LangGraph Orchestrator")

    st.info("🔍 Research Agent")

    st.info("📰 News Agent")

    st.info("💰 Finance Agent")

    st.info("✍️ Writer Agent")

    st.markdown("---")

    st.write(
        "Multi-Agent AI Research Platform"
    )


# -----------------------------------
# MAIN UI
# -----------------------------------
st.title("🤖 Multi-Agent Research Analyst")

st.write(
    "Research, News and Financial Analysis powered by LangGraph AI Agents"
)

query = st.text_input(
    "Enter company name or research topic:"
)


# -----------------------------------
# REPORT GENERATION
# -----------------------------------
if st.button("Generate Report"):

    if query:

        try:

            start_time = time.time()

            st.subheader("🤖 Live Agent Status")

            research_status = st.empty()
            news_status = st.empty()
            finance_status = st.empty()
            writer_status = st.empty()

            progress = st.progress(0)

            research_status.info(
                "🔍 Research Agent : Waiting"
            )

            news_status.info(
                "📰 News Agent : Waiting"
            )

            finance_status.info(
                "💰 Finance Agent : Waiting"
            )

            writer_status.info(
                "✍️ Writer Agent : Waiting"
            )

            progress.progress(10)

            research_status.warning(
                "🔍 Research Agent : Running"
            )

            news_status.warning(
                "📰 News Agent : Running"
            )

            finance_status.warning(
                "💰 Finance Agent : Running"
            )

            progress.progress(40)

            with st.spinner(
                "🤖 LangGraph Agents are working..."
            ):

                result = workflow.invoke(
                    {
                        "query": query
                    }
                )

                report = result[
                    "final_report"
                ]

            research_status.success(
                "🔍 Research Agent : Completed"
            )

            news_status.success(
                "📰 News Agent : Completed"
            )

            finance_status.success(
                "💰 Finance Agent : Completed"
            )

            progress.progress(80)

            writer_status.warning(
                "✍️ Writer Agent : Generating Report"
            )

            time.sleep(0.5)

            writer_status.success(
                "✍️ Writer Agent : Completed"
            )

            progress.progress(100)

            end_time = time.time()

            execution_time = round(
                end_time - start_time,
                2
            )

            st.success(
                "✅ Analysis Complete!"
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Execution Time",
                    f"{execution_time}s"
                )

            with col2:
                st.metric(
                    "Agents",
                    "4"
                )

            with col3:
                st.metric(
                    "Status",
                    "Success"
                )

            st.markdown("---")

            st.subheader(
                "📑 Generated Report"
            )

            st.markdown(report)

            pdf_file = create_pdf(
                report,
                query
            )

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_file,
                file_name=f"{query}_Research_Report.pdf",
                mime="application/pdf"
            )

        except Exception as e:

            st.error(
                f"Error generating report: {str(e)}"
            )

    else:

        st.warning(
            "Please enter a company name or research topic."
        )