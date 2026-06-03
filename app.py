import streamlit as st
from services.stt import transcribe_audio
from services.llm import get_llm_response
from services.tts import text_to_speech

st.set_page_config(
    page_title="E-Commerce Voice Bot",
    page_icon="🎙️"
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.title("🎙️ AI E-Commerce Customer Support Voice Bot")

st.markdown("---")
st.subheader("📝 Chat with the Assistant")
user_message = st.text_input("Type your message:", key="chat_input")
if st.button("Send", key="send_chat"):
    if not user_message:
        st.warning("Please enter a message to send to the assistant.")
    else:
        assistant_reply = get_llm_response(user_message)
        if not assistant_reply:
            assistant_reply = "Error: No response received from assistant."
        
        st.write("**You:**", user_message)
        st.write("**Assistant:**", assistant_reply)

        st.session_state.chat_history.append({"role": "user", "content": user_message})
        st.session_state.chat_history.append({"role": "assistant", "content": assistant_reply})

        if assistant_reply and assistant_reply.startswith("Error:"):
            st.error(assistant_reply)
        else:
            audio_path = text_to_speech(assistant_reply)
            if not audio_path.startswith("Error"):
                st.subheader("🔊 AI Voice Response")
                st.audio(audio_path)
            else:
                st.error(audio_path)

st.markdown("---")
st.subheader("🎤 Upload Audio File")
uploaded_file = st.file_uploader(
    "Choose File",
    type=["wav", "mp3", "m4a"],
    key="audio_upload"
)
if uploaded_file:
    st.audio(uploaded_file)

    if st.button("Transcribe", key="transcribe_audio"):
        transcript = transcribe_audio(uploaded_file)
        if not transcript:
            transcript = "Error: No transcript received."
        if transcript.startswith("Error:"):
            st.error(transcript)
        else:
            st.subheader("Transcript")
            st.write(transcript)

            response = get_llm_response(transcript)
            if not response:
                response = "Error: No response received from assistant."
            st.subheader("Bot Response")
            st.write(response)

            st.session_state.chat_history.append({"role": "user", "content": transcript})
            st.session_state.chat_history.append({"role": "assistant", "content": response})

            if response.startswith("Error:"):
                st.error(response)
            else:
                audio_path = text_to_speech(response)
                if audio_path and not audio_path.startswith("Error"):
                    st.subheader("🔊 AI Voice Response")
                    st.audio(audio_path)
                else:
                    st.error(audio_path)

if st.session_state.chat_history:
    st.markdown("---")
    st.subheader("Conversation History")
    for item in st.session_state.chat_history:
        if item["role"] == "user":
            st.write(f"👤 {item['content']}")
        else:
            st.write(f"🤖 {item['content']}")

