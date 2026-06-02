import streamlit as st
from services.stt import transcribe_audio
from services.llm import get_llm_response

from services.support import get_response
from services.stt import transcript

response = get_llm_response(transcript)

st.set_page_config(
    page_title="E-Commerce Voice Bot",
    page_icon="🎙️"
)

st.title("🎙️ AI E-Commerce Customer Support Voice Bot")

uploaded_file = st.file_uploader(
    "Upload Audio File",
    type=["wav", "mp3", "m4a"]
)

if uploaded_file:

    st.audio(uploaded_file)

    if st.button("Transcribe"):

        with st.spinner("Processing Audio..."):

            transcript = transcribe_audio(uploaded_file)

            response = get_response(transcript)

        st.subheader("Transcript")
        st.write(transcript)

        st.subheader("Bot Response")
        st.write(response)