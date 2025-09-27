import streamlit as st
import requests

API_URL = "https://bpe-tokenizer.onrender.com/tokenize"

st.title("BPE Tokenizer Frontend")
st.write("Type a sentence and see how a tokenizer splits it!")

sentence = st.text_input("Enter a sentence: ")

if st.button("Tokenize"):
    if sentence.split():
        response = requests.post(API_URL, json={"sentence": sentence})

        if response.status_code == 200:
            data = response.json()
            st.json(data)
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
    else:
        st.warning("Please enter a sentence.")