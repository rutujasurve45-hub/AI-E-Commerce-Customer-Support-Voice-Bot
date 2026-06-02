import os
import tempfile

from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

client = SarvamAI(
    api_subscription_key=os.getenv("SARVAM_API_KEY")
)


def transcribe_audio(uploaded_file):
    try:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        ) as temp_file:

            temp_file.write(uploaded_file.read())
            temp_file_path = temp_file.name

        with open(temp_file_path, "rb") as audio_file:

            response = client.speech_to_text.transcribe(
                file=audio_file,
                model="saaras:v3",
                mode="transcribe"
            )

        return response.transcript

    except Exception as e:
        return f"Error: {str(e)}"