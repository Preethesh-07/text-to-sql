# from dotenv import load_dotenv
# load_dotenv() ## load all the environemnt variables

# import streamlit as st
# import os
# import sqlite3

# import google.generativeai as genai
# ## Configure Genai Key

# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ## Function To Load Google Gemini Model and provide queries as response

# def get_gemini_response(question,prompt):
#     model=genai.GenerativeModel('gemini-pro')
#     response=model.generate_content([prompt[0],question])
#     return response.text

# ## Fucntion To retrieve query from the database

# def read_sql_query(sql,db):
#     conn=sqlite3.connect(db)
#     cur=conn.cursor()
#     cur.execute(sql)
#     rows=cur.fetchall()
#     conn.commit()
#     conn.close()
#     for row in rows:
#         print(row)
#     return rows

# ## Define Your Prompt
# prompt=[
#     """
#     You are an expert in converting English questions to SQL query!
#     The SQL database has the name STUDENT and has the following columns - NAME, CLASS, 
#     SECTION \n\nFor example,\nExample 1 - How many entries of records are present?, 
#     the SQL command will be something like this SELECT COUNT(*) FROM STUDENT ;
#     \nExample 2 - Tell me all the students studying in Data Science class?, 
#     the SQL command will be something like this SELECT * FROM STUDENT 
#     where CLASS="Data Science"; 
#     also the sql code should not have ``` in beginning or end and sql word in output

#     """


# ]

# ## Streamlit App

# st.set_page_config(page_title="I can Retrieve Any SQL query")
# st.header("Gemini App To Retrieve SQL Data")

# question=st.text_input("Input: ",key="input")

# submit=st.button("Ask the question")

# # if submit is clicked
# if submit:
#     response=get_gemini_response(question,prompt)
#     print(response)
#     response=read_sql_query(response,"student.db")
#     st.subheader("The REsponse is")
#     for row in response:
#         print(row)
#         st.header(row)





from dotenv import load_dotenv
load_dotenv()  # Load variables from .env

import streamlit as st
import os
import sqlite3
from google import genai  # ✅ New official SDK

# ✅ Configure API key from environment
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("API key not found. Please set GOOGLE_API_KEY in your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

# Function to load Google Gemini model and provide queries as response
def get_gemini_response(question, prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",  # Latest fast model
        contents=[prompt[0], question]
    )
    return response.text.strip()

# Function to retrieve query from the database
def read_sql_query(sql, db):
    try:
        conn = sqlite3.connect(db)
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        conn.close()
        return rows
    except sqlite3.Error as e:
        return [f"SQL Error: {e}"]

# Define your prompt
prompt = [
    """
    You are an expert in converting English questions to SQL query!
    The SQL database has the name STUDENT and has the following columns:
    NAME, CLASS, SECTION.

    Example 1 - How many entries of records are present?  
    SQL: SELECT COUNT(*) FROM STUDENT;

    Example 2 - Tell me all the students studying in Data Science class?  
    SQL: SELECT * FROM STUDENT WHERE CLASS="Data Science";

    Rules:
    - Only output valid SQL
    - Do NOT include ``` or 'sql' markers
    - SQL should be ready to run directly
    """
]

# Streamlit App
st.set_page_config(page_title="I can Retrieve Any SQL query")
st.header("Gemini App To Retrieve SQL Data")

question = st.text_input("Input your question:", key="input")

if st.button("Ask the question"):
    sql_query = get_gemini_response(question, prompt)
    st.subheader("Generated SQL Query")
    st.code(sql_query, language="sql")

    results = read_sql_query(sql_query, "student.db")

    st.subheader("The Response is")
    for row in results:
        st.write(row)




