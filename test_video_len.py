# test_video_len.py
import os
from video_pipeline.audio_utils import get_audio_duration
from video_pipeline.video_utils import make_driving_video_for_audio

# 1) 가장 최근 TTS mp3 자동 찾기
TTS_DIR = "tts_outputs"

def find_latest_mp3():
    files = [f for f in os.listdir(TTS_DIR) if f.endswith(".mp3")]
    if not files:
        raise FileNotFoundError("tts_outputs 폴더에 mp3 파일이 없습니다.")
    # 최신 파일 찾기
    files.sort()
    return os.path.join(TTS_DIR, files[-1])

if __name__ == "__main__":
    # 최신 mp3 파일 찾기
    audio_path = find_latest_mp3()
    print("사용할 mp3 파일:", audio_path)

    # 2) 오디오 길이 가져오기
    duration = get_audio_duration(audio_path)
    print("audio duration:", duration)

    # 3) 드라이빙 영상 생성
    base_video = "animations/driving.mp4"
    out_video = "outputs/test_driving_matched.mp4"

    make_driving_video_for_audio(base_video, duration, out_video)

    print("생성 완료:", out_video)
