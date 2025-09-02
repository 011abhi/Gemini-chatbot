import streamlit as st
import google.generativeai as genai
from api_key_file import api_key
genai.configure(api_key=api_key)
model=genai.GenerativeModel("gemini-pro")
st.title("CHATBOT")
user=st.text_input("Enter Message :")
if "chat_bot" not in st.session_state:
    st.session_state['chat_bot']=model.start_chat(history=[])
if 'history' not in st.session_state:
    st.session_state['history']=[]
button=st.button("Send Message")
if button and user:
    res=st.session_state["chat_bot"].send_message(user).text  
    st.session_state['history'].append((user,res))
    st.write(f"Bot:{res}")
show_history=st.button("show history")
if show_history and st.session_state['history']:
    for i,j in st.session_state['history']:
        st.write(f"user {i}" )
        st.write(f"user {j}")
    else:
        st.warning("NO history")
reset=st.button("Reset History")
if reset and st.session_state['history']:
    st.session_state['history'].clear()
    st.session_state['chat_bot']=model.start_chat(history=[])
    st.success('History cleared')
else:
    st.warning('No history to clear.')


st.markdown(
    """
    <style>
    .stApp {
        background-image: url('https://www.fastcapital360.com/wp-content/uploads/2021/03/graphic_01-2.gif');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        height: 100vh;
    }
    </style>
    """, 
    unsafe_allow_html=True
)

 




