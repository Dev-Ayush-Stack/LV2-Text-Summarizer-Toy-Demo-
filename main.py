#Pre-Requisites
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.summarize import load_summarize_chain


# LLM and key Loading Function 
def load_LLM(api_key):
    llm=ChatOpenAI(
        base_url="https://api.groq.com/openai/v1",
        model="openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.0,
    )
    return llm

# Page Title  
st.set_page_config(page_title="Text Summarizer")
st.title("Text Summarizer")

#Intro :Instructions

col1,col2=st.columns(2)

with col1:
    st.markdown("ChatGPT cannot summarize long texts. Now you can do it with this app.")

with col2:
    st.write("Contact wth [AP Solutions](https://portfolio-sandy-sigma-49.vercel.app/) to build your ai applications")

# Input your api key
st.markdown("## Enter Your API Key")
def get_api_key():
    input_text=st.text_input(label="Api Key",placeholder="Ex: gsk-2twmA8tfCb8un4...",key="groq_api_key",type="password")
    return input_text

user_api_key=get_api_key()

# Entering the text
txt_input=st.text_area(
    "Enter your Text",
    "",
    height =200
)
# Output 
st.markdown("### Here is your Summary:")

if txt_input:
    if not user_api_key:
        st.warning('Please insert OpenAI API Key. \
        Instructions [here](https://help.openai.com/en/articles/4936850-where-do-i-find-my-secret-api-key)', 
        icon="⚠️")
        st.stop()
    text_splitter=RecursiveCharacterTextSplitter(
        separators=["\n\n","\n"],
        chunk_size=5000,
        chunk_overlap=350
    )
    splitted_doc=text_splitter.create_documents([txt_input])
    llm=load_LLM(api_key=user_api_key)

    summarize_chain=load_summarize_chain(
        llm=llm,
        chain_type="map_reduce"
    )
    summary_output=summarize_chain.run(splitted_doc)
    st.write(summary_output)
