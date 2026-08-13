import streamlit as st

from Modules.ir_qa import ir_answer
from Modules.food_qa import food_answer
from Modules.dialogue import dialogue_response


# Page settings
st.set_page_config(
    page_title="Intelligent QA Chatbot",
    page_icon="🤖"
)


st.title("🤖 Intelligent QA Chatbot")

st.write(
    "IR-Based QA + Food Recommendation Knowledge-Based QA"
)


# Select chatbot mode

option = st.radio(
    "Choose Question Answering Type:",
    [
        "IR Based QA",
        "Food Recommendation QA"
    ]
)


# User input

question = st.text_input(
    "Enter your question:"
)


# Generate answer

if question:


    # First check conversation
    response = dialogue_response(question)


    if response:

        st.success(response)


    else:

        if option == "IR Based QA":

            answer = ir_answer(question)

        else:

            answer = food_answer(question)


        st.success(answer)