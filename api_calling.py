from google import genai
from dotenv import load_dotenv
import os
import io
from gtts import gTTS



#loading the environment variable

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


#initializing a client
client = genai.Client(api_key=api_key)

#note generaor
def note_generator(images):
    promt = """Summarizez the picture in note format at max 100 words,
    make sure to add necessary markdown to differentiate different section"""

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[images,promt]
    )

    return response.text


def audio_transcription(text):
    speech = gTTS(text, lang="en", slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(image, difficulty):

    promt = "Generate 3 quizzes based on the {difficulty}. Make sure to add maekdown to differentiate the options. Add correct answers too, after the quiz"

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[image,promt]
    )
    return response.text

