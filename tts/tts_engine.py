# tts/tts_engine.py

from gtts import gTTS
import os
from datetime import datetime

# 출력 폴더 (없으면 자동 생성)
OUTPUT_DIR = "tts_outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def text_to_speech_korean(text: str) -> str:
    """
    한국어 텍스트를 mp3 음성 파일로 저장하고,
    저장된 파일 경로를 리턴한다.
    """
    # 파일 이름을 시간 기준으로 생성 (겹치지 않게)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"reply_{timestamp}.mp3"
    out_path = os.path.join(OUTPUT_DIR, filename)

    # gTTS로 mp3 저장
    tts = gTTS(text=text, lang="ko")
    tts.save(out_path)

    print(f"[TTS] Saved: {out_path}")
    return out_path
