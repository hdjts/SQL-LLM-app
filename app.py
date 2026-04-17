from dotenv import load_dotenv
load_dotenv() #load all the environment variables

import streamlit as st 
import os 
import sqlite3

import google.generativeai as genai

#Configuration of our api key
genai.configure(api_key= os.getenv("GOOGLE_API_KEY"))


#Function to lead google gemini model and provide a sql query comme reponse
def get_gemini_response(question, prompt):
    model = genai.GenerativeModel("gemini-3-flash-preview")
    response = model.generate_content([prompt,question])
    return response.text

#Function to retreive query from sql database
def read_sql_query(sql, db):
    connection = sqlite3.connect(db)
    cursor= connection.cursor()
    cursor.execute(sql)
    rows = cursor.fetchall()
    connection.commit()
    connection.close()

    for row in rows:
        print(row)
    return rows

#Prompt definiton
prompt = """
You are an expert in converting English questions into SQL queries!

The SQL database is named STUDENT and has the following columns:
NAME, CLASS, SECTION, MARKS.

For example:

Example 1:
How many entries of records are present?
SQL query:
SELECT COUNT(*) FROM STUDENT;

Example 2:
Tell me all the students studying in Data Science class.
SQL query:
SELECT * FROM STUDENT WHERE CLASS = "Data Science";

Important:
- Do NOT include ``` at the beginning or end.
- Do NOT include the word "sql" in the output.
- Only return the SQL query.
"""


#Streamlit App
st.set_page_config(page_title="I can retrieve any sql query")
st.header("Gemini App to Retrieve SQL Data")

question =  st.text_input("Input :", key="input")

submit=st.button("Ask the question")

#if submit is clicked
if submit:
    response = get_gemini_response(question,prompt)
    print(response)
    data = read_sql_query(response, "student.db")
    st.subheader("The Response is")
    for row in data:
        print(row)
        st.header(row)