
import streamlit as st
import pandas as pd
import tempfile
import os

from database import get_schema, execute_query
from sql_generator import generate_sql
from validator import validate_sql


st.set_page_config(
    page_title="Natural Language to SQL AI",
    page_icon="🤖",
    layout="wide"
)

st.title("Natural Language to SQL AI Assistant")
st.caption("Ask questions about your database using natural language.")


# ---------------- DATABASE UPLOAD ----------------

st.subheader("Database")

uploaded_file = st.file_uploader(
    "Upload your SQLite database",
    type=["db", "sqlite", "sqlite3"]
)

# Save uploaded database temporarily
if uploaded_file is not None:

    uploaded_bytes = uploaded_file.getvalue()

    if st.session_state.get("uploaded_db_bytes") != uploaded_bytes:

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".db"
        )

        temp_file.write(uploaded_bytes)
        temp_file.close()

        st.session_state["uploaded_db_path"] = temp_file.name
        st.session_state["uploaded_db_bytes"] = uploaded_bytes


# Choose database
database_options = ["Sample database"]

if uploaded_file is not None:
    database_options.append("Uploaded database")

default_index = (
    1 if uploaded_file is not None else 0
)

database_choice = st.selectbox(
    "Choose database",
    database_options,
    index=default_index
)

if database_choice == "Uploaded database":

    db_path = st.session_state.get("uploaded_db_path")

else:

    db_path = "sample.db"


# Read database schema
try:

    schema = get_schema(db_path)

    if not schema.strip():
        st.warning("No tables found in this database.")

    else:
        st.success("Database connected successfully!")

except Exception as error:

    st.error(f"Database error: {error}")
    schema = ""


st.divider()


# ---------------- AI SQL GENERATION ----------------

st.subheader("Ask your database")

question = st.text_input(
    "Enter your question",
    placeholder="Example: Show the top 5 students by marks"
)

if st.button("Generate SQL", type="primary"):

    if not question.strip():

        st.warning("Please enter a question.")

    elif not schema:

        st.warning("Please select a valid database.")

    else:

        try:

            with st.spinner("AI is generating SQL..."):

                sql = generate_sql(question, schema)

                st.session_state["generated_sql"] = sql

                # Clear previous results
                st.session_state.pop("result_df", None)

        except Exception as error:

            st.error(f"AI Error: {error}")


# ---------------- DISPLAY SQL ----------------

if "generated_sql" in st.session_state:

    sql = st.session_state["generated_sql"]

    st.subheader("Generated SQL")
    st.code(sql, language="sql")

    if st.button("Execute SQL"):

        valid, result = validate_sql(sql)

        if not valid:

            st.error(result)

        else:

            try:

                columns, rows = execute_query(
                    result,
                    db_path
                )

                dataframe = pd.DataFrame(
                    rows,
                    columns=columns
                )

                st.session_state["result_df"] = dataframe

            except Exception as error:

                st.error(f"Query Error: {error}")


# ---------------- QUERY RESULTS ----------------

if "result_df" in st.session_state:

    dataframe = st.session_state["result_df"]

    st.subheader("Query Results")

    st.dataframe(
        dataframe,
        use_container_width=True
    )

    st.success(
        f"{len(dataframe)} rows returned."
    )

    # Export results as CSV
    csv_data = dataframe.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Results as CSV",
        data=csv_data,
        file_name="query_results.csv",
        mime="text/csv"
    )


st.divider()

st.subheader("Example questions")

st.markdown("""
- Show all records
- Find records with a specific condition
- Count records by category
- Calculate the average value
- Show the top 5 records
""")
