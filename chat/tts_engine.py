# chat/tts_engine.py
from openai import OpenAI

client = OpenAI()  # 환경변수 OPENAI_API_KEY 사용

def text_to_speech(text: str, out_path: str = "speech.mp3") -> str:
    """
    text(문자열)를 받아서 MP3 파일로 저장하고, 파일 경로를 리턴.
    """
    with client.audio.speech.with_streaming_response.create(
        model="tts-1",
        voice="alloy",   # 기본 여자 목소리 느낌
        input=text,
    ) as response:
        response.stream_to_file(out_path)

    return out_path
