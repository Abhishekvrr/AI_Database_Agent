import streamlit as st
import time

from database import get_schema, execute_query
from gemini import generate_sql, explain_data
from charts import generate_chart
from flowcharts import generate_er_diagram

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Database Assistant",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------
# Session State
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# Sidebar
# ----------------------------
with st.sidebar:

    st.title("🤖 AI Database Assistant")

    st.success("Hackathon Project")

    st.markdown("---")

    st.subheader("Features")

    st.write("✅ Natural Language → SQL")
    st.write("✅ Database Query")
    st.write("✅ Charts")
    st.write("✅ ER Diagram")
    st.write("✅ AI Explanation")
    st.write("✅ CSV Download")

# ----------------------------
# Main Page
# ----------------------------
st.title("🤖 AI Database Assistant")

st.caption("Ask anything about your database.")

# ----------------------------
# Display Chat History
# ----------------------------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

        if "chart" in msg and msg["chart"] is not None:
            st.plotly_chart(msg["chart"], use_container_width=True)

        if "er" in msg:
            st.code(msg["er"])

# ----------------------------
# Chat Input
# ----------------------------
question = st.chat_input("Ask your database...")

if question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            lower = question.lower()

            # ----------------------------
            # ER Diagram
            # ----------------------------
            if (
                "er diagram" in lower
                or "entity relationship" in lower
                or "database diagram" in lower
                or "schema diagram" in lower
                or "draw database" in lower
            ):

                time.sleep(1)

                st.success("Database ER Diagram")

                diagram = generate_er_diagram()

                st.code(diagram)

                st.session_state.messages.append(
                    {
                        "role":"assistant",
                        "content":"Here is the ER Diagram of the database.",
                        "er":diagram
                    }
                )

            else:

                schema = get_schema()

                sql = generate_sql(
                    question,
                    schema,
                    st.session_state.messages
                )

                # Check if the requested table is not available
                if sql.strip() == "NOT_AVAILABLE":

                    available_tables = list(schema.keys())

                    st.warning("⚠️ Requested data is not available in this database.")

                    st.markdown("### Available Tables")

                    for table in available_tables:
                        st.write(f"• {table}")

                    st.stop()

                result = execute_query(sql)


                if isinstance(result, str):

                    if result == "Query executed successfully.":

                        st.success("✅ Query executed successfully.")
                        st.code(sql, language="sql")
                        st.stop()

                    else:

                        st.error("❌ SQL Execution Failed")
                        st.code(result)
                        st.stop()

                # Continue only if result is a DataFrame
                explanation = explain_data(result.to_string())

                fig = generate_chart(result)

                time.sleep(1)

                st.markdown("## 🧠 AI Explanation")

                st.write(explanation)

                st.markdown("## 📝 Generated SQL")

                st.code(sql, language="sql")

                st.markdown("## 📊 Query Result")

                st.dataframe(result)

                if fig is not None:

                    st.markdown("## 📈 Visualization")

                    st.plotly_chart(fig, use_container_width=True)

                csv = result.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇ Download CSV",
                    csv,
                    "query_result.csv",
                    "text/csv"
                )

                st.session_state.messages.append(
                    {
                        "role":"assistant",
                        "content":explanation,
                        "chart":fig
                    }
                )