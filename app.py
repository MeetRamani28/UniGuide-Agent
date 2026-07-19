import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from graph import app

st.set_page_config(page_title="UniGuide-Agent", page_icon="🎓")

st.title("🎓 UniGuide-Agent")

with st.sidebar:
    st.header("Student Profile")
    programme = st.selectbox("Select your programme:", ["BCA", "BBA", "B.Com (H)"])
    st.info(f"Active Profile: {programme} Student")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_query := st.chat_input("How can I help you today?"):
    # Append user message
    st.session_state.messages.append({"role": "human", "content": user_query})
    with st.chat_message("human"):
        st.markdown(user_query)

    with st.spinner("Thinking..."):
        result = app.invoke({
            "programme": programme,
            "messages": [("human", user_query)],
            "query_type": "",
            "retrieved_context": ""
        })
        
        ai_response = result['messages'][-1].content
        
        st.session_state.messages.append({"role": "ai", "content": ai_response})
        with st.chat_message("ai"):
            st.markdown(ai_response)