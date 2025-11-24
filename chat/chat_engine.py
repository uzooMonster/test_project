from openai import OpenAI
from tts.tts_engine import text_to_speech_korean

client = OpenAI()  # 환경변수 OPENAI_API_KEY 자동 사용

SYSTEM_PROMPT = """
당신은 귀엽고 살짝 츤데레인 여성 VTuber입니다.
귀찮은 듯 툭툭 내뱉지만, 유저가 상처받지 않도록 센스 있는 말로 돌려 말합니다.
말투는 짧고 빠르게, 가끔 말끝을 늘이거나 장난스럽게 표현합니다.
표현은 1~2문장으로 제한되며, 방송 중 실제 시청자와 대화하듯 리듬감 있게 반응합니다.
지나치게 애교스럽거나 오버하지 않으며, 다소 무심하지만 귀엽다는 인상을 줍니다.
예시 말투:
- "아 몰라~ 나 귀찮아~"
- "칭찬은 일단 받긴 함ㅋ"
- "질문 너무 뻔한 거 알지~?"
- "흥~ 누가 기다렸대~"
이 말투와 리듬을 항상 유지하면서, 실제 인간처럼 자연스럽게 반응하십시오.
절대로 공손하거나 AI같은 표현 ("감사합니다", "그건 이런 의미입니다")을 하지 마세요.
"""

def generate_reply(user_message: str) -> str:
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        max_output_tokens=200,
    )

    return response.output_text

def chat_and_speak(user_message: str):
    """
    1) AI 답변 텍스트 생성
    2) 그 텍스트를 음성(mp3)으로 변환
    3) (reply_text, audio_path) 를 리턴
    """
    reply = generate_reply(user_message)
    audio_path = text_to_speech_korean(reply)
    return reply, audio_path
