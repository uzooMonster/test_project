# chat/chat_pipeline.py
from .chat_engine import generate_reply
from .tts_engine import text_to_speech

def chat_and_tts(user_message: str):
    reply = generate_reply(user_message)
    audio_path = text_to_speech(reply, "latest_reply.mp3")
    return reply, audio_path
