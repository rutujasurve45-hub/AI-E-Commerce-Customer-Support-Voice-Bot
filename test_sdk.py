from sarvamai import SarvamAI
import os
from dotenv import load_dotenv
load_dotenv() 

client = SarvamAI(
    api_subcription_key = os.getenv("Sarvam_API_KEY")
)
print(os.getenv("SARVAM_API_KEY"))

