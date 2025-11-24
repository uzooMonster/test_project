from chat.chat_engine import chat_and_speak

if __name__ == "__main__":
    user_msg = "테스트용으로 한 문장만 말해봐."
    reply, audio_path = chat_and_speak(user_msg)

    print("AI 답변:", reply)
    print("음성 파일 생성:", audio_path)
