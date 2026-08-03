import os

from langchain_classic.chains.summarize.map_reduce_prompt import prompt_template
from langchain_openai import ChatOpenAI
import streamlit as st
from langchain_core.prompts import PromptTemplate
from sqlalchemy import true

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
llm=ChatOpenAI(model="gpt-5.4-mini", api_key=OPENAI_API_KEY)

prompt = PromptTemplate(
    input_variables=['company', 'position',
                     'strengths', 'weaknesses'],
    template="""You are a career coach. Provide tailored interview tips for the
    position of {position} at {company}.
    Highlight your strengths in {strengths} and prepare for questions
    about your weaknesses such as {weaknesses}.""")

st.title("Interview Tips Generator LLM")

company = st.text_input("Enter your company?" , placeholder=" Ex:- ATT, Verizon, TMobile & etc")
position = st.text_input("which position are you applying for ?", placeholder="Ex: Software Enginer , AI Enginner & etc ")
strengths = st.selectbox("Strengths",["Hard Worker", " Workaholic"])
weaknesses = st.text_input("Enter your weaknesses ?")

if company and position and strengths and weaknesses:
    response = llm.invoke(prompt.format(company=company, position=position, strengths=strengths, weaknesses=weaknesses))
    st.write(response.content)
