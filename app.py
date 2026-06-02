import streamlit as st
from services.stt import transcribe_audio
from services.support import get_response

st.set_page_config(
    page_title="E-Commerce Voice Bot",
    page_icon="🎙️"
)


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.title("AI E-Commerce Customer Support Voice Bot")

uploaded_file = st.file_uploader(
    "Upload Audio File",
    type=["wav", "mp3", "m4a"]
)

if uploaded_file:

    st.audio(uploaded_file)

    if st.button("Transcribe"):

        transcript = transcribe_audio(uploaded_file)
        response = get_response(transcript)

        # store memory
        st.session_state.chat_history.append({
            "role": "user",
            "content": transcript
        })

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })

        st.subheader("Transcript")
        st.write(transcript)

        st.subheader("Bot Response")
        st.write(response)

# show history (ADD AT END)
st.subheader("Conversation History")

for msg in st.session_state.chat_history:

    if msg["role"] == "user":
        st.write(f"👤 {msg['content']}")
    else:
        st.write(f"🤖 {msg['content']}")