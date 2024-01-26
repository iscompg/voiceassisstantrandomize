import streamlit as st
st.set_page_config(page_title="your favourite virtual assisstant", page_icon="🌈", layout="wide")

with st.container():
    st.title("hi, i am AURA :wave:")
    st.header("i stand here to help you through your day-to-day activities")

with st.container():
    st.write("---")
    

with st.container():
    st.subheader("click the 'start' button below and say your command!!")
    if st.button("START"):
        st.write("Listening....")

with st.container():
    st.sidebar.header("About AURA")
    st.sidebar.markdown(
        "AURA is an intelligent voice assistant that understands everyday speech. It performs various activities and can help with your queries"
    )
