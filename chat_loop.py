# chat_loop.py
from chat.chat_engine import chat_and_speak

def main():
    print("=== AI 여BJ 채팅 테스트 ===")
    print("종료하려면 q 또는 quit 입력\n")

    while True:
        user_message = input("시청자: ")

        if user_message.strip().lower() in ("q", "quit", "exit"):
            print("방송 종료합니다~")
            break

        # 1) 답변 생성 + 2) 음성 파일 생성
        reply, audio_path = chat_and_speak(user_message)

        print(f"BJ  : {reply}")
        print(f"[TTS] 생성된 음성 파일: {audio_path}")
        print("-" * 40)

if __name__ == "__main__":
    main()
